# twaggs88/Nemotron-3.5-Parse-pulsar-f16

## Resumen

Nemotron-3.5-Parse-pulsar-f16 es un contenedor de inferencia listo para servir, empaquetado en formato pulsar, que contiene una cuantizacion a f16 del modelo nvidia/Nemotron-3.5-Parse. El modelo original es un sistema de vision-lenguaje para parsing de documentos: recibe la imagen de una pagina y devuelve su texto junto con clases de layout y cajas delimitadoras (bounding boxes). Combina un codificador de vision RADIO con un decodificador mBART, y el contenedor mantiene las capas Lineares (ViT, convoluciones del neck convertidas en Lineares y decodificador) en f16 redondeadas desde f32, mientras que normas, sesgos, tokens de clase y el campo de posicion se conservan en f32.

El paquete pesa 1,3 GB y cuenta con 628.701.296 parametros en los metadatos del Hub. No incluye la cabeza MTP de un paso. El autor lo ha validado en una Quadro RTX 5000 (arquitectura Turing, sm_75) junto a otros dos contenedores pulsar (Embed-8B y Rerank-8B), ocupando 12,6 GB de los 16 GB de la tarjeta. La relevancia actual radica en que ofrece una via de despliegue ligera y autocontenida para OCR y parsing estructural de documentos en GPUs Turing, con una fidelidad respecto al modelo original en f32 muy alta (26 de 30 paginas con Markdown identico y similitud media de 0,9997).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder RADIO + decodificador mBART (image-to-text) |
| Parametros totales | 628.701.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (Lineares y embedding/head atados); f32 para normas, sesgos, tokens de clase y campo de posicion |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (tokenizer MIT) |
| Formato de pesos | safetensors (contenedor pulsar) |

## Arquitectura y entrenamiento

El modelo base es un sistema de parsing de documentos compuesto por un codificador de vision RADIO y un decodificador mBART. El flujo es: imagen de pagina como entrada, salida de texto con clases de layout y cajas delimitadoras. En este contenedor pulsar, todas las capas Lineares (ViT, convoluciones del neck convertidas en Lineares y decodificador) junto con el embedding y la cabeza atados estan en f16, redondeadas desde los f32 originales de NVIDIA; las normas, sesgos, tokens de clase y el campo de posicion permanecen en f32 tal como los distribuye NVIDIA. La cabeza MTP de un paso no esta incluida.

La decodificacion sigue la receta de la model card: greedy, penalizacion de repeticion de 1,1 y hasta 9.000 tokens nuevos. El prompt por defecto son los tokens de tarea `<predict_bbox><predict_classes><output_markdown><predict_text_in_pic>`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF o DPO.

## Capacidades

- Parsing de documentos: convierte la imagen de una pagina en texto con clases de layout y cajas delimitadoras.
- OCR: extraccion de texto de imagenes de paginas.
- Salida en Markdown: mediante el token de tarea `<output_markdown>` y el postprocesado `postprocess_document` del paquete `nemotron_parse` de NVIDIA.
- Prediccion de bounding boxes y clases de layout: mediante los tokens `<predict_bbox>` y `<predict_classes>`.
- Prediccion de texto dentro de imagenes: mediante el token `<predict_text_in_pic>`.
- Servidor HTTP: expone `POST /v1/parse` con la imagen en linea (data URL base64) y devuelve `text`, `finish_reason`, `usage` y `timings`; admite los campos opcionales `prompt`, `max_tokens` y `return_ids`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Digitalizacion de documentacion tecnica: el modelo procesa paginas de manuales y estandares (el autor lo valida con MIL-HDBK-217F y MIL-STD-461H) y devuelve texto con layout y cajas, adecuado para pipelines de ingestion documental.
- Extraccion de texto y estructura de datasheets: al recibir la imagen de una hoja de datos, devuelve el texto y las clases de layout, lo que permite poblar bases de datos tecnicas.
- Conversion de presentaciones a Markdown: con el token `<output_markdown>` y el postprocesado `postprocess_document`, se obtiene Markdown a partir de imagenes de diapositivas.
- OCR en entornos con GPU Turing: el contenedor esta pensado para Quadro RTX 5000 (sm_75) y ocupa 1,3 GB, por lo que encaja en despliegues con GPUs de gama media ya existentes.
- Servicio de parsing como microservicio: el servidor pulsar expone `POST /v1/parse` en el puerto 8400, lo que permite integrarlo como endpoint HTTP en una arquitectura de servicios.
- Procesamiento por lotes de paginas a 1664 x 2048: el autor recomienda renderizar las paginas a ese tamano maximo; con un rendimiento de 5,4 s por pagina en una RTX 5000 limitada a 125 W, es viable para lotes moderados.
- Co-despliegue con modelos de embedding y reranking: el autor ejecuta este contenedor junto a Embed-8B y Rerank-8B en un mismo proceso pulsar, lo que habilita pipelines de recuperacion y parsing en una sola GPU.

