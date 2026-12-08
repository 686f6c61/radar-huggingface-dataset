# takumiecd/cst-resnet-cifar10

## Resumen

CST residual CNN for CIFAR-10 es un modelo de clasificación de imágenes desarrollado por takumiecd que implementa una red neuronal convolucional residual con un cabezal clasificador de tres capas densas (128→2.048→2.048→10) en el que las proyecciones densas del cabezal se sustituyen por proyecciones CST (Continuous Sparse Tensor, según la librería `torchcst`). El modelo se entrena desde cero sobre CIFAR-10 y su interés principal no es el rendimiento absoluto, sino servir como demostración empírica de que las proyecciones CST pueden reducir drásticamente el número de parámetros entrenables manteniendo o mejorando ligeramente la precisión frente a un cabezal denso equivalente.

El repositorio incluye tres checkpoints de la semilla 17 (Dense, una proyección CST y dos proyecciones CST) con ancho de cabezal 2.048, además de los resultados agregados de experimentos con ancho 4.096 y presupuestos de 81.920 y 163.840 átomos. La variante de dos proyecciones CST reduce los parámetros entrenables un 82,9% (de 4.978.410 a 849.642) y eleva la precisión media Top-1 en 0,29 puntos porcentuales (de 87,793% a 88,083%) en una comparación de tres semillas. El modelo es de tamaño muy reducido (repositorio de 0,1 GB) y está pensado como referencia de investigación, no como modelo de producción a gran escala.

La relevancia actual reside en la exploración de arquitecturas con matrices de pesos representadas de forma compacta (átomos) que se materializan en tiempo de inferencia, un enfoque que conecta con líneas de trabajo sobre parametrizaciones eficientes y compresión de modelos. La licencia Apache 2.0 permite uso comercial y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual con cabezal clasificador denso de 128→2.048→2.048→10; variantes con proyecciones CST en el cabezal |
| Parametros totales | 4.978.410 (Dense, ancho 2.048); 849.642 entrenables (dos CST, ancho 2.048); 878.314 entrenables (dos CST, ancho 4.096, 81.920 átomos); 1.205.994 entrenables (dos CST, ancho 4.096, 163.840 átomos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada 32×32 píxeles RGB de CIFAR-10) |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en safetensors; el entrenamiento usa BF16 en convolución y FP32 en el cabezal) |
| Idiomas soportados | No aplica (clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints materializados y ficheros `*-atoms.safetensors` con proyecciones CST como átomos físicos) |

## Arquitectura y entrenamiento

La arquitectura es una CNN residual pequeña con un tronco convolucional y un cabezal clasificador de tres capas densas (128→2.048→2.048→10). La innovación está en el cabezal: en lugar de matrices densas de 2.048×2.048 (y 128→2.048), se emplean proyecciones CST que representan los pesos como un conjunto de "átomos" (16.384 átomos para la proyección de entrada y 65.536 para la proyección intermedia en la variante de 81.920 átomos). Estas proyecciones se materializan como matrices portables en tiempo de inferencia mediante el script `expand_atoms.py`, y el export materializado coincide con los logits del modelo original en las 10.000 imágenes de test.

El entrenamiento se realizó desde cero con 4.096 actualizaciones, batch size 256, una sola RTX 4090, y el split oficial de CIFAR-10 dividido en 45.000 imágenes de entrenamiento y 5.000 de validación. Se usaron BF16 para convolución y FP32 para el cabezal, con orden de imágenes, aumentación e inicialización comunes entre semillas (17, 23 y 42). No se menciona RLHF, DPO ni ajuste fino supervisado adicional; es entrenamiento supervisado estándar con entropía cruzada. La ruta de entrenamiento en CUDA materializa las dos matrices de pesos en cada actualización, lo que explica el aumento del tiempo de update de 6,66 a 10,55 ms y del pico de VRAM de 687 a 1.303 MiB al pasar de ancho 2.048 a 4.096.

## Capacidades

