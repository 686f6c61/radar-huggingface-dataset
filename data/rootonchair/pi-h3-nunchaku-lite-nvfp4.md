# rootonchair/pi-H3-nunchaku-lite-nvfp4

## Resumen

pi-H3-nunchaku-lite-nvfp4 es una version cuantizada a NVFP4 mediante SVDQuant (Nunchaku Lite) del modelo de generacion de video y audio pi-H3 1.5, un transformer de 20.000 millones de parametros que genera clips con solo 2 o 4 pasos de denoising. La publica el usuario rootonchair sobre el modelo base Lakonik/pi-H3, a su vez derivado de MiniMaxAI/MiniMax-H3. No se ha empleado data de calibracion: la cuantizacion usa suavizado de rango de pesos (weight-span smoothing), una rama de bajo rango de rango 32 y grupos NVFP4 de 16 elementos, e incluye un text encoder cuantizado en NF4.

El paquete distribuye cuatro variantes del transformer (2step, 4step, 2step-dwd y 4step-dwd, esta ultima con una cabeza pixel dentro del transformer) cuyo proposito es reducir la huella de memoria y el tiempo de generacion frente a la version bf16 de 48 GiB de VRAM pico. El repositorio ocupa 29,7 GB y esta pensado para GPUs NVIDIA Blackwell o superiores (RTX 50, RTX PRO Blackwell), con PyTorch >= 2.7 y CUDA >= 12.8.

Su relevancia practica reside en la licencia y el hardware: reduce el pico de VRAM a unos 21-22 GiB en generacion y acelera los tiempos por clip, aunque con una fidelidad frente a bf16 medida en PSNR notablemente baja (12,6-14,9 dB). Ademas, la subida estaba en curso en la fecha de publicacion de la ficha: solo estaban disponibles `text_encoder/` y la variante `4step-dwd` en la raiz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer 3D de difusion para video y audio (clase LakonLab `_MiniMaxH3Transformer3DModelMod`), cuantizado con SVDQuant |
| Parametros totales | 20.000 millones segun la model card del modelo base; cifra sin verificar en este repo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; la ventana es el numero de frames y la resolucion del clip) |
| Tipos de cuantizacion | NVFP4 (grupos de 16, rama de bajo rango de rango 32) en el transformer; NF4 en el text encoder; version bf16 de referencia; existe variante INT4 para GPUs anteriores a Blackwell |
| Idiomas soportados | no disponibles |
| Licencia | minimax-h3-community-license-agreement (MiniMax H3 Community License Agreement) |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo base es pi-H3 1.5, un transformer de difusion text-to-video de 20.000 millones de parametros que integra generacion de video y audio y funciona en regimen de pocos pasos (2 o 4 pasos). El adaptador pi-H3 ya viene fusionado en los pesos. La cuantizacion NVFP4 emplea SVDQuant combinado con el runtime Nunchaku Lite (version 0.6.1) y no utiliza datos de calibracion: aplica suavizado del rango de pesos, una correccion de bajo rango de rango 32 y cuantizacion NVFP4 en grupos de 16. El text encoder se distribuye en NF4.

No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni sobre si el modelo original uso RLHF, DPO o tecnicas equivalentes. El proceso de cuantizacion se realizo con el repositorio diffuse-compressor, concretamente los scripts `examples/text_to_video/data_free/quantize_pi_h3.py` y `quantize_pi_h3_text_encoder.py`. Se distribuyen ademas dos modalidades de decodificacion: las variantes `-dwd` llevan una cabeza pixel en el transformer, mientras que `2step` y `4step` usan el VAE de video original, una descarga adicional de 9,7 GiB alojada en MiniMaxAI/MiniMax-H3.

## Capacidades

