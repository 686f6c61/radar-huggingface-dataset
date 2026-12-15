# ThalisAI/solstice-prism-140m-t5gemma2b-fp8

## Resumen

Solstice Prism 140M fp8 es la version cuantizada en fp8 de Solstice Prism 140M, un codificador de texto (text encoder) de 140 millones de parametros desarrollado por ThalisAI como componente del pipeline de generacion de pixel art Solstice. Se trata de un sustituto destilado del codificador de T5Gemma-2b, disenado para convertir prompts en representaciones vectoriales que alimentan al modelo de imagen Solstice 62M.

La relevancia de esta version concreta reside en su eficiencia: la cuantizacion weight-only en fp8 reduce el fichero de pesos de 552 MB (fp32) a 140 MB y la memoria de GPU necesaria para el codificador de 0.52 GB a 0.13 GB, manteniendo una superposicion de silueta del 97.9% respecto al original en fp32. No es un modelo generativo de texto, sino un componente de infraestructura para pipelines de difusion de pixel art.

La arquitectura subyacente es un transformer tipo T5Gemma destilado, con tokenizador de Gemma sin modificar. El modelo se distribuye bajo los terminos de licencia de Gemma y esta pensado para cargarse directamente en el flujo de trabajo de Solstice 62M o en ComfyUI mediante el nodo Pixel Art Text Encoder Loader.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo T5Gemma destilado (codificador de texto) |
| Parametros totales | 140M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 weight-only (float8_e4m3fn con escalas bf16 por fila de salida) |
| Idiomas soportados | No disponible (tokenizador de Gemma sin modificar) |
| Licencia | Gemma Terms of Use (Model Derivative de Gemma) |
| Formato de pesos | safetensors (model_fp8.safetensors, 140 MB) |

## Arquitectura y entrenamiento

El modelo es un codificador de texto transformer derivado de T5Gemma-2b mediante destilacion, con 140 millones de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El tokenizador es el de Gemma, sin modificaciones respecto al original.

La innovacion tecnica principal de esta version es la cuantizacion weight-only en fp8: cada capa lineal y de embedding almacena `<module>.weight` como `float8_e4m3fn` y `<module>.weight_scale` como una escala bf16 por fila de salida, de modo que el peso efectivo es `weight × weight_scale`. El resto de tensores (norms, biases, tabla de remapeo de tokens) conservan su dtype original. Las activaciones se calculan en bf16 o fp32, por lo que la cuantizacion reduce memoria y tamano de descarga pero no aporta ganancia de velocidad. El formato se registra en los metadatos del fichero como `solstice-fp8-rows` y requiere PyTorch 2.1 o superior y una version de safetensors compatible con `F8_E4M3`.

## Capacidades

- Extraccion de caracteristicas de texto (feature-extraction) para alimentar modelos de difusion de pixel art.
- Codificacion de prompts en representaciones vectoriales compatibles con Solstice 62M.
- Carga directa sin paso de conversion, tanto en CUDA (computo en bf16) como en CPU (computo en fp32).
- Integracion con ComfyUI mediante el nodo Pixel Art Text Encoder Loader de Pixel Art Nodes.
- No es un modelo generativo de texto: no produce respuestas, codigo ni razonamiento.
- No dispone de soporte documentado de tool calling, agentes ni modo thinking.
- Capacidades multilingues: no disponibles (tokenizador de Gemma sin modificar, sin datos de evaluacion).

## Casos de uso

