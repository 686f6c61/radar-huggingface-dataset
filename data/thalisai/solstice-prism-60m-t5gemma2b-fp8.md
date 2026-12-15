# ThalisAI/solstice-prism-60m-t5gemma2b-fp8

## Resumen

Solstice Prism 60M fp8 es una versión cuantizada a fp8 (float8_e4m3fn) del codificador de texto ThalisAI/solstice-prism-60m-t5gemma2b, un sustituto destilado del codificador T5Gemma-2b. Lo desarrolla ThalisAI y se distribuye como componente del pipeline de generación de pixel art Solstice 62M, actuando como el codificador de texto que traduce las descripciones en lenguaje natural a representaciones que consume el modelo de imagen.

El modelo no es un generador de texto ni un LLM conversacional: su pipeline declarado es `feature-extraction` y su función es la de text encoder. La cuantización es solo de pesos (weight-only): cada capa lineal y de embedding almacena sus pesos en `float8_e4m3fn` con una escala bf16 por fila de salida, lo que reduce el archivo a 60 MB frente a los 232 MB del modelo fp32 y el uso de VRAM del codificador a 0,06 GB frente a 0,22 GB.

Su relevancia práctica es la de permitir ejecutar el pipeline de Solstice 62M con una huella de memoria mínima en GPU, manteniendo una fidelidad alta respecto al codificador fp32 (97,5 % de solapamiento de silueta en la evaluación publicada), a costa de ligeras diferencias en algunos píxeles y sin ganancia de velocidad porque las activaciones se computan en bf16 o fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de codificador de texto (sustituto destilado del codificador T5Gemma-2b); código propio `solstice_prism` |
| Parametros totales | 60 M (según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp8 weight-only (`float8_e4m3fn`) con escala bf16 por fila de salida; el modelo base fp32 está disponible por separado |
| Idiomas soportados | No disponible (tokenizador de Gemma sin modificar) |
| Licencia | Gemma Terms of Use (modelo derivado de Gemma), sujeta a Gemma Prohibited Use Policy |
| Formato de pesos | safetensors (`model_fp8.safetensors`, 60 MB); metadatos con formato `solstice-fp8-rows` |

## Arquitectura y entrenamiento

El modelo es una cuantización weight-only del codificador ThalisAI/solstice-prism-60m-t5gemma2b, que a su vez es un sustituto destilado del codificador T5Gemma-2b. La arquitectura es la de un codificador Transformer con código propio (`modeling_solstice_prism.py`, `configuration_solstice_prism.py`) y el tokenizador original de Gemma sin modificaciones (`tokenizer.json`, `tokenizer.model`, `tokenizer_config.json`).

En cuanto a la cuantización, todas las capas lineales y de embedding almacenan `<module>.weight` como `float8_e4m3fn` y `<module>.weight_scale` como una escala bf16 por fila de salida, de modo que el peso efectivo es `weight × weight_scale`. El resto de tensores (normas, sesgos y la tabla de remapeo de tokens) conservan su dtype original. Las claves del archivo son los nombres ordinarios del state-dict del modelo. La carga requiere PyTorch 2.1 o superior y una versión de safetensors que soporte `F8_E4M3`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Codificación de texto para condicionamiento de modelos de generación de imagen (pipeline `feature-extraction`).
- Extracción de características textuales que alimentan al modelo de imagen Solstice 62M.
- Integración directa con el script `generate.py` de Solstice 62M mediante el alias `prism-60m-fp8`, sin paso de conversión.
- Integración con ComfyUI a través del nodo `Solstice Prism 60M fp8` en Pixel Art Text Encoder Loader (repositorio comfyui-pixel-art-nodes), con descarga automática opcional (`allow_download`).
- Ejecución en CUDA (cómputo en bf16) y en CPU (cómputo en fp32).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multimodalidad; el modelo es únicamente un codificador.

## Casos de uso

- Generación de pixel art por prompt: el codificador convierte una descripción como "a knight in silver armour holding a sword, facing left" en la representación que consume Solstice 62M, con una huella de memoria de 0,06 GB frente a 0,22 GB en fp32.
- Despliegue en equipos con VRAM limitada: al reducir el archivo a 60 MB y el uso de GPU del codificador a 0,06 GB, permite ejecutar el pipeline completo de Solstice 62M en tarjetas de gama media o en entornos donde el codificador fp32 no cabe junto al modelo de imagen.
- Flujos de trabajo en ComfyUI: el nodo Pixel Art Text Encoder Loader selecciona `Solstice Prism 60M fp8` y descarga el modelo en el primer uso, integrándose en grafos de generación de sprites.
- Iteración rápida de prompts: la carga tarda 2,0 s (igual que fp32) y el modelo mantiene el sujeto y la composición de los sprites, lo que permite probar variaciones de prompt con bajo coste de memoria.
- Prototipado en CPU: el modelo funciona en CPU computando en fp32, útil para pruebas sin GPU aunque sin las ventajas de rendimiento de CUDA.
- Distribución de pipelines ligeros: el archivo de 60 MB facilita empaquetar y descargar el codificador junto al modelo de imagen en entornos con ancho de banda o almacenamiento restringidos.

## Benchmarks y rendimiento

Evaluación publicada por el autor en una RTX PRO 5000 Blackwell con el modelo Regular (30 pasos Heun, guidance 4), comparando 16 captions en dos bloques de semilla frente al codificador fp32 con el mismo ruido:

| Codificador | Memoria GPU | Tiempo de carga | Solapamiento de silueta | Diferencia de color (de 255) |
|---|---|---|---|---|
| Solstice Prism 60M fp32 | 0,22 GB | 2,0 s | referencia | referencia |
| Solstice Prism 60M fp8 (este archivo) | 0,06 GB | 2,0 s | 97,5 % | 7,6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el codificador: 0,06 GB en fp8, frente a 0,22 GB en fp32.
- GPU recomendadas: no se especifican modelos concretos; la evaluación del autor se realizó en una RTX PRO 5000 Blackwell.
- Compatibilidad con GPU de consumo: el uso de memoria del codificador (0,06 GB) es muy reducido, por lo que cabe en cualquier GPU de consumo; el requisito real vendrá determinado por el modelo de imagen Solstice 62M al que acompaña.
- Opciones de despliegue: script `generate.py` de Solstice 62M (alias `prism-60m-fp8` o ruta local con `--text-encoder-dtype fp8`), ComfyUI mediante comfyui-pixel-art-nodes, y carga directa con transformers y safetensors.
- Latencia y throughput: no se publican cifras de throughput; el tiempo de carga medido es de 2,0 s. El autor indica que no hay ganancia de velocidad porque las activaciones se computan en bf16 o fp32; la mejora es únicamente de memoria y tamaño de descarga.
- Requisitos de software: PyTorch 2.1 o superior y una versión de safetensors compatible con `F8_E4M3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria GPU (codificador) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Prism 60M fp8 (este) | 60 M | No disponible | 0,06 GB | Gemma Terms of Use | Hugging Face, 0 descargas, 0 likes |
| Solstice Prism 60M fp32 (modelo base) | 60 M | No disponible | 0,22 GB | Gemma Terms of Use | Hugging Face |
| T5Gemma-2b (codificador original) | 2 B | No disponible | No disponible | Gemma Terms of Use | Hugging Face |

La comparativa con otros codificadores de texto de propósito general no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización fp8 altera algunos píxeles: los sprites mantienen sujeto y composición, pero difiere un pequeño porcentaje de píxeles de silueta y algunos tonos (diferencia de color de 7,6 sobre 255).
- No hay ganancia de velocidad: solo se cuantizan los pesos; las activaciones se computan en bf16 o fp32.
- Para la máxima fidelidad a las condiciones de entrenamiento del modelo de imagen se recomienda usar el codificador fp32 o bf16.
- El modelo es un codificador de texto, no un generador: no debe emplearse para tareas de generación, razonamiento o conversación.
- Licencia Gemma Terms of Use con Gemma Prohibited Use Policy; es un modelo derivado de Gemma y el uso comercial está sujeto a dichos términos.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- Requiere PyTorch 2.1 o superior y safetensors con soporte de `F8_E4M3`; versiones anteriores no podrán cargar los pesos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b-fp8
- Modelo base (fp32): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
