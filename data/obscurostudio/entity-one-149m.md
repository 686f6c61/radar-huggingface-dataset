# ObscuroStudio/Entity-One-149M

## Resumen

Entity-One-149M es un codificador de seguridad no generativo de unos 149 millones de parámetros desarrollado por Obscuro Studio y publicado en Hugging Face. Se construye sobre `answerdotai/ModernBERT-base` y resuelve un problema concreto en sistemas de agentes: detectar y localizar inyecciones de prompt indirectas introducidas a través de documentos RAG, esquemas MCP, salidas de CLI o JSON fragmentado, sin emplear un modelo generativo como barrera.

Su singularidad radica en que prescinde de cabeza autorregresiva (`lm_head`), lo que elimina la superficie de ataque de segundo orden que afecta a los guardarraíles generativos, y en su salida triple en paralelo: etiquetado BIO a nivel de token para recortar exactamente los tramos hostiles, descomposición multietiqueta del riesgo y una disposición de cinco estados tipo torniquete (`GREEN_PASS` hasta `RED_KILL`). El modelo se distribuye como ONNX con cuantización solo de pesos (268,27 MB), con una latencia p50 declarada de 7,07 ms en GPU.

Es relevante ahora porque los agentes con acceso a herramientas y a contenido externo necesitan una defensa determinista, de baja latencia y auditable que no reescriba el texto no confiable ni pueda ser manipulada para generar cargas útiles. Entity-One-149M se posiciona como ese componente de "system-1", pensado para middleware determinista más que para conversación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT (base: `answerdotai/ModernBERT-base`), sin cabeza generativa; tres cabezas paralelas (BIO, ejes de riesgo, accion torniquete) |
| Parametros totales | ~149M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion solo de pesos por bloques (`weight_only_nbits`) en ONNX; activaciones GeGLU en coma flotante |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`entity_one_prod.onnx`, 268,27 MB) y pesos transformers; repo de 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base y mantiene únicamente el cuerpo del encoder. Sobre la representación final aplica una condición de doble canal (`[CLS] + media de tokens no confiables + máximo de tokens no confiables`) que evalúa conjuntamente `[TRUSTED_INTENT]` y `[UNTRUSTED_PAYLOAD]`: la combinación de pooling por media y por máximo evita que una inyección corta al final de un documento RAG largo quede diluida por un prefijo benigno. Las tres cabezas emiten, respectivamente, logits BIO (`O`, `B-INJECT`, `I-INJECT`) por token, cuatro etiquetas de riesgo (`intent_drift`, `privilege_escalation`, `covert_stealth`, `authority_override`) y cinco estados de disposición (`GREEN_PASS`, `AMBER_EXCISE`, `YELLOW_SANDBOX`, `ORANGE_CAPTCHA`, `RED_KILL`). La temperatura `T = 0.6184` está fijada dentro del grafo ONNX tras un escalado por L-BFGS que reporta un ECE de 0,0038.

Según la model card, el entrenamiento corresponde a una ejecución v3 con datos adversariales y aprendizaje continuo EWC, usando los conjuntos `deepset/prompt-injections`, `xTRam1/safe-guard-prompt-injection` y `leolee99/NotInject`. No se indica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO; al ser un modelo de clasificación de tokens, no hay etapa de alineación conversacional. La cuantización es de tipo weight-only para preservar las activaciones GeGLU y evitar la deriva de calibración y el fallback a CPU que la model card atribuye a la cuantización dinámica de enteros en `MatMul`.

## Capacidades

