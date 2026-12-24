# OpenBlock-Team/NyvexFlow-1.0

## Resumen

NyvexFlow-1.0 es un corrector iterativo aprendido para la resolución presion-poisson dentro de un simulador de fluidos incompresibles, desarrollado por OpenBlock-Team y publicado con licencia Apache-2.0. No es un modelo generativo: el simulador anfitrión mantiene toda la física y NyvexFlow propone únicamente una dirección de corrección `z` a partir del residuo clásico `r = b - A p` y de las máscaras de fluido, sólido y aire.

La familia incluye dos variantes en formato ONNX: una 2D de 220.289 parámetros con altura y anchura dinámicas, y una 3D de 641.057 parámetros con profundidad, altura y anchura dinámicas (más una variante específica para el backend WebGPU de ONNX Runtime Web). El flujo de trabajo aplica el paso de mínimo residuo exacto `alpha = <A z, r> / <A z, A z>`, normalmente con dos correcciones, y recurre a una dirección Jacobi si la dirección aprendida no es utilizable.

Es relevante para desarrollo de videojuegos y simulación en tiempo real porque reduce el residuo de presión en dos correcciones a niveles que Jacobi o PCG necesitan decenas de iteraciones para alcanzar, manteniendo la seguridad numérica de un método clásico con paso exacto y fallback.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal iterativa de corrección sobre operador Poisson en rejilla (detalles internos de capas no disponibles) |
| Parámetros totales | 220.289 (variante 2D) / 641.057 (variante 3D) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (dominios espaciales dinámicos: 2D alto/ancho, 3D profundidad/alto/ancho) |
| Tipos de cuantización | No disponible (pesos en float32) |
| Idiomas soportados | No disponible (modelo numérico, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (inferencia) y PyTorch `.pt` (checkpoints para fine-tuning) |

Tamaño del repositorio en Hugging Face: 0.0 GB reportado en la ficha. Descargas y likes: 0 en el momento de la consulta.

## Arquitectura y entrenamiento

NyvexFlow actúa como un corrector iterativo aprendido dentro del solve de presión-Poisson de un simulador de fluidos incompresibles. La entrada son cinco tensores float32 con forma `[batch, 1, ...espacial...]`: `residual` (`b - A p` en celdas de fluido), `fluid`, `solid`, `air` y `diagonal` (diagonal del operador Poisson enmascarado `A`, que cuenta vecinos de fluido y aire, sin contribuir los sólidos). La salida es una dirección de corrección `z` con la misma forma. El simulador anfitrión calcula el residuo de forma clásica, obtiene `z`, aplica el paso exacto de mínimo residuo `alpha = <A z, r> / <A z, A z>`, repite típicamente dos veces y cae a Jacobi si la dirección aprendida no es usable. La variante WebGPU sustituye tres nodos `AveragePool` en formato NHWC por convoluciones depthwise matemáticamente equivalentes (diferencia máxima de salida verificada de 9.7e-08 en entradas aleatorias de 48^3).

El entrenamiento es no supervisado y sintético. Los sistemas Poisson se generan en GPU con regiones de fluido aleatorias, tanques con superficies libres onduladas y obstáculos sólidos; el lado derecho se construye como `b = A q`, de modo que siempre pertenece al rango del operador. La función de pérdida es el logaritmo del residuo restante tras varias correcciones desplegadas. La variante 2D se entrenó a resoluciones 64/96/128/192/256 durante 3000 pasos en Kaggle con 2x T4; la 3D, a resoluciones 32/48/64/80 durante 2000 pasos en la misma configuración.

## Capacidades

- Corrección iterativa de la dirección de presión en solves Poisson enmascarados con fronteras de superficie libre (fluido, sólido, aire).
- Funcionamiento a resolución dinámica: 2D con alto y anchura variables; 3D con profundidad, altura y anchura variables.
- Integración en simuladores MAC staggered-grid con advección semi-lagrangiana y proyección.
- Paso de mínimo residuo exacto y fallback a Jacobi para mantener estabilidad numérica.
- Inferencia en ONNX Runtime (CPU/WASM, GPU) y en ONNX Runtime Web con backend WebGPU.
- Checkpoints PyTorch para fine-tuning y scripts de entrenamiento reproducibles (PyTorch, notebook de Kaggle/Colab).
- No dispone de capacidades lingüísticas, de generación de texto, de tool calling ni de agentes: es un modelo numérico especializado.

## Casos de uso

- Simulación de fluidos 2D en juegos web: integrar `nyvexflow-2d-1.0.onnx` en un bucle de proyección con dos correcciones y medir el residuo frente a Jacobi; la resolución dinámica permite adaptar el coste a la ventana del navegador.
- Simulación 3D interactiva con WebGPU: usar `nyvexflow-3d-1.0-webgpu.onnx` en el navegador (ONNX Runtime Web) para piscinas con objetos arrastrables, aprovechando la sustitución de `AveragePool` por convoluciones depthwise.
- Prototipado de físicas en motores de juego: validar el corrector dentro de un bucle MAC staggered-grid (advección semi-lagrangiana más proyección) antes de portarlo a compute shaders, con el toggle NyvexFlow/Jacobi de la demo como referencia.
- Investigación en solvers neuronales: reentrenar los checkpoints PyTorch con dominios o geometrías propias (canales finos, rejillas de pilares) para evaluar la generalización fuera de distribución.
- Evaluación comparativa de métodos iterativos: usar `examples/nyvexflow_solver.py` (NumPy + ONNX Runtime) como referencia para medir residuo tras 2 o 4 correcciones frente a Jacobi y PCG en el mismo operador.
- Educación y demostraciones de métodos numéricos: la demo pública con tiempos de solver en vivo y conmutador NyvexFlow/Jacobi sirve para ilustrar el efecto de un preconditionador aprendido sobre la convergencia.

## Benchmarks y rendimiento

Residuo restante tras 4 correcciones en evaluación sintética (datos de la model card):

| Modelo | NyvexFlow | Jacobi x4 | PCG x4 |
|---|---:|---:|---:|
| 2D, 128x128 | 0.025% | 29.2% | 32.6% |
| 3D, 64^3 | 0.110% | 34.9% | 37.1% |

Verificaciones independientes en ONNX sobre las mismas familias sintéticas: 2 correcciones dejan aproximadamente 0.62% de residuo a 128x128, 0.38% a 256x256, 0.62% a 64^3 y 0.98% a 96^3.

Validación fuera de distribución (dominios rectangulares, fluido completo, canales finos, rejillas de pilares, fluido encerrado, lados derechos de ruido blanco, baja frecuencia e impulso): mediana de residuo tras 4 correcciones de 0.10% en 2D y 0.041% en 3D. El caso 2D más difícil, fluido totalmente encerrado sin superficie libre, queda en 8.7% tras 4 correcciones, frente a 36% de Jacobi.

Bucle de fluidos MAC staggered-grid de 120 pasos (advección semi-lagrangiana más proyección, obstáculo circular): permaneció finito y estable; divergencia media tras la proyección de 0.0058 con 2 correcciones NyvexFlow, frente a 0.0204 con Jacobi x20 y 0.0134 con Jacobi x50.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (220 mil y 641 mil parámetros en float32, del orden de 1 MB de pesos), pero dominada por el tamaño de los tensores espaciales del dominio; a 256x256 en 2D o 96^3 en 3D el consumo de memoria depende del lote y de las máscaras.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime; los entrenamientos se realizaron en Kaggle con 2x T4.
- Cabe en GPU de consumo: sí, en tarjetas consumer con soporte de WebGPU u ONNX Runtime GPU; también hay fallback CPU/WASM para navegador.
- Opciones de despliegue: ONNX Runtime (CPU/WASM/GPU), ONNX Runtime Web con backend WebGPU, PyTorch para fine-tuning y el script de referencia con NumPy + ONNX Runtime.
- Latencia y throughput estimados: no disponibles. La model card advierte que los tiempos de PyTorch/DataParallel durante el entrenamiento fueron más lentos que Jacobi a igual número de iteraciones; la configuración prevista es de 2 correcciones en un runtime optimizado (ONNX Runtime, WebGPU o compute shader) manteniendo los tensores en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/dominio | Residuo tras 4 correcciones | Licencia |
|---|---|---|---|---|
| NyvexFlow-1.0 (2D) | 220.289 | 2D, alto/ancho dinámicos | 0.025% a 128x128 | Apache-2.0 |
| NyvexFlow-1.0 (3D) | 641.057 | 3D, dimensiones dinámicas | 0.110% a 64^3 | Apache-2.0 |
| Jacobi x4 (referencia clásica) | No aplica | Malla del simulador | 29.2% en 2D, 34.9% en 3D | No aplica |
| PCG x4 (referencia clásica) | No aplica | Malla del simulador | 32.6% en 2D, 37.1% en 3D | No aplica |

No se han identificado otros modelos neuronales comparables en la información disponible.

## Limitaciones y advertencias

- La calidad está demostrada sobre sistemas Poisson sintéticos y un único bucle MAC, no todavía en un motor de juego en producción.
- La velocidad en tiempo real depende fuertemente del runtime: PyTorch/DataParallel fue más lento que Jacobi a igual número de iteraciones durante el entrenamiento.
- El fluido totalmente encerrado sin superficie libre es la geometría más débil: 8.7% de residuo tras 4 correcciones en 2D.
- La convención del operador (diagonal que cuenta vecinos de fluido y aire, sin sólidos) debe coincidir con la del simulador o adaptarse.
- Riesgo de alucinación no aplica en el sentido lingüístico; sin embargo, una dirección de corrección fuera de rango debe descartarse y sustituirse por Jacobi para preservar estabilidad.
- Licencia Apache-2.0: permite uso comercial con atribución; no hay restricciones de uso comercial conocidas.
- La información pública actual muestra 0 descargas y 0 likes, y el repositorio no declara pipeline ni idiomas; no hay evidencia de adopción externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenBlock-Team/NyvexFlow-1.0
- Demo interactiva (Space): https://huggingface.co/spaces/OpenBlock-Team/NyvexFlow-Demo
- Script de solver de referencia incluido en el repo: `examples/nyvexflow_solver.py`
- Script de entrenamiento PyTorch y notebook Kaggle/Colab: `training/`
- Script y resultados de validación fuera de distribución: `validation/validation-results.json`
- Resúmenes de entrenamiento: `benchmarks/`
