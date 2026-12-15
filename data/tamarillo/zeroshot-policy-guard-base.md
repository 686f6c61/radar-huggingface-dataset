# Tamarillo/zeroshot-policy-guard-base

## Resumen

Tamarillo/zeroshot-policy-guard-base es un clasificador zero-shot multilingue de 307,5 millones de parametros desarrollado por Tamarillo, orientado a la aplicacion de politicas (policy enforcement), moderacion de contenido y clasificacion NLI (inferencia de lenguaje natural). Se construye sobre el encoder jhu-clsp/mmBERT-base, un modelo de arquitectura ModernBERT multilingue con 8.192 posiciones maximas de embedding, y se distribuye como sustituto directo del pipeline `zero-shot-classification` de Transformers con dos clases de salida (0: entailment, 1: not_entailment).

El modelo cubre 23 idiomas y esta disenado para escenarios donde no se dispone de datos etiquetados por dominio: clasificacion de temas, intenciones de usuario, cumplimiento de politicas y deteccion de clausulas contractuales. Su relevancia actual radica en que combina cobertura multilingue amplia, licencia Apache-2.0 permisiva y exportacion a ONNX y transformers.js, lo que permite desplegarlo tanto en servidores GPU como en navegador o entornos edge sin dependencias de codigo remoto.

La version v3 anade supervision deductiva de NLI en los 15 idiomas de XNLI y 8 locales adicionales de MASSIVE, con mejoras notables en ContractNLI (AUC de 0,626 a 0,668) y XNLI (ROC-AUC de 0,882 a 0,891).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT multilingue (mmBERT-base), encoder transformer con RoPE y pooling por media |
| Parametros totales | 307.531.778 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 posiciones maximas de embedding; entrenado hasta 3.584 tokens, evaluado hasta 4.096 tokens, paridad ONNX verificada hasta 2.048 tokens |
| Tipos de cuantizacion | ONNX (exportacion); cuantizaciones adicionales no disponibles |
| Idiomas soportados | 23: en, ar, bg, de, el, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, sw, th, tr, ur, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Pipeline | zero-shot-classification (clasificacion de 2 clases: entailment / not_entailment) |
| Modelo base | jhu-clsp/mmBERT-base |
| Tamano del repositorio | 11,2 GB |
| Implementacion de atencion | eager (sin trust_remote_code) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT (mmBERT-base) con 307,5 millones de parametros, 8.192 posiciones maximas de embedding y pooling por media sobre la representacion final. La implementacion usa atencion eager y no requiere `trust_remote_code`, lo que simplifica su integracion en pipelines estandar de Transformers (>= 4.48.0). La salida es una cabeza de clasificacion binaria que se interpreta como entailment (clase 0) frente a not_entailment (clase 1), compatible con el template `hypothesis_template` del pipeline zero-shot.

El entrenamiento combina conjuntos NLI multilingues (MultiNLI, XNLI, WANLI, C2D-and-D2C-MiniCheck, SummEdits), datos sinteticos de zero-shot (synthetic_zeroshot_mixtral_v0.1), datasets de intencion y escenario (Amazon MASSIVE), datos de seguridad de contenido (PolyGuardMix, Aegis-AI-Content-Safety-Dataset-2.0) y dos datasets propios de Tamarillo: multilingual-nli-clause-entailment-2026 (15 idiomas) y multilingual-zeroshot-policy-2026 (10 idiomas). La version v3 incorpora supervision deductiva directa de NLI en los 15 idiomas de XNLI mas 8 locales adicionales. No se especifica el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO (en un encoder de clasificacion no es lo habitual).

## Capacidades

- Clasificacion zero-shot de texto en 23 idiomas mediante pares (premisa, hipotesis) con etiquetas candidatas arbitrarias.
- Inferencia de lenguaje natural (NLI) binaria: entailment frente a not_entailment.
- Aplicacion de politicas y guardrails: deteccion de solicitudes que violan normativas definidas por el usuario.
- Clasificacion de temas e intenciones de usuario (entrenado con datos tipo CLINC150, Banking77, Amazon MASSIVE).
- Clasificacion multietiqueta (`multi_label=True` en el pipeline).
- Analisis de clausulas contractuales y documentos legales (evaluado en ContractNLI).
- Clasificacion de seguridad de contenido (entrenado con PolyGuardMix y Aegis 2.0).
- Soporte de contexto largo: hasta 4.096 tokens en evaluacion, 3.584 en entrenamiento.
- Exportacion a ONNX y ejecucion en navegador via transformers.js.
- No soporta generacion de texto, tool calling, agentes ni vision: es un encoder de clasificacion.

## Casos de uso

- Moderacion de contenido en produccion: el modelo clasifica mensajes de usuario contra politicas definidas como etiquetas candidatas ("discurso de odio", "contenido sexual", "spam"), aprovechando su entrenamiento con PolyGuardMix y Aegis 2.0 y su cobertura de 23 idiomas para plataformas globales.
- Enrutamiento de intenciones en asistentes conversacionales: con `hypothesis_template="This text is about {}."` se clasifican consultas de usuario en categorias de negocio (soporte, facturacion, cancelacion) sin necesidad de reentrenar, gracias a su rendimiento de 0,875 en CLINC150 y 0,713 en Banking77.
- Revision de contratos y clausulas legales: el modelo evalua si un fragmento de NDA cumple o incumple una clausula candidata (AUC 0,668 en ContractNLI), util para precribado automatizado de documentos antes de revision humana.
- Guardrails en pipelines de LLM: como clasificador previo o posterior a un modelo generativo, verifica si una peticion o respuesta cumple las politicas de la organizacion, con latencia de milisegundos en GPU.
- Clasificacion de tickets y correos multilingues: en centros de soporte con clientes en 15 o mas idiomas, asigna topicos y prioridades sin datos etiquetados propios, usando SIB-200 (F1 macro 0,796 en 15 idiomas) como referencia de rendimiento OOD.
- Deteccion de temas en flujos de noticias y redes sociales: clasifica articulos o publicaciones en categorias editoriales (AG News, F1 0,765) para sistemas de recomendacion o monitorizacion de marca.
- Despliegue en navegador o edge: la exportacion ONNX y el soporte de transformers.js permiten ejecutar la clasificacion de politicas en el cliente, reduciendo costes de servidor y latencia de red en aplicaciones web.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en seis suites OOD estrictamente zero-shot y una prueba de aguja en contexto largo:

