# understudy/LFM2.5-230M-WebGPU-GGUF

## Resumen

LFM2.5-230M-WebGPU-GGUF es una cuantización comunitaria del checkpoint BF16 de Liquid AI LFM2.5-230M, publicada por el usuario `understudy` con el objetivo de habilitar experimentos de entrenamiento LoRA directamente en el navegador mediante WebGPU. El modelo base es un modelo de lenguaje de 229,7 millones de parámetros desarrollado por Liquid AI, y esta versión se distribuye en formato GGUF con cuantizaciones de 2 y 3 bits calibradas mediante importance matrix.

La relevancia de esta ficha radica en su caso de uso muy específico: no es un modelo pensado para producción generalista, sino un artefacto de investigación para validar flujos de ajuste fino (LoRA) en el cliente, sin servidor, ejecutando inferencia y entrenamiento en Chrome WebGPU sobre hardware Apple Silicon. El repositorio ocupa 0,3 GB e incluye tres variantes de pesos congelados (Q2_K, Q3_K y Q3_K-Q4_0 mixto) más calibración sintética y scripts de reproducción con llama.cpp build 9200.

El modelo se distribuye bajo la licencia LFM Open License 1.0, que incluye condiciones de uso comercial, y está etiquetado como `endpoints_compatible` y `conversational`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base LFM2.5 de Liquid AI; familia LFM, detalles de capas no especificados) |
| Parametros totales | 229.693.184 (aproximadamente 230M) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K, Q3_K con proyecciones sensibles en Q4_0 (variante mixta); tensores de normalizacion y convolucion en FP32 |
| Idiomas soportados | No disponibles |
| Licencia | LFM Open License 1.0 (`lfm1.0`), con condiciones de uso comercial |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

Tamanos de fichero por variante:

| Fichero | Tamano | Formato de matrices |
|---|---|---|
| LFM2.5-230M-Q2_K.gguf | 78,0 MB | Las 83 matrices en Q2_K |
| LFM2.5-230M-Q3_K.gguf | 101,3 MB | Las 83 matrices en Q3_K |
| LFM2.5-230M-Q3_K-Q4_0.gguf | 112,9 MB | 64 matrices en Q3_K; embedding atado y 18 proyecciones sensibles en Q4_0 |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectonicos del modelo base en la informacion proporcionada (tipo de bloque, atencion, capas, dimensiones). Lo que si se documenta es el proceso de cuantizacion: se partio del checkpoint BF16 de Liquid AI (`LFM2.5-230M-BF16.gguf`) y se aplico cuantizacion calibrada con importance matrix generada con `llama-imatrix` sobre texto sintetico de calibracion, cubriendo 82 proyecciones. La variante mixta Q3_K-Q4_0 selecciona 18 proyecciones sensibles y el embedding atado para mantenerlas en Q4_0, mientras que el resto permanece en Q3_K. Los tensores pequenos de normalizacion y convolucion se conservan en FP32.

El entrenamiento LoRA documentado por el autor se realizo en Chrome WebGPU sobre Apple Silicon: 30 capitales de estado de EE. UU., 48 pasos, rank 8 sobre proyecciones de atencion, alpha 16, batch size 4 y learning rate 0,001. Se exporto un adaptador PEFT. No se documenta el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Respuesta a preguntas factuales simples (evaluado en capitales de estado y paises).
- Ajuste fino en el cliente mediante LoRA sobre WebGPU (capacidad del flujo, no del modelo en si).
- Inferencia en navegador con expansion de pesos a FP32 en memoria.
- Capacidad multilingue: no disponible.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Experimentacion con LoRA en navegador: el modelo sirve como base congelada para entrenar adaptadores PEFT en Chrome WebGPU sin backend, ideal para prototipar personalizacion en el cliente con hardware Apple Silicon.
- Demostraciones educativas de cuantizacion extrema: permite ilustrar el impacto de Q2_K frente a Q3_K y Q4_0 mixto en tareas de recall factual, usando los resultados documentados de ARC-Easy y HellaSwag.
- Validacion de pipelines llama.cpp: los scripts de `llama-imatrix` y `llama-quantize` incluidos sirven como referencia reproducible para construir cuantizaciones calibradas de modelos pequenos.
- Pruebas de formato de salida tras ajuste: el autor documenta que el LoRA mejora el cumplimiento de formato de frase solicitado en 40 preguntas fuera del conjunto de entrenamiento, util para validar instruct-following basico.
- Evaluacion de trade-offs de memoria en el navegador: con ficheros de 78-113 MB, es adecuado para medir tiempos de carga, expansion a FP32 y latencia en WebGPU en equipos con recursos limitados.
- Banco de pruebas de alucinacion en modelos de 2 bits: el autor senala que la variante Q2_K repite y inventa hechos, por lo que sirve como caso negativo para estudiar degradacion por cuantizacion agresiva.

