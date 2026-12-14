# xgirls/wan2.2-ti2v-5b-openvino-int4-awq

## Resumen

`xgirls/wan2.2-ti2v-5b-openvino-int4-awq` es una conversión cuantizada a OpenVINO del modelo Wan2.2 TI2V 5B en formato Diffusers, orientada a generación de vídeo a partir de una imagen (image-to-video). El modelo original lo desarrolla Wan-AI y esta conversión la publica el usuario `xgirls`, aplicando compresión de pesos con NNCF (INT4 simétrico con AWQ y respaldo INT8 por canal) sobre el transformer, mientras el codificador de texto y los dos componentes VAE se exportan en FP16.

El objetivo de esta conversión es permitir la inferencia de un modelo de difusión vídeo de 5.000 millones de parámetros en hardware sin GPU NVIDIA de gama alta, principalmente CPU x86 y, con matices, GPU Intel Arc. El paquete completo de IR ocupa unos 15 GB, con un transformer de aproximadamente 2,8 GB, y está validado de forma determinista a 704 × 544 píxeles y 21 fotogramas con 4 pasos de denoising.

Su relevancia radica en que demuestra un flujo reproducible de cuantización INT4/AWQ para modelos de vídeo con OpenVINO 2026.4.0, incluyendo una ruta híbrida validada en NVIDIA A100 donde el transformer y el codificador de texto corren en OpenVINO y el VAE en PyTorch CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (transformer de Wan2.2 TI2V) exportado a OpenVINO IR; VAE y codificador de texto en FP16 |
| Parametros totales | 5B (según el nombre del modelo base Wan2.2-TI2V-5B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; es un modelo de generación de vídeo) |
| Tipos de cuantizacion | Transformer: INT4 simétrico con AWQ, group size 64, ratio 0,9, con el 10 % restante en INT8 simétrico por canal; codificador de texto y VAE en FP16. Cuantización solo de pesos (activaciones sin cuantizar) |
| Idiomas soportados | No disponible (las indicaciones de texto se procesan con el codificador de texto del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (transformer ~2,8 GB; paquete IR completo ~15 GB); VAE de referencia en PyTorch BF16 descargado del modelo base |

## Arquitectura y entrenamiento

El modelo base es Wan2.2 TI2V 5B, un modelo de difusión para generación de vídeo a partir de texto o de imagen. Esta conversión no reentrena el modelo: parte de los pesos de `Wan-AI/Wan2.2-TI2V-5B-Diffusers` y los exporta a OpenVINO IR siguiendo el cuaderno oficial de OpenVINO para Wan2.2. La compresión se realiza con NNCF 3.4.0 sobre el transformer, usando cuantización simétrica INT4 con AWQ calibrada con ocho capturas obtenidas del pipeline oficial de Diffusers, y un 10 % de los parámetros que definen el ratio se mantienen en INT8 simétrico por canal como respaldo.

El transformer exportado tiene entradas estáticas fijas para 704 × 544 píxeles y 21 fotogramas; el script `infer.py` rechaza otras combinaciones de resolución y número de fotogramas para evitar fallos en tiempo de ejecución dentro de OpenVINO. El codificador de texto y ambos componentes del VAE se exportan como IR OpenVINO en FP16. En la ruta híbrida para NVIDIA A100, el VAE no cuantizado se ejecuta mediante la implementación BF16 de PyTorch en CUDA, descargando los pesos originales del modelo base en el primer uso.

## Capacidades

- Generación de vídeo a partir de una imagen de entrada (image-to-video) con una indicación de texto y una indicación negativa.
- Generación condicionada por texto con control de pasos de denoising, guía (guidance) y semilla.
- Inferencia determinista reproducible con semilla fija.
- Ejecución en CPU x86 mediante el plugin CPU de OpenVINO.
- Ejecución híbrida en NVIDIA A100 con el plugin NVIDIA de OpenVINO para transformer y codificador de texto, y VAE en CUDA.
- Ejecución en GPU Intel Arc B390 (compilación de los cuatro componentes neuronales), aunque con corrupción observada en fotogramas tardíos.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües documentadas, al no ser un modelo de lenguaje.

## Casos de uso

- Prototipado de image-to-video en estaciones de trabajo sin GPU NVIDIA: el paquete permite generar clips de 704 × 544 y 21 fotogramas en CPU con OpenVINO, útil para validar ideas de animación de fotografías antes de invertir en hardware dedicado.
- Animación de fotografías de producto para comercio electrónico: a partir de una imagen fija y una indicación descriptiva se pueden generar clips cortos de presentación, con la ventaja de que el modelo está cuantizado a INT4 y cabe en un paquete de unos 15 GB.
- Generación de clips para redes sociales: con 4 pasos de denoising y 16 fps se obtienen vídeos cortos de 21 fotogramas, adecuados para pruebas de concepto de contenido vertical u horizontal a 704 × 544.
- Evaluación de cuantización en pipelines de difusión: el paquete incluye `quantization_config.json` con la receta y las formas estáticas, lo que lo convierte en una referencia reproducible para estudiar el impacto de INT4/AWQ en modelos de vídeo.
- Despliegue en servidores con CPU de muchos núcleos: la validación en un host Lambda de 30 vCPU completó un clip en 893,6 segundos, un escenario realista para procesamiento por lotes no interactivo.
- Ruta híbrida en clústeres con NVIDIA A100: el transformer y el codificador de texto corren en OpenVINO sobre la GPU y el VAE en PyTorch CUDA, permitiendo reutilizar infraestructura existente con un consumo de memoria menor que el modelo BF16 completo.
- Investigación sobre aceleración en GPU Intel Arc: el paquete sirve como punto de partida para medir latencia y calidad en Arc B390, aunque la corrupción de fotogramas tardíos obliga a usar recetas alternativas como la de Vulkan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no tratarse de un modelo de lenguaje. Sí se documentan métricas de validación específicas:

| Metrica | Valor |
|---|---|
| Tiempo de generación en CPU (30 vCPU Lambda, 704 × 544, 21 fotogramas, 4 pasos) | 893,6 s |
| Error absoluto medio de píxel frente a referencia BF16 (primer fotograma) | 0,383/255 |
| RMSE frente a referencia BF16 (primer fotograma) | 0,674/255 |
| Porcentaje de valores de canal idénticos | 64,4 % |
| MAE del vídeo híbrido NVIDIA frente a referencia BF16 CUDA | 24,50/255 |
| RMSE del vídeo híbrido NVIDIA frente a referencia BF16 CUDA | 37,98/255 |
| MAE del paquete CPU OpenVINO frente a referencia BF16 CUDA | 24,36/255 |
| RMSE del paquete CPU OpenVINO frente a referencia BF16 CUDA | 37,78/255 |
| Similitud coseno del transformer en el primer paso | 0,9989 (RMSE relativo 0,0477) |
| Similitud coseno del codificador de texto | 0,9986 (RMSE relativo 0,0530) |
| Tiempo de decodificación en Intel Arc B390 (544 × 704, 21 fotogramas) | 153,27 s (con corrupción en fotogramas tardíos) |
| Receta alternativa Wan Turbo Vulkan en Arc B390 | 25,21 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete IR completo ocupa unos 15 GB y el transformer cuantizado unos 2,8 GB, por lo que en GPU se requiere memoria suficiente para el transformer INT4, el codificador de texto FP16 y el VAE.
- GPU recomendadas: NVIDIA A100-SXM4-40GB validada en ruta híbrida (transformer y codificador de texto en OpenVINO NVIDIA, VAE en CUDA). Intel Arc B390 validada con corrupción en fotogramas tardíos. Iris Xe no medida.
- Cabe en GPU de consumo: no hay validación documentada en RTX 4090 ni en otras GPU de consumo; el modelo no está validado en esos entornos.
- Opciones de despliegue: OpenVINO 2026.4.0 con el plugin CPU, el plugin NVIDIA y el plugin de GPU Intel; el script `infer.py` incluido en el repositorio; VAE en PyTorch CUDA mediante `--vae-backend cuda`.
- Latencia y throughput: 893,6 s por clip de 21 fotogramas en CPU de 30 vCPU; 153,27 s en Arc B390 con la ruta OpenVINO; 25,21 s con la receta alternativa Wan Turbo Vulkan en Arc B390. El rendimiento depende del hardware de CPU y de la configuración de hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xgirls/wan2.2-ti2v-5b-openvino-int4-awq` | 5B | No aplica (vídeo) | OpenVINO IR INT4/AWQ + FP16 | Apache 2.0 | Hugging Face, 0 descargas, 1 like |
| `Wan-AI/Wan2.2-TI2V-5B-Diffusers` (base) | 5B | No aplica (vídeo) | Diffusers / safetensors BF16 | Apache 2.0 | Hugging Face, modelo oficial |
| `xgirls/Wan2.2-TI2V-5B-Turbo-Intel-Vulkan` | 5B | No aplica (vídeo) | Receta Vulkan con TAEHV por tiles | No disponible en la información | Hugging Face, enlace en la model card |

El paquete OpenVINO INT4/AWQ ofrece menor huella de memoria y ejecución en CPU y GPU Intel frente al modelo base en BF16, a costa de una forma de entrada fija (704 × 544, 21 fotogramas) y de calidad medida únicamente con ejemplos deterministas. La receta Turbo Vulkan del mismo autor es más rápida en Arc B390 (25,21 s frente a 153,27 s) y no presenta la corrupción de fotogramas tardíos observada en la ruta OpenVINO para esa GPU.

## Limitaciones y advertencias

- La forma de entrada del transformer es estática: solo se admite 704 × 544 píxeles y 21 fotogramas; `infer.py` rechaza otras combinaciones.
- La validación de calidad se basa en un único ejemplo determinista (semilla 42, 4 pasos, guidance 5,0) y no constituye una evaluación amplia de calidad.
- En NVIDIA A100 los IR OpenVINO del VAE no producen salida correcta a través del plugin NVIDIA; es obligatorio usar `--vae-backend cuda` para esa ruta.
- En Intel Arc B390 la ruta OpenVINO compila los cuatro componentes pero corrompe los fotogramas tardíos del clip; la ejecución en Iris Xe no se ha medido.
- La cuantización es solo de pesos: las activaciones no están cuantizadas, por lo que el ahorro de memoria es menor que en esquemas de cuantización completa.
- El repositorio tiene 0 descargas y 1 like, y la identidad del publicador no está verificada como organización oficial de Wan-AI; conviene tratar el paquete como una conversión de terceros.
- Los resultados de búsqueda web asociados al nombre `xgirls` apuntan a sitios para adultos y no guardan relación con el modelo; no deben considerarse documentación técnica.
- Licencia Apache 2.0: permite uso comercial, pero se deben respetar los términos de uso del modelo base `Wan-AI/Wan2.2-TI2V-5B-Diffusers`.
- El tiempo de generación en CPU (893,6 s por clip) hace inviable el uso interactivo en ese entorno.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xgirls/wan2.2-ti2v-5b-openvino-int4-awq
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Cuaderno oficial de OpenVINO para Wan2.2: https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/wan2.2-text-image-to-video
- Receta alternativa Wan Turbo Vulkan para Intel: https://huggingface.co/xgirls/Wan2.2-TI2V-5B-Turbo-Intel-Vulkan
- Muestra de vídeo en el repositorio: `sample_i2v.mp4`
- Primer fotograma de muestra: `sample_first_frame.png`
- Muestras de la ruta A100: `samples/a100_nvidia_cat_704x544_21f.mp4` y `samples/a100_nvidia_cat_track_704x544_21f.mp4`
- Licencia: `LICENSE.txt` en el repositorio
