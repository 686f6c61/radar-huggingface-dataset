# YC58876/smolvla-sort-f500

## Resumen

smolvla-sort-f500 es una política de robótica basada en SmolVLA, publicada por el usuario YC58876 en Hugging Face bajo la librería LeRobot. Se trata de un artefacto de investigación para un curso, entrenado para la fase de transporte de una tarea de clasificación (sort) con un robot simulado SO-101. El modelo parte de un checkpoint del equipo (denominado "B") y se continuó entrenando durante 500 actualizaciones.

La política recibe como entrada imágenes RGB, texto de tarea y propiocepción, y produce 12 objetivos articulares absolutos normalizados (dos brazos, ordenados izquierda y derecha). El repositorio incluye el backbone SmolVLM2, el procesador, el tokenizador, las estadísticas de normalización y la configuración de entrenamiento. El tamaño del repo es de 1,2 GB y el número total de parámetros es de 450.046.176.

Es relevante como ejemplo reproducible de un pipeline VLA (vision-language-action) de código abierto sobre LeRobot, aunque el propio autor advierte de que es un artefacto académico y que el rendimiento en hardware real no se ha medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política VLA sobre backbone SmolVLM2) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo es una política SmolVLA construida sobre un backbone SmolVLM2, que se incluye en el repositorio bajo el directorio `smolvlm2_backbone/`. La entrada combina RGB, texto de tarea y propiocepción; la salida son 12 objetivos articulares absolutos normalizados para dos brazos (izquierda y derecha). La configuración de la política permite cargar el backbone desde una ruta local absoluta con `load_vlm_weights=False` antes de cargar la política completa.

El entrenamiento consistió en continuar 500 actualizaciones desde un checkpoint previo del equipo ("B checkpoint"). No se especifican en la información disponible el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que se trata de un artefacto de investigación de curso y que el rendimiento en hardware no ha sido medido.

## Capacidades

- Generación de acciones robóticas: produce 12 objetivos articulares absolutos normalizados para dos brazos SO-101.
- Fusión multimodal: integra imágenes RGB, instrucción textual de tarea y propiocepción como entradas.
- Control de fase de transporte en una tarea de clasificación simulada.
- Compatible con el ecosistema LeRobot para carga, entrenamiento e inferencia.
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Investigación académica en VLA: reproducir el pipeline de entrenamiento y evaluación de SmolVLA sobre LeRobot usando el checkpoint y la configuración incluidos.
- Clasificación simulada con SO-101: ejecutar la fase de transporte de la tarea de sort en simulación con el controlador híbrido del proyecto (localización RGB, cinemática inversa, protección de agarre y liberación controlada).
- Punto de partida para fine-tuning: usar el checkpoint como base para nuevas tareas de manipulación con el mismo robot y espacio de acciones de 12 dimensiones.
- Validación de pipelines de simulación a realidad: emplear el modelo como referencia antes de trasladar políticas a hardware, verificando calibración de cámara y articulaciones.
- Benchmark de políticas VLA: comparar el rendimiento de SmolVLA frente a otras políticas sobre las mismas layouts de regresión fijas.
- Docencia y formación: ejemplo didáctico de integración de visión, lenguaje y acción en un flujo LeRobot reproducible.

## Benchmarks y rendimiento

El autor reporta que el controlador híbrido completo alcanzó 97/100 en las layouts de regresión fijas en simulación. Este resultado pertenece al controlador combinado (localización RGB, cinemática inversa, protección de agarre y liberación controlada), no exclusivamente a la política neuronal.

| Metrica | Valor |
|---|---|
| Éxito en layouts de regresión fijas (controlador híbrido completo) | 97/100 |
| Rendimiento en hardware real | no medido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo pesa 1,2 GB en safetensors, lo que sugiere que la inferencia en precisión completa puede requerir del orden de 2-3 GB de VRAM, aunque no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del backbone SmolVLM2 es plausible en GPUs de consumo medias, pero no hay datos.
- Opciones de despliegue: LeRobot (librería indicada por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa con alternativas concretas (parámetros, contexto, rendimiento, licencia y disponibilidad de otros modelos VLA). Se indica "no disponible".

## Limitaciones y advertencias

- Artefacto de investigación de curso: el autor advierte explícitamente de que no es un modelo de producción.
- Rendimiento en hardware real no medido; solo hay resultados en simulación.
- El resultado 97/100 corresponde al controlador híbrido completo, no a la política aislada.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas no disponibles: no se especifica el soporte multilingüe.
- Requiere verificar calibración de cámara y articulaciones antes de considerar pruebas en hardware.
- Depende de una implementación local concreta de LeRobot (Track 1 release) y de rutas locales para el backbone; las rutas específicas de máquina fueron eliminadas.
- Riesgo de sobreajuste a las layouts de regresión fijas de simulación; no hay evidencia de generalización fuera de ellas.

## Enlaces

- Hugging Face: https://huggingface.co/YC58876/smolvla-sort-f500
- Repositorio Track 1: https://github.com/Sigma166/EAI_track_1/tree/codex/track1-final-release