- Generacion text-to-video a partir de una descripcion textual, en clips de 768x1344 y 124 frames segun la evaluacion publicada.
- Generacion conjunta de video y audio (el modelo base se describe como video+audio transformer); la calidad de sonido no fue evaluada en el repo.
- Generacion en 2 o 4 pasos de denoising, lo que reduce drásticamente el coste frente a los modelos de decenas de pasos.
- Dos modos de salida: con cabeza pixel integrada en el transformer (`2step-dwd`, `4step-dwd`) o con el VAE de video original (`2step`, `4step`).
- Incluye un text encoder cuantizado en NF4 para completar el pipeline en local.
- No se distribuyen capacidades de tool calling, agentes, razonamiento multi-paso ni vision de entrada; el modelo no se ha probado con condicionamiento por primer o ultimo fotograma.

## Casos de uso

- Prototipado rapido de clips para previsualizacion de conceptos: con 2 pasos por clip se generan borradores de 768x1344 y 124 frames en menos de 30 segundos en una RTX PRO 6000 Blackwell, util para iterar guiones en horas.
- Generacion de material de storyboard e inner-marketing: el modelo combine video y audio en un unico pipeline, lo que evita montar dos modelos separados.
- Investigacion en cuantizacion y SVDQuant: la publicacion de variantes NVFP4 frente a bf16 con metricas de PSNR permite reproducir experimentos de cuantizacion sin datos de calibracion.
- Despliegue en GPUs de gama alta no H100: el pico de VRAM de ~21 GiB permite ejecutar el modelo en tarjetas como RTX 5090 o RTX PRO Blackwell con 24-32 GiB.
- Evaluacion de pipelines de difusion con diffusers: las instrucciones de carga muestran como integrar el transformer en diffusers 0.40 sin el runtime completo de LakonLab.
- Generacion de videos de grabaciones sinteticas de baja fidelidad para probar sistemas de visio o clasificacion de video, siempre etiquetando la salida como generada por maquina segun exige la licencia.
- No se recomienda para produccion final sin revision cualitativa: la PSNR frente a bf16 es de 12,6 a 14,9 dB y los clips difieren en fondo y ropa respecto a la version bf16.

## Benchmarks y rendimiento

Medido a 768x1344, 124 frames, sobre RTX PRO 6000 Blackwell, con seis prompts y una semilla. Tiempo medio por clip; el pico de VRAM y los tiempos corresponden a generacion y exluyen el text encoding. La PSNR se calcula frente a la version bf16 del mismo modelo.

| Modelo | Transformer | Segundos por clip | Pico de VRAM | PSNR |
|---|---|---|---|---|
| 4step-dwd | bf16 | 64,6 | 48,6 GiB | - |
| 4step-dwd | NVFP4, 12,1 GiB | 48,7 | 22,1 GiB | 12,6 dB |
| 2step-dwd | bf16 | 33,6 | 47,9 GiB | - |
| 2step-dwd | NVFP4, 12,1 GiB | 25,9 | 21,4 GiB | 14,9 dB |
| 4step | bf16 | 78,5 | 47,7 GiB | - |
| 4step | NVFP4, 11,0 GiB | 63,2 | 21,9 GiB | 13,2 dB |
| 2step | bf16 | 47,0 | 47,7 GiB | - |
| 2step | NVFP4, 11,0 GiB | 40,0 | 21,9 GiB | 14,0 dB |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La evaluacion publicada se limita a tiempo, VRAM y PSNR; no se evaluaron la calidad de movimiento ni de sonido.

## Requisitos de hardware

- GPU NVIDIA Blackwell o superior obligatoria: RTX 50 series, RTX PRO Blackwell. No funciona en generaciones anteriores con este repositorio; para esas tarjetas el autor remite a rootonchair/pi-H3-nunchaku-lite-int4.
- Pico de VRAM en generacion: 21,4-22,1 GiB con NVFP4, frente a 47,7-48,6 GiB en bf16.
- Tamanos de transformer cuantizado: 12,1 GiB en las variantes `-dwd` y 11,0 GiB en `2step` y `4step`.
- Descarga adicional necesaria: VAE de video original de 9,7 GiB para las variantes sin `-dwd`, alojado en MiniMaxAI/MiniMax-H3.
- Software: PyTorch >= 2.7, CUDA >= 12.8, diffusers 0.40.0, nunchaku-lite 0.6.1, kernels y bitsandbytes.
- Opciones de despliegue: carga con LakonLab y diffusers (clase `_MiniMaxH3Transformer3DModelMod`), y script `generate.py` distribuido en el repo. No hay soporte documentado para llama.cpp, Ollama ni TGI (no aplica por ser difusion).
- Latencia y throughput: 25,9 segundos por clip con 2step-dwd y 48,7 segundos con 4step-dwd en una RTX PRO 6000 Blackwell; los tiempos de 2step y 4step incluyen unos 14 segundos de decodificacion VAE.
- Repo de 29,7 GB en total, que incluye text encoder y varias variantes del transformer.

