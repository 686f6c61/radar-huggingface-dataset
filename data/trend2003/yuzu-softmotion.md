# trend2003/yuzu-softmotion

## Resumen

Yuzu SoftMotion es una red neuronal compacta de predicción de movimiento para tejido blando y telas en animación de personajes 3D. La desarrolla Mercury Yuzu 3D Studio (水星柚 3D 工作室) como avance de investigación independiente de su producto principal, y se publica en el Hub bajo el usuario trend2003. El modelo resuelve un problema muy concreto: predecir cómo un parche local de tejido blando se desplaza, rebota y se asienta tras una detención, una colisión o una presión puntual, devolviendo 81 desplazamientos tridimensionales por parche (lattice de 9 × 9 puntos).

La relevancia práctica está en su huella: el archivo Safetensors float32 pesa 454,6 kB, con 97.248 parámetros entrenables, inferencia causal en tiempo real (0,209 ms de mediana para dos parches en un Intel Core i9-14900HX bajo Node.js 24) y un módulo JavaScript sin dependencias que se ejecuta en navegador con WebGL y three.js. No depende de motores de física externos ni de fotogramas futuros: solo usa historial causal de movimiento y contacto con un campo receptivo de 141 fotogramas a 60 Hz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red convolucional temporal causal (TCN) con 9 bloques residuales con compuertas de ancho 48 y decodificación mediante base PCA sin centrar fija |
| Parámetros totales | 97.248 parámetros entrenables; 112.800 valores almacenados en el Safetensors, incluyendo la base PCA de 15.552 floats |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 141 fotogramas a 60 Hz, incluyendo el fotograma actual (campo receptivo) |
| Tipos de cuantización | No disponible; el único artefacto publicado es Safetensors en float32 |
| Idiomas soportados | No disponible (modelo numérico no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (float32), con módulo de inferencia Python (PyTorch) y JavaScript |

## Arquitectura y entrenamiento

El modelo recibe 54 características de movimiento y contacto más 19 señales de condicionamiento por fotograma y las procesa con una red convolucional temporal causal de nueve bloques residuales con compuertas, ancho 48 y campo receptivo de 141 fotogramas a 60 Hz. Las entradas se anulan en reposo, de modo que un historial completo sin movimiento ni contacto produce exactamente desplazamiento nulo: la red es estrictamente causal y no necesita fotogramas futuros, lo que permite streaming fotograma a fotograma en el navegador.

La salida no son directamente los 243 componentes de desplazamiento (81 puntos × 3 ejes), sino 64 coeficientes que se decodifican con una base fija obtenida por PCA sin centrar sobre 15.552 floats extraídos de los desplazamientos de entrenamiento; esa base conserva el 99,9968 % de la energía de los desplazamientos del conjunto de entrenamiento.

Los datos de entrenamiento son completamente sintéticos: cada muestra es un parche local generado por un simulador de celosía 11 × 11 de cuatro capas con fuerzas restauradoras no lineales, viscosidad, penalización de divergencia de celda y soporte espacialmente variable, con el reverso y el perímetro anclados y cuatro subpasos por fotograma. No se usaron escaneos, grabaciones corporales ni activos de clientes. Los informes de evaluación y entrenamiento son públicos en el repositorio.

## Capacidades

- Predicción de desplazamiento de campos tridimensionales para parches de tejido blando: 81 puntos (lattice 9 × 9) y 3 componentes por punto en cada fotograma.
- Modelado de dinámica tras impacto, aterrizaje, cambio de dirección, presión en movimiento y liberación súbita.
- Mezcla de señales de movimiento y presión de contacto, incluyendo presión localizada sobre un punto del parche.
- Inferencia causal en streaming a 60 Hz: puede avanzar fotograma a fotograma conservando el historial entre llamadas.
- Ejecución local en navegador (WebGL/three.js) mediante un módulo JavaScript sin dependencias.
- Ejecución en Python con PyTorch (`SoftMotion.load("model.safetensors")`).
- Capacidad de aislamiento: comparar el campo predicho frente al movimiento rígido de referencia para medir solo el aporte de la deformación.
- No soporta generación de texto, código, visión, tool calling, agentes ni capacidades multilingües; es un modelo numérico de cinemática deformable.

## Casos de uso

- Animación procedural de telas y ropa en tiempo real en el navegador: el módulo JavaScript sin dependencias se puede servir con `web/softmotion.js` y `model.safetensors`, avanzando cada parche 1/60 s y manteniendo el historial entre llamadas, lo que permite añadir deformación de tejido a escenas WebGL/three.js sin motor de física.
- Detección de artefactos en vertederos de ropa en motores de juego: la latencia medida de 0,209 ms de mediana para dos parches en CPU, combinada con los 454,6 kB del modelo, hace viable usarlo como capa de post-proceso de esqueletos rígidos en móvil y escritorio.
- Análisis de asentamiento tras movimiento: configuraciones de prueba como «Run» seguido de «Rest» permiten examinar que las trazas superiores e inferiores se asientan a velocidades distintas, útil para validar rigs y ajustar pesos de animación.
- Prototipado de simulaciones de presión sobre parches: el modelo acepta una presión negativa localizada (`x[:, 15:45, 5] = -30.0`) y devuelve el desplazamiento resultante, útil para estudiar contacto y liberación en un parche concreto.
- Validación frente a simuladores físicos: el repositorio incluye el simulador de celosía de entrenamiento y los informes de error en milímetros, de modo que un equipo puede usar el modelo como aproximación rápida del simulador en tareas de exploración de parámetros.
- Integración en pipelines de captura de movimiento: al consumir características de movimiento y contacto por fotograma y no requerir futuro, se puede encadenar tras un sistema de captura para generar desplazamientos de segundo orden sobre la trayectoria rígida.
- Demostración educativa de decodificación con base PCA: el par de 64 coeficientes más base fija de 15.552 floats sirve como caso práctico reducido para estudiar el compromiso entre tamaño de red y energía reconstruida (99,9968 %).

## Benchmarks y rendimiento

Evaluación frente al simulador sintético propio. El error se mide como RMSE vectorial en milímetros: raíz de la distancia euclidiana media al cuadrado sobre los 81 puntos de superficie, todos los fotogramas y clips. Menor es mejor. Las columnas comparan con un filtro de muelle sintonizado (segundo orden compartido a 3,75 Hz, ratio de amortiguación 0,38) y con una proyección estática sin filtro.

| Movimientos no vistos | Clips | SoftMotion | Muelle sintonizado | Proyección estática |
|---|---:|---:|---:|---:|
| Conjunto de prueba estándar | 512 | 0,505 | 5,231 | 9,895 |
| Movimiento y presión juntos | 209 | 0,674 | 6,013 | 10,916 |
| Conjunto de desafío separado | 256 | 0,310 | 2,975 | 7,160 |
| Aterrizaje | 64 | 0,249 | 3,091 | 6,746 |
| Cambio de dirección | 64 | 0,382 | 4,885 | 12,534 |
| Presión en movimiento | 64 | 0,275 | 0,634 | 0,472 |
| Liberación súbita | 64 | 0,319 | 1,260 | 1,487 |

En el conjunto estándar el error puntual medio es de 0,243 mm, el percentil 95 de 0,986 mm y el máximo de 19,293 mm. En el conjunto de desafío, el mayor desplazamiento predicho en el último fotograma de los clips con reposo prolongado fue de 0,029 mm. El autor advierte que las dos distribuciones de movimiento no son comparables en dificultad y que estas cifras miden frente a esos dos baselines concretos, no frente a otros motores de física.

## Requisitos de hardware

- VRAM: despreciable. El modelo es float32 y el checkpoint pesa 454,6 kB (112.800 valores); la activación por parche a 180 fotogramas y lattice 9 × 9 × 3 es del orden de varios centenares de kilovalores, por lo que cabe en menos de 50 MB de memoria de trabajo, incluida la base PCA de 15.552 floats.
- GPU recomendada: ninguna obligatoriamente. La medición publicada se hizo en CPU (Intel Core i9-14900HX) con Node.js 24.14.1: 0,209 ms de mediana y 0,230 ms en el percentil 95 sobre 6.000 llamadas tras 600 llamadas de calentamiento, para dos parches en streaming, incluyendo extracción de características y decodificación pero excluyendo renderizado.
- Cabe en cualquier GPU de consumo, integrada o incluso en ejecución puramente de CPU; no requiere A100, H100 ni RTX 4090.
- Despliegue: PyTorch en Python (`requirements-inference.txt`, Python 3.12) y módulo JavaScript sin dependencias para navegador servido por HTTP junto a `model.safetensors`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de este tipo.
- Latencia y throughput: mediana de 0,209 ms para dos parches en CPU; el rendimiento real en navegador y móvil variará según el hardware, y el autor no publica cifras de esas plataformas.

## Comparativa con modelos similares

| Alternativa | Tipo | Propiedades publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yuzu SoftMotion (este modelo) | TCN causal con decodificación PCA | 97.248 parámetros entrenables, 454,6 kB, campo receptivo de 141 fotogramas a 60 Hz, RMSE de 0,505 mm en prueba estándar | No disponible | Hugging Face y demo en Spaces |
| Muelle sintonizado (baseline del autor) | Filtro de segundo orden a 3,75 Hz con ratio de amortiguación 0,38 más regresión espacial | Error RMSE de 5,231 mm en prueba estándar, 6,013 mm con movimiento y presión | No disponible | Referencia interna en los informes del repositorio |
| Proyección estática (baseline del autor) | Regresión espacial sin filtro temporal | Error RMSE de 9,895 mm en prueba estándar, 10,916 mm con movimiento y presión | No disponible | Referencia interna en los informes del repositorio |
| Otros modelos de simulación de tejido blando por aprendizaje | No disponible | No disponible | No disponible | El autor no establece comparación con otros motores ni modelos de aprendizaje |

## Limitaciones y advertencias

- El entrenamiento es exclusivamente sintético (simulador de celosía 11 × 11 de cuatro capas); no hay validación contra datos reales, escaneos ni capturas de tejido o tela, por lo que el dominio de aplicación es el del simulador.
- Los benchmarks solo comparan con dos baselines propios (muelle sintonizado y proyección estática) y con las distribuciones de movimiento del autor; no demuestran superioridad sobre otros motores de física.
- Desajuste detectado en presión en movimiento y liberación súbita: en esas dos categorías los baselines obtienen mejor RMSE (0,472 y 1,487 mm frente a 0,275 y 0,319 mm de SoftMotion, y 0,634 mm del muelle en presión en movimiento frente a 0,275 mm). En presión en movimiento el margen es amplio, del doble aproximadamente.
- El error máximo en el conjunto de prueba estándar es de 19,293 mm, muy superior al error medio de 0,243 mm: existen casos puntuales con desviaciones grandes que pueden ser visibles en animación.
- La resolución espacial está fijada a un parche de 81 puntos por celosía de 9 × 9; no hay indicación de soporte para parches de mayor tamaño.
- El campo receptivo es finito (141 fotogramas a 60 Hz); eventos anteriores a ese margen no influyen, y no se modelan futuros, por lo que no sirve para planificación anticipada de movimiento.
- Licencia no especificada en la ficha del Hub: no hay autorización explícita de uso comercial, redistribución ni atribución. Para producción debe contactarse con el autor.
- El repositorio figura con 0 descargas, 0 likes y un tamaño de 0,0 GB en los metadatos del Hub, y el modelo es un avance de investigación separado del producto Mercury Yuzu 3D Studio; no hay garantía de mantenimiento ni soporte.
- No hay datos publicados sobre sesgos ni evaluación fuera del dominio; se recomienda validar en el escenario concreto antes de integrarlo en un pipeline de producción.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/trend2003/yuzu-softmotion
- Demo interactiva en Spaces: https://huggingface.co/spaces/trend2003/yuzu-softmotion
- Descarga de pesos: https://huggingface.co/trend2003/yuzu-softmotion/resolve/main/model.safetensors?download=true
- Documentación en chino: https://huggingface.co/trend2003/yuzu-softmotion/blob/main/README.zh.md
- Mercury Yuzu 3D Studio: https://uncensorcloud.com/mercury-yuzu/?lang=en&utm_source=huggingface&utm_medium=model_card&utm_campaign=yuzu_softmotion
- Informe de evaluación: https://huggingface.co/trend2003/yuzu-softmotion/blob/main/reports/evaluation.json
- Registro de entrenamiento: https://huggingface.co/trend2003/yuzu-softmotion/blob/main/reports/training.json
- Medidas de tiempo de inferencia: https://huggingface.co/trend2003/yuzu-softmotion/blob/main/reports/speed.json
- Vista previa: https://huggingface.co/trend2003/yuzu-softmotion/resolve/main/assets/preview.png
- Demo en vídeo: https://huggingface.co/trend2003/yuzu-softmotion/resolve/main/assets/motion.webp