## Benchmarks y rendimiento

Evaluacion de calidad sobre 30 paginas (MIL-HDBK-217F, MIL-STD-461H, datasheets y diapositivas), comparada con el modelo de NVIDIA ejecutado en f32 con transformers:

| Configuracion | Tokens identicos | Markdown identico | Similitud media de Markdown (peor caso) |
|---|---|---|---|
| Este contenedor en pulsar | 24 / 30 | 26 / 30 | 0,9997 (0,9945) |
| Modelo de NVIDIA en fp16 con transformers | no disponible | 27 / 30 | 0,9990 (0,9762) |

Rendimiento en una RTX 5000 limitada a 125 W: 5,4 s por pagina de media, con unos 2 s para la parte de vision y una decodificacion de 255-375 tokens/s.

## Requisitos de hardware

- VRAM estimada: el contenedor pesa 1,3 GB; el autor lo ejecuta en una Quadro RTX 5000 de 16 GB junto a Embed-8B y Rerank-8B, ocupando 12,6 GB en total.
- GPU recomendadas: el autor solo lo ha servido en Turing (sm_75), concretamente en una Quadro RTX 5000. No hay datos de otras arquitecturas.
- Cabe en GPU consumer: si, en GPUs Turing con al menos 1,3 GB libres para este contenedor aislado; el co-despliegue con los otros dos modelos requiere 12,6 GB.
- Opciones de despliegue: servidor pulsar (`make pulsar-server CUDA_ARCH=sm_75` y `pulsar-server -m /path/to/this/repo --host 0.0.0.0 --port 8400`), construido desde la rama `dev` de pulsar (commit `5139ba62` en adelante). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,4 s por pagina de media en RTX 5000 a 125 W; vision unos 2 s; decodificacion 255-375 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3.5-Parse-pulsar-f16 | 628.701.296 | no disponible | OpenMDW-1.1 | Contenedor pulsar en Hugging Face |
| nvidia/Nemotron-3.5-Parse (original) | no disponible | no disponible | OpenMDW-1.1 | Modelo base en Hugging Face; ejecutable con transformers |
| Nemotron-3.5-Embed-pulsar-k4 | no disponible | no disponible | no disponible | Contenedor pulsar; tarea de embedding, no de parsing |
| Nemotron-3.5-Rerank-pulsar-k4 | no disponible | no disponible | no disponible | Contenedor pulsar; tarea de reranking, no de parsing |

No se dispone de datos de benchmarks comparativos frente a modelos de parsing de documentos de otros fabricantes.

## Limitaciones y advertencias

- El contenedor solo se ha servido en GPUs Turing (sm_75); no hay validacion en otras arquitecturas.
- La cabeza MTP de un paso no esta incluida.
- La decodificacion esta fijada a la receta de la model card (greedy, penalizacion de repeticion 1,1, hasta 9.000 tokens nuevos); no se documentan otras estrategias.
- Para obtener Markdown es necesario aplicar el postprocesado `postprocess_document` del paquete `nemotron_parse` de NVIDIA; la salida del servidor es texto en el marcado propio del modelo.
- Se recomienda renderizar las paginas a 1664 x 2048 como tamano maximo de entrada.
- La licencia OpenMDW-1.1 es de tipo "other"; es necesario revisar sus terminos para uso comercial. El tokenizer tiene licencia MIT.
- El modelo base conserva secciones de sesgo, explicabilidad, privacidad y seguridad de NVIDIA en `NVIDIA_MODEL_CARD.md` y otros archivos `.md` del repositorio, que deben consultarse.
- No se dispone de informacion sobre idiomas soportados ni sobre el riesgo de alucinacion en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion de la comunidad.

## Enlaces

- Contenedor en Hugging Face: https://huggingface.co/twaggs88/Nemotron-3.5-Parse-pulsar-f16
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Motor de inferencia pulsar: https://github.com/tylerwagler/pulsar
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Contenedor relacionado Embed-8B: https://huggingface.co/ElytronSystems/Nemotron-3.5-Embed-pulsar-k4
- Contenedor relacionado Rerank-8B: https://huggingface.co/ElytronSystems/Nemotron-3.5-Rerank-pulsar-k4