## Comparativa con modelos similares

No hay datos publicados sobre modelos comparables de text-to-video cuantizados a NVFP4 en la informacion disponible. La comparacion mas cercana es frente a la version bf16 del mismo modelo y frente a la variante INT4 distribuida para GPUs anteriores a Blackwell:

| Modelo | Precsion | Pico de VRAM aprox. | Tiempo por clip (2step-dwd) | Licencia | GPU minima |
|---|---|---|---|---|---|
| pi-H3-nunchaku-lite-nvfp4 (este) | NVFP4 | 21,4 GiB | 25,9 s | MiniMax H3 Community | Blackwell |
| pi-H3-nunchaku-lite-int4 | INT4 | no disponible | no disponible | MiniMax H3 Community | Anteriores a Blackwell |
| pi-H3 1.5 (bf16) | bf16 | 47,9 GiB | 33,6 s | MiniMax H3 Community | sin restriccion de arquitectura conocida |

## Limitaciones y advertencias

- Licencia restrictiva: la MiniMax H3 Community License Agreement no otorga derechos en la Union Europea, el Reino Unido, Corea del Sur ni Estados Unidos; ademas exige etiquetar las salidas como generadas por maquina. Es un bloqueo importante para despliegues comerciales en Espana.
- Los pesos son Model Derivatives de MiniMax H3 (poda, fusion con el adaptador pi-H3 y cuantizacion), por lo que heredan todas las restricciones de la licencia base.
- Fidelidad reducida: la PSNR frente a bf16 es de 12,6-14,9 dB, y los clips difieren en detalles como fondo y ropa respecto a la version original con la misma semilla.
- No determinismo: los kernels de 4 bits no son deterministas, por lo que dos ejecuciones con la misma semilla tambien difieren.
- No se han evaluado calidad de movimiento ni calidad de sonido; solo se revisaron fotogramas fijos a ojo.
- Solo se ha probado text-to-video, no condicionamiento por primer o ultimo fotograma.
- Requisito estricto de hardware: solo funciona en GPUs NVIDIA Blackwell o posteriores con CUDA >= 12.8 y PyTorch >= 2.7.
- Inestabilidad de la carga: el autor advierte de que LakonLab pasa algunas capas como slices no contiguos y que nunchaku-lite 0.6.1 y diffusers 0.40.0 los interpretan sin lanzar error, por lo que es necesario registrar el hook indicado en la documentacion del repo para obtener resultados correctos.
- Subida incompleta en el momento de la publicacion: faltaban `2step-dwd/`, `4step/` y `2step/`; el repositorio solo ofrece `text_encoder/` y la raiz (`4step-dwd`).
- No hay informacion sobre idiomas soportados por el text encoder ni sobre sesgos del modelo base.
- Riesgo de alucinacion visual y de artefactos propio de los modelos de difusion a pocos pasos y 4 bits: no apto para contenido en produccion sin revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rootonchair/pi-H3-nunchaku-lite-nvfp4
- Modelo base pi-H3: https://huggingface.co/Lakonik/pi-H3
- Modelo original MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Guia de prompts de MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md
- Variante INT4 para GPUs anteriores a Blackwell: https://huggingface.co/rootonchair/pi-H3-nunchaku-lite-int4
- LakonLab (runtime y clase del modelo): https://github.com/Lakonik/LakonLab#installation
- diffuse-compressor (scripts de cuantizacion): https://github.com/rootonchair/diffuse-compressor
