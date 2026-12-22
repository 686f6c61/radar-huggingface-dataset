# t8star/Comfy-SenseNova-Realita

## Resumen

Comfy-SenseNova-Realita es un paquete de pesos cuantizados y utilidades de carga para ComfyUI y Realita Studio, derivado del modelo SenseNova-Realita-V1.0 de SenseNova. No es un modelo de lenguaje, sino un modelo de generacion de video (pipeline image-to-video y audio-to-video) distribuido por el usuario t8star con cuantizaciones adicionales orientadas a acelerar la inferencia en GPUs consumer, en particular la serie RTX 50 de NVIDIA mediante kernels TensorCore.

El repositorio empaqueta los archivos base de SenseNova y LightX2V junto con variantes cuantizadas en formato GGUF, FP8, NVFP4 e INT8, ademas de un VAE cuantizado en INT8 con rotacion de canales (ConvRot). El modelo completo pesa 33.122.992.896 parametros (unos 33,1 mil millones) y el repositorio ocupa 431,7 GB, lo que refleja la multiplicidad de formatos y shards incluidos.

Su relevancia actual radica en que permite ejecutar generacion de video con audio (texto a video con sonido, video guiado por audio y clonacion de timbre de referencia) en equipos de consumo, reduciendo el peso de los pesos principales a unos 10,84 GB en NVFP4 o a un paquete base Q4_0 de 41,12 GB, en lugar de requerir los cientos de gigabytes del modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para video, con DiT y VAE segun los nombres de archivo) |
| Parametros totales | 33.122.992.896 (unos 33,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q4_0), FP8, NVFP4, INT8 (ConvRot), BF16 en el modelo base |
| Idiomas soportados | zh, en |
| Licencia | minimax-h3-community-license-agreement ("other") |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Los nombres de los archivos del paquete indican la presencia de un componente DiT (Diffusion Transformer) y un VAE, coherente con un modelo de difusion para generacion de video. El modelo base es SenseNova-Realita-V1.0, con variantes publicadas por LightX2V en GGUF y FP8.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens o frames de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF o DPO. La innovacion tecnica destacable de este repositorio concreto es la conversion de los pesos a formatos acelerados por TensorCore (NVFP4 e INT8 ConvRot) para GPUs Blackwell y posteriores, junto con un VAE cuantizado en INT8 que reduce el peso del decodificador a 2,42 GB.

## Capacidades