## Benchmarks y rendimiento

Resultados documentados por el autor con llama.cpp build 9200, ranking zero-shot por probabilidad logarítmica media de tokens, sobre el split de test completo de ARC-Easy y 1.000 ejemplos de validacion de HellaSwag:

| Pesos base | ARC-Easy | HellaSwag | Capitales correctas antes de LoRA | Tras LoRA (semillas 7 / 17 / 27) |
|---|---:|---:|---:|---:|
| Q3_K | 52,4% | 35,5% | 23/40 | 19 / 20 / 19 de 40 |
| Q3_K con Q4_0 | 51,6% | 36,8% | 5/40 | 20 / 19 / 17 de 40 |

Resultados de la variante Q2_K tras 48 pasos de entrenamiento (semilla 7) frente al modelo original QAD Q4_0 de la demo:

| Tras entrenamiento | Q2_K | QAD Q4_0 original |
|---|---:|---:|
| Ocho prompts del conjunto de entrenamiento | 8/8 | 8/8 |
| Otras capitales de estado de EE. UU. | 3/20 | 3/20 |
| Capitales de pais | 12/20 | 16/20 |

Nota del autor: los dos modelos comparados provienen de checkpoints distintos, por lo que la comparacion mide el efecto de reemplazar la descarga completa, no una diferencia aislada de cuantizacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los ficheros pesan entre 78,0 MB (Q2_K) y 112,9 MB (Q3_K-Q4_0); en el navegador los pesos se expanden a FP32, por lo que el consumo en memoria es mayor que el tamano de descarga.
- GPU recomendadas: el autor valida el flujo en Chrome WebGPU sobre Apple Silicon; no se especifican modelos de GPU concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU consumer: si, por el tamano reducido del modelo (230M parametros), aunque no se documentan pruebas en GPU consumer concretas.
- Opciones de despliegue: llama.cpp (build 9200 documentado), navegador con WebGPU (demo de 2 bits en optimizemyllm.com), exportacion de adaptadores PEFT. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-230M-WebGPU-GGUF (esta ficha) | 229,7M | No disponible | ARC-Easy 52,4% (Q3_K), HellaSwag 35,5% | LFM Open License 1.0 | Hugging Face, 352 descargas |
| LiquidAI/LFM2.5-230M (base) | 229,7M | No disponible | No disponible en esta ficha | LFM Open License 1.0 | Hugging Face (checkpoint BF16 y GGUF) |
| QAD Q4_0 (demo original) | No disponible | No disponible | Capitales de pais 16/20 tras LoRA | No disponible | Demo en navegador |
| Otros modelos de ~230M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada alternativas directas de la misma categoria con datos comparables.

## Limitaciones y advertencias

- La variante Q2_K "a menudo se repite e inventa hechos" segun el autor; no es apta para uso factual sin validacion.
- Ambas variantes de 3 bits "a veces ignoran instrucciones de salida corta".
- El conjunto de desarrollo de LoRA es pequeno y reutilizado (30 capitales de entrenamiento, 20 de test), lo que limita las conclusiones sobre recall factual.
- La variante mixta Q3_K-Q4_0 requiere un lector que soporte Q3_K y Q4_0 dentro del mismo GGUF.
- El modelo base tiene solo 230M parametros, por lo que su capacidad de razonamiento y conocimiento general es muy limitada.
- Idiomas soportados no documentados; no asumir multilingue.
- La licencia LFM Open License 1.0 incluye condiciones de uso comercial que deben revisarse antes de desplegar en produccion.
- Los benchmarks reportados son de tareas muy concretas (ARC-Easy, HellaSwag, capitales) y no miden calidad general.
- No hay datos de contexto maximo, tool calling ni capacidades de agente; no asumir su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/understudy/LFM2.5-230M-WebGPU-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Checkpoint BF16 de referencia: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF/blob/03502067c64ce32ac4fe87b0cec0310a1a13d3e9/LFM2.5-230M-BF16.gguf
- Demo de 2 bits en navegador: https://optimizemyllm.com/?bits=2
- Dataset ARC-Easy: https://huggingface.co/datasets/allenai/ai2_arc/viewer/ARC-Easy/test
- HellaSwag: https://rowanzellers.com/hellaswag/
- Licencia LFM Open License 1.0: fichero LICENSE en el repositorio
