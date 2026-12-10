# nvidia/Cosmos3-Nano-Sim-Bimanual

## Resumen

Cosmos3-Nano-Sim-Bimanual es un modelo generativo de vídeo desarrollado por NVIDIA dentro de la familia Cosmos3, orientado a la simulación interactiva de entornos para IA física. Se trata de un checkpoint post-entrenado y destilado de forma causal a partir de Cosmos3-Nano, especializado en simular cómo evoluciona una escena ante las acciones de un robot bimanual, incluyendo navegación de cámara y manipulación dentro de una misma secuencia de acciones. Con 15.173.136.576 parámetros reales en safetensors (16B reportados por el autor), arquitectura Transformer con Mixture-of-Transformers (MoT) y salida de vídeo a 480p y 30 fps, el modelo genera vídeo en pequeños fragmentos de fotogramas latentes condicionados por historial cacheado y por las acciones entrantes.

El problema que resuelve es la necesidad de entornos simulados realistas y controlables para robótica: evaluación y verificación de políticas, entrenamiento por refuerzo y generación de datos de demostración sintéticos sin teleoperación, cuando las entradas de control las proporciona un modelo de política como un VLA o un world-action model. Es relevante ahora porque permite cerrar el bucle entre política y simulación con control intercalado de cámara y brazos, manteniendo continuidad de escena ante cambios de punto de vista.

La licencia es OpenMDW1.1 y el autor declara que el modelo está listo para uso comercial y no comercial. El repo ocupa 31,8 GB y se distribuye en formato safetensors con la librería `cosmos`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Transformers (MoT) |
| Parametros totales | 15.173.136.576 (safetensors); 16B reportados por el autor |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de texto opcional para descripción de escena) |
| Licencia | OpenMDW1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors |
| Entrada | Imagen inicial (JPG, PNG, JPEG, WebP), acciones de robot en JSON con forma (T, D), trayectorias de cámara (p. ej. representación 9D), texto opcional |
| Salida | Vídeo MP4 o flujo de fotogramas, 480p, 30 fps |
| Embodiment soportado | AgiBot |
| Librería | cosmos |
| Tamano del repo | 31,8 GB |

## Arquitectura y entrenamiento

El modelo parte de Cosmos3-Nano y se obtiene mediante post-entrenamiento sobre una mezcla de vídeos de manipulación robótica emparejados con acciones de robot y vídeos de navegación de cámara emparejados con trayectorias de cámara, seguido de una destilación causal. La arquitectura es un Transformer con Mixture-of-Transformers, que genera vídeo en pequeños fragmentos de fotogramas latentes condicionados por historial cacheado y por las entradas de control entrantes. Esto permite operar en bucle abierto y cerrado, con control inyectado en cualquier punto del rollout por un modelo de política o por un joystick humano.

