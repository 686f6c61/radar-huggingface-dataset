# StanleyYang/so101-multitask-dagger-mt01

## Resumen

SO-101 multitask DAgger MT-01 es una política visuomotora de 5,57 millones de parámetros desarrollada por StanleyYang para tres tareas de manipulación simuladas con dos brazos robóticos SO-101: levantar un cubo rojo, apilar rojo sobre verde y clasificar objetos rojos y verdes en zonas separadas. Un identificador discreto de tarea selecciona el comportamiento. Se trata de la ronda 10 de un proceso de entrenamiento con DAgger (Dataset Aggregation), que combinó clonación de comportamiento inicial con nueve rondas de recogida de episodios del estudiante y correcciones del profesor.

El modelo emplea una arquitectura de acción por bloques (action chunking): un backbone ResNet-18 compartido hasta la capa 3, un encoder Transformer de dos capas que fusiona imágenes, propiocepción y tokens de tarea, y un decoder de tres capas con consultas de paso futuro y brazo. La salida son 30 pasos de acción por predicción a 30 Hz, con cinco ángulos articulares absolutos en grados y un logit de cierre de pinza por brazo.

Es relevante como ejemplo de política visuomotora ligera entrenada íntegramente en simulación con un pipeline DAgger reproducible, con resultados de validación del 90,3 % de media en semillas fijas y 89,7 % en semillas frescas. No se ha evaluado en robot real y la licencia no está especificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-18 (hasta capa 3) + Transformer encoder de 2 capas + decoder de 3 capas con action chunking |
| Parámetros totales | 5.578.258 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historial fijo de 4 observaciones en t-15, t-10, t-5 y t) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo robótico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (inferencia) y PyTorch .pt (checkpoint de entrenamiento) |

## Arquitectura y entrenamiento

La política comparte un backbone ResNet-18 hasta la capa 3 que produce 108 tokens espaciales por imagen. Un encoder Transformer de dos capas fusiona tokens de imagen, propiocepción y tarea, con anchura oculta de 192 y seis cabezas de atención. Un decoder de tres capas con consultas de paso futuro y de brazo genera bloques de 30 acciones. Las entradas RGB tienen forma `[batch, 4, views, 144, 192, 3]` con valores 0-255 y normalización interna; el estado tiene forma `[batch, 4, arms, 7]` con cinco ángulos articulares en grados, apertura de pinza en porcentaje e intención binaria previa de cierre. Las salidas auxiliares son coordenadas de imagen normalizadas y logits de agarre en orden rojo, verde.

El entrenamiento combinó una ronda inicial de clonación de comportamiento con tres épocas sobre 3.000 demostraciones exitosas, seguida de nueve rondas DAgger con 200 episodios del estudiante por tarea y ronda y 750 actualizaciones de optimizador por ronda. En total se generaron 108.000 ventanas de corrección del profesor. La ronda 10 fue la de mejor puntuación media de validación. Los datos de entrenamiento, los activos de simulación y el pipeline de entrenamiento no se incluyen en la release.

## Capacidades

- Generación de acciones visuomotoras para manipulación robótica bimanual en simulación.
- Soporte multitarea mediante identificador discreto de tarea (0: Lift, 1: Stack, 2: Sort).
- Action chunking: predice 30 pasos de acción por inferencia a 30 Hz, con cinco pasos ejecutados por predicción.
- Control de pinza binario con logit de cierre y conversión a apertura mediante `BinaryGripper`.
- Salidas auxiliares de coordenadas de imagen normalizadas y logits de agarre por brazo.
- Fusión de múltiples vistas RGB (frontal, muñeca derecha, muñeca izquierda según tarea) e historial de cuatro observaciones.
- No dispone de capacidades lingüísticas, de visión general ni de tool calling.

## Casos de uso

- Investigación en aprendizaje por imitación: usar la política como línea base reproducible para comparar algoritmos DAgger y variantes de action chunking en tareas de manipulación simuladas.
- Benchmark de manipulación bimanual en simulación: evaluar políticas candidatas con los mismos criterios de éxito (100 % Lift, 74 % Stack, 97 % Sort en validación fija) y plazos de 13 s y 45 s.
- Desarrollo de pipelines de simulación a real: emplear el modelo como punto de partida para experimentos de transferencia sim-to-real, dado que la arquitectura es ligera (5,57 M parámetros) y cabe en CPU para pruebas de forma.
- Clasificación y ordenación de objetos por color: la tarea Sort con dos brazos y zonas separadas sirve para validar coordinación bimanual y asignación de objetos por color.
- Validación de infraestructura de inferencia robótica: el ejemplo incluido con tensores sintéticos permite comprobar formas de entrada y salida en CPU antes de conectar un simulador.
- Estudio de acción por bloques: analizar el efecto de ejecutar cinco pasos por predicción a 30 Hz y del limitado de cambios articulares respecto al comando previo.
- Docencia en robótica e IA: ejemplo compacto de política visuomotora con backbone CNN, Transformer y decoder de consultas, con código de carga estricto incluido.

## Benchmarks y rendimiento

Resultados de simulación publicados en la model card (100 episodios por tarea y evaluación):

| Evaluación | Lift | Stack | Sort | Media |
|---|---:|---:|---:|---:|
| Validación fija | 100 % | 74 % | 97 % | 90,3 % |
| Evaluación fresca | 100 % | 73 % | 96 % | 89,7 % |

Las semillas fijas se reutilizaron para seleccionar el checkpoint; las semillas frescas fueron independientes del entrenamiento y la selección. Lift y Stack tuvieron plazos de 13 segundos y Sort de 45 segundos. Stack exigió centrado dentro de 5 mm; Sort exigió que cada brazo desplazara un objeto distinto al menos 10 mm horizontalmente desde la zona central. Cambios posteriores en estos criterios quedan excluidos de las puntuaciones. No se han publicado resultados de benchmarks en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,57 M parámetros en fp32 los pesos ocupan aproximadamente 22 MB, más activaciones de las cuatro observaciones y vistas.
- GPU recomendadas: no disponible; el ejemplo incluido funciona en CPU con tensores sintéticos.
- Cabe en cualquier GPU consumer y en CPU para pruebas de forma; el rendimiento en simulación no está documentado.
- Opciones de despliegue: PyTorch con `modeling_so101.py` y `load_policy()`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia interna de la misma categoría, la propia model card reporta las rondas DAgger del mismo entrenamiento, con la ronda 10 como mejor puntuación media de validación. No hay datos de otras políticas visuomotoras para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en simulación; el rendimiento en robot real no se ha evaluado.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Los datos de entrenamiento, los activos de simulación y el pipeline de entrenamiento no se incluyen, lo que dificulta la reproducibilidad completa.
- El checkpoint `latest.pt` requiere el pipeline y los datos originales para reanudar el experimento.
- Los resultados de Stack (74 % en validación fija) son inferiores a Lift y Sort; el criterio de centrado de 5 mm es estricto.
- Los criterios de evaluación cambiaron después de las puntuaciones publicadas; las cifras corresponden a los criterios originales.
- Todas las muestras de un lote deben compartir el mismo diseño de brazos; el historial de cuatro observaciones debe repetir la primera si falta.
- Riesgo de sobreajuste a las condiciones de simulación y a los colores y objetos concretos de las tres tareas.
- No es un modelo de lenguaje: no soporta texto, tool calling ni capacidades multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/StanleyYang/so101-multitask-dagger-mt01
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
