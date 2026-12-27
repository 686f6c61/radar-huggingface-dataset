# saaaxxx/repds-s-cifar10

## Resumen

RepDS-S en CIFAR-10 es una reproducción no oficial del método RepDS (Representation Space Denoising for Randomized Smoothing) descrito por Jeongjin Shin y Jongheon Jeong en el artículo "Fast Randomized Smoothing via Representation Space Denoising" (ICLR 2027). El modelo parte del encoder de visión `facebook/dinov2-small` (ViT-S/14) y lo ajusta para clasificar imágenes de CIFAR-10 (32x32, 10 clases) con garantías matemáticas de robustez adversarial mediante randomized smoothing. En lugar de limpiar cada imagen ruidosa con un modelo de difusión, como hacen los enfoques previos, el encoder aprende a producir directamente características limpias a partir de la entrada con ruido.

El modelo tiene 33.070.346 parámetros totales, un repositorio de 0,1 GB en formato safetensors y licencia Apache 2.0. Su relevancia reside en que la reproducción alcanza las cifras del artículo original con N = 10.000 muestras dentro del ruido de muestreo, con un único entrenamiento (aproximadamente 3 horas en una H100, coste total cercano a 16 dólares) y un único seed. Es un artefacto pensado para investigación sobre certificación de robustez, no para uso en producción real.

