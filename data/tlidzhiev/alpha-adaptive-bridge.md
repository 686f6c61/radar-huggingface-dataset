# tlidzhiev/alpha-adaptive-bridge

## Resumen

Alpha-Adaptive Bridge es una coleccion de checkpoints para un modelo de difusion basado en puentes de Schrodinger (Schrodinger bridge) y en la formulacion I2SB (Image-to-Image Schrodinger Bridge), disenado especificamente para eliminar marcas de agua y superposiciones de contacto en imagenes. Lo desarrolla el autor tlidzhiev y se publica bajo licencia MIT en un repositorio de Hugging Face compatible con la libreria `diffusers`.

El modelo resuelve un problema muy concreto: la restauracion de imagenes que contienen marcas de agua o textos superpuestos, mediante inpainting guiado por una mascara y un mapa continuo de opacidad (`alpha`). La propuesta tecnica clave es un "puente adaptativo" que condiciona el proceso de difusion tanto en la varianza como en el punto final, combinado con adaptadores LoRA y Conv-LoRA sobre un UNet ADM de I2SB.

El checkpoint principal (`exp12_alpha_bridge_v2_full_convlora_l1`) alcanza 35,28 dB de PSNR y 0,0459 de LPIPS en el conjunto de test de OTR-alpha a 256 px con solo 2 evaluaciones de funcion (NFE=2), lo que lo hace interesante para pipelines de restauracion de imagenes con requisitos de latencia moderados. El repositorio ocupa 39 GB e incluye los checkpoints de las etapas 2 y 3, ademas de 12 experimentos de ablacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet ADM de I2SB (Image-to-Image Schrodinger Bridge) con adaptadores LoRA / Conv-LoRA |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion sobre imagenes; resolucion de entrenamiento 256 px y 512 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (UNet fusionado), adaptadores PEFT, `ema.pth`, `i2sb_config.json`, `trainer_state.json`, `train_config.yaml` |

## Arquitectura y entrenamiento

El modelo se construye sobre un UNet ADM empleado en la formulacion I2SB, un marco de puentes de Schrodinger para traduccion imagen-a-imagen. La innovacion principal es el "alpha-adaptive bridge": en lugar de un puente global fijo, el proceso de difusion se condiciona con un mapa continuo `alpha` que representa la opacidad de la marca de agua o superposicion, afectando a la varianza del puente (`alpha-variance`) y al punto final del puente (`alpha-endpoint`). Sobre esta base se anaden adaptadores LoRA y Conv-LoRA, y en la version final se emplea una perdida L1 junto con un muestreador ODE (`sample_ot_ode`).

El entrenamiento se organiza en etapas. La etapa 2 entrena puentes globales a 512 px sobre los conjuntos CLWD y OTR (baselines I2SB y LBM). La etapa 3 ejecuta 12 experimentos de ablacion a 256 px sobre OTR-alpha, variando el condicionamiento por `alpha`, las puertas de fondo (`bg_gate`), la dilatacion de mascara y el tipo de adaptador. El checkpoint final (`exp12`) combina la version v2 del puente, Conv-LoRA, perdida L1 y muestreo ODE, con mejor paso de validacion en 5000. No se detallan en la informacion disponible el numero total de tokens de imagen, la composicion exacta de los datasets ni si hubo etapas de refinamiento adicionales.

## Capacidades

- Eliminacion de marcas de agua y superposiciones de contacto en imagenes mediante inpainting condicionado por mascara.
- Restauracion de imagenes con mapas continuos de opacidad (`alpha`) para casos de marcas semitransparentes.
- Inferencia con un numero muy bajo de evaluaciones de funcion (NFE=1, 2 o 4), lo que reduce el coste computacional frente a modelos de difusion clasicos.
- Generalizacion zero-shot a 512 px aunque el entrenamiento se realize a 256 px, con resultados medidos en un benchmark cross-dataset de 108 imagenes.
- Compatibilidad con la libreria `diffusers` y con adaptadores PEFT (LoRA, Conv-LoRA).
- Soporte de dos formulaciones de puente: I2SB y LBM (baselines de la etapa 2).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes, al ser un modelo puramente de imagen.

## Casos de uso

- Restauracion automatica de imagenes de stock: el modelo puede eliminar marcas de agua de catalogo en lotes de imagenes de 256 o 512 px, usando la mascara de la marca y el mapa `alpha` de opacidad para preservar el fondo.
- Limpieza de imagenes de archivo y prensa: util para retirar superposiciones de contacto o creditos incrustados en fotografias historicas antes de su publicacion, con NFE bajo para procesar volumenes grandes.
- Pipelines de curaduria de datasets: eliminacion de marcas de agua en conjuntos de imagenes de entrenamiento para modelos de vision, reduciendo el sesgo introducido por overlays repetidos.
- Edicion fotografica asistida: integracion del checkpoint en una herramienta de retoque que permita al usuario seleccionar la zona de la marca y reconstruir el fondo con resultados de 21-23 dB de PSNR en escenarios zero-shot.
- Investigacion en puentes de Schrodinger: los 12 experimentos de ablacion publicados sirven como referencia reproducible para estudiar el efecto del condicionamiento por `alpha`, las puertas de fondo y el tipo de adaptador.
- Prototipado rapido con `diffusers`: al estar en formato safetensors y acompanado de configuraciones JSON y YAML, el modelo se puede cargar directamente en scripts de inferencia sin conversiones adicionales.
- Evaluacion comparativa de metodos de inpainting: el repositorio incluye baselines I2SB y LBM a 512 px, lo que facilita reproducir comparativas frente a otros metodos de restauracion.

