# pottokao/pottoalpha-vae-zimage-16ch

## Resumen

PottoAlpha-VAE 16-ch es un autoencoder RGBA (con canal alfa en espacio recto, *straight alpha*) construido sobre el VAE original de Z-Image, que se mantiene completamente congelado. Lo publica el usuario pottokao el 30 de diciembre de 2026 en Hugging Face y anade al VAE base un encoder, un decoder y un lector de alfa con un total de 9,05 millones de parametros entrenables. El modelo base es Tongyi-MAI/Z-Image-Turbo y el repositorio ocupa 0,4 GB.

El problema que resuelve es la representacion de transparencia real en el espacio latente de Z-Image sin sacrificar la compatibilidad con el ecosistema existente: al no reentrenar ni modificar ningun peso del VAE base, los checkpoints, LoRAs y pipelines de Z-Image (y, segun el autor, tambien los de la familia FLUX.1) siguen siendo validos. Cada imagen RGBA se descompone en dos latentes: `z_main` (16 canales, H/8 x W/8) y `z_panel` (16 canales, H/16 x W/16), que codifica un panel de alfa a media resolucion con un sobrecoste de un 25 % de tokens.

Es relevante porque la mayoria de autoencoders RGBA comparables (AlphaVAE sobre FLUX, Qwen-Image-Layered) reentrenan el VAE y sustituyen el espacio latente, obligando a reentrenar adaptadores; esta propuesta demuestra que se puede obtener una reconstruccion competitiva (PSNR 39,12 dB, SSIM 0,9803 en AIM-500) manteniendo el VAE intacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder (VAE) con encoder, decoder y lector de alfa adicionales sobre el VAE de Z-Image congelado; latente espacial 8x de 16 canales en `z_main` y 16x de 16 canales en `z_panel` |
| Parametros totales | 9,05 M parametros (parte anadida por el autor; no incluye el VAE base congelado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto); resolucion evaluada a 1024 px, lados multiples de 16 |
| Tipos de cuantizacion | no disponible (evaluacion realizada en bfloat16) |
| Idiomas soportados | no disponible (no aplica a un autoencoder de imagen) |
| Licencia | pottoalpha-community-license-1.0 (campo `license: other`) |
| Formato de pesos | no disponible en la informacion proporcionada (la carga se hace mediante `PottoAlphaVAE.from_pretrained`, sin especificar formato de fichero; el VAE base se descarga de `Tongyi-MAI/Z-Image-Turbo`, subcarpeta `vae`) |

## Arquitectura y entrenamiento

El diseño parte del VAE de Z-Image, que el autor identifica como identico tensor a tensor al `ae.safetensors` de FLUX.1 redondeado a bfloat16. Ese VAE se carga tal cual, sin fine-tuning ni reentrenamiento, y queda fuera del repositorio. Sobre el se anaden un encoder y un decoder pequenos (9,05 M de parametros en total) y un lector que recupera alfa en espacio recto. La imagen RGB (3 canales) y el alfa (1 canal) se codifican conjuntamente en dos latentes de 16 canales: `z_main` para la imagen y `z_panel` para el panel de alfa a media resolucion. Decodificar `z_main` con el VAE de Z-Image sin modificar produce la imagen compuesta sobre gris medio, y `decode(z_main)` sin panel devuelve RGBA con menor precision de alfa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se empleo RLHF o DPO (no aplica en un autoencoder de este tipo). La evaluacion de reconstruccion se realizo con el protocolo del paper Qwen-Image-Layered (500 imagenes de AIM-500, composicion sobre 9 colores de fondo, guardado como JPEG con calidad 75 y media equitativa de 7 categorias), en CUDA con el VAE base en bfloat16 y latentes redondeados a bfloat16. No se indican detalles del entrenamiento de los modulos anadidos.

## Capacidades

- Codificacion y decodificacion de imagenes RGBA con alfa en espacio recto (*straight alpha*).
- Reconstruccion de transparencia con un canal alfa cuantificado en `z_panel`, con un 25 % adicional de tokens respecto al latente principal.
- Codificacion y decodificacion de imagenes RGB ordinarias sin cambios, porque el VAE base permanece congelado y el comportamiento RGB es identico al original.
- Compatibilidad directa con el espacio latente de Z-Image: los latentes producidos son latentes de Z-Image de 16 canales, por lo que checkpoints, LoRAs y pipelines de Z-Image (y de la familia FLUX.1, segun el autor) siguen siendo validos sin reentrenar.
- Decodificacion parcial: `decode(z_main)` sin panel devuelve RGBA con menor exactitud en el alfa.
- No soporta modelos con otro VAE (SDXL, SD3, Qwen-Image, FLUX.2) porque el latente esta ligado al VAE de Z-Image.
- No dispone de generacion de texto, razonamiento, tool calling, agentes, capacidades multilingues, vision de alto nivel ni modo thinking; es un autoencoder de imagen, no un modelo generativo de texto ni un difusor.

