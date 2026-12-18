# zblasingame/improved-strong-stochastic-flow-maps

## Resumen

Improved Strong Stochastic Flow Maps (iSSFM) es una familia de checkpoints de investigación para generación incondicional y condicional de imágenes a 256x256 píxeles sobre ImageNet-1k, desarrollada por Zander W. Blasingame y colaboradores. El modelo parte del backbone DMF-XL/2+ (Decoupled MeanFlow, de kyungmnlee) y lo afina durante 100.000 pasos con una parametrización y funciones de pérdida mejoradas que reducen drásticamente el número de evaluaciones de función (NFE) necesarias para muestrear.

La clave técnica es que un "strong stochastic flow map" salta a lo largo de la solución de una ecuación diferencial estocástica (SDE) para una trayectoria browniana dada, de modo que las muestras generadas con la misma trayectoria convergen a la misma imagen a medida que crece el número de pasos. Con solo 4 NFE, la variante iSSFM alcanza un FID-50k de 5,96, frente a 31,00 de la reproducción base de SSFM.

El repositorio publica cinco variantes incrementales (`ssfm`, `ssfm_lift`, `ssfm_lift_martingale`, `ssfm_lift_martingale_drift`, `issfm`) en formato safetensors, cada una de 150-165 MB, con licencia MIT. Es relevante ahora porque demuestra que la generación de imágenes de alta calidad en pocos pasos (1-4 NFE) es viable dentro del marco de flow maps estocásticos, un área activa de investigación en modelos generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow map estocástico fuerte sobre backbone DMF-XL/2+ (transformer de difusión/flow matching, tipo DiT-XL/2) |
| Parametros totales | No disponible (el backbone DMF-XL/2+ congelado no se incluye en el repo; los adaptadores LoRA publicados ocupan 150-165 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generación de imágenes; resolución 256x256) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de imagen, sin componentes de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (EMA de LoRA, inyección de coeficientes brownianos y cabeza de difusión aprendida) + config.yaml |

## Arquitectura y entrenamiento

El modelo se construye sobre DMF-XL/2+ (Decoupled MeanFlow), a su vez afinado desde SiT-XL/2+REPA, un transformer de difusión escalable tipo DiT-XL/2. Sobre ese backbone congelado se añaden adaptadores LoRA, una inyección de coeficientes brownianos y, en las variantes `ssfm` y `ssfm_lift`, una cabeza de difusión aprendida. El entrenamiento parte de los pesos de DMF-XL/2+ y se afina durante 100.000 pasos con N=3 coeficientes de Legendre desplazados.

Las cinco variantes corresponden a mejoras incrementales: la reproducción base de SSFM, la adición de un "exponential lift", una martingala en forma cerrada, el emparejamiento de deriva (drift matching) y, finalmente, la pérdida iMF de Wong-Zakai que da lugar a iSSFM. Los datos de entrenamiento son ImageNet-1k (ILSVRC/imagenet-1k) a resolución 256. No se documentan detalles sobre el número de tokens, composición del dataset más allá de ImageNet ni el uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Generación de imágenes a 256x256 píxeles, tanto incondicional como condicional por clase (ImageNet-1k, 1000 clases).
- Muestreo en muy pocos pasos: funciona desde 1 NFE hasta 16 NFE, con calidad creciente según el número de evaluaciones.
- Consistencia estocástica: para una misma trayectoria browniana y ruido inicial, las muestras convergen a la misma imagen a medida que aumenta el NFE.
- Control fino del compromiso calidad-coste computacional mediante la elección de NFE (1, 2, 4, 8, 16).
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente de imagen).

## Casos de uso

- Investigación en modelos generativos de pocos pasos: iSSFM sirve como referencia reproducible para estudiar flow maps estocásticos y comparar parametrizaciones (lift, martingala, drift matching, pérdida iMF) con métricas FID y FD_DINOv2.
- Generación condicional por clase en benchmarks: permite evaluar la calidad de muestras de ImageNet-1k a 4 NFE y comparar directamente con SSFM y DMF-XL/2+ bajo el mismo protocolo.
- Experimentos de consistencia estocástica: al fijar el ruido inicial y la trayectoria browniana, se pueden estudiar visualmente cómo convergen las muestras al aumentar el NFE, replicando la Figura 5 del paper.
- Base para fine-tuning en dominios específicos: al ser adaptadores LoRA sobre un backbone congelado, es posible reentrenar sobre otros datasets manteniendo la arquitectura de flow map.
- Estudio de eficiencia computacional: con 1-4 NFE, el modelo es útil para medir el coste de muestreo en entornos con recursos limitados frente a modelos de difusión clásicos que requieren decenas de pasos.
- Docencia y divulgación: el repositorio incluye scripts de muestreo (`scripts.imagenet.sample`) que permiten reproducir resultados con comandos concretos, adecuado para demostraciones de SDE y flow maps.

