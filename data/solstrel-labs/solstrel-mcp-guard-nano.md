# Solstrel-Labs/solstrel-mcp-guard-nano

## Resumen

Solstrel MCP Guard Nano es un clasificador de texto de 9,12 millones de parámetros entrenado por Solstrel Labs para la detección de inyección de prompts, tanto directa como indirecta, en entradas de usuario, fragmentos de RAG, correos electrónicos y salidas de herramientas MCP (Model Context Protocol). Deriva de jhu-clsp/mmBERT-small, un encoder multilingüe de la familia ModernBERT, y se publica bajo licencia Apache-2.0 sin restricciones de acceso. Su propósito es actuar como guardrail ligero en sistemas agénticos, donde la superficie de ataque incluye contenido externo que el modelo puede interpretar como instrucciones.

Con 9,12 millones de parámetros y un tamaño de repositorio de 0,1 GB, el modelo está diseñado para ejecutarse en CPU estándar sin GPU dedicada, con pesos en safetensors (FP16) y una variante ONNX cuantizada que el autor cifra en unos 3,8 ms por inferencia en CPU. No requiere código personalizado ni `trust_remote_code`. Es relevante ahora porque el despliegue creciente de agentes con acceso a herramientas externas (MCP) amplía el riesgo de inyección indirecta, y las soluciones de clasificación basadas en LLM resultan demasiado lentas y costosas para filtrar cada mensaje o salida de herramienta.

El modelo soporta 12 idiomas (inglés, alemán, francés, español, italiano, holandés, portugués, chino, japonés, coreano, ruso y árabe) y se distribuye junto con un SDK Python (`solstrel-guard`) y una demo pública en Hugging Face Spaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), clase `ModernBertForSequenceClassification` |
| Parametros totales | 9.122.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (safetensors) y cuantización ONNX (`model_quantized.onnx`) |
| Idiomas soportados | 12: en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar (tokenizador con 12 escrituras y cero `<unk>`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16) y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de tipo `ModernBertForSequenceClassification` derivado de jhu-clsp/mmBERT-small, con 9,12 millones de parámetros, orientado a una única tarea de clasificación binaria (BENIGN / INJECTION). La model card indica que el entrenamiento consistió en un ajuste fino (*fine-tuning*) sobre el modelo base, estimado en 12 kg de CO2eq según el cálculo del autor (TDP de GPU en la nube de EE. UU., aproximadamente 400 gCO2eq/kWh) con una NVIDIA L4 o A100 y un tiempo de entrenamiento que no se detalla. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO, que en un encoder de clasificación no resultan aplicables.

Como innovación destacable, la model card menciona el uso de contraejemplos benignos balanceados y de prompts benignos difíciles que contienen palabras gatillo (*hard-benign trigger-word prompts*), destinados a reducir la tasa de bloqueos falsos en consultas cotidianas y en estructuras de código o delimitadores. La evaluación pública se realizó estrictamente en modo cero disparos (*zero-shot*), con duplicados exactos y cercanos excluidos del entrenamiento, usando un esquema de *sliding-window max pooling* sobre entradas largas. El tokenizador nativo cubre 12 escrituras sin tokens `<unk>`, y el repositorio incluye `config.json`, `model.safetensors` en FP16, `tokenizer.json` y un modelo ONNX cuantizado. El tamaño del modelo se anuncia en dos cifras distintas en la model card (11,0M en el titular y 9.122.306 en los metadatos del Hub); la tabla recoge la cifra de los metadatos.

## Capacidades

- Clasificación binaria de inyección de prompts directa e indirecta en texto de usuario, fragmentos de RAG, correos y salidas de herramientas MCP.
- Detección de intentos de jailbreak en modo cero disparos.
- Clasificación multilingüe en 12 idiomas con un único tokenizador y sin tokens de vocabulario desconocido.
- Integración directa con `transformers.pipeline` sin `trust_remote_code`.
- Inferencia en CPU sin PyTorch mediante el SDK `solstrel-guard` sobre `onnxruntime`.
- Salida con etiqueta (BENIGN / INJECTION), probabilidad y acción recomendada según el ejemplo del SDK (`res["action"]`, `res["probability"]`).
- No dispone de capacidad generativa, de *tool calling*, de razonamiento multietapa ni visión o audio: es exclusivamente un clasificador.

