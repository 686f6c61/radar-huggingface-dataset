# Xeiron/krea2-turbo-xeiron

## Resumen

Xeiron/krea2-turbo-xeiron es una cuantización del transformer de generación de imágenes Krea 2 Turbo (krea/Krea-2-Turbo), publicada por el desarrollador Axel Rocholl Gullón bajo la organización Xeiron. El modelo aplica una técnica propia de cuantización polar sobre el toro de Clifford, almacenada en un formato binario propietario denominado `.xeiron`, que no es compatible directamente con `diffusers` y requiere el código de XEIRON y una GPU NVIDIA para su uso. El pipeline declarado es text-to-image y el repositorio ocupa 105,9 GB, incluyendo pesos en varias configuraciones de bits por peso y material de evaluación.

La relevancia de esta ficha reside en que se trata de la primera publicación experimental de un formato de cuantización alternativo orientado a GPU de consumo, con una batería de evaluación explícita (PSNR, SSIM, LPIPS y FID frente al modelo sin cuantizar) ejecutada en una RTX 5090 y una RTX 5070 Ti. El autor publica además un preprint con DOI en Zenodo que describe la geometría polar y el formato binario.

Los pesos se distribuyen en nueve variantes que van de 4,48 a 8,23 bits por peso, con tamaños de 7,18 a 13,19 GB y picos de VRAM de 8,91 a 14,39 GB. El modelo base subyacente es Krea 2 Turbo, un transformer de difusión para texto a imagen; esta ficha no dispone de los detalles de arquitectura del modelo original, por lo que los campos correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion texto a imagen (modelo base Krea 2 Turbo); detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no aplica ventana de tokens de texto) |
| Tipos de cuantizacion | Cuantizacion polar XEIRON sobre el toro de Clifford, formato `.xeiron`; variantes de 4,48 a 8,23 bits por peso (A4-S, A4-L, A5-S, A5-L, A6-S, A6-L, A7-S, A7-L, A8-S) |
| Idiomas soportados | Ingles y espanol |
| Licencia | krea-2-community-license (licencia "other", PDF en el repositorio) |
| Formato de pesos | `.xeiron` (formato binario propietario); requiere el codigo de XEIRON, no funciona con `diffusers` de forma autonoma |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del transformer de difusion Krea 2 Turbo. La innovacion tecnica no esta en el modelo generativo en si, sino en el metodo de compresion: XEIRON aplica cuantizacion polar en un espacio transformado, con angulos definidos sobre el toro de Clifford, y serializa los tensores en un formato binario propio (`.xeiron`). El nombre de cada fichero `A<n>-<S|L>` codifica los bits por peso reales: `n` es la parte entera y `S` o `L` indica la mitad inferior o superior de la parte decimal. Asi, `A4-S` corresponde a 4,48 bits por peso y `A8-S` a 8,23 bits por peso.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni sobre si hubo RLHF o DPO, ya que la model card se centra exclusivamente en el proceso de cuantizacion y su evaluacion. La evaluacion publicada mide la fidelidad respecto al modelo sin cuantizar mediante PSNR, SSIM, LPIPS y FID, con 100 prompts en una RTX 5090 a 1024x1024, 8 pasos, CFG 0 y semilla 4386, y un segundo conjunto de 10 prompts en una RTX 5070 Ti. Las cifras corresponden a la ejecucion sin kernels fusionados.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con resolucion de al menos 1024x1024 segun la evaluacion publicada.
- Inferencia en 8 pasos con CFG 0, lo que indica un modelo destilado o turbo orientado a baja latencia.
- Soporte de prompts en ingles y espanol.
- Integracion con ComfyUI mediante un plugin propio y un flujo de trabajo JSON (`Xeiron_Krea2_t2i.json`).
- Evaluacion reproducible: el repositorio incluye embeddings de texto precalculados, galerias de imagenes, mapas de diferencia y un informe HTML navegable.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento, por lo que se consideran no disponibles.

## Casos de uso

- Generacion de imagenes en estaciones de trabajo con GPU de consumo: las variantes A4-S y A4-L caben en picos de 8,91 y 9,38 GB de VRAM, lo que permite ejecutar el modelo en tarjetas de gama alta para consumidores sin recurrir a hardware de centro de datos.
- Prototipado rapido de conceptos visuales: la inferencia en 8 pasos con CFG 0 y latencias de 5,21 a 6,68 segundos por imagen a 1024x1024 en una RTX 5090 facilita iteraciones de diseno en ciclos cortos.
- Produccion de ilustraciones para publicaciones en espanol e ingles: el soporte declarado de ambos idiomas permite redactar prompts en castellano sin traduccion previa.
- Integracion en flujos de ComfyUI: el plugin y el JSON incluidos permiten incorporar el modelo a grafos de generacion existentes para tareas de posprocesado o composicion.
- Investigacion sobre cuantizacion: las nueve variantes con metricas de fidelidad publicadas permiten estudiar el compromiso entre bits por peso y calidad de imagen (por ejemplo, el salto de FID de 71,2 en A4-S a 31,3 en A8-S).
- Despliegue en entornos con VRAM limitada: la variante A4-S, con 7,18 GB de fichero y 8,91 GB de pico, es la opcion adecuada cuando el presupuesto de memoria es el factor restrictivo.
- Evaluacion sin GPU: el material de evaluacion (informe HTML y graficas, unos 12 MB) puede descargarse y revisarse sin hardware grafico, util para comparar configuraciones antes de invertir en despliegue.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad respecto al modelo sin cuantizar (no de calidad estetica), medidas con 100 prompts en RTX 5090 a 1024x1024, 8 pasos, CFG 0, semilla 4386, sin kernels fusionados.