## Benchmarks y rendimiento

Resultados del checkpoint principal `exp12_alpha_bridge_v2_full_convlora_l1` en OTR-alpha a 256 px con NFE=2:

| Conjunto | PSNR (dB) | PSNR_wm (dB) | LPIPS |
|---|---|---|---|
| test | 35,28 | 25,57 | 0,0459 |
| test_easy | 42,39 | 26,60 | 0,0069 |
| test_hard | 27,42 | 23,73 | 0,1563 |

Benchmark cross-dataset zero-shot a 512 px (108 imagenes, entrenado solo con OTR-alpha a 256 px):

| Configuracion | PSNR (dB) | LPIPS | p50 (ms) |
|---|---|---|---|
| Mascara binaria, NFE=1 | 21,43 | 0,0202 | 168,2 |
| Mascara binaria, NFE=2 | 21,30 | 0,0173 | 330,4 |
| Mascara binaria, NFE=4 | 20,78 | 0,0165 | 655,7 |
| Alpha continuo en ABO-RU, NFE=1 | 23,68 | no disponible | no disponible |
| Alpha continuo en ABO-RU, NFE=2 | 23,71 | no disponible | no disponible |

Media en 4 datasets emparejados con NFE=1: 21,90 dB.

Comparativa interna de los experimentos de la etapa 3 (OTR-alpha 256 px, NFE=2):

| Experimento | PSNR (dB) | PSNR_wm (dB) | LPIPS |
|---|---|---|---|
| exp1_i2sb_baseline_lora | 30,42 | 21,65 | 0,0726 |
| exp2_alpha_cond_only_lora | 30,27 | 23,07 | 0,0825 |
| exp3_alpha_bridge_lora | 31,15 | 24,14 | 0,0678 |
| exp4_i2sb_inpaint_lora | 34,49 | 24,14 | 0,0500 |
| exp10_alpha_bridge_v2_otode_lora | 34,64 | 24,37 | 0,0488 |
| exp12_alpha_bridge_v2_full_convlora_l1 | 35,28 | 25,57 | 0,0459 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 39 GB, aunque cada checkpoint individual es mucho menor. Para un UNet ADM con LoRA a 256-512 px se espera un consumo en el rango de 4-12 GB segun resolucion y precision, pero no hay cifras confirmadas en la informacion disponible.
- GPU recomendadas: no disponible. La latencia medida (168 ms a NFE=1 en 512 px) sugiere que el modelo es viable en GPUs de gama media, pero no se especifica el hardware de referencia.
- Compatibilidad con GPU de consumo: no confirmada; por el tipo de arquitectura (UNet ADM con LoRA) es plausible que quepa en GPUs de 8-16 GB, pero debe validarse.
- Opciones de despliegue: inferencia mediante el repositorio del proyecto (`src/lab/inference.py`, `src/lab/eval_benchmark.py`), carga directa con `diffusers` y adaptadores PEFT. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagen.
- Latencia y throughput: p50 de 168,2 ms (NFE=1), 330,4 ms (NFE=2) y 655,7 ms (NFE=4) en el benchmark de 512 px; no se detalla el hardware ni el throughput por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Alpha-Adaptive Bridge (exp12) | Puente de Schrodinger adaptativo con LoRA | 256 px entrenamiento, 512 px zero-shot | MIT | Hugging Face, codigo en GitHub | 35,28 dB PSNR en OTR-alpha test (NFE=2) |
| I2SB baseline (exp1, mismo repo) | I2SB global con LoRA | 256 px | MIT | Incluido en el mismo repositorio | 30,42 dB PSNR, 0,0726 LPIPS |
| I2SB-inpaint baseline (exp4, mismo repo) | I2SB con mascara binaria | 256 px | MIT | Incluido en el mismo repositorio | 34,49 dB PSNR, 0,0500 LPIPS |
| LBM baseline (stage2_baselines/lbm_512) | Puente LBM global | 512 px | MIT | Incluido en el mismo repositorio | no disponible |

No se dispone de comparativas frente a modelos externos de eliminacion de marcas de agua en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado especificamente para eliminacion de marcas de agua y superposiciones de contacto; su uso fuera de ese dominio (inpainting generico, edicion creativa) no esta validado.
- El rendimiento cae de forma notable en el subconjunto `test_hard` (27,42 dB PSNR, 0,1563 LPIPS) frente a `test_easy` (42,39 dB), lo que indica dificultades con marcas de agua complejas u opacas.
- Los resultados zero-shot a 512 px (21-23 dB) son sensiblemente inferiores a los obtenidos a 256 px, por lo que el uso a resolucion alta requiere reentrenamiento o fine-tuning.
- No hay informacion sobre sesgos, composicion de los datasets de entrenamiento ni posibles artefactos generados en zonas reconstruidas.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio tiene 0 descargas y 0 likes, lo que sugiere un proyecto reciente y poco validado por la comunidad.
- El repositorio completo ocupa 39 GB, por lo que conviene descargar solo la carpeta del checkpoint necesario mediante el filtro `--include`.
- No se especifican requisitos de hardware ni un entorno de ejecucion reproducible fuera del repositorio de codigo del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tlidzhiev/alpha-adaptive-bridge
- Codigo del proyecto en GitHub: https://github.com/tlidzhiev/alpha-adaptive-bridge
