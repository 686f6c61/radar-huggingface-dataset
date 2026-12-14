# VivekSai07/xvla-franka-vla-inputs-m3-box-101520

## Resumen

X-VLA (force/torque state + target box overlay) es un checkpoint de política visomotora-lenguaje-acción (VLA) para robótica manipulativa, publicado por el usuario VivekSai07 en Hugging Face bajo la librería LeRobot. Se trata de la variante M3 de un programa de investigación sobre entradas VLA, entrenada sobre 540 episodios sellados del dataset props-P2 con un robot Franka Panda en el simulador robosuite. El modelo recibe como entrada las imágenes de dos cámaras, el estado de fuerza/par (force-torque) y una caja objetivo dibujada sobre las imágenes, y produce acciones de control.

El checkpoint seleccionado corresponde al paso 101.520 de un entrenamiento de 126.900 actualizaciones, con 879.738.545 parámetros totales y un repositorio de 3,5 GB en formato safetensors. Su relevancia es acotada: es un artefacto de archivo para reproducir un experimento concreto de generalización (brazo A3), no un modelo de propósito general. La model card advierte explícitamente que es solo simulación, con una única semilla, y que no constituye una afirmación sobre robots reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | X-VLA (visión-lenguaje-acción), política LeRobot; detalles internos no disponibles |
| Parametros totales | 879.738.545 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | other (licencias upstream aplicables: modelo base y assets del simulador) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un checkpoint de la familia X-VLA implementado en LeRobot, orientado a control robótico de manipulación con un brazo Franka Panda en robosuite. La model card no detalla la arquitectura interna (backbone visual, codificador de lenguaje, cabeza de acciones), por lo que no se dispone de información sobre capas, atención o mecanismo de fusión multimodal. Las entradas del pipeline incluyen dos imágenes de cámara, estado de fuerza/par añadido al estado del robot y una caja objetivo renderizada sobre ambas imágenes a partir de geometría privilegiada de la escena.

El entrenamiento se realizó sobre 540 episodios sellados del dataset franka-panda-props-p2-540 durante 126.900 actualizaciones, con el paso 101.520 seleccionado como checkpoint final. No se especifican el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es la combinación de estado force-torque con una superposición visual de la caja objetivo; en el programa de generalización, esta variante (brazo A3) obtiene 571/573 = 99,65 % en el nivel de comparación de M0, frente al 91,3 % de A2. La run M3b (brazo A5) sustituye la caja privilegiada por un detector sobre esta política congelada.

## Capacidades

- Generación de acciones de control para manipulación robótica en simulación (robosuite, Franka Panda).
- Procesamiento multimodal: dos cámaras, estado force-torque y superposición de caja objetivo.
- Condicionamiento por objetivo visual (target box overlay) para tareas de tipo "colocar en contenedor".
- Integración con el ecosistema LeRobot para carga y evaluación de políticas.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo más allá del inglés en las etiquetas.

## Casos de uso

- Reproducción de experimentos de generalización: cargar el checkpoint en LeRobot y evaluar el brazo A3 sobre el nivel de comparación de M0 para verificar el 99,65 % reportado.
- Investigación en políticas VLA con estado force-torque: usar el modelo como línea base para estudiar el efecto de añadir fuerza/par al estado del robot en tareas de manipulación.
- Estudio de superposición visual de objetivos: comparar el rendimiento con caja objetivo privilegiada frente a la variante M3b con detector, para medir la brecha entre geometría privilegiada y percepción.
- Desarrollo de pipelines de evaluación en simulación: integrar el checkpoint en robosuite para generar trayectorias y métricas de éxito en tareas de colocación en contenedor.
- Experimentos de destilación o fine-tuning: partir de los pesos safetensors para adaptar la política a nuevas tareas o entornos simulados.
- Análisis de robustez de políticas VLA: evaluar sensibilidad a variaciones de cámara, estado force-torque o renderizado de la caja objetivo en un entorno controlado.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de éxito (nivel de comparación M0) | 571/573 = 99,65 % | Brazo A3 (este checkpoint) |
| Tasa de éxito (nivel de comparación M0) | 91,3 % | Brazo A2 (referencia del programa) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 879,7 M de parámetros en safetensors, una estimación en fp32 ronda los 3,5 GB de pesos, y en fp16/bf16 aproximadamente 1,8 GB, más overhead de activaciones y del simulador.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090), aunque la evaluación requiere además ejecutar robosuite.
- Cabe en consumer GPU: previsiblemente sí, según el tamaño de pesos; no confirmado por el autor.
- Opciones de despliegue: LeRobot (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-VLA M3 (este checkpoint) | 879,7 M | no disponible | 99,65 % en nivel M0 (simulación) | other | Hugging Face (VivekSai07) |
| X-VLA A2 (referencia del programa) | no disponible | no disponible | 91,3 % en nivel M0 | no disponible | no disponible |
| X-VLA M3b / A5 (con detector) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos VLA comparables (por ejemplo, familias OpenVLA o RT-2) en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente que no constituye una afirmación sobre robots reales.
- Una única semilla: los resultados no tienen validación estadística más allá de esa ejecución.
- La caja objetivo se dibuja con geometría privilegiada de la escena en evaluación; no es una entrada disponible en un despliegue real sin el detector de la variante M3b.
- Licencia "other": aplican las licencias upstream del modelo base y de los assets del simulador; es necesario revisarlas antes de cualquier uso comercial.
- Idioma limitado a inglés en las etiquetas; no hay evidencia de capacidades multilingües.
- No hay punto de entrada de re-evaluación incluido en el bundle; el pipeline de entradas (constantes de fuerza, renderizado de caja) reside en el repositorio de investigación, no en el repositorio de Hugging Face.
- Riesgo de alucinación no aplicable en el sentido habitual de generación de texto, pero sí existe riesgo de generalización deficiente fuera de la distribución de entrenamiento (props-P2, robosuite, Franka Panda).
- Sin descargas ni likes en el momento de la consulta; el modelo es un artefacto de archivo con soporte comunitario mínimo.

## Enlaces

- Hugging Face: https://huggingface.co/VivekSai07/xvla-franka-vla-inputs-m3-box-101520
- Dataset de entrenamiento: https://huggingface.co/datasets/VivekSai07/franka-panda-props-p2-540