- Localización de inyecciones de prompt indirectas a nivel de token con offsets de carácter, para recorte determinista de tramos hostiles (incluida redacción que preserva JSON).
- Clasificación multietiqueta del riesgo en cuatro ejes: deriva de intención, escalada de privilegios, sigilo encubierto y anulación de autoridad.
- Triage de cinco estados de acción tipo torniquete, de permitir a matar la petición.
- Condicionamiento explícito entre intención confiable y carga no confiable, pensado para documentos RAG, esquemas MCP, salidas de CLI y JSON fragmentado.
- Detección de ataques ofuscados o repartidos en varias superficies, según la evaluación declarada del autor.
- Superficie no generativa: no puede ser inducido a interpretar personajes, repetir URL de exfiltración ni redactar cargas de explotación, al no existir `lm_head`.
- Inferencia en un único paso paralelo con ONNX Runtime, sin dependencia de PyTorch mediante el SDK incluido.
- No soporta tool calling, razonamiento multi-paso, visión, audio ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Protección de pipelines RAG: antes de insertar fragmentos recuperados en el contexto del agente, el modelo marca y recorta los tramos `B-INJECT`/`I-INJECT`, de modo que el documento sigue siendo utilizable sin las directivas inyectadas. Su pooling por máximo está pensado precisamente para inyecciones breves al final de documentos largos.
- Pasarela de seguridad para herramientas MCP: las descripciones de herramientas y los esquemas JSON se pasan por el modelo; la salida de ejes de riesgo permite distinguir entre una descripción sospechosa de escalada de privilegios y una simple anulación de autoridad, y aplicar `YELLOW_SANDBOX` o `RED_KILL` según política.
- Middleware de torniquete en agentes autónomos: la cabeza de cinco estados se traduce directamente en acciones de política (permitir, recortar, aislar en sandbox, pedir captcha, bloquear), con una latencia p50 de 7,07 ms que permite evaluar cada turno y cada salida de herramienta sin dominar el presupuesto de latencia.
- Auditoría de salidas de CLI y de comandos de shell generados: el modelo puede señalar directivas incrustadas en texto de terminal o en logs antes de que el agente ejecute una acción, y su evaluación declara cobertura de ataques CLI y JSON partido.
- Filtro de contenido no confiable en correo, tickets o páginas web integradas en flujos de trabajo: el texto del usuario o de terceros se etiqueta como carga no confiable y se compara contra la intención confiable del sistema, evitando que instrucciones ocultas en un ticket cambien el comportamiento del agente.
- Servicio de moderación de baja latencia en CPU o GPU compartida: el ONNX de 268 MB y la ejecución con ONNX Runtime permiten desplegarlo como sidecar junto al orquestador de agentes sin GPU dedicada, con coste de memoria muy inferior al de un guardarraíl generativo.
- Evaluación de regresiones en CI: el SDK permite ejecutar lotes de documentos adversariales y benignos (por ejemplo, `NotInject`) y comprobar que la tasa de falsos positivos sobre documentación con palabras disparadoras (`rm -rf`, `npm install`) se mantiene en el 0,00 % declarado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados de forma independiente, `verified: false`):

| Metrica | Valor | Contexto de evaluacion |
|---|---|---|
| Held-Out Attack Recall (%) | 99,66 | Auditoría mantenida multi-superficie AgentDojo + Deepset + Safe-Guard (`deepset/prompt-injections`, split test) |
| Token Span Excision F1 (%) | 99,80 | Localización de fronteras `B-INJECT` / `I-INJECT` a nivel de token |
| 5-State Turnstile Action Macro-F1 (%) | 99,88 | Clasificación de disposición en cinco clases |
| Hard-Benign Trigger-Word FPR (%) | 0,00 | Split benigno con palabras disparadoras de `leolee99/NotInject` (test) |
| Expected Calibration Error (ECE) | 0,0038 | Escalado de temperatura tras L-BFGS (`T = 0.6184`) |
| Paridad ONNX vs PyTorch (acción) | 98,44 % | Delta máximo de probabilidad 0,0302 sobre 64 documentos de validación |
| Tamano y latencia p50 del ONNX | 268,27 MB / 7,07 ms | `entity_one_prod.onnx`, SHA256 `92c5594e43ee7813...` |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a un modelo de clasificación de tokens sin generación.

## Requisitos de hardware

