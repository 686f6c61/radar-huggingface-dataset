# nmnijilkhan/deskbud-mind

## Resumen

Deskbud Mind es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-2B, desarrollado por nmnijilkhan como el componente de inteligencia del asistente de escritorio open source Deskbud para Windows. El modelo está diseñado para ejecutarse completamente en local a través de llama.cpp sobre CPU, ocupando aproximadamente 1,3 GB de memoria, sin enviar datos del usuario fuera del equipo. Su propósito es interpretar el contexto completo del escritorio (ventana activa, pestañas abiertas, botones visibles, historial de conversación y notas aprendidas) y responder con comandos estructurados que la aplicación ejecuta.

Con 1.881.825.088 parámetros totales y una ventana de contexto configurada en 4.096 tokens, el modelo se distribuye en formato GGUF cuantizado a Q4_K_M (1,29 GB) y se acompaña de un proyector de visión F16 heredado sin cambios del modelo base. La relevancia actual reside en su enfoque: un modelo pequeño, especializado y con licencia Apache-2.0 que demuestra que tareas de automatización de escritorio y asistencia de escritura pueden resolverse en local con hardware modesto, priorizando privacidad y control determinista sobre la generación abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B, ajustado con LoRA y fusionado) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (configuración de referencia con llama-server) |
| Tipos de cuantizacion | Q4_K_M (4 bits), proyector de visión F16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (Apache-2.0) y se ajusta mediante LoRA con rango 128, alpha 128, aplicado a todas las capas lineales, durante 1 época con tasa de aprendizaje 2e-4. Se emplea la plantilla de chat propia del modelo base con el modo de razonamiento desactivado (etiquetas think deshabilitadas). Posteriormente, los adaptadores se fusionan en los pesos, se convierte a GGUF y se cuantiza a Q4_K_M con llama.cpp. El proyector de visión no se modifica y procede de unsloth/Qwen3.5-2B-GGUF.

Los datos de entrenamiento no incluyen voz, pantallas ni texto de usuarios reales. Las situaciones de tareas de PC se generan a partir de patrones escritos a mano; las preguntas sobre contenido en pantalla combinan páginas de práctica generadas con preguntas y párrafos de SQuAD 2.0 (CC BY-SA 4.0); y los ejemplos de escritura los produce un modelo maestro más grande, Qwen3-14B (AWQ, Apache-2.0), sobre textos inventados, descartando respuestas que copiaban el texto, omitían hechos, añadían preámbulos o incumplían la longitud. El entrenamiento se realizó en GPUs gratuitas de Kaggle (2× T4).

## Capacidades

- Generación de comandos estructurados para controlar el PC a partir del contexto del escritorio, con pasos separados por líneas en formato `accion | clave=valor` (por ejemplo, `tab_close | app=brave | q=gmail`).
- Interpretación de contexto amplio: ventana activa, ventanas y pestañas abiertas, botones visibles, últimas interacciones, notas previas y transcripciones de voz (incluso con errores).
- Asistencia de escritura sobre texto seleccionado: corregir, reformular, hacer más cortés, acortar, explicar, resumir o instrucciones libres del usuario.
- Lectura de imágenes mediante el proyector de visión del modelo base, orientada a ordenar y buscar archivos por contenido.
- Modo conversacional con plantilla de chat de Qwen y razonamiento desactivado por defecto.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Automatización de tareas de escritorio en Windows: el modelo recibe el estado del escritorio y devuelve comandos que Deskbud valida y ejecuta, lo que permite cerrar pestañas, abrir aplicaciones o navegar sin que el usuario escriba instrucciones técnicas.
- Asistencia de escritura integrada: al seleccionar texto en cualquier aplicación, el modelo aplica correcciones, reformulaciones o resúmenes con instrucciones en lenguaje natural, aprovechando su ajuste específico en tareas de edición.
- Búsqueda y organización de archivos por contenido visual: el proyector de visión permite clasificar imágenes y documentos escaneados, extrayendo texto y agrupando por temática.
- Asistente por voz en local: combinado con un modelo de reconocimiento de voz, el modelo tolera transcripciones imprecisas y responde con acciones concretas, manteniendo todo el procesamiento en el equipo.
- Preguntas sobre el contenido en pantalla: el ajuste con SQuAD 2.0 y páginas de práctica permite responder consultas sobre texto visible en documentos o páginas web sin salir del entorno local.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en CPU con 1,3 GB de memoria y sin conexión, encaja en equipos corporativos o personales donde no se permite enviar datos a servicios en la nube.
- Prototipado de agentes deterministas: su salida estructurada por líneas facilita la integración en pipelines donde cada acción se valida antes de ejecutarse, útil para experimentar con agentes de escritorio controlados.