| Suite | Metrica | Valor |
|---|---|---|
| OOD SIB-200 (15 idiomas) | Macro F1 | 0,796 |
| OOD CLINC150 (10 clases) | Accuracy | 0,875 |
| OOD XNLI (15 idiomas) | Macro ROC-AUC | 0,891 |
| OOD AG News | Macro F1 | 0,765 |
| OOD Banking77 (10 clases) | Accuracy | 0,713 |
| OOD ContractNLI | ROC-AUC | 0,668 |

Evolucion v2 a v3 declarada por el autor: XNLI ROC-AUC de 0,882 a 0,891 (ingles de 0,966 a 0,969), ContractNLI AUC de 0,626 a 0,668, CLINC150 de 0,863 a 0,875, Banking77 de 0,710 a 0,713, SIB-200 de 0,801 a 0,796 y AG News de 0,775 a 0,765. El autor compara ContractNLI con bge-m3-zeroshot-v2.0-c (0,638). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB para los pesos (307,5M parametros x 4 bytes), mas overhead de activaciones; en bf16 o fp16 baja a unos 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en precision media; el autor reporta latencias p50 de 13,9 ms (64 tokens) y 18,9 ms (2K tokens) en una NVIDIA A100-SXM4-40GB con batch size 1.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con suficiente memoria compartida, dado el reducido tamano del modelo.
- Opciones de despliegue: Transformers (pipeline zero-shot-classification), ONNX Runtime, transformers.js para navegador; no se mencionan vLLM, llama.cpp ni Ollama (no aplicables a un encoder de clasificacion).
- Throughput y latencia: 13,9 ms para secuencias de 64 tokens y 18,9 ms para 2K tokens en A100 (bs=1, bf16). El rendimiento en CPU o GPU de consumo no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Contexto | Idiomas | OOD XNLI 15L AUC | OOD ContractNLI AUC | OOD CLINC150 Acc |
|---|---:|---|---|---|---:|---:|---:|
| Tamarillo/zeroshot-policy-guard-base (v3) | 307,5M | Apache-2.0 | 8K (eval 4K) | 23 | 0,891 | 0,668 | 0,875 |
| Tamarillo/zeroshot-policy-guard-small (v3) | 140,6M | Apache-2.0 | 8K | Multilingue | 0,870 | No disponible | 0,845 |
| Tamarillo/zeroshot-policy-guard-tiny-en (v2) | 32,0M | Apache-2.0 | 8K | Ingles | 0,670 (EN 0,958) | 0,669 | 0,780 |
| bge-m3-zeroshot-v2.0-c | No disponible | No disponible | No disponible | Multilingue | No disponible | 0,638 | No disponible |

Los datos de los modelos de la familia Tamarillo y de bge-m3-zeroshot-v2.0-c provienen de la tabla comparativa del autor. No se dispone de comparativas con otros clasificadores zero-shot (por ejemplo, mDeBERTa-v3-mnli-xnli) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un encoder de clasificacion: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no debe usarse como modelo conversacional.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); conviene reproducirlos en el dominio objetivo antes de confiar en ellos.
- Riesgo de alucinacion en el sentido de falsos positivos de entailment: en tareas de guardrails, una clasificacion erronea puede dejar pasar contenido no permitido o bloquear contenido legitimo; se recomienda umbral calibrado y revision humana en casos limite.
- El contexto efectivo de entrenamiento es de 3.584 tokens, aunque el modelo soporta hasta 8.192 posiciones; el rendimiento mas alla de 4.096 tokens no esta garantizado.
- La cobertura de 23 idiomas no implica rendimiento uniforme: SIB-200 en 15 idiomas (F1 0,796) es notablemente inferior al rendimiento en ingles, y ContractNLI (AUC 0,668) indica margen de mejora en dominios legales.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero los datasets de terceros usados en el entrenamiento (PolyGuardMix, Aegis 2.0, MultiNLI, etc.) tienen sus propias condiciones que conviene revisar si se redistribuye el modelo.
- El repositorio ocupa 11,2 GB, muy por encima del tamano de los pesos (307,5M parametros), probablemente por artefactos ONNX y ficheros de evaluacion; verificar el contenido antes de descargarlo en entornos con cuota.
- No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset, lo que dificulta evaluar sesgos de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/zeroshot-policy-guard-base
- Dataset multilingual-nli-clause-entailment-2026: https://huggingface.co/datasets/Tamarillo/multilingual-nli-clause-entailment-2026
- Dataset multilingual-zeroshot-policy-2026: https://huggingface.co/datasets/Tamarillo/multilingual-zeroshot-policy-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/zeroshot-policy-guard-demo
- Modelo base jhu-clsp/mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