La innovación destacable es la capacidad de intercalar manipulación de robot y navegación de cámara en una única secuencia de acciones, manteniendo continuidad de escena ante el movimiento del robot y los cambios de punto de vista. El autor indica que es posible un post-entrenamiento adicional con datos del usuario para adaptar el modelo a otros embodiments y configuraciones de brazos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Simulación interactiva de entornos ante acciones de un robot bimanual, con generación de vídeo a 480p y 30 fps.
- Control intercalado de navegación de cámara y manipulación de brazos o pinzas en una misma secuencia de acciones.
- Operación en bucle abierto y en bucle cerrado, con entradas de control suministradas en cualquier momento del rollout.
- Aceptación de control procedente de modelos de política (VLA, world-action models) o de un joystick humano.
- Generación de vídeo en fragmentos de fotogramas latentes con historial cacheado, lo que habilita rollouts continuos.
- Condicionamiento por imagen inicial y descripción de escena en texto opcional.
- Adaptación a otros embodiments y configuraciones de brazos mediante post-entrenamiento con datos propios.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación y verificación de políticas robóticas: el modelo recibe las acciones propuestas por un VLA y genera el vídeo resultante, permitiendo comparar el comportamiento esperado antes de desplegar en hardware real.
- Entrenamiento por refuerzo en simulación: el bucle cerrado con control inyectado en cualquier paso permite generar rollouts condicionados por la política en entrenamiento, con continuidad de escena ante cambios de cámara.
- Generación de datos de demostración sintéticos sin teleoperación: al aceptar control de un modelo de política, se producen trayectorias de vídeo etiquetadas con acciones para ampliar datasets de manipulación bimanual.
- Validación de cambios de punto de vista: la navegación de cámara intercalada con manipulación permite comprobar la robustez de una política ante movimientos de cámara sin repetir capturas físicas.
- Prototipado de configuraciones de brazos: mediante post-entrenamiento con datos del usuario se adapta el modelo a otras morfologías y se simulan tareas antes de invertir en hardware.
- Análisis de fallos y depuración de políticas: la reproducción en vídeo de la evolución de la escena ante acciones concretas facilita identificar colisiones, agarres fallidos o pérdidas de referencia visual.
- Generación de material audiovisual para documentación técnica de robótica, con escenas controladas y reproducibles a partir de una imagen inicial y una secuencia de acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, un modelo de 15,17B parámetros en safetensors ocupa aproximadamente 30,3 GB en precisión de 16 bits solo para pesos, antes de cachés de activaciones y del estado de vídeo latente.
- GPU recomendadas: el autor indica que los modelos están diseñados y optimizados para ejecutarse en sistemas acelerados por GPU NVIDIA con CUDA; no se detallan modelos concretos (A100, H100, RTX 4090) en la información disponible.
- ¿Cabe en GPU de consumo? No disponible; no se han publicado requisitos mínimos ni configuraciones validadas para GPUs de consumo.
- Opciones de despliegue: librería `cosmos` y Cosmos Framework (https://github.com/NVIDIA/cosmos-framework); no se confirman vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles. El autor aclara que los 30 fps de salida describen la reproducción del vídeo y que el throughput de inferencia se reporta por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Sim-Bimanual | 15,17B (16B reportados) | no disponible | Vídeo 480p, 30 fps, bimanual + cámara | OpenMDW1.1 | Hugging Face, GitHub |
| Cosmos3-Nano (modelo base) | no disponible | no disponible | Vídeo | no disponible | Hugging Face |
| Otros modelos de simulación para IA física | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El único embodiment soportado de forma nativa es AgiBot; otros robots requieren post-entrenamiento con datos propios.
- La salida está limitada a 480p y 30 fps; no se documentan modos de mayor resolución.
- No se especifican sesgos conocidos, pero al ser un modelo entrenado con vídeos de manipulación y navegación, puede reproducir sesgos presentes en esos datos (escenas, objetos, iluminación y morfologías sobrerrepresentadas).
- Riesgo de alucinación visual: al ser un modelo generativo, puede producir evoluciones de escena plausibles pero físicamente incorrectas; no debe usarse como sustituto de validación física sin comprobación.
- No se documentan límites de longitud de contexto ni de duración de rollout; conviene validar la estabilidad de la continuidad de escena en secuencias largas.
- Idiomas soportados no disponibles; el texto de entrada es opcional y su cobertura lingüística no está documentada.
- Licencia OpenMDW1.1: el autor declara uso comercial y no comercial permitido, pero deben revisarse los términos completos en el enlace de licencia antes de un despliegue en producción.
- El modelo está optimizado para hardware NVIDIA con CUDA; el rendimiento en otras plataformas no está documentado.
- No se han publicado benchmarks en la información disponible, por lo que la evaluación de calidad debe hacerse con datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Cosmos3-Nano-Sim-Bimanual
- Colección Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Modelo base Cosmos3-Nano: https://huggingface.co/nvidia/Cosmos3-Nano
- Código: https://github.com/nvidia/cosmos
- Cosmos Framework: https://github.com/NVIDIA/cosmos-framework
- Skill de inferencia: https://github.com/NVIDIA/cosmos/blob/main/skills/cosmos3-inference-simulation-bimanual/SKILL.md
- Skill de post-entrenamiento: https://github.com/NVIDIA/cosmos-framework/blob/main/.agents/skills/cosmos3-post-train-simulation-bimanual/SKILL.md
- Informe técnico: https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/technical-report.pdf
- Sitio web: https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/
- Licencia OpenMDW1.1: https://openmdw.ai/license/1-1/