## Benchmarks y rendimiento

El autor publica una evaluación cualitativa sobre situaciones retenidas escritas a mano y juicios ciegos de escritura, comparando con Qwen3.5-4B sin ajuste y con ejemplos en el prompt, en una ronda anterior (ronda 8) con la misma base y receta:

| Tarea | Deskbud Mind (ronda 8) | Qwen3.5-4B (few-shot) |
|---|---|---|
| Tareas de PC | Por delante en todos los tipos de situación probados | Por detrás |
| Escritura (juicios ciegos) | 52 de 66 | 58 de 66 |
| Velocidad | Aproximadamente 3× más rápido | Referencia |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El propio autor advierte que las situaciones de prueba se escribieron igual que las de entrenamiento (inventadas), por lo que el rendimiento en uso real será inferior.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,3 GB en CPU con la cuantización Q4_K_M (1,29 GB de pesos) más el proyector de visión F16.
- GPU recomendadas: no requiere GPU; el caso de uso principal es ejecución en CPU. Para el ajuste se usaron 2× T4.
- Cabe en cualquier GPU de consumo con más de 2 GB de VRAM, aunque el diseño apunta a inferencia en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-server -m deskbud-mind-r9-Q4_K_M.gguf --mmproj deskbud-mind-mmproj-F16.gguf -c 4096`, con `"chat_template_kwargs": {"enable_thinking": false}` en cada petición. Compatible con endpoints de la API de Hugging Face.
- Latencia y throughput: no disponibles de forma numérica; el autor indica que es aproximadamente 3× más rápido que Qwen3.5-4B en las pruebas de escritura.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deskbud Mind | 1.881.825.088 | 4.096 tokens (configuración de referencia) | Asistente de escritorio especializado, GGUF | Apache-2.0 | Hugging Face (nmnijilkhan/deskbud-mind) |
| Qwen3.5-2B (base) | ~2B | No disponible en la información | Modelo generalista con visión | Apache-2.0 | Hugging Face (Qwen/Qwen3.5-2B) |
| Qwen3.5-4B | ~4B | No disponible en la información | Modelo generalista | No disponible en la información | Referenciado en la evaluación del autor |

El modelo se posiciona como una alternativa especializada frente al modelo base y a variantes más grandes: pierde generalidad y capacidades de chat abierto, pero gana en precisión para tareas de escritorio y en velocidad de inferencia (aproximadamente 3× frente al 4B).

## Limitaciones y advertencias

- Al ser un modelo de 2B, comete errores de interpretación y puede equivocarse con seguridad; Deskbud solo actúa de forma autónoma cuando está seguro y siempre pregunta antes de acciones destructivas, de envío, de pago o de apagado.
- La lectura de dígitos en imágenes es menos fiable que la de texto: en una prueba, el número de vuelo "SK 482" se leyó como "SK42".
- Solo inglés; las situaciones de entrenamiento son inventadas, por lo que aplicaciones o formulaciones poco habituales rinden peor.
- Riesgo de inyección de instrucciones: el texto de páginas web y documentos que lee puede intentar darle órdenes; la aplicación protege las acciones en código, no confiando en el modelo.
- No es un modelo de chat general ni de conocimiento: fue entrenado solo para estas tareas y puede responder mal a preguntas ajenas.
- La evaluación se realizó sobre situaciones inventadas similares a las de entrenamiento, por lo que el rendimiento en uso real será inferior.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento incluyen texto de SQuAD 2.0 bajo CC BY-SA 4.0, cuyos términos de atribución deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/nmnijilkhan/deskbud-mind
- Repositorio Deskbud: https://github.com/nijil71/Deskbud
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Proyector de visión de origen: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Dataset SQuAD 2.0: https://huggingface.co/datasets/rajpurkar/squad_v2
- Modelo maestro Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