| Fichero | Tamano (GB) | Bits/peso | VRAM pico (GB) | Latencia (s) | PSNR (dB) | SSIM | LPIPS | FID |
|---|---|---|---|---|---|---|---|---|
| A4-S | 7,18 | 4,48 | 8,91 | 5,21 | 19,86 | 0,704 | 0,260 | 71,2 |
| A4-L | 7,73 | 4,82 | 9,38 | 5,22 | 21,36 | 0,753 | 0,221 | 62,7 |
| A5-S | 8,51 | 5,31 | 10,11 | 5,25 | 22,52 | 0,802 | 0,184 | 53,4 |
| A5-L | 9,29 | 5,80 | 10,76 | 5,30 | 23,56 | 0,828 | 0,162 | 47,9 |
| A6-S | 10,07 | 6,28 | 11,52 | 5,41 | 24,58 | 0,850 | 0,142 | 41,9 |
| A6-L | 10,85 | 6,77 | 12,16 | 5,84 | 25,65 | 0,875 | 0,123 | 35,2 |
| A7-S | 11,63 | 7,26 | 13,01 | 6,40 | 26,36 | 0,891 | 0,110 | 33,9 |
| A7-L | 12,41 | 7,75 | 13,73 | 6,58 | 26,68 | 0,889 | 0,110 | 35,0 |
| A8-S | 13,19 | 8,23 | 14,39 | 6,68 | 27,06 | 0,900 | 0,102 | 31,3 |

No se han publicado resultados de benchmarks comparativos con otros modelos de generacion de imagen en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: de 8,91 GB (A4-S) a 14,39 GB (A8-S), segun los picos medidos en RTX 5090.
- GPU recomendadas: RTX 5090 para las mediciones publicadas; el autor menciona tambien una ejecucion en RTX 5070 Ti con 10 prompts. No se documentan pruebas en A100, H100 ni otras GPU de centro de datos.
- Cabe en GPU de consumo: si, en tarjetas con al menos 9 GB de VRAM para la variante A4-S y al menos 15 GB para la A8-S. Se requiere GPU NVIDIA.
- Opciones de despliegue: el codigo de XEIRON desde GitHub y el plugin de ComfyUI con el flujo `Xeiron_Krea2_t2i.json`. No es compatible con `diffusers`, vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.xeiron` es propietario.
- Componentes adicionales necesarios: text encoder, tokenizer y VAE descargados del modelo original `krea/Krea-2-Turbo`.
- Latencia y throughput: 5,21 a 6,68 segundos por imagen a 1024x1024 en RTX 5090, segun la configuracion. El autor advierte que la latencia depende del hardware y de la implementacion del cargador.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos de generacion de imagen comparables, ni del modelo base sin cuantizar en terminos de parametros o contexto.

## Limitaciones y advertencias

- Primera version experimental: el autor la califica como lanzamiento inicial y experimental, sin garantias de estabilidad.
- El formato `.xeiron` no funciona de forma autonoma con `diffusers`; requiere el codigo de XEIRON y una GPU NVIDIA, lo que limita la portabilidad frente a GGUF o safetensors.
- Las metricas PSNR, SSIM, LPIPS y FID miden similitud con las imagenes del modelo sin cuantizar, no calidad estetica; no deben interpretarse como una medida absoluta de calidad.
- La evaluacion se realizo sin kernels fusionados; el rendimiento con kernels fusionados puede diferir.
- La latencia depende del hardware y de la implementacion del cargador, por lo que los valores publicados no son extrapolables directamente a otros equipos.
- Licencia krea-2-community-license: es una licencia "other" con condiciones especificas recogidas en un PDF; es imprescindible revisarla antes de cualquier uso comercial.
- Obra derivada modificada: no es un producto oficial de Krea ni esta respaldada por Krea.
- Riesgo de alucinacion visual y sesgos del modelo base: no se documentan en la informacion disponible, pero son inherentes a los modelos de difusion entrenados con datos web a gran escala.
- Idiomas limitados a ingles y espanol segun la model card.
- El repositorio completo ocupa 105,9 GB; la descarga del material de evaluacion completo (unos 12 GB y alrededor de 14.000 ficheros) puede toparse con el limite de tasa de Hugging Face (error 429).
- El autor advierte de obtener la herramienta de verificacion exclusivamente desde el repositorio oficial de GitHub, nunca desde una descarga de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xeiron/krea2-turbo-xeiron
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Organizacion Xeiron en Hugging Face: https://huggingface.co/xeiron
- Codigo en GitHub: https://github.com/Aishor/xeiron
- Instrucciones del plugin de ComfyUI: https://github.com/Aishor/xeiron/blob/main/Plugin_ComfyUI/README.md
- Licencia (PDF): https://huggingface.co/xeiron/krea2-turbo-xeiron/blob/main/LICENSE.pdf
- Paper (DOI): https://doi.org/10.5281/zenodo.24864290
- Paper en ingles (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-en.pdf
- Paper en espanol (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-es.pdf