- Generacion de sprites de pixel art en local: el codificador transforma un prompt descriptivo (por ejemplo, "a knight in silver armour holding a sword, facing left") en embeddings que el modelo Solstice 62M usa para generar el sprite, con un consumo de solo 0.13 GB de VRAM para el codificador.
- Despliegue en equipos con VRAM limitada: al reducir la memoria del codificador de 0.52 GB a 0.13 GB, permite ejecutar el pipeline completo de Solstice en GPUs consumer donde la version fp32 no cabria junto al modelo de imagen.
- Flujos de trabajo en ComfyUI: el nodo Pixel Art Text Encoder Loader lista el modelo como "Solstice Prism 140M fp8" y puede descargarlo automaticamente con `allow_download`, lo que facilita la integracion en grafos de generacion de pixel art.
- Distribucion de pipelines: el fichero de 140 MB frente a 552 MB reduce el tamano de descarga y el almacenamiento en entornos con muchos usuarios o despliegues empaquetados.
- Prototipado rapido de prompts: la carga en 2.1 s y el bajo consumo de memoria permiten iterar sobre descripciones de sprites sin penalizacion de recursos.
- Evaluacion comparativa de encoders: sirve como punto de referencia cuantizado frente a las versiones fp32 y bf16 para medir el impacto de la cuantizacion en la calidad visual del sprite generado.

## Benchmarks y rendimiento

Datos medidos en una RTX PRO 5000 Blackwell con el modelo Regular (30 pasos Heun, guidance 4), comparando 16 captions en dos bloques de semilla frente al encoder fp32 con el mismo ruido:

| Encoder | Memoria GPU | Tiempo de carga | Superposicion de silueta | Diferencia de color (de 255) |
|---|---|---|---|---|
| Solstice Prism 140M fp32 | 0.52 GB | 2.1 s | referencia | referencia |
| Solstice Prism 140M fp8 (este fichero) | 0.13 GB | 2.1 s | 97.9% | 6.5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que el modelo es un codificador de texto y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: 0.13 GB para el codificador en fp8 (frente a 0.52 GB en fp32).
- GPU recomendadas: cualquier GPU CUDA con soporte de bf16; los datos de referencia se midieron en una RTX PRO 5000 Blackwell.
- Cabe en cualquier GPU consumer, dado su consumo de 0.13 GB; tambien funciona en CPU con computo en fp32.
- Opciones de despliegue: scripts de Solstice 62M (`generate.py` con `--text-encoder prism-140m-fp8`), ComfyUI mediante Pixel Art Nodes, o carga directa con transformers y safetensors.
- Latencia y throughput: no disponibles; el tiempo de carga medido es de 2.1 s, igual que en fp32. La cuantizacion no aporta ganancia de velocidad porque las activaciones se computan en bf16 o fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Prism 140M fp8 | 140M | No disponible | 0.13 GB | Gemma Terms of Use | Hugging Face (ThalisAI) |
| Solstice Prism 140M fp32 | 140M | No disponible | 0.52 GB | Gemma Terms of Use | Hugging Face (ThalisAI) |
| T5Gemma-2b (encoder original) | 2B (aprox.) | No disponible | No disponible | Gemma Terms of Use | Hugging Face (Google) |

La comparativa se limita al ecosistema de encoders de Solstice y al T5Gemma-2b del que deriva; no se dispone de datos de rendimiento de T5Gemma-2b en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion fp8 modifica algunos pixeles: los sprites conservan sujeto y composicion, pero difiere un pequeno porcentaje de pixeles de silueta y algunos tonos (diferencia de color de 6.5 sobre 255).
- Solo los pesos estan en fp8; las activaciones se computan en bf16 o fp32, por lo que no hay ganancia de velocidad, solo menor memoria y descarga.
- Para obtener la maxima fidelidad a las condiciones de entrenamiento del modelo se recomienda usar las versiones fp32 o bf16.
- El modelo no es generativo de texto: no debe emplearse para tareas de generacion, razonamiento o codigo.
- Restricciones de licencia: es un Model Derivative de Gemma y esta sujeto a Gemma Terms of Use y a la Gemma Prohibited Use Policy; el uso comercial requiere cumplir dichos terminos.
- Requiere PyTorch 2.1 o superior y una version de safetensors compatible con `F8_E4M3`.
- Sesgos conocidos y riesgo de alucinacion: no disponibles (el modelo no genera texto libre).

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b-fp8
- Modelo base (fp32): https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
