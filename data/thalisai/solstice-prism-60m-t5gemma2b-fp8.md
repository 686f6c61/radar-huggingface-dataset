# ThalisAI/solstice-prism-60m-t5gemma2b-fp8

## Resumen

Solstice Prism 60M fp8 es la version cuantizada en fp8 de Solstice Prism 60M, un codificador de texto (text encoder) pequeno desarrollado por ThalisAI como componente del sistema de generacion de pixel art Solstice 62M. Se trata de un modelo derivado y destilado del codificador de T5Gemma-2b, reducido a unos 60 millones de parametros y cuantizado a peso fp8 para ocupar aproximadamente una cuarta parte del espacio del modelo original en fp32.

El modelo resuelve un problema muy concreto: proporcionar las representaciones de texto que condicionan la generacion de sprites en el modelo de imagen Solstice 62M, con una huella de memoria de solo 0,06 GB en GPU frente a los 0,22 GB de la version fp32. Es relevante porque permite ejecutar el pipeline completo de generacion de pixel art en hardware mas modesto y reduce el tamano de descarga del repositorio a unos 0,1 GB.

La cuantizacion es exclusivamente de pesos (weight-only): las activaciones se calculan en bf16 en CUDA y en fp32 en CPU, por lo que la ganancia es de memoria y almacenamiento, no de velocidad de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador (derivado destilado del encoder de T5Gemma-2b) |
| Parametros totales | 60M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (float8_e4m3fn, weight-only, escalas bf16 por fila) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (`model_fp8.safetensors`, ~60 MB) |

## Arquitectura y entrenamiento

Solstice Prism 60M es un codificador de texto destilado que actua como sustituto del encoder de T5Gemma-2b. La version fp8 mantiene la arquitectura del modelo base y unicamente cuantiza los pesos: cada capa lineal y de embedding almacena `<module>.weight` como `float8_e4m3fn` junto a `<module>.weight_scale`, una escala bf16 por fila de salida, de modo que el peso efectivo es `weight × weight_scale`. El resto de tensores (normalizaciones, sesgos y la tabla de remapeo de tokens) conserva su dtype original. Los nombres de las claves son los habituales del state-dict del modelo y los metadatos del archivo registran el formato como `solstice-fp8-rows`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El tokenizador es el de Gemma sin modificaciones. La carga requiere PyTorch 2.1 o superior y una version de safetensors que soporte `F8_E4M3`.

## Capacidades

- Extraccion de caracteristicas y codificacion de texto para condicionar modelos de generacion de imagen (pipeline `feature-extraction`).
- Integracion directa como text encoder del modelo Solstice 62M de pixel art, sin paso de conversion.
- Ejecucion en CUDA (computo en bf16) y en CPU (computo en fp32).
- Compatibilidad con ComfyUI mediante el nodo Pixel Art Nodes (`Solstice Prism 60M fp8` en el Pixel Art Text Encoder Loader).
- No es un modelo generativo de texto: no produce respuestas, codigo ni razonamiento.

## Casos de uso

- Generacion de sprites de pixel art con Solstice 62M: el modelo actua como codificador de la descripcion textual (por ejemplo, "a knight in silver armour holding a sword, facing left") que condiciona la difusion; su reducido tamano permite cargarlo junto al modelo de imagen en GPUs con poca memoria.
- Despliegue en entornos con VRAM limitada: con 0,06 GB de memoria para el encoder frente a 0,22 GB en fp32, es adecuado para maquinas donde el modelo de imagen ya consume la mayor parte del presupuesto de memoria.
- Flujos de trabajo en ComfyUI: se integra como nodo de carga de text encoder y se descarga automaticamente en el primer uso si se activa `allow_download`.
- Prototipado rapido de pipelines de generacion condicionada por texto: el archivo de 60 MB y la carga directa sin conversion simplifican la iteracion en local.
- Distribucion de demos o aplicaciones empaquetadas: el menor tamano de descarga (0,1 GB de repositorio) reduce el coste de distribucion del pipeline completo.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir el impacto de fp8 frente a fp32/bf16 en pipelines de generacion de imagen (solapamiento de silueta del 97,5 % y diferencia de color de 7,6 sobre 255 en las pruebas del autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona una comparativa de fidelidad de generacion frente al encoder fp32, medida en una RTX PRO 5000 Blackwell con el modelo Regular (30 pasos Heun, guidance 4), usando 16 captions y dos bloques de semilla:

| Encoder | Memoria GPU | Tiempo de carga | Solapamiento de silueta | Diferencia de color (de 255) |
|---|---|---|---|---|
| Solstice Prism 60M fp32 | 0,22 GB | 2,0 s | referencia | referencia |
| Solstice Prism 60M fp8 (este archivo) | 0,06 GB | 2,0 s | 97,5 % | 7,6 |

## Requisitos de hardware

- VRAM estimada para el encoder: 0,06 GB en fp8 (frente a 0,22 GB en fp32).
- GPU recomendadas: cualquier GPU CUDA con soporte para bf16; el autor midio en una RTX PRO 5000 Blackwell. Tambien funciona en CPU con computo en fp32.
- Cabe en cualquier GPU consumer actual, dado su tamano minimo; el cuello de botella sera el modelo de imagen Solstice 62M, no el encoder.
- Opciones de despliegue: script `generate.py` del repositorio Solstice 62M (`--text-encoder prism-60m-fp8`), carga local con `--text-encoder path/to/folder --text-encoder-dtype fp8`, y ComfyUI mediante Pixel Art Nodes.
- Latencia y throughput: no disponibles; el autor indica que no hay ganancia de velocidad respecto a fp32, solo menor memoria y menor descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria GPU (encoder) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Prism 60M fp8 (este) | 60M | no disponible | 0,06 GB | Gemma Terms of Use | Hugging Face |
| Solstice Prism 60M fp32 | 60M | no disponible | 0,22 GB | Gemma Terms of Use | Hugging Face |
| T5Gemma-2b (encoder original) | ~2B | no disponible | no disponible | Gemma Terms of Use | Hugging Face |

No se dispone de datos de rendimiento de T5Gemma-2b en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La cuantizacion fp8 modifica algunos pixeles: los sprites conservan sujeto y composicion, pero difieren un pequeno porcentaje de pixeles de silueta y algunos tonos.
- No hay ganancia de velocidad: solo se cuantizan los pesos; las activaciones se calculan en bf16 o fp32.
- Para obtener la maxima fidelidad a las condiciones de entrenamiento del modelo de imagen, el autor recomienda usar el encoder fp32 o bf16.
- Licencia Gemma Terms of Use con Gemma Prohibited Use Policy: existen restricciones de uso comercial y usos prohibidos que deben revisarse antes de produccion.
- El modelo es un codificador de texto, no un modelo generativo; no debe emplearse para tareas de generacion de texto, razonamiento o codigo.
- Requiere PyTorch 2.1 o superior y soporte de `F8_E4M3` en safetensors.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion en la documentacion proporcionada.
- El modelo esta disenado especificamente para el pipeline Solstice 62M; su uso fuera de ese contexto no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b-fp8
- Modelo base (fp32): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Solstice Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