- Clasificación de imágenes en 10 clases (CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Entrada de imágenes RGB de 32×32 píxeles.
- Evaluación sobre el split oficial de test de 10.000 imágenes.
- Inferencia en CPU o GPU (script `infer.py` con `--device cuda` para la ruta BF16 del tronco).
- Reconstrucción de matrices portables a partir de ficheros de átomos (`expand_atoms.py`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, ni capacidades multilingües, de audio o de visión general más allá de la clasificación de CIFAR-10.

## Casos de uso

- Investigación sobre parametrizaciones eficientes: sirve como banco de pruebas reproducible para comparar cabezales densos frente a proyecciones CST con el mismo tronco, mismo orden de imágenes y misma aumentación, controlando semillas (17, 23, 42).
- Docencia y divulgación: ejemplo mínimo y ejecutable en una sola GPU consumer (RTX 4090) para explicar cómo se materializan pesos compactos en inferencia y cómo afecta al tiempo de actualización y a la VRAM.
- Reproducción de experimentos de compresión: el par de ficheros `*-atoms.safetensors` y `expand_atoms.py` permite estudiar el coste de reconstrucción de matrices portables en CPU frente a la ruta CUDA.
- Validación de pipelines de clasificación de imágenes a pequeña escala: útil para probar scripts de evaluación (`evaluate.py`) sobre el split oficial de 10.000 imágenes antes de escalar a datasets mayores.
- Benchmark de infraestructura: las métricas de tiempo de update (4,23 ms Dense frente a 6,66 ms una CST y 10,55 ms dos CST a ancho 2.048/4.096) permiten medir el sobrecoste de materializar matrices en cada paso.
- Referencia para comparativas de recuento de parámetros: con 849.642 parámetros entrenables (4,9% del Dense a ancho 4.096) es un punto de comparación para técnicas de reducción de parámetros en cabezales de clasificación.

## Benchmarks y rendimiento

Resultados sobre el split oficial de test de CIFAR-10 (10.000 imágenes), media de tres semillas (17, 23, 42):

| Ancho de cabezal | Variante | Atomos totales | Top-1 medio | Delta vs. Dense | Parametros entrenables | Tiempo de update | VRAM pico |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2.048 | Dense | — | 87,793% | — | 4.978.410 | 4,23 ms | 595 MiB |
| 2.048 | Dos proyecciones CST | 81.920 | 88,083% | +0,29 pp | 849.642 | 6,66 ms | 687 MiB |
| 4.096 | Dense | — | 87,863% | — | 17.852.138 | 5,90 ms | 812 MiB |
| 4.096 | Dos proyecciones CST | 81.920 | 88,150% | +0,29 pp | 878.314 | 10,55 ms | 1.303 MiB |
| 4.096 | Dos proyecciones CST | 163.840 | 88,173% | +0,31 pp | 1.205.994 | 11,83 ms | 1.318 MiB |

Desglose por semilla a ancho 2.048:

| Variante | Top-1 medio | Semilla 17 | Semilla 23 | Semilla 42 | Parametros entrenables | Tiempo de update |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Dense | 87,793% | 87,73% | 87,88% | 87,77% | 4.978.410 | 4,23 ms |
| Una proyección CST | 88,040% | 88,04% | 88,11% | 87,97% | 1.046.250 | 5,99 ms |
| Dos proyecciones CST | 88,083% | 88,00% | 88,04% | 88,21% | 849.642 | 6,66 ms |
| Dos proyecciones CST + atajo 1×1 CST | 87,923% | 87,68% | 87,98% | 88,11% | 842.676 | 9,08 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de clasificación de imágenes; los datos anteriores son los únicos disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el entrenamiento con ancho 2.048 y dos CST registró un pico de 687 MiB y el Dense 595 MiB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con al menos 1-2 GB libres.
- GPU recomendadas: RTX 4090 (usada en todos los experimentos), aunque cualquier GPU CUDA con soporte BF16 es suficiente; también puede ejecutarse en CPU con `infer.py` sin `--device cuda`.
- Cabe en GPU consumer: sí, en cualquier modelo con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: scripts propios del repositorio (`infer.py`, `evaluate.py`), PyTorch nativo y carga de safetensors; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no se publican cifras de latencia de inferencia; sí se publican tiempos de update de entrenamiento (4,23 ms Dense a 6,66 ms dos CST a ancho 2.048; 5,90 ms Dense a 10,55 ms dos CST a ancho 4.096) y picos de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CST residual CNN (dos CST, ancho 2.048) | 849.642 entrenables | 32×32 RGB | 88,083% (media 3 semillas) | Apache 2.0 | Hugging Face + GitHub |
| CST residual CNN (Dense, ancho 2.048) | 4.978.410 | 32×32 RGB | 87,793% (media 3 semillas) | Apache 2.0 | Incluido en el mismo repo |
| CST residual CNN (dos CST, ancho 4.096, 163.840 átomos) | 1.205.994 entrenables | 32×32 RGB | 88,173% (media 3 semillas) | Apache 2.0 | Resultados en el repo, no se indica checkpoint publicado |

No se dispone en la información proporcionada de comparaciones con otras arquitecturas de referencia para CIFAR-10 (ResNet, WideResNet, etc.), por lo que no se incluyen cifras de terceros.

## Limitaciones y advertencias

- Modelo de demostración: entrenado desde cero con solo 4.096 actualizaciones y batch size 256; no está pensado para producción ni para precisión state-of-the-art en CIFAR-10.
- Dominio muy restringido: solo clasifica 10 clases de CIFAR-10 a 32×32 píxeles; no generaliza a otras resoluciones, dominios ni tareas.
- Sin datos sobre sesgos: la model card no documenta análisis de sesgos ni de robustez frente a perturbaciones adversariales.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas en imágenes ambiguas o fuera de distribución.
- La ruta de entrenamiento en CUDA materializa las dos matrices de pesos en cada actualización, lo que incrementa tiempo y VRAM; la inferencia requiere materializar las matrices portables, con el coste asociado.
- El checkpoint publicado corresponde a la semilla 17; los resultados agregados de tres semillas no implican que el checkpoint distribuido reproduzca exactamente la media reportada.
- No se especifican limitaciones de licencia para uso comercial más allá de la Apache 2.0, que permite uso comercial, modificación y redistribución con atribución.
- No hay información sobre cuantización ni sobre despliegue en entornos de producción a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/takumiecd/cst-resnet-cifar10
- GitHub del proyecto: https://github.com/takumiecd/cst-resnet-cifar10
- README en japonés: https://github.com/takumiecd/cst-resnet-cifar10/blob/main/README.ja.md#分類ヘッド幅-2048-と-4096-の比較
- Configuración y resultados agregados (ancho 2.048): https://github.com/takumiecd/cst-resnet-cifar10/blob/main/results/summary.json
- Resultados de test por semilla: https://github.com/takumiecd/cst-resnet-cifar10/blob/main/results/test-by-seed.csv
- Instantáneas de validación: https://github.com/takumiecd/cst-resnet-cifar10/blob/main/results/validation-by-step.csv
- Configuración y resultados agregados (ancho 4.096): https://github.com/takumiecd/cst-resnet-cifar10/blob/main/results/width-comparison/summary.json
- Resultados por semilla (ancho 4.096): https://github.com/takumiecd/cst-resnet-cifar10/blob/main/results/width-comparison/per-seed.csv
- Curvas de validación (ancho 4.096): https://github.com/takumiecd/cst-resnet-cifar10/blob/main/results/width-comparison/learning-curves.csv
- Curvas de aprendizaje (imagen): https://github.com/takumiecd/cst-resnet-cifar10/blob/main/results/width-comparison/learning-curves.png
- Curvas de validación (imagen, ancho 2.048): https://github.com/takumiecd/cst-resnet-cifar10/blob/main/results/learning-curves.png
