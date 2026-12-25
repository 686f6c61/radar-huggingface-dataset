# Tamarillo/factcheck-gate-guard-tiny-en

## Resumen

`Tamarillo/factcheck-gate-guard-tiny-en` es un clasificador binario de texto (etiquetas `FACTCHECK_NEEDED` / `NO_FACTCHECK_NEEDED`) desarrollado por Tamarillo, disenado como puerta de entrada (*gate*) en pipelines de LLM y agentes para decidir si una consulta requiere verificacion factual con RAG o comprobacion de alucinaciones, o si por el contrario puede saltarse ese coste al tratarse de matematicas, codigo o prompts creativos. Se construye sobre el encoder `jhu-clsp/ettin-encoder-32m` (arquitectura ModernBERT) fino-ajustado, con 32,0 millones de parametros y licencia Apache-2.0.

El valor practico reside en su coste: el checkpoint en ONNX FP16 ocupa 61,3 MB y se ejecuta en 7,64 ms por consulta en CPU (INT8, 64 tokens), o incluso en el navegador mediante Transformers.js y WASM. En la tabla publicada por el autor reporta un F1 de 0,9906 en su conjunto mixto OOD y una tasa de falsos positivos sobre consultas de matematicas y codigo del 0,42%, lo que lo convierte en una pieza adecuada para enrutamiento semantico y guardarrailes de agentes en entornos locales o de borde. Es un modelo unilingue (ingles) y no genera texto: solo clasifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder estilo ModernBERT (fine-tune de `jhu-clsp/ettin-encoder-32m`) |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita en la informacion; los ejemplos de uso truncan a 2048 tokens |
| Tipos de cuantizacion | FP16 (ONNX, 61,3 MB), INT8 selectivo (ONNX, 86,8 MB), FP32 (Pesos PyTorch/safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch/transformers), ONNX (`onnx/model_fp16.onnx`, `onnx/model_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo parte del encoder `jhu-clsp/ettin-encoder-32m`, un ModernBERT de 32 millones de parametros orientado a tareas de codificacion y clasificacion de texto en ingles, y se ajusta como clasificador de dos clases. Los metadatos no detallan la configuracion exacta de capas, dimension de embeddings ni atencion, por lo que esos datos no estan disponibles. La salida son logits por clase (`NO_FACT_CHECK_NEEDED` / `FACT_CHECK_NEEDED`) con una temperatura de calibracion publicada de `T=1.0010` en `calibration.json` para el backend ONNX en crudo.

Para el entrenamiento se citan varios datasets en la model card: `Tamarillo/factcheck-gate-boundary-2026` (corpus propio de frontera), `vllm-sr/fact-check-classification-dataset`, `OpenAssistant/oasst1`, `nvidia/HelpSteer2`, `microsoft/orca-math-word-problems-200k` e `ise-uiuc/Magicoder-OSS-Instruct-75K`. No se especifican el numero de tokens, la composicion exacta ni si hubo RLHF o DPO; al ser un clasificador, lo habitual seria supervision directa sobre etiquetas binarias, pero el dato no esta publicado. Una innovacion tecnica destacable es la ausencia de `trust_remote_code`: el modelo funciona con pipelines estandar de `transformers`, con ONNX Runtime y con `@huggingface/transformers` en el navegador.

## Capacidades

- Clasificacion binaria de consultas: decide si una peticion requiere verificacion factual (`FACT_CHECK_NEEDED`) o no (`NO_FACT_CHECK_NEEDED`).
- Deteccion de afirmaciones (*claim detection*) en ingles para alimentar pipelines de fact-checking.
- Enrutamiento semantico en arquitecturas RAG: indicar cuando lanzar una busqueda o comprobar una respuesta.
- Separacion de prompts no factologicos: matematicas, programacion y creatividad, con una tasa de falsos positivos declarada del 0,42%.
- Uso como guardarrail de agentes en modo local, sin llamadas a la nube.
- Ejecucion en tres backends: PyTorch (`transformers`), ONNX Runtime y JavaScript (`@huggingface/transformers` en navegador o Node.js).
- No genera texto, no tiene modo razonamiento ni soporta tool calling: es estrictamente un clasificador.

## Casos de uso

- Enrutamiento previo a RAG: antes de lanzar una busqueda vectorial o web, el modelo clasifica la query y descarta las que no requieren verificacion, evitando coste de embedding, retrieval y tokens de contexto. Es adecuado por su latencia de milisegundos en CPU.
- Guardarrail de agentes autonomos: intercalar el clasificador en cada paso del agente para decidir si es necesario consultar una fuente externa o pasar directamente la salida del LLM, reduciendo llamadas innecesarias a herramientas de verificacion.
- Moderacion de costes en APIs de LLM: situado delante de un modelo grande, permite desviar solo las consultas factologicas a un pipeline de comprobacion, lo que reduce el uso de modelos caros o de recuperacion externa.
- Verificacion de respuestas en aplicaciones de atencion al cliente: cuando el usuario plantea hechos verificables (fechas, cifras, normativa), el gate lo detecta y activa la comprobacion contra una base documental; las consultas de codigo o calculo siguen su camino sin sobrecoste.
- Ejecucion en el navegador con Transformers.js: integrarlo en una extension o web app para etiquetar prompts del usuario localmente, con 61,3 MB en FP16 y sin salida de datos a servidores.
- Pre-filtrado en pipelines de evaluacion de alucinaciones: clasificar grandes lotes de prompts de forma masiva en CPU con ONNX Runtime para decidir sobre que subconjunto aplicar un evaluador costoso.
- Despliegue en entornos de borde o sin GPU: con 86,8 MB en INT8 y 7,64 ms por consulta, encaja en contenedores pequenos o dispositivos de recursos limitados que no pueden ejecutar modelos generativos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (v2):

| Metrica | Valor |
|---|---|
| F1 en conjunto mixto OOD | 0,9906 |
| Falsos positivos en matematicas y codigo (FPR) | 0,42% |
| Media OOD-2 (F1 / AUC) | 0,9246 / 0,9748 |
| Latencia CPU (INT8, 64 tokens) | 7,64 ms |
| Tasa de deteccion de consultas factologicas | 98,92% |

No se han publicado resultados de benchmarks en la informacion disponible sobre MMLU, HumanEval, GSM8K ni otros estandar de proposito general, ya que el modelo es un clasificador especifico y no un generador.

## Requisitos de hardware

- VRAM: no requiere GPU. En CPU con ONNX Runtime el checkpoint INT8 ocupa 86,8 MB y el FP16 61,3 MB; en PyTorch con safetensors el repo completo ocupa 0,8 GB.
- GPU recomendadas: cualquiera, incluida una iGPU; tambien funciona en CPU de un solo nucleo. No se han documentado referencias a A100, H100 o RTX 4090 porque no son necesarias.
- Cabe en cualquier GPU de consumo y en dispositivos sin GPU (portatiles, Raspberry Pi, navegador).
- Opciones de despliegue: `transformers` (pipeline de text-classification), ONNX Runtime (CPUExecutionProvider documentado), `@huggingface/transformers` (WASM en navegador y Node.js), Text Embeddings Inference (tag `text-embeddings-inference` en el Hub) y endpoints compatibles.
- Latencia estimada: 7,64 ms por consulta en CPU con INT8 a 64 tokens; el autor indica que es apto para entornos con presupuesto inferior a 8 ms. No se ha publicado throughput para GPU ni para lotes grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | ONNX | F1 OOD | FPR Math/Code | Licencia |
|---|---|---|---|---|---|---|
| `factcheck-gate-guard-tiny-en` (este) | 32,0M | Ingles | 61,3 MB FP16 / 86,8 MB INT8 | 0,9906 | 0,42% | Apache-2.0 |
| `factcheck-gate-guard-small` | 140,6M | 14+ idiomas | 268,7 MB FP16 / 417,1 MB INT8 | 0,9894 | 0,83% | no disponible en la informacion |
| `factcheck-gate-guard-base` | 307,5M | 14+ idiomas | 587,1 MB FP16 | 0,9906 | 0,83% | no disponible en la informacion |
| `vllm-sr/mmbert32k-factcheck-classifier-merged` | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los tres primeros forman una familia del mismo autor, ordenada por tamano y cobertura idiomatica: `tiny-en` prioriza latencia minima y ejecucion en navegador; `small` y `base` apuestan por multilingue y mayor AUC en OOD (0,9979 y 0,9972 frente a 0,9748 del tiny). No se dispone de otros clasificadores publicos de enrutamiento fact-check con metricas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: cualquier consulta en otro idioma puede caer fuera de la distribucion de entrenamiento y degradar la precision.
- Es un clasificador binario: no verifica hechos ni genera correcciones; su salida solo indica si conviene lanzar una comprobacion.
- Riesgo de falsos positivos en prompts que mezclen matematicas o codigo con afirmaciones factuales, aunque el autor reporta un 0,42% en su conjunto de prueba.
- Riesgo de falsos negativos en dominios factuales no representados en los datasets de entrenamiento (OOD-2 medio de 0,9246 en F1).
- Los datos de entrenamiento provienen de datasets publicos y sinteticos que pueden introducir sesgos de dominio, estilo y distribucion; no se ha publicado analisis de sesgo.
- No se especifica la longitud de contexto real del encoder; los ejemplos truncan a 2048 tokens, pero la ventana efectiva de `ettin-encoder-32m` no queda documentada en la ficha.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar los terminos de los datasets de origen para casos que reproduzcan datos derivados.
- Para ONNX en crudo debe aplicarse la temperatura de calibracion `T=1.0010`; obviarla altera las probabilidades. Con el pipeline de `transformers` la calibracion no se aplica automaticamente segun se documenta.
- En produccion conviene umbralizar la probabilidad (el ejemplo usa 0,9964 frente a 0,0021) y monitorizar desviaciones en dominios nuevos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/factcheck-gate-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Variante small: https://huggingface.co/Tamarillo/factcheck-gate-guard-small
- Variante base: https://huggingface.co/Tamarillo/factcheck-gate-guard-base
- Dataset propio: https://huggingface.co/datasets/Tamarillo/factcheck-gate-boundary-2026
- Dataset base: https://huggingface.co/datasets/vllm-sr/fact-check-classification-dataset
- Demo interactiva (WASM en el navegador): https://huggingface.co/spaces/Tamarillo/factcheck-gate-guard-demo
- Paquete Python: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
