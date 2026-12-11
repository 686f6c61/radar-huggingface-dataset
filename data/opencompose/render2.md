# opencompose/render2

## Resumen

Render2 es un modelo de generacion de imagenes texto-a-imagen de tipo latent diffusion desarrollado por opencompose. Su componente principal, la UNet, se entreno desde cero (from-scratch) con aproximadamente 141 millones de parametros, mientras que el VAE y el codificador de texto son modelos preentrenados y congelados: `stabilityai/sd-vae-ft-mse` y `openai/clip-vit-large-patch14` respectivamente. El modelo se presenta como un ejercicio de entrenamiento reproducible y ligero, no como un generador de proposito general.

El entrenamiento se realizo sobre el dataset `opencompose/openfaces`, compuesto por unas 2000 imagenes a resolucion 256x256, durante aproximadamente 90 minutos en una unica GPU T4 (16319 pasos, batch de 32). Las leyendas de las imagenes se generaron automaticamente con BLIP usando el prefijo "a portrait photo of", por lo que el modelo responde mejor a prompts con ese estilo.

Su relevancia es acotada: sirve como referencia educativa de un pipeline Stable Diffusion completo con UNet propia, es compatible con la libreria diffusers y se distribuye bajo licencia Apache 2.0. No esta pensado para produccion ni para generar imagenes fuera del dominio de retratos faciales a 256 px.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent diffusion (StableDiffusionPipeline de diffusers); UNet entrenada desde cero, VAE y text encoder congelados |
| Parametros totales | 141.470.980 (UNet, segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; condicionamiento por prompt CLIP) |
| Tipos de cuantizacion | no disponible (pesos en fp16/fp32; compatible con cuantizacion via diffusers/ONNX, sin variantes publicadas) |
| Idiomas soportados | no disponible (prompts en ingles recomendados por el prefijo BLIP) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Render2 sigue la arquitectura clasica de difusion latente de Stable Diffusion: un autoencoder variacional (VAE) que comprime las imagenes a un espacio latente, un codificador de texto CLIP que proyecta el prompt y una UNet que predice el ruido en el espacio latente condicionada por el embedding de texto. La innovacion respecto a un Stable Diffusion estandar es que la UNet se entreno completamente desde cero, mientras que el VAE (`stabilityai/sd-vae-ft-mse`) y el text encoder (`openai/clip-vit-large-patch14`) se mantuvieron congelados y preentrenados.

El entrenamiento uso el dataset `opencompose/openfaces` (aproximadamente 2000 imagenes) a 256x256, con 16319 pasos y batch de 32, durante unos 90 minutos en una sola GPU T4. Las leyendas se autogeneraron con BLIP anteponiendo el prefijo "a portrait photo of". No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El modelo incluye pesos en safetensors y ONNX y es compatible con `StableDiffusionPipeline` de diffusers.

## Capacidades

- Generacion de imagenes texto-a-imagen en formato retrato facial a resolucion 256x256.
- Condicionamiento por prompt de texto en ingles, con mejor rendimiento si se usa el estilo "a portrait photo of ...".
- Integracion directa con diffusers mediante `StableDiffusionPipeline` (carga con `from_pretrained`).
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No soporta vision, audio ni otras modalidades de entrada.
- Capacidades multilingues: no documentadas; el entrenamiento con leyendas BLIP en ingles limita la eficacia de prompts en otros idiomas.

## Casos de uso

- Docencia y aprendizaje de diffusion models: sirve para estudiar el pipeline completo de Stable Diffusion con una UNet propia de solo 141M de parametros, entrenable en una T4 en 90 minutos.
- Experimentacion con fine-tuning: al ser pequeno y Apache 2.0, permite probar tecnicas de entrenamiento, schedulers o datasets propios sin grandes costes de computo.
- Generacion de avatares o retratos sinteticos de baja resolucion (256x256) para prototipos, maquetas o pruebas de interfaz.
- Pruebas de integracion en pipelines diffusers/ONNX: util para validar flujos de inferencia, exportacion y despliegue en entornos ligeros.
- Generacion de datos sinteticos de caras para tareas de aumento de dataset o pruebas de robustez de detectores faciales, siempre con supervision humana.
- Benchmarking de infraestructura: modelo de referencia para medir latencia y throughput en GPUs modestas o en CPU con ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 4 GB en fp16 a 256x256 (UNet de 141M de parametros mas VAE y CLIP congelados); valores exactos no disponibles.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento original se hizo en una T4.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: diffusers (PyTorch), ONNX Runtime (pesos ONNX incluidos), potencialmente llama.cpp/Ollama no aplican por ser modelo de difusion.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo (16319 pasos, batch 32) requirio unos 90 minutos en T4, lo que sugiere inferencia rapida en hardware similar.

## Comparativa con modelos similares

| Modelo | Parametros (UNet) | Resolucion | Contexto de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Render2 (opencompose) | 141M | 256x256 | CLIP ViT-L/14 | Apache 2.0 | Hugging Face |
| Stable Diffusion 1.5 | ~860M | 512x512 | CLIP ViT-L/14 | CreativeML OpenRAIL-M | Hugging Face |
| Stable Diffusion 2.1 | ~865M | 512x512 | OpenCLIP ViT-H/14 | CreativeML OpenRAIL++-M | Hugging Face |
| Kandinsky 2.2 | ~1.000M (UNet) | 768x768 | CLIP + imagen prior | Apache 2.0 | Hugging Face |

Render2 es entre cinco y siete veces mas pequeno que las UNet de Stable Diffusion 1.5/2.1 y opera a menor resolucion, pero su licencia Apache 2.0 es mas permisiva que las OpenRAIL de Stability AI. No hay datos publicados de calidad comparada.

## Limitaciones y advertencias

- Entrenado con solo unas 2000 imagenes: la salida se limita practicamente a retratos faciales a 256x256; otros dominios produciran resultados pobres.
- Riesgo elevado de sobreajuste al dataset y de reproducir sesgos demograficos de `opencompose/openfaces` (composicion no documentada).
- Alta probabilidad de alucinacion visual y artefactos en prompts fuera del estilo "a portrait photo of ...".
- Prompts en ingles recomendados; el rendimiento en otros idiomas no esta documentado.
- No apto para produccion ni para generacion de imagenes de alta calidad o resolucion.
- Aunque la licencia es Apache 2.0, el uso comercial de las salidas debe evaluarse con cautela por la calidad limitada y los posibles sesgos del dataset.
- El VAE y el text encoder son preentrenados de terceros; conviene revisar sus condiciones originales ademas de la licencia del conjunto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opencompose/render2
- Dataset de entrenamiento: https://huggingface.co/datasets/opencompose/openfaces
- VAE utilizado: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Text encoder utilizado: https://huggingface.co/openai/clip-vit-large-patch14
- Libreria diffusers: https://github.com/huggingface/diffusers
