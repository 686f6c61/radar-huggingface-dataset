# zelusmeetai/Stable-Diffusion-v1.5-QNN-SM8850

## Resumen

Stable-Diffusion-v1.5-QNN-SM8850 es un re-empaquetado no modificado de los binarios de contexto QNN (Qualcomm Neural Network) precompilados en Qualcomm AI Hub para Stable Diffusion v1.5, cuantizados a w8a16. Lo publica el usuario `zelusmeetai` para su uso en la aplicación Android Tui AI sobre el SoC Qualcomm Snapdragon 8 Elite Gen 5 para Galaxy (SM8850). No se trata de un modelo entrenado o afinado por el autor, sino de una redistribución de artefactos de ejecución listos para el HTP (Hexagon Tensor Processor) de Qualcomm.

Resuelve un problema concreto de despliegue: ofrece los grafos compilados (text encoder, UNet y VAE) en formato QNN junto con el tokenizador CLIP ViT-L/14, de modo que una aplicación Android pueda ejecutar generación texto-a-imagen de forma local en el acelerador de IA del dispositivo sin recompilar el modelo. La relevancia es práctica: facilita la inferencia on-device de un modelo de difusión clásico en hardware móvil de gama alta, reduciendo la barrera de entrada para desarrolladores.

El repositorio ocupa 1,1 GB y se publica bajo licencia CreativeML Open RAIL-M, con las restricciones de uso de su Anexo A aplicables a todos los usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion latente (Stable Diffusion v1.5): text encoder CLIP ViT-L/14, UNet y VAE, compilados como binarios de contexto QNN |
| Parametros totales | no disponible (los binarios QNN no exponen el recuento de parametros en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto (entrada del text encoder, int32[1,77]) |
| Tipos de cuantizacion | w8a16 (entrada/salida en uint16 segun los tensores declarados) |
| Idiomas soportados | no disponible |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | binarios de contexto QNN (`.bin`) + `metadata.json` con parametros de cuantizacion; tokenizador CLIP en `vocab.json` y `merges.txt` |

## Arquitectura y entrenamiento

El modelo subyacente es Stable Diffusion v1.5, un modelo de difusion latente compuesto por un text encoder CLIP ViT-L/14, una UNet que predice el ruido en el espacio latente y un VAE que decodifica latentes a imagen. En este repositorio no se publican pesos sin procesar, sino los binarios compilados para QNN (QAIRT 2.51, release v0.70.0 de Qualcomm AI Hub), con las siguientes firmas de tensor documentadas: `text_encoder.bin` transforma tokens int32[1,77] en uint16[1,77,768]; `unet.bin` procesa un latente uint16[1,64,64,4], un timestep uint16[1,1] y un embedding de texto uint16[1,77,768] para devolver uint16[1,64,64,4]; y `vae.bin` convierte el latente uint16[1,64,64,4] en una imagen uint16[1,512,512,3].

No se ha realizado entrenamiento, destilacion ni ajuste por parte del autor: es un re-host sin modificar de los artefactos de Qualcomm AI Hub (configuracion `qualcomm_snapdragon_8_elite_gen5_for_galaxy`). Los parametros de cuantizacion estan en `metadata.json`. El tokenizador CLIP procede de `openai/clip-vit-large-patch14` (MIT). No se documentan detalles adicionales sobre datos de entrenamiento, RLHF/DPO ni innovaciones tecnicas, ya que corresponden al modelo base Stable Diffusion v1.5 y no se reproducen en esta ficha.

## Capacidades

- Generacion de imagenes texto-a-imagen de 512x512 pixeles a partir de prompts de hasta 77 tokens.
- Ejecucion local en el acelerador HTP de Qualcomm mediante QNN, disenada para inferencia on-device.
- Integracion en aplicaciones Android (el autor la emplea en la app Tui AI) con los artefactos ya compilados para el SoC SM8850.
- Tokenizacion CLIP incluida (`vocab.json`, `merges.txt`).
- No se documentan capacidades de razonamiento, codigo, matematicas, tool calling, agentes, modo thinking, vision de entrada ni audio: es un modelo exclusivamente texto-a-imagen.

## Casos de uso

- Generacion de imagenes en aplicaciones Android sin conexion: la app carga los binarios QNN y ejecuta los tres grafos en el HTP del Snapdragon para producir imagenes de 512x512 localmente, sin enviar prompts a la nube.
- Prototipado de funciones de generacion de imagenes en dispositivos de gama alta: utilizar los binarios precompilados para validar flujos de texto-a-imagen en el SoC SM8850 antes de invertir en compilacion propia.
- Edicion estilistica o avatar generation offline: con prompts de hasta 77 tokens se pueden generar retratos o ilustraciones para perfiles de usuario sin coste de API.
- Herramientas creativas para entornos con conectividad limitada: aplicaciones de collage, fondos o stickers que generan contenido en el dispositivo usando el VAE y la UNet ya optimizados.
- Investigacion sobre inferencia de difusion en HTP: los binarios permiten medir latencia y comportamiento de la cuantizacion w8a16 en el Snapdragon 8 Elite Gen 5.
- Integracion en demos o pruebas de concepto de Qualcomm AI Hub: sirve de referencia para comparar el rendimiento del despliegue precompilado frente a compilaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- SoC objetivo: Qualcomm Snapdragon 8 Elite Gen 5 para Galaxy (SM8850), con aceleracion en el HTP via QNN (QAIRT 2.51).
- VRAM no aplica: la ejecucion es on-device en moviles; no se proporciona estimacion de memoria ni latencia.
- No son binarios adecuados para GPU de sobremesa (A100, H100, RTX 4090) ni para ejecucion directa en x86.
- Opciones de despliegue: runtime QNN en Android con los binarios de contexto; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion QNN).
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 1,1 GB.

## Comparativa con modelos similares

| Modelo | Formato | Contexto texto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stable-Diffusion-v1.5-QNN-SM8850 | Binarios QNN | 77 tokens | w8a16 | CreativeML Open RAIL-M | HF (re-host) |
| Stable Diffusion v1.5 (original) | safetensors / checkpoint | 77 tokens | FP16 | CreativeML Open RAIL-M | HF |
| Otros builds QNN de Qualcomm AI Hub para otros SoC | Binarios QNN | 77 tokens | w8a16 | CreativeML Open RAIL-M | AI Hub |

No se dispone de datos de benchmarks ni comparativas de rendimiento entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Es un re-host sin modificaciones: la calidad de imagen depende integramente de Stable Diffusion v1.5 y de la cuantizacion w8a16, que puede introducir perdida de fidelidad respecto al modelo en FP16.
- Los binarios solo son ejecutables en el HTP del SM8850; no son portables a otros SoC ni a escritorios sin recompilacion.
- Limite de 77 tokens de prompt y resolucion fija de 512x512 segun las firmas de tensor declaradas.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de sesgos y de contenido inapropiado heredado del modelo base; se recomienda filtrado en produccion.
- La licencia CreativeML Open RAIL-M impone restricciones de uso del Anexo A a todos los usuarios; es necesario revisarlas antes del uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; procede de un tercero, no de Qualcomm de forma oficial en este enlace.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zelusmeetai/Stable-Diffusion-v1.5-QNN-SM8850
- Modelo base Stable Diffusion v1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Tokenizador CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
- Qualcomm AI Hub (origen de los binarios): https://aihub.qualcomm.com
