# TUM-AVS/VOLA

## Resumen

VOLA (VLM-based Open-world driving by semantic Attribute prediction) es un modelo de percepción para conducción autónoma desarrollado por el grupo TUM-AVS de la Universidad Técnica de Múnich. En lugar de segmentar la escena por categorías de objetos, VOLA predice atributos densos por píxel directamente relevantes para la acción: una escala ordenada de 7 niveles de "drivability" (si se puede circular sobre esa región) y 5 niveles de "vulnerability" (gravedad de una colisión con esa región). El objetivo es manejar el mundo abierto: un colchón caído, un ciervo o cualquier objeto fuera del vocabulario de entrenamiento.

Técnicamente, VOLA reutiliza los estados ocultos de los tokens de imagen de un VLM Qwen3.5 como representación semántica espacial y los pasa por un decodificador ligero con conciencia de bordes que produce mapas de atributos a resolución completa. No requiere generación autoregresiva de texto ni un modelo de máscaras externo como SAM. Se entrena con etiquetas densas generadas en el simulador CARLA y se evalúa en escenas reales y ante obstáculos novedosos. El repositorio ocupa 2,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (Qwen3.5) con decodificador ligero boundary-aware sobre tokens de imagen |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (.pt), checkpoint principal en 00_main_model/vola.pt |

## Arquitectura y entrenamiento

VOLA se apoya en un VLM Qwen3.5 del que lee directamente los estados ocultos de los tokens de imagen como representación semántica espacial. Sobre esa rejilla de tokens, relativamente gruesa, aplica un decodificador ligero con conciencia de bordes que la convierte en mapas de atributos densos a resolución completa. El diseño evita dos costes típicos: no hay generación autoregresiva de texto (lo que reduce latencia) y no se depende de un modelo de segmentación externo como SAM.

El entrenamiento utiliza etiquetas densas de atributos construidas en el simulador CARLA, con dos atributos ordenados: drivability de 7 rangos y vulnerability de 5 rangos. La evaluación incluye transferencia a escenas reales y a obstáculos novedosos nunca vistos en entrenamiento. Se compara con segmentadores solo de visión entrenados con los mismos atributos y con segmentadores VLM guiados por prompt. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Predicción densa por píxel de atributos orientados a la acción: drivability (7 rangos) y vulnerability (5 rangos).
- Segmentación semántica de mundo abierto: transfiere a objetos fuera del vocabulario de entrenamiento (anomalías, obstáculos novedosos).
- Transferencia de simulación (CARLA) a escenas reales.
- Percepción sin generación autoregresiva de texto, lo que reduce la latencia frente a VLM prompteados.
- No requiere modelo de máscaras externo (SAM u similar).
- No se documentan capacidades de tool calling, agentes, multilingüismo ni modos de razonamiento en la información disponible.

## Casos de uso

- Percepción de mundo abierto en conducción autónoma: el modelo etiqueta cada píxel según cómo debe afectar al movimiento (si es transitable y cuán peligroso es), lo que permite al planificador reaccionar ante objetos no vistos en entrenamiento sin necesidad de reconocer su categoría.
- Detección de anomalías en carretera: al predecir vulnerabilidad por región, el sistema puede priorizar la atención sobre objetos con alta severidad potencial (por ejemplo, un ciervo o un colchón caído) aunque no aparezcan en el vocabulario de un detector clásico.
- Evaluación de riesgo de colisión a nivel de píxel: los mapas de vulnerabilidad de 5 rangos sirven como señal densa para módulos de frenado de emergencia o cálculo de trayectorias seguras.
- Segmentación densa en pipelines de simulación: al entrenarse en CARLA y transferir a escenas reales, es útil para generar etiquetas de atributos en nuevos entornos simulados y validar políticas de conducción.
- Investigación en representaciones de VLM: el modelo demuestra que los tokens de imagen de un VLM contienen señales semánticas útiles para tareas de percepción densa, por lo que sirve como base para experimentos de reutilización de features de VLM.
- Prototipado de sistemas de percepción sin SAM: al no depender de un modelo de máscaras externo, simplifica el despliegue en entornos con restricciones de cómputo o de latencia.
- Benchmark de transferencia sim-to-real: puede emplearse como referencia para medir la capacidad de generalización de modelos de percepción ante obstáculos novedosos.

## Benchmarks y rendimiento

| Metrica | VOLA | Mejor baseline vision-only | Mejor baseline VLM prompteado |
|---|---|---|---|
| Mean vulnerability-rank recall | 69,4 % | 57,1 % | 53,9 % |

Los datos disponibles indican que VOLA iguala a segmentadores solo de visión en categorías familiares y mejora la transferencia a anomalías reales de mundo abierto. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a esta tarea de percepción densa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 2,1 GB, lo que sugiere que el checkpoint cabe en GPUs de consumo, pero no se confirma el tamaño del VLM Qwen3.5 subyacente.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repo (2,1 GB) es compatible con GPUs de gama media-alta, pero depende del VLM base.
- Opciones de despliegue: no disponible (el checkpoint es PyTorch .pt; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible; el diseño evita generación autoregresiva de texto, lo que previsiblemente reduce la latencia frente a VLM prompteados, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| VOLA (TUM-AVS) | VLM + decodificador denso | Atributos de acción por píxel (drivability, vulnerability) | Apache 2.0 | Hugging Face |
| Segmentadores vision-only entrenados con los mismos atributos | Segmentación densa | Etiquetas de atributos sin VLM | no disponible | Baseline del paper |
| Segmentadores VLM prompteados | VLM con prompt | Segmentación guiada por prompt textual | no disponible | Baseline del paper |

No se dispone de datos detallados de parámetros, contexto ni licencias de los baselines comparados en la información proporcionada.

## Limitaciones y advertencias

- Entrenado principalmente con etiquetas densas generadas en CARLA; la transferencia a escenas reales se evalúa, pero el dominio de entrenamiento es simulado.
- No se documentan sesgos conocidos ni evaluación multilingüe o multicultural.
- Riesgo de alucinación en la predicción de atributos ante escenas muy alejadas de la distribución de entrenamiento; no se cuantifica.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar las condiciones del VLM base Qwen3.5 subyacente, cuyos términos no se detallan en la información disponible.
- El modelo está orientado a percepción densa de atributos de conducción; no es un modelo de propósito general y no se documentan capacidades de texto, código o agentes.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar su despliegue en producción sin pruebas adicionales.
- El número de descargas y likes es 0 en el momento de la consulta, lo que indica un modelo recién publicado y sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/TUM-AVS/VOLA
- Paper arXiv: https://arxiv.org/abs/2608.11777v1
- Repositorio GitHub: https://github.com/TUM-AVS/VOLA
- Checkpoint principal: https://huggingface.co/TUM-AVS/VOLA/resolve/main/00_main_model/vola.pt?download=true
