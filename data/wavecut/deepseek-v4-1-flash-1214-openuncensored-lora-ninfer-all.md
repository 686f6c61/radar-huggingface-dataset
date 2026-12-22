# WaveCut/DeepSeek-V4.1-Flash-1214-OpenUncensored-LoRA-NInfer-all

## Resumen

DeepSeek-V4.1-Flash-1214-OpenUncensored-LoRA-NInfer-all es un adaptador de direccion (direction adapter) de 2,55 MB publicado por WaveCut para modelos derivados de DeepSeek-V4.1-Flash-1214. No es un modelo de lenguaje completo, sino un fichero GGUF que contiene columnas de base en FP32 y factores de fuerza que modifican las salidas del modelo base en tiempo de inferencia, concretamente la salida de atencion de los bloques 0 a 31 y la salida del experto compartido de los bloques 10 a 39, dejando intactos los expertos enrutados.

El adaptador se deriva del `edit.safetensors` de OpenUncensored mediante el conversor de NInfer-all y su proposito es aplicar una edicion de estilo "uncensored" que puede activarse o desactivarse por peticion sin recargar el modelo, mediante el campo `lora` del cuerpo de la peticion HTTP. Requiere un build de NInfer-all con soporte de `ninfer.direction` para DeepSeek-V4.1-Flash-1214 y un modelo base con la misma geometria de capas y proyecciones.

