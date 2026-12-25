# timmyboy26/stable-diffusion-v1-5-QNN

## Resumen

`timmyboy26/stable-diffusion-v1-5-QNN` es una distribucion de los pesos originales de Stable Diffusion 1.5 compilados como context binaries de Qualcomm QNN 2.28 para ejecutarse sobre la NPU Hexagon de los chips Snapdragon. El autor (timmyboy26) no ha realizado fine-tuning ni ha fusionado modelos: se trata de la misma red UNet y los mismos autoencoders de Stable Diffusion 1.5, transformados para inferencia en NPU en lugar de GPU o CPU.

El paquete resuelve un problema muy concreto: ejecutar generacion texto-a-imagen de 512x512 (y tambien imagen-a-imagen) en dispositivos moviles y edge con SoC Snapdragon, sin depender de CUDA ni de GPUs dedicadas. La UNet, el decoder de imagen y el encoder de imagen se distribuyen como ficheros `.bin` de QNN, mientras que el codificador de texto CLIP se mantiene en CPU en formato MNN (`clip_v2.mnn`).

Es relevante ahora por la creciente demanda de inferencia local en movil: la plataforma QNN permite explotar la NPU Hexagon (V68 o superior) con un consumo energetico muy inferior al de la CPU, y este repositorio ofrece tres compilaciones segmentadas por generacion de chip (8 Gen 2+, 8 Gen 1/8+ Gen 1 y un paquete minimo generico). El repositorio ocupa 3,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (red UNet + autoencoder VAE + codificador de texto CLIP), compilada para Qualcomm QNN 2.28 |
| Parametros totales | No disponible en la informacion proporcionada (corresponde a Stable Diffusion 1.5 base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen); ventana de tokens del prompt no disponible |
| Tipos de cuantizacion | No disponible (los context binaries de QNN suelen llevar cuantizacion interna, pero no se especifica) |
| Idiomas soportados | No disponible (el prompt se procesa con CLIP; la model card no declara idiomas) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | Context binaries de QNN (`.bin`) para NPU + MNN (`clip_v2.mnn`, `token_emb.bin`, `pos_emb.bin`) para CPU + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Stable Diffusion 1.5: un modelo de difusion latente con una UNet que predice el ruido en el espacio latente, un VAE con encoder y decoder para pasar entre pixeles y latentes, y un codificador de texto CLIP ViT-L/14 para condicionar la generacion. El autor no aporta datos de entrenamiento propios porque no ha reentrenado ni ajustado el modelo: los pesos son los originales de `stable-diffusion-v1-5/stable-diffusion-v1-5`.

La innovacion tecnica de esta distribucion es la compilacion para Qualcomm QNN 2.28 y su empaquetado por familia de SoC. Cada archivo ZIP contiene `unet.bin`, `vae_decoder.bin` y `vae_encoder.bin` como context binaries para la NPU Hexagon, mas `clip_v2.mnn`, `token_emb.bin`, `pos_emb.bin` y `tokenizer.json` para el codificador de texto en CPU. Los tres paquetes son `sd15_qnn2.28_8gen2.zip` (8 Gen 2 y posteriores de la serie 8), `sd15_qnn2.28_8gen1.zip` (8 Gen 1 y 8+ Gen 1) y `sd15_qnn2.28_min.zip` (otros Snapdragon con NPU Hexagon V68 o superior).

## Capacidades

- Generacion texto-a-imagen a 512x512.
- Generacion imagen-a-imagen (el paquete incluye `vae_encoder.bin`).
- Inferencia en NPU Hexagon mediante Qualcomm QNN 2.28, con el codificador de texto ejecutandose en CPU.
- Ejecucion local en dispositivos Snapdragon sin GPU dedicada.
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento.
- No se declaran capacidades multilingues especificas.

## Casos de uso

- Generacion de imagenes en aplicaciones moviles Android: el paquete `8gen2` o `8gen1` permite integrar texto-a-imagen a 512x512 en apps nativas que llamen a QNN, aprovechando la NPU Hexagon para reducir consumo y latencia frente a CPU.
- Edicion de imagenes en dispositivo con imagen-a-imagen: el `vae_encoder.bin` incluido permite codificar una imagen de entrada y aplicar denoising condicionado por un prompt, util para filtros creativos o variaciones locales sin subir la imagen a la nube.
- Prototipado de pipelines de difusion en edge: investigadores que quieran comparar el rendimiento de SD 1.5 en NPU frente a GPU pueden usar estos context binaries con el runtime QNN y medir throughput y consumo.
- Generacion offline en escenarios sin conectividad: aplicaciones de campo, educacion o entretenimiento que necesitan crear ilustraciones sin acceso a red ni a servidores de inferencia.
- Baterias de pruebas de cuantizacion y portabilidad: el paquete `min` (Hexagon V68+) sirve para validar la compatibilidad de SD 1.5 en distintos chips Snapdragon antes de decidir un despliegue.
- Demos y pruebas de concepto en dispositivos de desarrollo con Snapdragon: util para evaluar la viabilidad de un producto de generacion de imagenes local antes de invertir en un modelo mas grande o en fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU Hexagon con soporte QNN 2.28: chips Snapdragon 8 Gen 2 o posteriores para `sd15_qnn2.28_8gen2.zip`; 8 Gen 1 y 8+ Gen 1 para `sd15_qnn2.28_8gen1.zip`; otros Snapdragon con Hexagon V68 o superior para `sd15_qnn2.28_min.zip`.
- No requiere GPU dedicada; la inferencia principal corre en NPU y el codificador de texto CLIP en CPU.
- VRAM estimada: no disponible (no es un despliegue GPU). El repositorio completo ocupa 3,0 GB, repartidos entre los tres ZIP.
- Opciones de despliegue: runtime Qualcomm QNN 2.28 para los `.bin` de UNet y VAE, y runtime MNN para `clip_v2.mnn` en CPU.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje y los pesos no estan en safetensors ni GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stable-diffusion-v1-5-QNN (este) | SD 1.5 compilado para QNN/NPU | No disponible (base SD 1.5) | No aplica | creativeml-openrail-m | Hugging Face, 3,0 GB, 0 descargas |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | SD 1.5 original en safetensors | No disponible en la informacion | No aplica | creativeml-openrail-m | Hugging Face (modelo base declarado) |
| Alternativas moviles para NPU (p. ej. compilaciones QNN de otros autores) | SD compilado para NPU | No disponible | No aplica | Variable | No disponible en la informacion |

## Limitaciones y advertencias

- Al ser Stable Diffusion 1.5 sin cambios de pesos, hereda sus sesgos conocidos y su tendencia a reproducir estereotipos de los datos de entrenamiento originales.
- Riesgo de alucinacion visual y de artefactos propios de SD 1.5, especialmente en manos, texto y composiciones complejas.
- La resolucion nativa es 512x512; no se declara soporte para resoluciones mayores.
- La licencia `creativeml-openrail-m` impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar sus terminos antes de un despliegue en produccion.
- Los context binaries estan compilados para versiones concretas de QNN (2.28) y familias de SoC; usar un paquete con un chip no soportado puede fallar.
- No se declaran idiomas soportados ni comportamiento multilingue del prompt.
- El repositorio no tiene descargas ni likes, y no se han publicado benchmarks ni mediciones de latencia; el rendimiento real en dispositivo no esta verificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/timmyboy26/stable-diffusion-v1-5-QNN
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