- Generacion de video a partir de texto, con audio integrado ("texto a video con sonido").
- Generacion de video guiada por audio (audio-to-video).
- Clonacion o condicionamiento por timbre de referencia ("referencia de timbre").
- Pipeline image-to-video, segun los metadatos del Hub.
- Integracion nativa con ComfyUI mediante nodos propios y con la aplicacion Realita Studio.
- Soporte de carga de pesos en multiples precisiones seleccionables manualmente (NVFP4, INT8 ConvRot, Q4_0, FP8).
- No se describe soporte de tool calling, agentes ni razonamiento multi-paso, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Prototipado de video generativo en ComfyUI: el paquete se instala como nodo nativo y permite lanzar generaciones texto-a-video con audio desde el grafo de ComfyUI, usando el paquete base Q4_0 (41,12 GB) como punto de partida.
- Aceleracion en RTX 50: con los dos archivos NVFP4+INT8_VAE (13,26 GB) se reduce el peso descargado y se aprovechan los kernels TensorCore de Blackwell, adecuado para iterar rapidamente en equipos con una sola GPU de consumo.
- Doblaje o sincronizacion con audio: el modo audio-to-video permite generar clips cuyo movimiento se condiciona a una pista de audio, util para crear visuales musicales o contenido locutado.
- Clonacion de voz y timbre: la capacidad de referencia de timbre permite generar narraciones con una voz concreta para videos corporativos o educativos.
- Produccion de contenido multilingue zh/en: el modelo declara soporte de chino e ingles, por lo que sirve para generar piezas audiovisuales en ambos idiomas sin cambiar de modelo.
- Despliegue en Realita Studio: el mismo conjunto de pesos funciona en la aplicacion de escritorio Realita Studio, lo que facilita flujos de trabajo sin programacion para equipos de marketing o diseno.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece cinco combinaciones de precision, lo que permite medir el compromiso entre calidad visual/audio y velocidad en una misma GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, los pesos principales ocupan 10,84 GB en NVFP4, 19,28 GB en INT8 ConvRot y el paquete base Q4_0 completo unos 41,12 GB; a esto hay que sumar el VAE (2,42 GB en INT8) y las activaciones, por lo que la VRAM real sera mayor.
- GPU recomendadas: RTX 50 (Blackwell) para NVFP4; el resto de combinaciones INT8 y Q4_0 no requieren Blackwell segun la model card.
- Cabe en GPU consumer: si, con las cuantizaciones NVFP4, INT8 ConvRot y Q4_0; el modelo en BF16 no es viable en GPU consumer.
- Opciones de despliegue: ComfyUI (nodos nativos de Realita) y Realita Studio; requiere la extension CUDA comfy-kitchen (probada con 0.2.43). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que la velocidad depende de la GPU, la VRAM y la resolucion.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de generacion de video con audio (parametros, contexto, rendimiento y licencia) para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Comfy-SenseNova-Realita (este) | 33,1 mil millones | no disponible | no disponible | minimax-h3-community-license-agreement | Hugging Face, ComfyUI, Realita Studio |
| SenseNova-Realita-V1.0 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de video generativo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es "minimax-h3-community-license-agreement", no una licencia abierta estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- El paquete no es autonomo: las variantes TensorCore (NVFP4, INT8) solo contienen capas de atencion y feed-forward aceleradas y requieren conservar el paquete base Q4_0 y el directorio GGUF.
- NVFP4 exige GPU Blackwell o posterior; en arquitecturas anteriores no funcionara.
- Todas las combinaciones necesitan comfy-kitchen con extension CUDA; las actualizaciones del programa o los parches de compatibilidad no instalan esa dependencia.
- La cuantizacion puede alterar la calidad de imagen y audio; la model card recomienda empezar con Q4_0 para pruebas.
- El selector "Auto" sigue priorizando Q4_0, por lo que hay que fijar manualmente la precision deseada.
- Los archivos de un solo componente deben conservar su nombre exacto y verificarse con SHA-256; si estan incompletos, la carga falla.
- El parche de compatibilidad solo aplica a la version v1.3.0 original y requiere copia de seguridad previa de tensorpack.py y tensorcore.py.
- Solo se declaran los idiomas chino e ingles; no hay informacion sobre otros idiomas.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/t8star/Comfy-SenseNova-Realita
- Repositorio GitHub del autor: https://github.com/T8mars/Comfyui-SenseNova-Realita-T8
- Guia en chino: https://github.com/T8mars/Comfyui-SenseNova-Realita-T8/blob/main/README.md
- Guia en ingles: https://github.com/T8mars/Comfyui-SenseNova-Realita-T8/blob/main/README.en.md
- Licencia (MiniMax H3 Community License): https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Modelo base SenseNova-Realita-V1.0: https://huggingface.co/sensenova/SenseNova-Realita-V1.0
- Variante GGUF de LightX2V: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0-GGUF
- Variante FP8 de LightX2V: https://huggingface.co/lightx2v/SenseNova-Realita-V1.0-FP8
- Documentacion de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Parche de compatibilidad v1.3.0: https://huggingface.co/t8star/Comfy-SenseNova-Realita/resolve/main/SenseNova-Realita-V1.0-TensorCore/Realita-v1.3.0-single-loader.zip
- Sumas SHA-256 de archivos unicos: https://huggingface.co/t8star/Comfy-SenseNova-Realita/blob/main/SenseNova-Realita-V1.0-TensorCore/SHA256SUMS-single.txt
- Sumas SHA-256 de shards: https://huggingface.co/t8star/Comfy-SenseNova-Realita/blob/main/SenseNova-Realita-V1.0-TensorCore/SHA256SUMS.txt