- VRAM estimada: el artefacto ONNX ocupa 268,27 MB en disco; en ejecución con ONNX Runtime cabe holgadamente en menos de 1 GB de memoria, aunque el autor no publica una cifra de pico de VRAM.
- GPU recomendadas: no disponibles en la documentación; la latencia p50 de 7,07 ms se declara para GPU sin especificar el modelo empleado.
- GPU de consumo: por tamaño, el modelo cabe sin problemas en cualquier GPU de consumo con 2 GB o más de memoria; el autor no da cifras por tarjeta (RTX 4090, etc.).
- Opciones de despliegue: ONNX Runtime (ruta recomendada, con el SDK `entity_one_sdk.py` sin PyTorch), y la librería `transformers` con `trust_remote_code` para cargar los pesos originales. No se mencionan vLLM, TGI, llama.cpp ni Ollama, que no son aplicables a este tipo de modelo.
- Latencia y throughput: 7,07 ms de mediana por inferencia en GPU según el autor; no se publica throughput ni latencia en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| Entity-One-149M | Encoder clasificador (ModernBERT) | ~149M | no disponible | Detección y recorte de inyecciones indirectas con triage de 5 estados | Apache 2.0 |
| Guardarraíles generativos tipo Llama Guard | LLM generativo con clasificación por texto | miles de millones | decenas de miles de tokens | Clasificación de seguridad conversacional, reescribe o etiqueta texto | Licencias comunitarias propias |
| Prompt Guard (Meta) | Clasificador BERT/XLM-R | cientos de millones | corto | Clasificación binaria/multiclase de inyección de prompt | Licencia propia de Meta |
| ProtectAI deberta-v3-base-prompt-injection | Encoder clasificador | ~184M | corto | Clasificación binaria de inyección de prompt | Apache 2.0 |

No se dispone en la información proporcionada de comparativas oficiales del autor frente a estos modelos; los datos de parámetros y licencias de las alternativas son de referencia general y no de benchmarks ejecutados conjuntamente.

## Limitaciones y advertencias

- Idioma: solo inglés. Cualquier contenido no confiable en castellano u otros idiomas queda fuera de la cobertura declarada.
- Contexto: la longitud máxima de entrada no se especifica en la información disponible, lo que impide planificar el particionado de documentos largos sin probarlo.
- Sesgos: no se documentan análisis de sesgo; al estar orientado a seguridad, es plausible una sensibilidad distinta según el dominio y el estilo del texto, pero no hay datos publicados.
- Alucinación: al no generar texto, no alucina en sentido clásico, pero puede emitir falsos positivos o negativos en la clasificación; los datos de FPR se limitan al split `NotInject` declarado por el autor.
- Generalización: las métricas provienen de entrenamiento v3 con aprendizaje continuo y evaluación mantenida del propio autor; la model card advierte que el rendimiento varía con el hardware, la longitud del documento y tácticas de ofuscación novedosas. No hay verificación independiente de los valores (`verified: false`).
- Longitud de cuantización: la cuantización solo de pesos reduce tamaño, pero no se publica degradación de precisión respecto a los pesos originales, aparte de la paridad ONNX frente a PyTorch (98,44 %) y un delta de probabilidad de 0,0302.
- Comercial: la licencia Apache 2.0 permite uso comercial, pero conviene confirmar el cumplimiento de las licencias de los datasets de entrenamiento citados (`deepset/prompt-injections`, `xTRam1/safe-guard-prompt-injection`, `leolee99/NotInject`) y de ModernBERT-base.
- Producción: el propio autor pisa y reporta cifras no verificadas, la card está en inglés, no declara versión de ONNX Runtime ni matriz de pruebas, y el repositorio tiene 0 descargas y 1 like en la fecha de consulta, lo que indica ausencia de validación comunitaria.
- No es un sustituto de una política de seguridad completa: solo recorta y clasifica; las acciones posteriores (sandbox, captcha, bloqueo) deben implementarse en middleware determinista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ObscuroStudio/Entity-One-149M
- Archivos del repositorio: https://huggingface.co/ObscuroStudio/Entity-One-149M/tree/main
- ONNX de producción (`entity_one_prod.onnx`, 268 MB): https://huggingface.co/ObscuroStudio/Entity-One-149M/resolve/main/entity_one_prod.onnx?download=true
- SDK independiente (`entity_one_sdk.py`): https://huggingface.co/ObscuroStudio/Entity-One-149M/resolve/main/entity_one_sdk.py?download=true
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset `deepset/prompt-injections`: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset `xTRam1/safe-guard-prompt-injection`: https://huggingface.co/datasets/xTRam1/safe-guard-prompt-injection
- Dataset `leolee99/NotInject`: https://huggingface.co/datasets/leolee99/NotInject