Su relevancia es practica: demuestra un mecanismo de adaptacion por direccion que funciona sobre cualquier cuantizacion o fine-tune compatible, sin conversion por cada variante. El repo tiene 45 descargas, 0 likes y 0,0 GB de tamano reportado, lo que es coherente con un adaptador de 2,55 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador de direccion sobre transformer MoE (la arquitectura del modelo base no se detalla en la informacion disponible) |
| Parametros totales | no disponible (adaptador de 2,55 MB; no se especifica numero de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el adaptador; el ejemplo de la model card usa 2.048 tokens |
| Tipos de cuantizacion | el adaptador se distribuye en GGUF con columnas de base FP32 y factores de fuerza; el modelo base de referencia es IQ2_XXS |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (adaptador de direccion); requiere el loader `--lora` de NInfer-all |

## Arquitectura y entrenamiento

El adaptador no es un LoRA convencional de pares de tensores A/B. Segun la model card, el GGUF de direccion de NInfer-all almacena columnas de base en FP32 y factores de fuerza: para una salida `y` del escritor, cada columna `b` contribuye con una resta de `scale x strength x b x (b^T y)` calculada sobre la `y` original. El fichero no contiene pesos base y necesita el loader `--lora` de NInfer-all; los loaders genericos de PEFT y llama.cpp esperan pares de tensores distintos y no son compatibles.

La edicion 1214 usa dos direcciones con fuerzas individuales: una para la salida de atencion de los bloques 0 a 31 y otra para la salida del experto compartido de los bloques 10 a 39. Los expertos enrutados no se modifican. Es obligatorio usar el checkpoint 1214 y su tabla Engram; la version anterior 1017 emplea una edicion distinta. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, ya que el adaptador se obtiene por conversion del `edit.safetensors` de OpenUncensored.

## Capacidades

- Modificacion de estilo "uncensored" sobre las salidas del modelo base en atencion (bloques 0-31) y experto compartido (bloques 10-39).
- Activacion y desactivacion por peticion mediante el campo `lora` del cuerpo HTTP: omitir el campo aplica las fuerzas de origen, `"lora": []` desactiva todos los adaptadores externos y `"lora": [{"id": 0, "scale": 0.5}]` aplica la mitad de las fuerzas.
- Escalado parcial de la intensidad de la edicion por peticion.
- Compatibilidad con cualquier cuantizacion o fine-tune del modelo base que comparta geometria de capas y proyecciones, sin conversion adicional.
- Introspeccion del estado: `GET /lora-adapters` lista los adaptadores cargados y sus escalas de arranque; la cabecera HTTP `X-NInfer-LoRA` devuelve la lista activa, incluso en streaming.
- No se documentan capacidades propias de generacion, razonamiento, codigo, vision ni tool calling: dependen integramente del modelo base.

## Casos de uso

- Despliegue de un asistente sin filtros de contenido en produccion: cargar el adaptador con `lora = models/DeepSeek-V4.1-Flash-1214-OpenUncensored.gguf` en el INI de `ninfer-serve` aplica la edicion por defecto a todas las peticiones sin recargar el modelo.
- Alternancia de comportamiento por usuario o por peticion: un mismo servidor puede atender peticiones con la edicion activa (omitiendo `lora`) y peticiones con el modelo base sin edicion (`"lora": []`), util para entornos con politicas distintas por cliente.
- Ajuste fino de intensidad: usar `"lora": [{"id": 0, "scale": 0.5}]` para reducir a la mitad la fuerza de la edicion en casos donde la version completa degrada demasiado la coherencia.
- Evaluacion comparativa A/B: servir el mismo modelo base con y sin el adaptador y medir diferencias de calidad, rechazo y coherencia mediante la cabecera `X-NInfer-LoRA` para etiquetar cada respuesta.
- Reutilizacion sobre fine-tunes: aplicar el adaptador sobre un fine-tune compatible del modelo base sin reconvertir, siempre que se parta de un modelo base sin una edicion previa para evitar aplicar la edicion dos veces.
- Integracion en pipelines de investigacion sobre seguridad y alineacion: estudiar el efecto de una direccion de edicion concreta sobre las salidas de atencion y del experto compartido, con control granular de escala por peticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: despreciable; el fichero ocupa 2,55 MB y almacena columnas FP32 y factores de fuerza.
- VRAM del modelo base: no disponible en la informacion proporcionada; el ejemplo de la model card usa la variante IQ2_XXS y una tabla Engram IQ4_NL, pero no se indican cifras de memoria.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Despliegue: exclusivamente mediante `ninfer-serve` de NInfer-all con soporte de `ninfer.direction` para DeepSeek-V4.1-Flash-1214. No es compatible con llama.cpp, vLLM, TGI ni Ollama, cuyos loaders esperan pares de tensores distintos.
- Almacenamiento: la model card recomienda mantener tanto el modelo como la tabla Engram en almacenamiento local rapido, porque el servidor lee los expertos desde disco.
- Latencia y throughput: no disponible; el ejemplo usa contexto de 2.048 tokens y drafting desactivado.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-OpenUncensored-LoRA-NInfer-all (este) | Adaptador de direccion GGUF | 2,55 MB | no disponible | MIT | NInfer-all |
| OpenUncensored DeepSeek-V4.1-Flash-1214-Uncensored (`edit.safetensors`) | Edicion original en safetensors | no disponible | no disponible | no disponible | formato safetensors de origen |
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all | Modelo base cuantizado IQ2_XXS | no disponible | no disponible | no disponible | NInfer-all |
| DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all | Tabla Engram cuantizada IQ4_NL | no disponible | no disponible | no disponible | NInfer-all |

No se dispone de datos de rendimiento comparado entre estas variantes.

## Limitaciones y advertencias

- El adaptador no contiene pesos base: sin un modelo compatible cargado en NInfer-all no produce ningun efecto.
- El efecto puede variar entre fine-tunes; la model card indica explicitamente que los fine-tunes individuales no han sido evaluados.
- Debe partirse de un modelo base sin una edicion existente para evitar aplicar la edicion dos veces.
- La edicion 1214 es incompatible con la 1017: hay que usar el checkpoint 1214 y su tabla Engram correspondiente.
- El redondeo puede diferir respecto a fusionar la edicion antes de cuantizar.
- No es compatible con loaders genericos de PEFT ni con llama.cpp.
- El contenido "uncensored" implica un mayor riesgo de generar material sensible o inapropiado; en produccion conviene acompanarlo de filtros de salida y politicas de uso.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion del adaptador.
- El repo tiene 45 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-OpenUncensored-LoRA-NInfer-all
- Modelo base: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Tabla Engram: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Edicion original de OpenUncensored: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored/blob/fd9ada7b1790658c30f1b930e5bcff3ca2d0a409/edit.safetensors
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Conversor OpenUncensored: https://github.com/iamwavecut/ninfer-all/blob/master/tools/convert/openuncensored_lora.py
- Guia de adaptadores: https://iamwavecut.github.io/ninfer-all/docs/adapters.html#openuncensored-direction-adapters
- Licencia: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-OpenUncensored-LoRA-NInfer-all/blob/main/LICENSE
