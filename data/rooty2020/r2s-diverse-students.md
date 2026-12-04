# rooty2020/r2s-diverse-students

## Resumen

r2s-diverse-students es una colección de políticas robóticas (modelos VLA, vision-language-action) publicada por el usuario rooty2020 en Hugging Face. No es un modelo único, sino el conjunto de todos los "estudiantes" completados de un bucle real-to-sim-to-real: cada estudiante es un fine-tune de nvidia/GR00T-N1.5-3B entrenado sobre demostraciones generadas por un programa profesor dentro de un simulador construido a partir de una sola demostración real teleoperada. El repositorio recoge las rondas finalizadas del experimento `261202_diverse`, con un brazo por tarea.

El interés técnico está en el método: en cada ronda se revisa el simulador y el profesor, y el estudiante continúa entrenando desde la ronda anterior, incorporando recuperaciones de los fallos del estudiante previo. Las tareas cubiertas son straw, banana_basket, chilgyo y air_fryer, y el repositorio incluye además utilidades de evaluación (conjunto D de 96 escenas retenidas) y especificaciones de cámaras, estado y acción por estudiante.

Es relevante ahora porque documenta de forma abierta un protocolo de escalado de datos sintéticos para manipulación robótica, con métricas de éxito en un mundo proxy (sim2sim) y no en robot real. El tamaño del repositorio es de 30,3 GB y la licencia hereda los términos del modelo base de NVIDIA.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en GR00T N1.5; detalles internos no disponibles en la información proporcionada |
| Parametros totales | 3B (heredados del modelo base nvidia/GR00T-N1.5-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gr00t-n1.5-base-model-terms (license: other) |
| Formato de pesos | safetensors |
| Modelo base | nvidia/GR00T-N1.5-3B |
| Pipeline | robotics |
| Tamaño del repositorio | 30,3 GB |
| Tareas incluidas | straw, banana_basket, chilgyo, air_fryer |

## Arquitectura y entrenamiento

Cada estudiante es un fine-tune de GR00T N1.5-3B, un modelo vision-language-action de NVIDIA. La información disponible no detalla la arquitectura interna del modelo base (composición de torre visual, lingüística y cabeza de acción), por lo que no se puede confirmar aquí si emplea transformer denso, MoE o atención lineal. Lo que sí está documentado es el esquema de entrenamiento del bucle real-to-sim-to-real.

La ronda 0 se entrena durante 30k pasos desde nvidia/GR00T-N1.5-3B sobre 1200 demostraciones verificadas del profesor en el simulador Sim R0, compartidas por los brazos de cada tarea. Cada ronda posterior añade 30k pasos desde la ronda anterior del mismo brazo, con batch 64 y learning rate 1e-4. Los datos de la ronda k >= 1 son 1200 demostraciones generadas en el simulador revisado de esa ronda: las escenas de la ronda 0 resueltas de nuevo más las recuperaciones desde donde falló el estudiante (30 nuevas por ronda, acumulativas). Una ronda cuyo profesor no supera su puerta de validación no entrena nada y no genera carpeta. El fichero `student.json` lista los ficheros de datos de cada ronda, y `model/groot15_spec.json` define el layout de cámaras, estado y acción.

## Capacidades

- Manipulación robótica visuomotora: políticas entrenadas para tareas de picking y colocación (straw, banana_basket, chilgyo, air_fryer) a partir de observaciones de cámara y estado del robot.
- Control por imitación: cada estudiante reproduce comportamientos aprendidos de demostraciones del profesor en simulador.
- Entrada multimodal: observaciones visuales (cámara de muñeca y otras, según `groot15_spec.json`) más estado del robot; salida de acciones.
- Aprendizaje iterativo por rondas: los pesos de cada ronda incorporan recuperaciones de fallos del estudiante anterior.
- Evaluación sim2sim: el conjunto D permite medir éxito en un mundo proxy con protocolo reproducible.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento.

## Casos de uso

- Investigación en real-to-sim-to-real: usar los pesos de cada ronda para estudiar cómo evoluciona el éxito al revisar el simulador y el profesor, comparando rondas 0 a 3 por tarea.
- Generación de datos sintéticos para robótica: reutilizar el esquema de 1200 demostraciones por ronda y el profesor con puerta de validación para escalar datasets de manipulación sin teleoperación adicional.
- Benchmarking de políticas VLA: el conjunto D de 96 escenas retenidas en el mundo proxy sirve como test reproducible para comparar fine-tunes de GR00T N1.5.
- Estudio de memorización frente a generalización: el experimento coloca objetos y objetivo ampliamente por escena contra un estudiante que memoriza un único layout, lo que permite analizar robustez posicional.
- Transferencia a robot real: los pesos pueden servir de inicialización para un despliegue posterior en hardware, siempre que se valide fuera del proxy.
- Análisis de fallos y recuperación: las recuperaciones acumulativas por ronda permiten estudiar qué tipos de error del estudiante requieren más datos correctivos.
- Reproducción de experimentos: los ficheros `student.json` y `groot15_spec.json` permiten reconstruir el pipeline de entrenamiento y evaluación.

## Benchmarks y rendimiento

Resultados del conjunto D (96 escenas retenidas, mundo proxy, sim2sim; no son resultados en robot real). Una semilla por brazo; diferencias menores de unas 12 escenas están dentro del ruido.

| Experimento | Tarea | Brazo | Ronda | Set D (proxy) | Pesos |
|---|---|---|---|---|---|
| 261202_diverse | straw | todos los brazos | r0 | 3/96 | straw/r0/model |
| 261202_diverse | banana_basket | todos los brazos | r0 | 40/96 | banana_basket/r0/model |
| 261202_diverse | chilgyo | todos los brazos | r0 | 8/96 | chilgyo/r0/model |
| 261202_diverse | air_fryer | todos los brazos | r0 | 50/96 | air_fryer/r0/model |

No se han publicado en la información disponible resultados de rondas posteriores a r0 ni de benchmarks estándar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 3B parámetros en safetensors, la inferencia en precisión completa requiere del orden de 6 GB solo para pesos, más memoria para el codificador visual y buffers de acción. La cifra exacta no está documentada.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del modelo base, cabría esperar GPUs de 16 GB o más, pero no se confirma.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas de 24 GB (RTX 3090/4090) en precisión reducida, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: no documentadas para este repositorio; al ser un fine-tune de GR00T N1.5, habría que consultar el repositorio del modelo base para el stack soportado (no disponible aquí).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| r2s-diverse-students | 3B (base GR00T N1.5) | no disponible | gr00t-n1.5-base-model-terms | Hugging Face |
| nvidia/GR00T-N1.5-3B | 3B | no disponible | gr00t-n1.5-base-model-terms | Hugging Face |
| Otros fine-tunes de GR00T N1.5 | 3B | no disponible | según autor | no disponible en la información |

No se dispone de datos de rendimiento comparables con otras políticas VLA en la información proporcionada.

## Limitaciones y advertencias

- Los resultados del conjunto D son en mundo proxy (sim2sim) y no en robot real; no deben presentarse como evidencia de éxito en hardware físico.
- Una sola semilla por brazo: diferencias de menos de unas 12 escenas sobre 96 están dentro del ruido estadístico.
- Sesgos conocidos: no documentados; al entrenarse sobre demostraciones de un profesor en simulador, puede heredar sesgos del simulador y del profesor.
- Riesgo de alucinación o de acciones erróneas fuera de la distribución de escenas del simulador; el experimento se diseñó precisamente contra un estudiante que memoriza un layout.
- Limitaciones de idioma: el modelo es de acción robótica; no se documentan capacidades lingüísticas.
- Restricciones de licencia: hereda los términos de gr00t-n1.5-base-model-terms; es necesario revisar el enlace de licencia del modelo base antes de cualquier uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria.
- Rondas cuyo profesor no supera la puerta de validación no generan pesos; algunas carpetas pueden faltar.
- Fecha de creación indicada como 2026-12-03, posterior a la fecha habitual de consulta; conviene verificar la integridad del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rooty2020/r2s-diverse-students
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.5-3B
- Licencia (términos del modelo base): https://huggingface.co/nvidia/GR00T-N1.5-3B
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
