# shumpei777/rae-cifar

## Resumen

nanoRAE es una reproducción a pequeña escala del trabajo "Diffusion Transformers with Representation Autoencoders (RAE)" (arXiv:2510.11690), publicada por shumpei777 como pesos preentrenados para el repositorio nanoRAE. No es un modelo de lenguaje, sino un conjunto de pesos para generación de imágenes por difusión sobre CIFAR-10 y CIFAR-100, con autoencoders de representación basados en DINOv2 entrenados desde cero con nanoDINO.

El paquete incluye tres componentes: encoders DINOv2 ViT-Tiny/4 y ViT-S/4, decodificadores de etapa 1 (ViT-B, ViT-L, ViT-XL con y sin discriminador GAN) y modelos de difusión de etapa 2 (DiT con cabeza DDH, LightningDiT y variantes con RJF, RFM, x-prediction y REPA Guidance). El mejor resultado reportado es un FID de 4.05 sobre 50.000 muestras sin classifier-free guidance, usando el modelo `DiTDH-S-h512-xpred-IG-K11`.

Su relevancia es fundamentalmente investigadora: permite reproducir y experimentar con la hipótesis de que los autoencoders de representación (latentes de DINOv2) superan a los VAE tradicionales en difusión de imágenes, a una escala asequible en una sola GPU. El repositorio ocupa 21,5 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder de representacion (DINOv2 ViT) + Diffusion Transformer (DiT/LightningDiT) sobre latentes |
| Parametros totales | No disponible de forma agregada; componentes individuales: DiT-DH-Ti 18,5 M, DiT-DH-S con cabeza de 512 (0,2 GB de pesos), encoders ViT-Tiny/4 (22 MB) y ViT-S/4 (85 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; entrada CIFAR 32x32) |
| Tipos de cuantizacion | No disponible (pesos PyTorch en punto flotante) |
| Idiomas soportados | No aplica (generacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints); estadisticas en `.pt` y `.npz` |

## Arquitectura y entrenamiento

El pipeline sigue el esquema RAE en dos etapas. En la etapa 1, un encoder DINOv2 ViT (Tiny/4 o S/4) entrenado desde cero con nanoDINO sobre CIFAR proyecta cada imagen a un latente por parche; un decodificador ViT (B, L o XL) reconstruye la imagen desde ese latente, opcionalmente con un discriminador GAN cuya columna vertebral es un DINO v1 ViT-Tiny/4 congelado. Se aplica aumento de ruido en algunas variantes y se dispone de estadisticas de normalización por canal y posición calculadas sobre el conjunto de entrenamiento con volteos.

En la etapa 2, un Diffusion Transformer (DiT con cabeza DDH, o LightningDiT-S/Ti) modela la distribución de los latentes del encoder. Se exploran variantes de predicción (velocity frente a x-prediction), radios por token para RJF/RFM (R = 18 en entrenamiento, 13,66 en muestreo), AutoGuidance con modelos guía cortos (80 épocas) y REPA Guidance interna mediante una cabeza REPA tras el bloque 4 del cuerpo. Los modelos de etapa 2 se entrenan 2000 épocas con EMA. Las variantes `-K4` y `-K11` usan salidas de encoders de 4 y 11 capas respectivamente, con sus propias estadísticas de normalización.

## Capacidades

- Generación de imágenes de 32x32 para las clases de CIFAR-10 y CIFAR-100 mediante difusión sobre latentes.
- Reconstrucción de imágenes a través del par encoder/decodificador de etapa 1.
- Muestreo condicionado por clase con distintos backbones de difusión (DiT-DH, LightningDiT).
- Soporte de classifier-free guidance implícito vía AutoGuidance con modelos guía dedicados.
- Soporte de REPA Guidance interna (autoguía con cabeza REPA).
- Variantes de predicción de velocidad y x-prediction.
- Cálculo de FID con estadísticas Inception precalculadas para CIFAR-10 (train y test).
- No soporta tool calling, agentes, texto ni multimodalidad texto-imagen.

## Casos de uso

- Reproducción de resultados de investigación: ejecutar los checkpoints de etapa 2 con las configuraciones indicadas (`DiTDH-S-h512-xpred-IG-K11`, etc.) para verificar los FID reportados (4,05 el mejor) sobre 50.000 muestras.
- Estudio de autoencoders de representación: comparar latentes DINOv2 frente a VAE en un pipeline de difusión a escala CIFAR, usando los decodificadores ViT-B/L/XL y sus rFID (2,34 el mejor con encoder de 11 capas).
- Experimentación con técnicas de guiado: evaluar AutoGuidance (FID 6,07–6,48) frente a REPA Guidance (4,05–5,45) con los modelos guía incluidos.
- Ablación de profundidad del encoder: usar las variantes K4 y K11 con sus estadísticas de normalización para medir el impacto de la profundidad del encoder en la calidad de reconstrucción y generación.
- Docencia y prototipado en generación de imágenes: el tamaño reducido (modelos de etapa 2 de 0,03–0,8 GB) permite entrenar y muestrear en una sola GPU de consumo.
- Referencia para evaluación FID: reutilizar `cifar10_train_fid_stats.npz` y `cifar10_test_fid_stats.npz` (Inception-v3-compat, 2048-d) en otras comparaciones sobre CIFAR-10.

## Benchmarks y rendimiento

FID sobre 50.000 muestras sin classifier-free guidance (etapa 2, encoder Tiny, salvo indicación):

