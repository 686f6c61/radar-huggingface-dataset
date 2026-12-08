# openroboto-ai/champion

## Resumen

Champion es un checkpoint de política robótica de tipo VLA (vision-language-action) publicado por openroboto-ai. Se trata de un ajuste fino del modelo base `openroboto-ai/lingbot-vla-v2-6b-libero`, derivado a su vez de la familia π0.5 de Physical Intelligence y empaquetado en el formato nativo de OpenPI (JAX/Orbax). El modelo consume una imagen RGB de cámara frontal (y, cuando el evaluador la proporciona, una cámara de muñeca) junto con un estado articular de 9 dimensiones, y produce objetivos articulares absolutos también de 9 dimensiones bajo la configuración `pi05_axis_joint`.

El repositorio tiene un carácter marcadamente efímero: según la propia model card, dejó de actualizarse y su último commit corresponde al campeón de la temporada 5 de una competición de robótica. A partir de ese momento, los snapshots de campeones se publican en repositorios por temporada (`openroboto-ai/champion-sim-<season>`), por lo que este repositorio debe considerarse un artefacto histórico más que una versión mantenida.

Por su naturaleza, no es un modelo de propósito general: no genera texto libre ni resuelve tareas de NLP, sino que implementa una política de control para un robot concreto dentro de un entorno de evaluación concreto. Su relevancia es, por tanto, acotada a investigación en manipulación robótica y a la reproducibilidad de resultados de dicha competición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (config `pi05_axis_joint`), checkpoint JAX/Orbax de OpenPI |
| Parametros totales | no disponible (el nombre del modelo base sugiere ~6B, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos nativos en Orbax, no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | no disponible |
| Licencia | `other` con `license_name: gemma`; pesos sujetos a los Gemma Terms of Use, código bajo licencia OpenPI |
| Formato de pesos | JAX/Orbax (`params/`, `assets/`), safetensors como tag de librería |
| Entradas | imagen RGB cámara0 (+ cámara de muñeca opcional) + estado articular 9D |
| Salidas | objetivos articulares absolutos 9D |
| Tamano del repositorio | 0,1 GB |
| Libreria declarada | transformers |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de identificarla como π0.5 con la configuración `pi05_axis_joint` dentro del ecosistema OpenPI. π0.5 es la línea de modelos vision-language-action de Physical Intelligence, que combina un backbone de visión-lenguaje con un experto de acción; el checkpoint se distribuye en el formato nativo JAX/Orbax que emplea OpenPI, con directorios `params/` y `assets/`.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o ajuste por imitación supervisada. El modelo base (`lingbot-vla-v2-6b-libero`) sugiere un ajuste orientado al benchmark LIBERO, pero no se confirma el procedimiento exacto ni los datos empleados para producir este checkpoint concreto. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o mecanismos de atención lineal.

## Capacidades

- Control robótico de manipulación: genera trayectorias de articulaciones absolutas de 9 dimensiones a partir de observaciones visuales y propioceptivas.
- Fusión visio-motora: integra imagen RGB de cámara frontal y, opcionalmente, cámara de muñeca para producir acciones.
- Condicionamiento en estado articular: utiliza el estado de 9 articulaciones como entrada, lo que permite control en bucle cerrado.
- Ejecución de políticas entrenadas para tareas específicas de un entorno simulado o benchmark concreto.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües, modo de razonamiento explícito, visión general, audio ni generación de texto libre.

## Casos de uso

- Reproducción de resultados de competición: cargar el checkpoint en OpenPI con la configuración `pi05_axis_joint` para replicar la política ganadora de la temporada 5 y verificar métricas de éxito en el mismo entorno de evaluación.
- Investigación en VLA: servir como punto de partida o baseline para comparar variantes de políticas vision-language-action sobre el mismo conjunto de tareas.
- Ajuste fino sobre un robot de 9 grados de libertad: al partir de un estado articular 9D y objetivos absolutos, encaja en brazos manipuladores con esa cadena cinemática.
- Evaluación de robustez visio-motora: someter la política a variaciones de iluminación, oclusión o ruido en la cámara de muñeca para medir degradación del éxito.
- Destilación o compresión: usar el checkpoint como profesor para generar trayectorias y entrenar políticas más ligeras desplegables en hardware embebido.
- Estudio de generalización sim-to-real: analizar la transferencia de una política entrenada en simulación antes de aplicarla a un banco físico, siempre que la morfología coincida.
- Docencia en robótica: ilustrar el pipeline completo OpenPI (observación, estado, acción) con un artefacto real y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. El repositorio ocupa 0,1 GB, lo que sugiere que no contiene pesos completos en el formato habitual o que se distribuyen de forma comprimida; no se puede derivar la VRAM necesaria a partir de ese dato.
- GPU recomendadas: no disponibles. Al ser un checkpoint JAX/Orbax, requiere aceleradores compatibles con JAX (GPU NVIDIA con CUDA o TPU); no se documentan modelos concretos.
- GPU de consumo: no confirmado. Si el modelo base ronda los 6B parámetros, cabría en GPUs de 24 GB en precisión reducida, pero es una estimación no verificada.
- Opciones de despliegue: OpenPI (JAX) es el entorno natural; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de acción.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openroboto-ai/champion | VLA π0.5 (JAX/Orbax) | no disponible | no disponible | Gemma Terms of Use | Hugging Face, repo histórico |
| openroboto-ai/lingbot-vla-v2-6b-libero | VLA (modelo base) | ~6B (por el nombre) | no disponible | no disponible | Hugging Face |
| π0.5 (Physical Intelligence) | VLA generalista | no disponible | no disponible | no disponible | Referencia original de la arquitectura |
| openpi (repositorio de código) | Framework | no aplica | no aplica | OpenPI | GitHub |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Repositorio obsoleto: la model card indica explícitamente que ya no se actualiza y que los campeones se publican en repositorios por temporada.
- Especialización extrema: la política está ligada a una morfología de 9 articulaciones y a un entorno de evaluación concreto; no es un modelo de propósito general.
- Licencia restrictiva: los pesos están sujetos a los Gemma Terms of Use, lo que impone condiciones adicionales al uso comercial y a la redistribución; el código OpenPI tiene su propia licencia.
- Idiomas no documentados: no hay información sobre capacidades lingüísticas, y en la práctica no se espera generación de lenguaje.
- Riesgo de fallo fuera de distribución: al no documentarse el dataset de entrenamiento, se desconoce la cobertura de escenarios y la robustez ante cambios de cámara, iluminación o morfología.
- Sin datos de benchmarks ni de hardware: imposible estimar coste de despliegue o rendimiento esperado a partir de la información disponible.
- Posible alucinación de acciones: como toda política neuronal, puede producir comandos articulares plausibles pero incorrectos ante observaciones ambiguas, sin señal de confianza asociada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openroboto-ai/champion
- Organización openroboto-ai: https://huggingface.co/openroboto-ai
- Modelo base: https://huggingface.co/openroboto-ai/lingbot-vla-v2-6b-libero
- Repositorios de campeones por temporada: https://huggingface.co/openroboto-ai/champion-sim-<season>
