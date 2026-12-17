# rooty2020/r2s-diverse-students

## Resumen

`rooty2020/r2s-diverse-students` es un repositorio de politicas robóticas (modelos VLA, vision-language-action) obtenidas mediante un bucle real-to-sim-to-real. Parte de `nvidia/GR00T-N1.5-3B`, un modelo de 3.000 millones de parámetros de NVIDIA, y lo ajusta de forma iterativa: una demostración teleoperada real se convierte en un simulador, un programa "profesor" genera demostraciones en ese simulador y un estudiante VLA se entrena con ellas; cada ronda revisa simulador y profesor y continúa el entrenamiento del estudiante.

El repositorio no contiene un unico modelo, sino todos los estudiantes finalizados de varias rondas y brazos experimentales (variantes del harness de entrenamiento) para cinco tareas: `straw`, `banana_basket`, `chilgyo`, `towel` y `air_fryer`. Cada ronda añade 30.000 pasos de ajuste fino (batch 64, lr 1e-4) sobre 1.200 demostraciones generadas por el profesor, con 30 escenas de recuperación nuevas por ronda.

Su relevancia es metodológica: documenta de forma trazable cómo un VLA preentrenado mejora al iterar sobre simuladores construidos a partir de muy pocos datos reales, e incluye evaluaciones por escena en un mundo proxy (Set D, 96 escenas retenidas). El tamaño del repositorio (136,5 GB) refleja que almacena los pesos de todas las rondas y brazos, no un único checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) derivada de GR00T N1.5; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 3B (heredados de `nvidia/GR00T-N1.5-3B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `gr00t-n1.5-base-model-terms` (licencia "other" del modelo base de NVIDIA) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los estudiantes son ajustes finos de `nvidia/GR00T-N1.5-3B`, un modelo VLA que combina percepción visual y lenguaje con generación de acciones para control robótico. La model card no detalla la arquitectura interna (backbone, mecanismo de atención, tokenizador de acciones), por lo que ese nivel de detalle no está disponible; sí especifica que cada estudiante incluye un `model/groot15_spec.json` con el layout de cámaras, estado y acciones.

El entrenamiento sigue un esquema iterativo por rondas. La ronda 0 entrena 30.000 pasos desde el modelo base sobre 1.200 demostraciones verificadas del profesor en el simulador inicial (Sim R0). Cada ronda posterior parte del checkpoint de la ronda anterior del mismo brazo y añade 30.000 pasos con 1.200 demostraciones del profesor en el simulador revisado: las escenas de la ronda 0 resueltas de nuevo más recuperaciones desde los estados donde falló el estudiante (30 nuevas por ronda, acumulativas). Una ronda cuyo profesor no supera su puerta de validación no entrena y no genera carpeta. Los brazos experimentales (`ours_gap_deploy_state`, `ours_gap_deploy`, `ours_gap_deploy_jh`) difieren en el harness de evaluación y en cómo el profesor continúa desde el estado de fallo del estudiante.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales y estado del robot (política VLA), no generación de texto general.
- Ejecución de tareas de manipulación específicas: recogida de objetos (`straw`, `banana_basket`, `chilgyo`), manipulación de tela (`towel`) y uso de electrodoméstico (`air_fryer`).
- Generalización a variaciones de posición de objetos y objetivo dentro de escenas simuladas ("placed widely per scene").
- Recuperación de fallos: las rondas posteriores incorporan demostraciones desde los estados donde el estudiante falló.
- Soporte de múltiples cámaras y estado del robot según el spec incluido en cada checkpoint.
- No se documentan capacidades de tool calling, razonamiento multi-paso en texto, multilingüismo ni visión generalista fuera del dominio robótico.

## Casos de uso

- Investigación en real-to-sim-to-real: usar el pipeline documentado para convertir una única demostración teleoperada en un simulador y entrenar políticas VLA sin más datos reales, evaluando la mejora ronda a ronda con el Set D.
- Benchmarking de harnesses de evaluación: comparar los brazos `ours_gap_deploy_state`, `ours_gap_deploy` y `ours_gap_deploy_jh` sobre las mismas tareas y escenas para medir el efecto del ledger de 7 capas y de las sondas de despliegue.
- Punto de partida para ajuste fino en tareas de pick-and-place: cargar el checkpoint de una tarea concreta (por ejemplo `banana_basket/ours_gap_deploy_state/r2/model`, 66/96 en Set D) y continuar el entrenamiento con demostraciones propias.
- Estudio de generalización posicional: el experimento `261202_diverse` coloca objetos y objetivo ampliamente por escena frente a un estudiante que memoriza un único layout, lo que sirve para medir robustez a variaciones de disposición.
- Selección de checkpoints por tarea: la tabla de resultados por ronda permite elegir la ronda con mejor tasa en el proxy (por ejemplo `chilgyo` r3 con 34/96 frente a r0 con 8/96) para transferir a un simulador distinto.
- Docencia y reproducción de experimentos: el repositorio conserva todas las rondas y el `student.json` con los ficheros de datos por ronda, lo que facilita reproducir la curva de aprendizaje de cada brazo.

## Benchmarks y rendimiento

Evaluación en Set D (96 escenas retenidas en un mundo proxy, protocolo sim2sim; no son resultados en robot real; una semilla por brazo y diferencias menores de ~12 escenas están dentro del ruido):

| Tarea | Brazo | Ronda | Set D (proxy) |
|---|---|---|---|
| straw | todos | r0 | 3/96 |
| straw | ours_gap_deploy_state | r1 | 7/96 |
| straw | ours_gap_deploy_state | r2 | 9/96 |
| straw | ours_gap_deploy_state | r3 | 15/96 |
| banana_basket | todos | r0 | 40/96 |
| banana_basket | ours_gap_deploy_state | r1 | 47/96 |
| banana_basket | ours_gap_deploy_state | r2 | 66/96 |
| banana_basket | ours_gap_deploy_state | r3 | 59/96 |
| chilgyo | todos | r0 | 8/96 |
| chilgyo | ours_gap_deploy_state | r1 | 12/96 |
| chilgyo | ours_gap_deploy_state | r2 | 30/96 |
| chilgyo | ours_gap_deploy_state | r3 | 34/96 |
| towel | todos | r0 | 44/96 |
| towel | ours_gap_deploy | r1 | 50/96 |
| air_fryer | todos | r0 | 50/96 |
| air_fryer | ours_gap_deploy_jh | r1 | 42/96 |
| air_fryer | ours_gap_deploy_jh | r2 | 44/96 |
| air_fryer | ours_gap_deploy_jh | r3 | 41/96 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el modelo base tiene 3B parámetros; en fp16 rondaría unos 6 GB de pesos más el estado de activaciones y las cámaras de entrada, pero no hay cifras publicadas para estos checkpoints.
- GPU recomendadas: no disponible. El repositorio ocupa 136,5 GB por almacenar todos los brazos y rondas; cada checkpoint individual es una fracción de ese tamaño.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: no documentadas en la model card; al ser un VLA de robótica, el despliegue típico requiere el stack de inferencia de GR00T N1.5, cuyos detalles no se especifican aquí.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rooty2020/r2s-diverse-students` | 3B (base GR00T N1.5) | no disponible | Set D proxy por tarea y ronda (ver tabla) | gr00t-n1.5-base-model-terms | Hugging Face, 0 descargas |
| `nvidia/GR00T-N1.5-3B` | 3B | no disponible | no disponible aquí | gr00t-n1.5-base-model-terms | Hugging Face (modelo base) |
| Otros VLA de robótica (p. ej. familias OpenVLA, RT-2) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas queda limitada porque la información proporcionada no incluye datos de otros modelos VLA; el único punto de referencia directo es el modelo base de NVIDIA del que derivan estos checkpoints.

## Limitaciones y advertencias

- Los resultados de Set D son de un mundo proxy en protocolo sim2sim y no de robot real; la propia model card lo advierte explícitamente.
- Una sola semilla por brazo y diferencias inferiores a ~12 escenas sobre 96 están dentro del ruido, por lo que las comparaciones entre rondas cercanas no son concluyentes.
- El rendimiento es muy bajo en algunas tareas (`straw` llega a 15/96 en la mejor ronda; `chilgyo` a 34/96), lo que limita su uso directo en producción.
- Cada checkpoint está especializado en una única tarea y brazo; no es un modelo generalista.
- La licencia `gr00t-n1.5-base-model-terms` es "other" y remite a los términos de NVIDIA; deben revisarse antes de cualquier uso comercial.
- El repositorio pesa 136,5 GB y contiene múltiples rondas y brazos; es fácil cargar el checkpoint equivocado si no se consulta `student.json` y la tabla de resultados.
- Riesgo de alucinación y sesgos: no aplica en el sentido de texto generativo, pero sí existe riesgo de sobreajuste al simulador y de fallo ante disposiciones de escena no vistas.
- No se documentan idiomas, cuantizaciones ni requisitos de hardware, lo que dificulta planificar el despliegue sin consultar el repositorio del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rooty2020/r2s-diverse-students
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.5-3B
- Licencia (enlace indicado en la model card): https://huggingface.co/nvidia/GR00T-N1.5-3B
