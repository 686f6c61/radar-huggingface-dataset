# tensorwire/Qwen3.5-2B-int8b64

## Resumen

`tensorwire/Qwen3.5-2B-int8b64` es una cuantizacion a 8 bits de Qwen/Qwen3.5-2B (revision `15852e8c16360a2fea060d615a32b45270f8a8fc`), realizada por el usuario tensorwire. El modelo original lo desarrolla Qwen (Alibaba Cloud) y es un modelo pequeno multimodal de la familia Qwen3.5, con pipeline `image-text-to-text`, pensado para tareas de conversacion con entrada de imagen y texto.

La relevancia de esta version concreta es que reduce el peso de las capas lineales y de la cabeza de salida del modelo de texto a un formato propietario llamado int8b64 (bloques de 64 pesos en int8 con una escala FP16 por bloque), dejando en FP16 el embedding, las normas de atencion y MLP y la torre de vision. El conjunto completo ocupa 3,85 GB, de los cuales 1,94 GB son tensores int8b64, 1,68 GB en F16 y menos de 0,01 GB en F32 (72 tensores pequenos de las capas de atencion lineal).

La advertencia principal es que estos pesos no son un GGUF ni un checkpoint estandar: requieren el motor Tensorwire (version posterior a la 1.0.3), y ni transformers ni vLLM pueden cargar este layout como modelo. Ademas, se ha eliminado la capa draft del original (`mtp.*`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + torre de vision), con capas de atencion lineal; 24 capas segun el reparto de ficheros |
| Parametros totales | No disponible; el ID indica 2B pero el recuento no esta verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8b64 (187 tensores: capas lineales del modelo de texto y cabeza de salida), FP16 (359 tensores), FP32 (72 tensores pequenos) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout propietario de Tensorwire (un fichero por capa, `L00000.safetensors`-`L00023.safetensors`, `skeleton.safetensors`, `vision.safetensors`, `chain-freeze.json`, `model.safetensors.index.json`, `MANIFEST.md5`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B, un modelo multimodal de la familia Qwen3.5 con torre de vision y capas de atencion lineal (la cuantizacion del autor menciona cuatro tensores FP32 por cada capa de atencion lineal). El checkpoint original incluia una capa draft indicada en `mtp_num_hidden_layers`, que ha sido eliminada en esta version. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

En cuanto a la cuantizacion, cada fila de las matrices lineales del modelo de texto y de la cabeza de salida se divide en bloques de 64 pesos; cada peso es un entero de 8 bits con signo y cada bloque tiene una escala FP16. Los tensores FP16 originales en BF16 se truncan a FP16, lo que pierde bits en valores muy pequenos. En el original, embedding y cabeza de salida comparten matriz; aqui se separan: el embedding queda en FP16 y la cabeza de salida se cuantiza a int8b64.

## Capacidades

- Generacion de texto conversacional multirrol (`image-text-to-text`, tag `conversational`).
- Comprension de imagenes mediante la torre de vision incluida en `vision.safetensors`.
- Plantilla de chat disponible (`chat_template.jinja`), tokenizer incluido.
- Capacidades multilingues: no disponibles en la informacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, audio u otras modalidades: no disponibles.
- Capa de prediccion especulativa (draft): eliminada respecto al original.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo puede procesar pares imagen-texto (pipeline `image-text-to-text`) en un entorno controlado con el motor Tensorwire, sin depender de APIs en la nube.
- Asistentes conversacionales con entrada de imagen: integrable en un chatbot que reciba capturas o fotos y responda en texto, aprovechando su tamano reducido (2B, entorno a 3,85 GB en disco) para despliegues con recursos limitados.
- Clasificacion y extraccion de informacion a partir de documentos escaneados o capturas: el modelo puede recibir la imagen y devolver texto estructurado mediante la plantilla de chat.
- Prototipado de aplicaciones multimodales en investigacion: util para experimentar con modelos Qwen3.5 de bajo coste en un entorno de laboratorio con el motor Tensorwire.
- Evaluacion comparativa de cuantizaciones: este repositorio permite medir el impacto de int8b64 frente al modelo original en la misma tarea (sin que las puntuaciones del original se trasladen a esta version).
- Distribucion offline en entornos sin acceso a servicios externos: el formato compacto (3,85 GB) facilita copiar el modelo por USB o red interna junto con el motor Tensorwire.
- Verificacion de integridad de despliegue: el manifiesto `MANIFEST.md5` permite comprobar la copia en produccion con `md5sum -c MANIFEST.md5`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explicitamente de que las puntuaciones publicadas en la tarjeta del modelo original corresponden a los pesos originales y al software del fabricante, no a esta cuantizacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo ocupa 3,85 GB en disco, por lo que los pesos en carga completa rondarian ese orden, pero no se confirma la memoria en ejecucion.
- GPU recomendadas: no disponible; el motor de referencia es Tensorwire, no se documentan GPUs concretas.
- Cabe en GPU de consumo: no confirmado por el autor; por tamano de ficheros (3,85 GB) seria compatible con GPUs de 8-12 GB, pero es una inferencia no verificada.
- Opciones de despliegue: exclusivamente Tensorwire (version posterior a 1.0.3). No es compatible con vLLM, transformers ni llama.cpp; no es un GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensorwire/Qwen3.5-2B-int8b64 | 2B (ID, no verificado) | No disponible | safetensors propietario (Tensorwire) | Apache-2.0 | Requiere motor Tensorwire > 1.0.3 |
| Qwen/Qwen3.5-2B | 2B (ID) | No disponible en esta informacion | safetensors estandar | Apache-2.0 | Transformers, vLLM, etc. |
| Alternativas GGUF de Qwen3.5-2B | 2B | No disponible | GGUF | Apache-2.0 | llama.cpp, Ollama |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos de 8 bits se aproximan a los originales pero no son iguales; las respuestas pueden diferir.
- El truncado de BF16 a FP16 pierde bits en valores muy pequenos.
- Se ha eliminado la capa draft (`mtp.*`); `config.json` sigue mencionandola en `mtp_num_hidden_layers`, lo que puede confundir a herramientas externas.
- No es cargable por transformers ni vLLM; solo con Tensorwire (version posterior a 1.0.3).
- Faltan `preprocessor_config.json` y `video_preprocessor_config.json` del fabricante; el motor de Tensorwire no los lee y lleva sus propios ajustes de imagen.
- Los benchmarks de la tarjeta original no aplican a esta version.
- Siguen aplicando las limitaciones, riesgos y consejos de uso de la tarjeta del modelo original.
- Licencia Apache-2.0 (misma que el original, con copyright de Alibaba Cloud); Tensorwire no ha sido revisado por Qwen.
- No hay informacion publicada sobre sesgos, idiomas, contexto o alucinacion especifica de esta cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tensorwire/Qwen3.5-2B-int8b64
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision fuente: `15852e8c16360a2fea060d615a32b45270f8a8fc` (en el repositorio del modelo base)
- Paper, blog, demo o repositorio del motor Tensorwire: no disponibles en la informacion proporcionada.