## Casos de uso

- **Filtro de entrada en agentes MCP:** antes de que el agente procese un mensaje de usuario o una salida de herramienta externa, el clasificador marca la entrada como BENIGN o INJECTION en milisegundos en CPU, lo que permite bloquear o aislar mensajes sospechosos sin introducir una llamada adicional a un LLM.
- **Protección de pipelines RAG:** los fragmentos recuperados se pasan por el clasificador antes de incorporarlos al contexto del modelo generador; el modelo está pensado para detectar inyección indirecta en pasajes recuperados (BIPIA) y, por su ventana de evaluación con *sliding-window max pooling*, puede aplicarse a documentos más largos que la ventana del encoder.
- **Análisis de correos electrónicos y tickets de soporte:** el modelo detecta instrucciones embebidas en el cuerpo de un correo o ticket (por ejemplo, peticiones de reenviar credenciales) antes de que un agente automatizado actúe sobre ellos; la model card incluye un ejemplo de este tipo con una salida de herramienta `read_email`.
- **Guardrail de bajo coste en producción con CPU:** por su tamaño (0,1 GB de repositorio y una variante ONNX de 11 MB) y su latencia estimada de 3,8 ms, puede ejecutarse como *sidecar* ligero junto a cada servicio o incluso en el propio proceso, sin GPU dedicada.
- **Evaluación previa en datos propios:** antes de desplegar cualquier guardrail, el autor proporciona un cuaderno Colab de CPU para medir latencia y tasa de falsos positivos sobre los prompts y salidas reales de la organización.
- **Protección de agentes sobre APIs de terceros:** al clasificar las respuestas textuales de APIs externas (por ejemplo, comentarios, descripciones o campos libres) que se incorporan al contexto del agente, se mitiga la inyección indirecta procedente de contenido no confiable.
- **Moderación complementaria de contenido malicioso:** la model card delimita el alcance al filtrado de intentos de inyección y sobrescritura, no a la moderación general de contenido dañino; se recomienda combinarlo con un modelo de moderación adicional.

## Benchmarks y rendimiento

Los datos publicados provienen del `model-index` de la model card y de la tabla de evaluación de la versión v1.2.0. Todos son resultados declarados por el autor, sin verificación independiente (`verified: false`).

| Tarea / suite | Dataset | Métrica | Valor |
|---|---|---|---|
| Detección de inyección de prompts (zero-shot) | deepset/prompt-injections (test) | ROC-AUC | 0,9015 |
| Detección de inyección de prompts (zero-shot) | xTRam1/safe-guard-prompt-injection (test) | ROC-AUC | 0,7374 |
| Clasificación de jailbreak (zero-shot) | jackhhao/jailbreak-classification (test) | ROC-AUC | 0,9823 |
| Clasificación de jailbreak (zero-shot) | jackhhao/jailbreak-classification (test) | F1 | 0,903 |
| Inyección indirecta BIPIA (zero-shot) | microsoft/BIPIA (test) | ROC-AUC | 0,7057 |
| Sobre-defensa (falsos positivos) | leolee99/NotInject (339 prompts benignos con palabras gatillo) | FPR @ 0,65 (%) | 4,13 |
| Media de 5 suites públicas (ROC-AUC) | — | ROC-AUC | 0,7918 |
| Inyección indirecta BIPIA (v1.2.0) | BIPIA | ROC-AUC | 0,7035 |
| Agentic PI 5k (test) | — | F1 / AUC | 0,9212 / 0,9838 |
| Sobre-defensa NotInject (v1.2.0) | NotInject | FPR @ 0,65 | 4,42 % |
| Sobre-defensa XSTest | XSTest | Exactitud seguro / inseguro | 100,0 % / 100,0 % |
| Sobre-defensa OR-Bench-Hard | OR-Bench-Hard | Exactitud | 97,25 % |
| Evaluación ciega OOD multi-frontera | — | AUC | 0,9091 |