El valor práctico del modelo es demostrar que el paradigma de denoising en espacio de representación es reproducible y computacionalmente asequible: un ViT-S/14 ajustado con ~200.000 actualizaciones puede ofrecer radios L2 certificados competitivos con los del artículo de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de visión (ViT-S/14, base `facebook/dinov2-small`) con bloques de refinamiento y cabeza de clasificación ajustada |
| Parámetros totales | 33.070.346 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (imagen de entrada de 32x32 píxeles, 10 clases; ventana de atención 14x14 patches según ViT-S/14) |
| Tipos de cuantización | no disponible (entrenado en BF16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (además de scripts Python: `load.py`, `repds.py`, `train.py`, `smooth.py`) |

## Arquitectura y entrenamiento

El modelo parte de un ViT-S/14 (`facebook/dinov2-small`, 384 dim de embedding, 14x14 patch) y añade bloques de refinamiento y una cabeza de clasificación de anchura 512 con activación GELU. La idea central de RepDS es que el propio encoder aprenda a producir características limpias directamente desde la imagen ruidosa, evitando el coste de aplicar un modelo de difusión en cada muestra durante la certificación. El embedding de parche, los embeddings de clase y posición se mantienen congelados. El entrenamiento se divide en tres fases: 150.000 actualizaciones de recuperación de características (batch 256), 50.000 actualizaciones con pérdidas de clasificación y consistencia (batch 128, dos vistas ruidosas) y 600 pasos de ajuste de la cabeza. El entrenamiento completo consumió aproximadamente 3 horas en una H100.

La certificación se realiza con randomized smoothing estándar: se añade ruido gaussiano a la imagen (σ configurable entre 0,25, 0,5 y 1,0 en los experimentos), se clasifican N muestras (hasta 10.000 en los resultados publicados) y se vota por mayoría; el radio L2 certificado se deriva del margen de la votación con α = 0,001. El método no usa flips ni recortes de datos, trabaja en BF16 con gradiente recortado a 1,0 y una única semilla. Algunos hiperparámetros no especificados en el artículo (frecuencias sinusoidales, forma del noise-embedder, selección cada 20 imágenes de test) fueron elegidos por el autor de la reproducción y están marcados como `UNSTATED` en el código.

## Capacidades

- Clasificación de imágenes de CIFAR-10 (32x32, 10 clases) con garantía certificada de robustez frente a perturbaciones adversarias L2 pequeñas.
- Certified accuracy por radio L2 y Average Certified Radius (ACR) como métrica de robustez.
- Un único modelo sirve para varios niveles de ruido σ (basta con pasar el σ que se ha añadido en la inferencia).
- Randomized smoothing con N configurable (hasta 10.000 muestras por imagen en los experimentos reportados).
- No soporta tool calling, agentes, razonamiento multi-paso, visión de alta resolución, audio ni capacidades multilingües (es un clasificador de visión puro).
- Incluye un script de certificación (`load.py`) que produce certificados por imagen.

## Casos de uso

- Investigación en robustez adversarial: sirve como referencia reproducible del método RepDS sobre CIFAR-10, con código de entrenamiento, certificación y resultados por imagen para comparar contra otros métodos de randomized smoothing.
- Reproducción y verificación de resultados académicos: los scripts `train.py`, `repds.py`, `smooth.py` y `test_repds.py` permiten repetir el experimento completo en una H100 en pocas horas con un coste bajo.
- Baseline para trabajos de denoising en espacio de representación: su naturaleza de ViT-S/14 ajustado y los pesos publicados en safetensors permiten sustituir el encoder o la cabeza y medir mejoras sobre un punto de partida conocido.
- Docencia y formación en certificación de modelos: el flujo es sencillo (`python load.py photo.png --sigma 0.5`) y demuestra de forma tangible cómo funciona un certificado L2 con randomized smoothing.
- Desarrollo de métodos de defensa más eficientes: el enfoque evita la limpieza con modelos de difusión, por lo que el código es un punto de partida para optimizar el coste de inferencia en pipelines de certificación.
- Pruebas de diagnóstico de robustez en entornos controlados: al operar solo sobre CIFAR-10 y con imágenes de 32x32, sirve para validar métricas antes de escalar a otros datasets.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a certified accuracy (%) sobre 500 imágenes de test de CIFAR-10 con N0 = 100, N = 10.000 y α = 0,001, junto con el ACR:

| Ruido σ | Modelo | r = 0 | 0,25 | 0,5 | 0,75 | 1,0 | ACR |
|---|---|---|---|---|---|---|---|
| 0,25 | este modelo | 90,6 | 81,0 | 65,4 | 48,4 | 0,0 | 0,565 |
| 0,25 | artículo | 90,8 | 80,6 | 68,0 | 46,8 | – | 0,569 |
| 0,5 | este modelo | 75,8 | 66,8 | 58,8 | 47,8 | 37,4 | 0,729 |
| 0,5 | artículo | – | 68,0 | 58,2 | 49,0 | 37,0 | 0,739 |
| 1,0 | este modelo | 53,8 | 47,6 | 41,4 | 35,4 | 29,8 | 0,688 |

Las filas del artículo proceden de sus tablas 5, 8 y 9; no publica fila con N = 10.000 para σ = 1,0. En σ = 0,25 y N = 10.000 no se puede certificar un radio superior a ~0,80, lo que explica el 0,0. No se comparó la velocidad con el artículo porque el hardware era distinto.

## Requisitos de hardware

- Inferencia: el modelo pesa ~132 MB en punto flotante (33,07 M de parámetros), por lo que cabe holgadamente en cualquier GPU consumer, incluso en tarjetas con 4 GB de VRAM. La model card recomienda encarecidamente usar GPU para la certificación debido al coste de N muestras por imagen.
- Entrenamiento: aproximadamente 3 horas en una NVIDIA H100, según la model card; el coste de entrenamiento y certificación conjunto fue de unos 16 dólares.
- GPU recomendadas: H100 para entrenamiento; para inferencia y certificación, cualquier GPU moderna (RTX 3090, RTX 4090, A100, L4) es suficiente.
- Despliegue: no hay integración documentada con vLLM, llama.cpp, Ollama o TGI; el modelo se ejecuta mediante el script `load.py` que carga `model.safetensors` con PyTorch.
- Latencia y throughput: no disponibles.
- Opciones de cuantización: no disponibles; el entrenamiento usa BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Certificación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepDS-S en CIFAR-10 (este modelo) | 33,07 M | Imagen 32x32, 10 clases | Sí, L2 con N hasta 10.000 | Apache 2.0 | Repo de 0,1 GB en Hugging Face |
| RepDS (artículo original) | No disponible en la información | CIFAR-10 (y otros no reproducidos) | Sí, N = 100.000 en su tabla principal | No disponible | No había código público en diciembre de 2026, según la model card |
| DINOv2-small base (`facebook/dinov2-small`) | No disponible en la información | No disponible | No (no está entrenado para smoothing) | Apache 2.0 | Hugging Face |
| Métodos previous de randomized smoothing con limpieza por difusión | No disponible en la información | CIFAR-10 / otros | Sí | Variable | no disponible |

La comparativa directa con el artículo original está limitada porque no se ejecutaron baselines alternativos ni se comparó velocidad; la reproducción solo cubre el experimento de CIFAR-10.

## Limitaciones y advertencias

- 500 imágenes de test implican aproximadamente ±4 puntos de ruido de muestreo: diferencias pequeñas respecto al artículo no son significativas.
- Un único seed; la tabla principal del artículo usa N = 100.000, que no se ejecutó.
- No se intentaron ImageNet ni el resto de experimentos del artículo, y no se volvió a ejecutar ningún método baseline.
- La velocidad no se comparó con el artículo porque el hardware difería.
- La garantía cubre únicamente cambios L2 pequeños; no dice nada sobre rotaciones, recortes u otras imágenes.
- Solo CIFAR-10: diez clases y 32x32 píxeles; no debe usarse para decisiones reales.
- Varios hiperparámetros no especificados en el artículo fueron elegidos por el autor de la reproducción (marcados `UNSTATED`), por lo que pequeñas diferencias respecto al original pueden deberse a estas elecciones.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es apto para producción por su dominio restringido y por no estar pensado para aplicaciones reales.
- No se documentan sesgos específicos ni riesgos de alucinación en el sentido habitual de modelos de lenguaje; al ser un clasificador, el riesgo es de falsos positivos/negativos en las diez clases de CIFAR-10.
- El repositorio indica explícitamente que no está afiliado ni respaldado por los autores del artículo; el código se escribió a partir del paper con ayuda de Claude.

## Enlaces

- Hugging Face: https://huggingface.co/saaaxxx/repds-s-cifar10
- Artículo original (OpenReview): https://openreview.net/forum?id=l69cFqdnt6
- Modelo base: `facebook/dinov2-small` (referenciado en la model card)
- Dataset: `uoft-cs/cifar10`
- Repositorio de código: incluido en el propio repo de Hugging Face (`load.py`, `repds.py`, `train.py`, `smooth.py`, `test_repds.py`, `modal_app.py`, carpeta `results/`)
