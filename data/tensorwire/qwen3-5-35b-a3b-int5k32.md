# tensorwire/Qwen3.5-35B-A3B-int5k32

## Resumen

Qwen3.5-35B-A3B-int5k32 es una cuantizacion a 5 bits del modelo Qwen/Qwen3.5-35B-A3B, realizada por Tensorwire. Se trata de una variante MoE (mixture of experts) multimodal de tipo image-text-to-text, con 40 capas y una torre de vision separada, distribuida en 25,77 GB de archivos safetensors. El modelo original lo desarrolla Qwen (Alibaba Cloud) y esta cuantizacion conserva su licencia Apache-2.0.

La relevancia de esta ficha es acotada: no es un checkpoint generico cargable en transformers o vLLM, sino un formato propietario pensado exclusivamente para el motor Tensorwire (version posterior a la 1.0.3). Los tensores lineales, expertos, router y cabeza de salida del modelo de texto se almacenan en el formato int5k32 (5,5 bits por peso), mientras que embeddings, normas y la torre de vision permanecen en FP16.

Para cualquier evaluacion rapida: el checkpoint sirve si el despliegue se hace sobre el motor Tensorwire; en caso contrario, debe usarse el repositorio original Qwen/Qwen3.5-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), 40 capas |
| Parametros totales | Etiquetado como 35B en el nombre; recuento sin verificar, no se infiere del tamano del repo |
| Parametros activos | No disponible (etiqueta A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int5k32 (5,5 bits/peso) en lineales, expertos, router y output head; FP16 en embeddings, normas y vision; FP32 en 4 tensores por capa de atencion lineal |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout propietario Tensorwire: L00000-L00039, skeleton, vision) |

Datos adicionales del repositorio: 31.111 tensores en int5k32 (23,48 GB), 435 en FP16 (1,91 GB) y 120 en F32 (<0,01 GB). Tamano total 25,77 GB. Requiere motor Tensorwire posterior a 1.0.3; no es GGUF ni compatible con llama.cpp, transformers o vLLM.

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Qwen con 40 capas, torre de vision independiente y capas de atencion lineal (el autor menciona "linear-attention layer" con cuatro tensores FP32 por capa). La cuantizacion int5k32 divide cada fila de matriz de pesos en grupos de 256 pesos, cada grupo en 8 bloques de 32; cada peso es un entero de 5 bits y cada bloque lleva una escala y un minimo de 6 bits, con dos factores FP16 por grupo. La estructura de bloques replica Q5_K de llama.cpp, pero con orden de bytes propio de Tensorwire.

Cambios aplicados por Tensorwire respecto al original: cuantizacion de lineales, expertos, router y output head a int5k32; truncado de BF16 a FP16 en tensores no cuantizados (perdida de bits en valores muy pequenos); separacion de los expertos de cada capa en tres tensores individuales (el original los agrupa en dos); reorganizacion en un archivo por capa; y eliminacion de la capa draft (`mtp.*`), aunque `config.json` sigue nombrandola en `mtp_num_hidden_layers`. La revision fuente es `Qwen/Qwen3.5-35B-A3B` en el commit `59d61f3ce65a6d9863b86d2e96597125219dc754`.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text).
- Procesamiento de imagenes junto con texto: la torre de vision se conserva en FP16.
- Razonamiento y generacion sobre el modelo base Qwen3.5-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible en la informacion (la model card no detalla etiquetas think).
- La capa draft (MTP) del original no esta incluida en este checkpoint.

## Casos de uso