## Casos de uso

- **Generacion de imagenes con fondo transparente en pipelines Z-Image**: el autoencoder permite codificar y decodificar capas RGBA dentro del mismo espacio latente que Z-Image, de modo que un pipeline de difusion puede producir imagenes con alfa real sin sustituir el VAE ni reentrenar LoRAs.
- **Edicion por capas en produccion de diseno grafico**: al almacenar la imagen (`z_main`) y un panel de alfa (`z_panel`) a media resolucion, se pueden recomponer capas sobre fondos nuevos (los ejemplos del repositorio incluyen PSD de 2048 px con 6 capas) sin degradar la parte RGB.
- **Almacenamiento intermedio de material RGBA**: el repositorio ocupa 0,4 GB y los modulos anadidos suman 9,05 M de parametros, por lo que el coste de mantener el autoencoder junto a un pipeline Z-Image existente es bajo.
- **Reconstruccion de recortes (matting)**: sobre AIM-500 el modelo obtiene alpha MAE de 0,0031 y PSNR de 39,12 dB, cifras adecuadas para validar recortes de producto o retratos antes de exportarlos a formatos finales.
- **Integracion en flujos FLUX.1**: segun el autor, el VAE de Z-Image es identico al de FLUX.1, por lo que el modelo puede emplearse en pipelines de FLUX.1 que compartan ese VAE, siempre que se verifique con la copia concreta del VAE.
- **Evaluacion academica de autoencoders RGBA**: el protocolo AIM-500 descrito (9 fondos, JPEG calidad 75, media de 7 categorias) permite comparar directamente este modelo con AlphaVAE y Qwen-Image-Layered usando el mismo script.
- **Prototipado de capas PSD**: los cuatro conjuntos de ejemplo del repositorio (zorro artico, retrato de patio, coctel de cristal y galgo afgano) sirven como material de prueba para flujos que convierten RGBA en capas editables.

## Benchmarks y rendimiento

Reconstruccion en AIM-500 (500 imagenes; composicion sobre 9 colores de fondo, JPEG calidad 75, media equitativa de 7 categorias):

| Modelo | VAE base | PSNR ↑ | SSIM ↑ | LPIPS ↓ | rFID ↓ | alpha MAE ↓ |
|---|---|---:|---:|---:|---:|---:|
| PottoAlpha-VAE 32-ch (pesos no publicados) | FLUX.2 VAE, congelado | 39,60 | 0,9842 | 0,0135 | 3,77 | 0,0029 |
| PottoAlpha-VAE 16-ch (este repositorio) | Z-Image VAE, congelado | 39,12 | 0,9803 | 0,0162 | 3,93 | 0,0031 |
| Qwen-Image-Layered VAE | reentrenado | 38,73 | 0,9805 | 0,0119 | 3,13 | 0,0035 |
| AlphaVAE (FLUX) | reentrenado | 38,62 | 0,9803 | 0,0187 | 6,91 | 0,0048 |

PSNR por color de fondo (dB):

| Modelo | gris | negro | blanco | rojo | verde | azul | amarillo | cian | magenta | media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PottoAlpha-VAE 32-ch (pesos no publicados) | 41,11 | 39,38 | 39,39 | 39,60 | 39,56 | 39,12 | 39,19 | 39,54 | 39,53 | 39,60 |
| PottoAlpha-VAE 16-ch (este repositorio) | 40,85 | 38,82 | 38,81 | 39,09 | 39,13 | 38,62 | 38,67 | 39,11 | 39,02 | 39,12 |
| Qwen-Image-Layered VAE | 40,06 | 38,42 | 39,16 | 38,48 | 38,47 | 38,22 | 38,56 | 38,68 | 38,53 | 38,73 |
| AlphaVAE (FLUX) | 40,75 | 38,64 | 38,05 | 38,70 | 38,80 | 37,96 | 38,26 | 38,30 | 38,13 | 38,62 |

