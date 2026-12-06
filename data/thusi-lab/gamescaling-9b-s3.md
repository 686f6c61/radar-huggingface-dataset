# THUSI-Lab/GameScaling-9B-S3

## Resumen

GameScaling-9B-S3 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de Honkai AI de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un fine-tuning por preentrenamiento continuado sobre Qwen/Qwen3.5-9B, orientado a la construcción de agentes encarnados capaces de operar en entornos de videojuego mediante control de teclado y ratón.

El modelo resuelve el problema de la transferencia de agentes visuales generales a mundos virtuales diversos, donde la observación es puramente visual (frames de juego) y la acción se expresa como eventos de teclado y ratón de baja latencia. La familia GameScaling se publica en varios tamaños (0,8B, 2B, 9B y 27B) y en dos etapas de entrenamiento (S1 y S3); esta ficha cubre la variante de 9B en su etapa S3, la más avanzada de esa escala.

Con 9.409.813.744 parámetros reales en safetensors, licencia Apache 2.0 y un repositorio de 18,8 GB, el modelo es relevante ahora porque demuestra que el preentrenamiento continuado sobre datos de juego escala de forma consistente en tamaños medios, y porque su licencia permisiva permite uso comercial en pipelines de agentes y automatización de pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen/Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9,4 mil millones de parámetros con capacidad de procesamiento conjunto de imagen y texto, y se somete a un proceso de preentrenamiento continuado (continued pre-training) sobre datos de interacción en videojuegos. La model card no detalla la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO; la información disponible se limita a la descripción del pipeline (image-text-to-text) y a las etiquetas del repositorio, que indican el uso de datos de agente de juego, agente encarnado y control de teclado y ratón.

La innovación principal que declara el proyecto es el escalado del preentrenamiento continuado en mundos virtuales diversos: la familia GameScaling se entrena en varios entornos de juego para que el agente generalice entre ellos, y se publican variantes S1 y S3 que corresponden a distintas etapas o volúmenes de ese entrenamiento. No se especifican en la información proporcionada detalles sobre atención lineal, decodificación especulativa ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imágenes (frames de juego) y texto.
- Percepción visual de escenas de videojuego para la toma de decisiones del agente.
- Emisión de acciones de control de teclado y ratón (keyboard-mouse), orientada a agentes encarnados.
- Razonamiento multi-paso para planificación de acciones en entornos interactivos.
- Capacidad de agente en mundos virtuales diversos gracias al preentrenamiento continuado multi-juego.
- Soporte de conversación multi-turno (etiqueta conversational en el repositorio).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés (en).

## Casos de uso

- Automatización de pruebas de videojuegos: el modelo puede observar frames del juego y emitir secuencias de teclado y ratón para recorrer rutas, activar menús o reproducir escenarios de prueba de regresión sin intervención manual.
- Agentes de juego autónomos: integrado en un bucle percepción-acción, el modelo interpreta la escena visual y decide la siguiente acción de control, lo que permite prototipar NPCs o bots de asistencia dentro del propio juego.
- Investigación en agentes encarnados: sirve como base para experimentos de generalización entre distintos mundos virtuales, comparando el rendimiento de las variantes S1 y S3 de la familia GameScaling.
- Generación de datos sintéticos de interacción: el modelo puede registrar trayectorias de acciones coherentes con la escena para alimentar posteriores entrenamientos o evaluaciones de otros agentes.
- Asistencia a jugadores: un sistema que recibe capturas de pantalla y sugiere la siguiente acción o ruta, útil en tutoriales interactivos o herramientas de accesibilidad.
- Evaluación de interfaces y UX de juego: el agente puede navegar menús y flujos de UI para detectar bloqueos, errores de disposición o pasos confusos de forma automatizada.
- Moderación y análisis de partidas: al interpretar frames, puede etiquetar comportamientos o describir secuencias de juego para revisiones posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 19-20 GB solo para los pesos, más overhead de activaciones y del codificador visual; se recomienda un mínimo de 24 GB para comodidad.
- VRAM estimada en cuantización de 8 bits: aproximadamente 10-11 GB para pesos, con margen adicional para contexto y visión.
- VRAM estimada en cuantización de 4 bits: aproximadamente 5-6 GB para pesos, aunque la cuantización no está documentada oficialmente para este modelo.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue de alta concurrencia; RTX 4090 (24 GB) para FP16 en instancia única; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB en FP16 y en tarjetas de 12-16 GB con cuantización, siempre que se valide el soporte multimodal.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con endpoints; vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-9B-S3 | 9,4B | no disponible | Agente encarnado multimodal en videojuegos | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Modelo multimodal general | no disponible | Hugging Face |
| GameScaling-2B-S3 | ~2B | no disponible | Agente encarnado multimodal (misma familia) | Apache 2.0 | Hugging Face |
| GameScaling-27B-S1 | ~27B | no disponible | Agente encarnado multimodal (misma familia) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre estas variantes.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Al ser un fine-tuning especializado en videojuegos, su rendimiento en tareas generales de texto puede degradarse respecto al modelo base Qwen/Qwen3.5-9B.
- Riesgo de alucinación en la descripción de escenas visuales y en la planificación de acciones cuando la observación es ambigua o el entorno difiere de los juegos vistos en entrenamiento.
- No se documentan sesgos conocidos, pero al entrenarse sobre datos de juego puede heredar sesgos de los títulos y comunidades utilizados.
- La longitud de contexto no está publicada, lo que dificulta planificar tareas que requieran historiales largos de frames o interacciones.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base Qwen/Qwen3.5-9B antes de desplegarlo en producción.
- No hay información sobre cuantizaciones validadas ni sobre soporte en motores de inferencia de alto rendimiento, lo que puede limitar el despliegue a gran escala.
- El uso como agente de control real de teclado y ratón requiere medidas de seguridad y supervisión para evitar acciones no deseadas en entornos de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variantes de la familia: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1, https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3, https://huggingface.co/THUSI-Lab/GameScaling-2B-S1, https://huggingface.co/THUSI-Lab/GameScaling-2B-S3, https://huggingface.co/THUSI-Lab/GameScaling-9B-S1, https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Papers adicionales citados en los tags: arxiv:2611.30771, arxiv:2605.09965, arxiv:2611.18397