- Despliegue con motor Tensorwire en entornos con VRAM limitada: el formato int5k32 reduce el peso a 23,48 GB en tensores cuantizados, lo que permite servir el modelo en GPUs de 24-32 GB donde el BF16 original no cabria.
- Analisis de imagenes y documentos escaneados: el pipeline image-text-to-text y la torre de vision en FP16 permiten describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas.
- Asistentes conversacionales con entrada visual: integracion en un chat que acepte imagenes del usuario y mantenga contexto multi-turno.
- Evaluacion comparativa de cuantizaciones: util para medir la perdida de calidad de int5k32 frente al checkpoint original en tareas concretas antes de adoptarlo en produccion.
- Prototipado de aplicaciones MoE en post-produccion: al separar cada experto en tres tensores propios por capa, el formato facilita inspeccionar o cargar selectivamente expertos si el motor lo permite.
- Pipeline interno de vision-lenguaje: clasificacion de imagenes con justificacion textual, moderacion de contenido visual o generacion de descripciones para catalogos.
- Uso no soportado: despliegue en vLLM, llama.cpp, Ollama o transformers; para esos casos debe emplearse Qwen/Qwen3.5-35B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte expresamente que las puntuaciones del modelo base corresponden a los pesos originales sobre el software de Qwen, no a esta cuantizacion.

## Requisitos de hardware

- VRAM para inferencia: el repositorio ocupa 25,77 GB en disco; la VRAM efectiva depende del motor Tensorwire (overhead de KV cache y activaciones no disponible).
- Encaje por tamano de checkpoint: 23,48 GB de pesos cuantizados + 1,91 GB FP16 + 120 tensores F32, mas cache. En la practica, un checkpoint de ~25,8 GB no cabe en GPUs consumer de 24 GB sin offloading; cabe con holgura en GPUs de 40-80 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB. En RTX 4090 (24 GB) solo con offloading parcial, no confirmado por la informacion disponible.
- Opciones de despliegue: exclusivamente el motor Tensorwire en version posterior a 1.0.3. No es compatible con vLLM, llama.cpp, Ollama ni TGI segun la propia model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B-int5k32 (este) | 35B etiqueta (recuento sin verificar) | No disponible | safetensors int5k32 (motor Tensorwire) | Apache-2.0 | HF, 0 descargas, 0 likes |
| Qwen/Qwen3.5-35B-A3B (original) | 35B etiqueta | No disponible | safetensors BF16, carga en transformers/vLLM | Apache-2.0 | Repositorio oficial de Qwen |
| Otras cuantizaciones de Qwen3.5-35B-A3B | Igual que base | Igual que base | GGUF, AWQ, GPTQ (no verificado) | Apache-2.0 tipicamente | No disponible en la informacion |

La comparativa objetiva es contra el original: mismo modelo, misma licencia, pero este checkpoint solo funciona en un motor propietario y con perdida de precision en FP16 y cuantizacion de 5 bits.

## Limitaciones y advertencias

- Compatibilidad restringida: los `.safetensors` se abren con cualquier lector safetensors, pero transformers y vLLM no pueden cargar este layout como modelo.
- Requiere Tensorwire posterior a 1.0.3; las versiones 1.0.3 y anteriores no cargan este conjunto.
- Los pesos de 5 bits se aproximan a los originales pero no son identicos; las respuestas pueden diferir.
- El truncado BF16 a FP16 hace perder bits en valores muy pequenos.
- La capa draft (`mtp.*`) fue eliminada, aunque `config.json` la sigue declarando en `mtp_num_hidden_layers`, lo que puede causar discrepancias.
- Faltan `preprocessor_config.json` y `video_preprocessor_config.json`; el motor Tensorwire aplica sus propios ajustes de imagen.
- Los benchmarks del modelo original no aplican a estos pesos.
- Licencia Apache-2.0 permite uso comercial, con atribucion; el archivo LICENSE conserva el copyright de Alibaba Cloud. Tensorwire no ha sido revisado por Qwen.
- Sesgos y riesgos: los del modelo original, no detallados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados y longitud de contexto: no disponibles; deben consultarse en la model card del original.
- Recuento de parametros sin verificar; no debe inferirse tamano de pesos o VRAM a partir de la etiqueta del nombre.
- Verificacion de integridad disponible: `md5sum -c MANIFEST.md5`.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/tensorwire/Qwen3.5-35B-A3B-int5k32
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