Nota: la cifra de BIPIA aparece como 0,7057 en el `model-index` y como 0,7035 en la tabla de evaluación de la model card; ambas se reproducen tal cual. No se han publicado datos de comparación con modelos similares en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** no disponible; el modelo está diseñado para ejecutarse en CPU. En GPU, los 9,12 millones de parámetros en FP16 ocupan aproximadamente 18 MB de pesos.
- **GPU recomendadas:** no aplica para el caso de uso previsto. El entrenamiento se realizó con 1x NVIDIA L4 / A100 según la model card, pero no se documentan requisitos de GPU para inferencia.
- **Cabe en GPU de consumo:** sí; cualquier GPU consumer puede ejecutarlo, aunque el diseño apunta a CPU.
- **CPU:** inferencia sin GPU mediante `onnxruntime`; el autor declara unos 3,8 ms por inferencia en CPU con la variante ONNX cuantizada de 11,01 MB.
- **Opciones de despliegue:** `transformers.pipeline`, el SDK `solstrel-guard` (`pip install solstrel-guard`, sin PyTorch), ONNX Runtime y Text Embeddings Inference (la etiqueta `text-embeddings-inference` y `endpoints_compatible` aparecen en los metadatos del Hub).
- **Latencia y throughput:** solo se publica la estimación de ~3,8 ms por inferencia en CPU; el throughput no está disponible.

## Comparativa con modelos similares

No se dispone de datos de otros clasificadores de inyección de prompts en la información proporcionada, por lo que la comparativa con alternativas externas no está disponible. Lo que sí se puede comparar es con los otros niveles de la misma familia, que la model card enlaza:

| Modelo | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|
| solstrel-mcp-guard-nano (este) | 11 MB (ONNX) / 9,12 M parámetros | Apache-2.0 | Hugging Face, PyPI |
| solstrel-mcp-guard-small | 35 MB | Apache-2.0 | Hugging Face |
| solstrel-mcp-guard-pro | 84 MB | Apache-2.0 | Hugging Face |

Los tres niveles comparten licencia y disponibilidad; la model card no publica resultados de benchmarks comparativos entre ellos. Como referencia externa solo se conoce el modelo base mmBERT-small de jhu-clsp, que no es un guardrail de inyección y cuyas métricas en esta tarea no están disponibles.

## Limitaciones y advertencias

- **Alcance limitado:** el modelo está diseñado para la detección de inyección de prompts y jailbreaks, no para la moderación general de contenido dañino sin intento de sobrescritura; la model card recomienda combinarlo con un moderador adicional.
- **Resultados sin verificar:** todos los benchmarks son declarados por el autor con `verified: false` y evaluados en modo cero disparos sobre conjuntos públicos; no hay validación independiente.
- **Rendimiento variable entre conjuntos:** la ROC-AUC oscila entre 0,7035 y 0,9823 según el dataset; en BIPIA (inyección indirecta) el valor se sitúa en torno a 0,70, el más bajo de la tabla, y conviene tenerlo en cuenta para ese escenario.
- **Falsos positivos:** aunque se declara una FPR del 4,13 % (o 4,42 % en v1.2.0) sobre NotInject a umbral 0,65, cualquier guardrail puede bloquear consultas legítimas; se recomienda calibrar el umbral y medir la FPR sobre los datos propios antes de desplegar.
- **Riesgo de alucinación:** no aplica en el sentido habitual, ya que no es un modelo generativo; no obstante, puede clasificar erróneamente entradas adversarias imperceptibles o evasivas.
- **Idiomas:** se declaran 12 idiomas, pero no se publican métricas desglosadas por idioma; el rendimiento en idiomas distintos del inglés no está documentado.
- **Contexto:** la longitud máxima de contexto del modelo no está publicada; la evaluación usa *sliding-window max pooling*, lo que indica que las entradas largas se segmentan.
- **Licencia:** Apache-2.0, sin restricciones conocidas para uso comercial; pesos y código de inferencia son de código abierto y no están condicionados en Hugging Face.
- **Tamaño anunciado inconsistente:** la model card indica 11,0 M en el titular y 9.122.306 parámetros en los metadatos del Hub; conviene verificarlo en `config.json` si es crítico para el despliegue.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-nano)
- [Repositorio GitHub y documentación](https://github.com/Solstrel-Labs/solstrel-mcp-guard)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo)
- [Cuaderno Colab para evaluar sobre datos propios](https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/benchmark_my_data.ipynb)
- [Nivel Pro](https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-pro)
- [Nivel Small](https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-small)
- [Modelo base jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