Las cifras se midieron en CUDA con el VAE base en bfloat16 y los latentes redondeados a bfloat16. No se han publicado resultados de otros benchmarks (FID, CLIP, etc.) en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 0,4 GB. Los modulos anadidos suman 9,05 M de parametros, pero el VAE base de Z-Image se descarga aparte; su tamano no se indica en la informacion proporcionada.
- La evaluacion se ejecuto en CUDA con el VAE base en bfloat16 y latentes bfloat16; el autor no publica requisitos minimos de VRAM.
- No se indican GPU recomendadas (A100, H100, RTX 4090) ni si el modelo cabe en GPU de consumo; el unico dato es que la inferencia se realizo en CUDA.
- Opciones de despliegue: el repositorio incluye `requirements.txt`, un script `scripts/roundtrip.py` y la interfaz `PottoAlphaVAE.from_pretrained`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, inaplicables a este tipo de modelo.
- No se proporcionan datos de latencia ni de throughput.
- Restriccion de entrada: los lados de la imagen deben ser multiplos de 16. La evaluacion se hizo a 1024 px.

## Comparativa con modelos similares

| Aspecto | PottoAlpha-VAE 16-ch | Qwen-Image-Layered VAE | AlphaVAE (FLUX) | PottoAlpha-VAE 32-ch |
|---|---|---|---|---|
| VAE base | Z-Image VAE, congelado | reentrenado | reentrenado | FLUX.2 VAE, congelado |
| Latente | 16 ch, 8x | no disponible | no disponible | 32 ch, 8x |
| PSNR (AIM-500) | 39,12 | 38,73 | 38,62 | 39,60 |
| SSIM | 0,9803 | 0,9805 | 0,9803 | 0,9842 |
| LPIPS | 0,0162 | 0,0119 | 0,0187 | 0,0135 |
| rFID | 3,93 | 3,13 | 6,91 | 3,77 |
| Alpha MAE | 0,0031 | 0,0035 | 0,0048 | 0,0029 |
| Mantiene el latente original | si | no | no | si |
| Pesos publicados | si | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no |
| Licencia | pottoalpha-community-license-1.0 | no disponible | no disponible | no disponible |

La principal ventaja de PottoAlpha-VAE 16-ch frente a Qwen-Image-Layered y AlphaVAE es no reentrenar el VAE base, lo que conserva la compatibilidad con el ecosistema Z-Image/FLUX.1. En metricas puras de reconstruccion queda por detras de Qwen-Image-Layered en LPIPS y rFID, y supera a ambos en PSNR y alpha MAE.

## Limitaciones y advertencias

- El modelo esta ligado al VAE de Z-Image. No funciona con modelos que usen otro VAE (SDXL, SD3, Qwen-Image, FLUX.2).
- Las puntuaciones del 16-ch se midieron con la copia del VAE de Z-Image; otras copias del mismo VAE (por ejemplo, de FLUX.1) no han sido evaluadas.
- Los lados de la imagen deben ser multiplos de 16.
- `decode(z_main)` sin `z_panel` devuelve RGBA pero con menor precision de alfa.
- La licencia es propietaria/community (`pottoalpha-community-license-1.0`, `license: other`) y no se detallan en la informacion disponible las restricciones comerciales; hay que revisar el fichero LICENSE antes de usarlo en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el mismo dia, por lo que no existe validacion externa ni uso comunitario documentado.
- El espacio latente de `z_panel` ocupa un 25 % adicional de tokens, lo que afecta al coste de memoria y de difusion si se integra en un pipeline generativo.
- No se dispone de datos sobre sesgos: es un autoencoder de reconstruccion, no un generador, y no se han documentado sesgos ni tasas de alucinacion (no aplica en el sentido habitual).
- Los ejemplos del repositorio (conjuntos de capas) son entradas ilustrativas, no reconstrucciones del modelo.
- No se detalla el proceso de entrenamiento de los modulos anadidos (dataset, tokens, funcion de perdida), lo que limita la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pottokao/pottoalpha-vae-zimage-16ch
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo (subcarpeta `vae`)
- Ejemplo PSD, zorro artico: https://huggingface.co/pottokao/pottoalpha-vae-zimage-16ch/resolve/main/examples/arctic_white_fox_layers.psd
- Ejemplo PSD, retrato de patio: https://huggingface.co/pottokao/pottoalpha-vae-zimage-16ch/resolve/main/examples/courtyard_portrait_layers.psd
- Ejemplo PSD, coctel de cristal: https://huggingface.co/pottokao/pottoalpha-vae-zimage-16ch/resolve/main/examples/crystal_cocktail_layers.psd
- Ejemplo PSD, galgo afgano: https://huggingface.co/pottokao/pottoalpha-vae-zimage-16ch/resolve/main/examples/afghan_hound_layers.psd
- Imagen de conjuntos de capas: assets/layer_sets.jpg dentro del repositorio
- Paper Qwen-Image-Layered (referencia del protocolo de evaluacion): no disponible como enlace en la informacion proporcionada
- Paper AlphaVAE: no disponible como enlace en la informacion proporcionada
- Dataset AIM-500: no disponible como enlace en la informacion proporcionada