| Modelo | Config | FID |
|---|---|---:|
| DiT-DH-S h512 + x-pred + REPA-IG (K11) | `DiTDH-S-h512-xpred-IG-K11` | 4,05 |
| DiT-DH-S h512 + x-pred + REPA-IG (K4) | `DiTDH-S-h512-xpred-IG-K4` | 4,23 |
| DiT-DH-S h512 + x-pred + REPA-IG | `DiTDH-S-h512-xpred-IG` | 4,70 |
| DiT-DH-S h512 + v-pred + IG | `DiTDH-S-h512-vpred-IG` | 5,45 |
| LightningDiT-S + RJF + AG | `LightningDiT-S-RJF-AG` | 6,07 |
| LightningDiT-S + RFM + AG | `LightningDiT-S-RFM-AG` | 6,11 |
| DiT-DH-S h512 + RJF + AG | `DiTDH-S-h512-RJF-AG` | 6,31 |
| DiT-DH-S h512 + AG | `DiTDH-S-h512-AG` | 6,48 |
| DiT-DH-S h512 + RJF | `DiTDH-S-h512-RJF` | 6,81 |
| LightningDiT-S + RJF | `LightningDiT-S-RJF` | 6,97 |
| LightningDiT-S + RFM | `LightningDiT-S-RFM` | 7,09 |
| DiT-DH-S h512 (por defecto) | `DiTDH-S-h512` | 7,94 |
| DiT-DH-S h512 x-pred | `DiTDH-S-h512-xpred` | 8,22 |
| LightningDiT-S | `LightningDiT-S` | 8,70 |
| DiT-DH-S h512 sin time shift | `DiTDH-S-h512-noshift` | 9,01 |
| LightningDiT-Ti + RJF | `LightningDiT-Ti-RJF` | 9,22 |
| LightningDiT-Ti + RFM | `LightningDiT-Ti-RFM` | 9,41 |
| DiT-DH-Ti | `DiTDH-Ti` | 9,64 |
| DiT-DH-S cabeza 2048 | `DiTDH-S` | 13,59 |

Reconstrucción de etapa 1 (rFID, EMA):

| Decoder | Encoder | GAN | Ruido | rFID |
|---|---|---|---:|---:|
| ViT-XL | Tiny 11 capas | si | si | 2,34 |
| ViT-XL | S/4 | si | si | 3,71 |
| ViT-XL | Tiny 4 capas | si | si | 3,89 |
| ViT-XL | S/4 | no | si | 3,97 |
| ViT-XL | Tiny | si | no | 4,22 |
| ViT-L | Tiny | no | si | 5,15 |
| ViT-XL | Tiny | no | si | 5,25 |
| ViT-B | Tiny | no | si | 5,51 |
| ViT-XL | Tiny | si | si | 5,71 |
| ViT-L | Tiny | si | si | 5,80 |
| ViT-B | Tiny | si | si | 6,57 |

## Requisitos de hardware

- Inferencia de etapa 2: los modelos ocupan entre 0,03 GB (LightningDiT-Ti) y 0,8 GB (DiT-DH-S cabeza 2048); cabe holgadamente en cualquier GPU de consumo con 4 GB o más.
- Etapa 1: decodificadores de 0,3 GB (ViT-B) a 1,7 GB (ViT-XL); el pipeline completo encoder + decoder + modelo de difusión se mantiene por debajo de unos pocos GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3060 en adelante) para inferencia; para entrenamiento a escala CIFAR, una RTX 4090 o A100 acelera las 2000 épocas de etapa 2.
- Despliegue: el repositorio es PyTorch puro con el código de nanoRAE; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen).
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio completo ocupa 21,5 GB, dominado por los decodificadores ViT-XL y las estadísticas FID.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Contexto/entrada | FID reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nanoRAE (este) | RAE + DiT | CIFAR-10/100, 32x32 | Imagen 32x32 | 4,05 (mejor) | MIT | Hugging Face |
| RAE original (arXiv:2510.11690) | RAE + DiT | Mayor escala | No disponible | No disponible | No disponible | Paper |
| LightningDiT (referencia interna) | DiT sobre VAE | CIFAR, variantes S/Ti | Imagen 32x32 | 8,70 (S), 9,64 (Ti) en esta reproducción | No disponible | Incluido en el repo |
| DiT clásico (Peebles y Xie) | DiT sobre VAE | CIFAR-10 | Imagen 32x32 | No disponible en esta ficha | No disponible | Repositorio público |

La comparación cuantitativa con el RAE original no es posible con los datos disponibles; las cifras de LightningDiT y DiT corresponden a las variantes reentrenadas dentro de este mismo repositorio, no a los resultados publicados por sus autores.

## Limitaciones y advertencias

- Modelo de investigación a pequeña escala: solo genera imágenes de 32x32 de CIFAR-10/CIFAR-100; no es adecuado para generación de imágenes de alta resolución ni uso comercial directo.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes.
- Los FID reportados son sobre 50.000 muestras sin CFG; los valores con guiado dependen de hiperparámetros (w, radio esférico) que deben ajustarse por configuración.
- Las variantes K4/K11 requieren emparejar el decoder y las estadísticas de normalización correctas; un emparejamiento erróneo degrada la calidad sin aviso.
- Riesgo de sobreajuste al dominio CIFAR: los encoders se entrenaron desde cero solo con esos datasets.
- Sesgos: no se documentan sesgos específicos, pero las clases de CIFAR limitan la diversidad de lo generable.
- Licencia MIT permite uso comercial del código y pesos, pero el modelo no está pensado para producción; verificar la licencia de los datasets CIFAR subyacentes.
- No se han publicado resultados de benchmarks fuera de los FID del propio repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/shumpei777/rae-cifar
- Repositorio nanoRAE: https://github.com/shumpei-takezaki/nanoRAE
- Repositorio nanoDINO: https://github.com/shumpei-takezaki/nanoDINO
- Paper RAE: https://arxiv.org/abs/2510.11690
