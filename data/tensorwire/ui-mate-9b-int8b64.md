# tensorwire/UI-Mate-9B-int8b64

## Resumen

UI-Mate-9B-int8b64 es una cuantizacion a 8 bits del modelo multimodal tencent/UI-Mate-9B, realizada por Tensorwire. El modelo original, desarrollado por Tencent, esta orientado a tareas de vision y agentes sobre interfaces graficas: recibe una imagen (por ejemplo, una captura de pantalla) y texto, y genera respuestas conversacionales. La arquitectura subyacente es del tipo qwen3_5, segun las etiquetas del repositorio, con un total de 9B de parametros y un tower de vision independiente.

La relevancia de esta version concreta es el formato de pesos int8b64: cada fila de las matrices lineales del modelo de texto se divide en bloques de 64 pesos enteros de 8 bits con una escala FP16 por bloque. Esto reduce el peso de los tensores cuantizados a 8,18 GB dentro de un repositorio de 11,44 GB. La contrapartida es que el formato solo lo lee el motor propio de Tensorwire; no es compatible con transformers ni vLLM, que deben usar el repositorio original.

El modelo se publica bajo licencia Apache-2.0, igual que el original, y se distribuye en ficheros safetensors por capas mas un fichero de vision y un esqueleto con embedding y cabeza de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta qwen3_5) con tower de vision y capas de atencion lineal |
| Parametros totales | 9B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8b64 (bloques de 64 pesos int8 con escala FP16 por bloque) en capas lineales y cabeza de salida; FP16 en embedding, normas y tower de vision; FP32 en cuatro tensores por capa de atencion lineal |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors por capas (L00000 a L00031), skeleton.safetensors, vision.safetensors; requiere el motor Tensorwire |

## Arquitectura y entrenamiento

La arquitectura base es un transformer multimodal con etiqueta qwen3_5, que segun la model card incluye capas de atencion lineal: en cada una de ellas cuatro tensores pequenos se conservan en FP32. El tower de vision se mantiene en FP16, al igual que el embedding y las normas de atencion y MLP. La cuantizacion de Tensorwire convierte las capas lineales y la cabeza de salida del modelo de texto a int8b64: cada fila se parte en bloques de 64 enteros con signo de 8 bits y una escala FP16 por bloque, donde el peso reconstruido es el entero multiplicado por la escala de su bloque. Los tensores en FP16 se obtuvieron truncando valores BF16, con perdida de bits en valores muy pequenos.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La cuantizacion se hizo a partir de tencent/UI-Mate-9B en la revision 05dd5f2975195a5bb03d4363e8767f12158c8421. El repositorio contiene 249 tensores en int8b64 (8,18 GB), 415 en FP16 (2,95 GB) y 96 en FP32 (menos de 0,01 GB).

## Capacidades

- Generacion de texto conversacional a partir de imagenes y texto (pipeline image-text-to-text).
- Comprension de capturas de pantalla y elementos de interfaz, orientada a agentes sobre UI.
- Capacidad de vision mediante un tower de imagen dedicado incluido en vision.safetensors.
- Uso como agente en varios pasos, segun las etiquetas vision y agent del repositorio.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Automatizacion de pruebas de interfaz: el modelo puede analizar capturas de pantalla de una aplicacion y describir o localizar controles, integrándose en pipelines de QA que verifican cambios visuales tras un despliegue.
- Asistentes de navegacion guiada: a partir de capturas de pantalla del usuario, el modelo puede responder preguntas sobre donde esta un boton o que paso en una pantalla concreta en una conversacion multi-turno.
- Agentes de operacion de escritorio: con las etiquetas agent y vision del repositorio, es apto para encadenar observaciones de pantalla y acciones en flujos de automatizacion de aplicaciones.
- Soporte tecnico con evidencia visual: un usuario adjunta una captura de un error de interfaz y el modelo ayuda a diagnosticar el problema a partir de la imagen y el texto.
- Documentacion y accesibilidad: generacion de descripciones textuales de interfaces para lectores de pantalla o para documentar flujos de uso de una aplicacion.
- Prototipado de agentes en local o en infraestructura propia: al ser Apache-2.0 y con un peso de 11,44 GB, puede desplegarse en entornos controlados con el motor Tensorwire cuando no se requiere usar transformers o vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones del repositorio original pertenecen a los pesos originales con el software del autor y no a esta version cuantizada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio ocupa 11,44 GB en disco (8,18 GB en int8b64 y 2,95 GB en FP16), por lo que la inferencia con este formato parte de ese orden de peso mas la memoria de activaciones y vision.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el requisito principal no es solo de VRAM sino de disponer del motor Tensorwire.
- Opciones de despliegue: exclusivamente el motor Tensorwire; segun la model card, transformers y vLLM no pueden cargar este layout como modelo y deben usar tencent/UI-Mate-9B. No es un GGUF para llama.cpp.
- Latencia y throughput: no disponible.
- Verificacion de integridad: `md5sum -c MANIFEST.md5` en la carpeta principal; el indice tensorial esta en model.safetensors.index.json y la descripcion de formato en chain-freeze.json.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad | Notas |
|---|---|---|---|---|---|---|
| tensorwire/UI-Mate-9B-int8b64 | 9B (sin verificar) | no disponible | safetensors por capas, int8b64 | Apache-2.0 | Solo motor Tensorwire | Cuantizacion no revisada por Tencent |
| tencent/UI-Mate-9B | 9B (sin verificar) | no disponible | safetensors original | Apache-2.0 | transformers, vLLM | Modelo base; benchmarks oficiales en su card |
| Otras alternativas multimodales de 9B | no disponible | no disponible | no disponible | no disponible | no disponible | No hay datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Los pesos de 8 bits se aproximan a los originales pero no son identicos; las respuestas pueden diferir de las de tencent/UI-Mate-9B.
- El truncado de BF16 a FP16 pierde bits en valores muy pequenos.
- El formato solo es legible por el motor Tensorwire; no es un GGUF y transformers o vLLM no pueden cargarlo como modelo.
- La model card advierte de que la cuantizacion se comprobo solo con preguntas de texto y recomienda validarla con capturas de pantalla propias antes de confiar en ella.
- Faltan preprocessor_config.json y processor_config.json del autor; el motor Tensorwire aplica ajustes de imagen propios equivalentes.
- Los benchmarks del repositorio original no son validos para esta version.
- Riesgo de alucinacion y sesgos: no hay datos especificos; se aplican las limitaciones y riesgos de la model card del modelo original.
- Licencia Apache-2.0 con archivo LICENSE copiado del repositorio GitHub de Tencent; el repositorio Hugging Face no incluye el archivo de licencia y la card remite a GitHub. La cuantizacion es trabajo de Tensorwire y Tencent no la ha revisado.
- Idiomas soportados no documentados.
- Los ficheros de configuracion, tokenizer y plantilla de chat se conservan sin cambios respecto al autor.

## Enlaces

- Hugging Face: https://huggingface.co/tensorwire/UI-Mate-9B-int8b64
- Modelo base: https://huggingface.co/tencent/UI-Mate-9B
- Repositorio GitHub y licencia: https://github.com/Tencent/UI-Mate/blob/main/LICENSE