## Benchmarks y rendimiento

Resultados publicados en la model card (ImageNet-256, FID-50k y FD_DINOv2 a 4 NFE):

| Variante | FID-50k @ 4 NFE | FD_DINOv2 @ 4 NFE |
|---|---|---|
| `ssfm` (SSFM) | 31.00 | 475.1 |
| `ssfm_lift` (+ exponential lift) | 28.15 | 447.4 |
| `ssfm_lift_martingale` (+ martingala cerrada) | 18.33 | 301.6 |
| `ssfm_lift_martingale_drift` (+ drift matching) | 14.67 | 288.1 |
| `issfm` (+ pérdida iMF Wong-Zakai) | 5.96 | 143.0 |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, a otros NFE o comparativas numéricas con DMF-XL/2+).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El backbone DMF-XL/2+ (tipo DiT-XL/2, cientos de millones de parámetros) debe cargarse completo junto con los adaptadores de 150-165 MB; se recomienda al menos 16-24 GB de VRAM para inferencia a 256x256, aunque no se documenta la cifra exacta.
- GPU recomendadas: no disponible. Por el tamaño del backbone, caben en GPUs de gama alta como A100, H100 o RTX 4090; en GPUs consumer de gama media puede requerir reducir batch o precisión.
- Cabe en consumer GPU: probablemente en RTX 4090 y GPUs con 24 GB; no confirmado en la documentación.
- Opciones de despliegue: el repositorio usa PyTorch con `uv` y scripts propios (`scripts.imagenet.sample`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen de este tipo).
- Latencia y throughput: no disponibles; el muestreo con 1-4 NFE reduce el coste frente a modelos de difusión de decenas de pasos, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | NFE | FID-50k | Licencia |
|---|---|---|---|---|---|
| iSSFM (este modelo) | Flow map estocástico sobre DMF-XL/2+ | 256x256 | 4 | 5.96 | MIT |
| SSFM (reproducción en este repo) | Flow map estocástico | 256x256 | 4 | 31.00 | MIT |
| DMF-XL/2+ (backbone base) | Decoupled MeanFlow | 256x256 | no disponible | no disponible | no disponible |
| SiT-XL/2+REPA (origen del backbone) | Diffusion transformer | 256x256 | no disponible | no disponible | no disponible |

No se dispone de datos numéricos de DMF-XL/2+ ni de SiT-XL/2+REPA en la información proporcionada; la comparativa se limita a las variantes del propio repositorio.

## Limitaciones y advertencias

- Modelo de investigación: orientado a reproducción académica y experimentos, no a producción sin validación adicional.
- Requiere descargar el backbone DMF-XL/2+ por separado (`dmf_xl_2_256.pt`); el repositorio no es autocontenido.
- Sesgos conocidos: entrenado sobre ImageNet-1k, hereda los sesgos de clase y representación de ese dataset.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir imágenes plausibles pero incorrectas respecto a la clase solicitada, especialmente a 1 NFE.
- Limitaciones de resolución y dominio: solo 256x256 y clases de ImageNet-1k; no es un modelo de texto a imagen ni soporta prompts en lenguaje natural.
- Restricciones de licencia: MIT permite uso comercial, pero el backbone base DMF-XL/2+ tiene su propia licencia que debe verificarse por separado.
- Caveat de producción: los checkpoints son adaptadores LoRA con EMA; el flujo de muestreo depende de la trayectoria browniana y del ruido inicial, lo que exige controlar la reproducibilidad en pipelines.
- No se documentan cuantizaciones ni optimizaciones de despliegue (TensorRT, ONNX, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/zblasingame/improved-strong-stochastic-flow-maps
- Paper (arXiv): https://arxiv.org/abs/2610.29605
- Repositorio GitHub: https://github.com/zblasingame/improved-strong-stochastic-flow-maps
- Backbone DMF: https://huggingface.co/kyungmnlee/DMF
- Repositorio DMF: https://github.com/kyungmnlee/dmf
- Dataset: https://huggingface.co/datasets/ILSVRC/imagenet-1k
