# Shivale/gemma-4-E2B-skyfall-coreai

## Resumen

Gemma 4 E2B Skyfall Core AI es un fine-tuning comunitario de `google/gemma-4-E2B-it-qat-mobile-transformers`, orientado a automatización de escritorio en macOS mediante el árbol de accesibilidad. Lo desarrolla el usuario Shivale (no es una publicación oficial de Google) y se distribuye como bundle LiteRT-LM para Core AI, con el decodificador de texto ejecutándose en la Apple Neural Engine.

El modelo resuelve un problema muy concreto: convertir una petición del usuario y el estado de la interfaz (árbol de accesibilidad o captura de pantalla) en una decisión ejecutable —clic, pulsación, escritura, desplazamiento, apertura, respuesta, rechazo o pregunta aclaratoria— dentro del asistente local Skyfall. Todo el procesamiento ocurre en el Mac, sin salida de datos a la nube.

La versión 1.1, publicada junto con la 1.0, añade entrenamiento con capturas de pantalla (la 1.0 solo usaba árboles de accesibilidad) y mejora la precisión en localización de controles sobre imagen. El bundle pesa 3,0 GB y declara 4096 tokens de contexto. La relevancia ahora es que demuestra un pipeline de agentes nativo en NPU con cuantización QAT de 4 bits y datos de reproducir conversacional para no degradar el chat general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4 E2B; decodificador de texto en Apple Neural Engine, visión en GPU, audio en CPU) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | QAT: atención 4 bits; MLP 4 bits en capas 0–14 y 2 bits en capas 15–34; proyecciones por capa 8 bits |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle LiteRT-LM de 15 secciones (`.litertlm`), 3,0 GB; sha256 `e843e31a6697bad728db5e8125efcf5c9b0e9a34a44e49db49f82829293d9232` |

## Arquitectura y entrenamiento

El modelo parte de los pesos QAT móviles de Gemma 4 E2B instruct, cuyo decodificador es numéricamente idéntico al bundle oficial Core AI: atención cuantizada a 4 bits, MLP a 4 bits en la primera mitad de capas y 2 bits en la segunda, y proyecciones por capa a 8 bits. Sobre esa base se aplicó un fine-tune con LoRA consciente de cuantización (rank 16, alpha 32) sobre las capas lineales de atención y MLP del decodificador de texto, según la información disponible.

Los datos de entrenamiento provienen de cuatro conjuntos: `macpaw-research/Screen2AX-Tree`, `macpaw-research/Screen2AX-Task`, `macpaw-research/UPad` y `OpenAssistant/oasst1`. La versión 1.0 se entrenó solo con árboles de accesibilidad; la 1.1 incorpora capturas de pantalla, más práctica con listas y tablas y con peticiones de varios pasos. Para preservar el comportamiento conversacional se mezclan datos de reproducir (*replay*) procedentes de OpenAssistant, lo que mantiene el chat general cerca del modelo base. No se indica número total de tokens ni si hubo RLHF o DPO.

## Capacidades

- Ruteo de acciones de escritorio: clasifica una petición en una de ocho acciones (click, press, type, scroll, open, answer, decline, ask).
- Selección de elemento: devuelve el identificador del nodo del árbol de accesibilidad sobre el que actuar, o `none` cuando ninguno encaja.
- Verificación de pasos: respuestas binarias sí/no sobre el resultado de una acción.
- Seguimiento: genera una línea corta con un nombre de aplicación, teclas a pulsar, texto a escribir o una respuesta.
- Localización en captura de pantalla (modo Point): devuelve la posición de un control descrito por nombre o descripción.
- Evaluación de riesgo: función de segunda opinión sí/no sobre si un paso es peligroso, complementaria a las reglas propias de Skyfall.
- Comprensión de listas y tablas en pantalla y de comandos formulados de forma oral.
- Chat general en inglés, con respuestas conversacionales similares a las del modelo base.
- Capacidades multimodales heredadas del bundle: visión en GPU y audio en CPU (el fine-tune se centra en texto y capturas).
- Ejecución completamente local en Apple Silicon, sin conexión a servicios externos.

## Casos de uso

- Asistente de escritorio que opera aplicaciones: el modelo traduce cada instrucción en una acción sobre el árbol de accesibilidad, con un contexto de 4096 tokens suficiente para la ventana activa y la petición.
- Automatización de aplicaciones sin API: el modo Point permite encontrar controles en capturas cuando la aplicación no expone etiquetas accesibles.
- Automatización de tareas con lista o tabla visible: la versión 1.1 se entrenó específicamente con estos patrones y obtiene 70 de 77 aciertos en preguntas sobre listas y tablas en pantalla.
- Automatizaciones con protección frente a acciones peligrosas: la función de evaluación de riesgo detecta pasos arriesgados (34 de 40) y apenas marca falsos positivos (1 de 40).
- Asistentes de accesibilidad: el árbol de accesibilidad es la misma estructura que usan las herramientas de lectores de pantalla, por lo que el modelo encaja en flujos donde el usuario dicta órdenes de forma hablada (25 aciertos de 30 en comandos nunca vistos).
- Agente local con privacidad: el modelo se ejecuta en la Neural Engine sin salida de datos, adecuado para entornos con información sensible (correo, documentos, credenciales).
- Evaluación de bundles LiteRT-LM en NPU: sirve como referencia para pipelines que cuantizan con QAT y necesitan mantener chat general además de la tarea especializada.

## Benchmarks y rendimiento

Los resultados publicados se miden ejecutando el propio archivo `.litertlm` en la Neural Engine (sin proxy en PyTorch). El conjunto de evaluación es el split de test de UPad: 660 decisiones sobre pantallas de macOS que no están en entrenamiento.

| Paso | Base oficial | 1.0 | 1.1 |
|---|---|---|---|
| Router, global (n=324) | 53,1% | 98,1% | 99,4% |
| decline (n=52) | 15,4% | 100% | 100% |
| answer (n=124) | 46,0% | 98,4% | 100% |
| ask (n=10) | 0% | 80,0% | 90,0% |
| press (n=9) | 0% | 100% | 100% |
| click (n=97) | 78,4% | 99,0% | 99,0% |
| scroll (n=7) | 85,7% | 100% | 100% |
| open (n=11) | 100% | 90,9% | 100% |
| type (n=14) | 100% | 100% | 100% |
| Decide, global (n=149) | 89,3% | 100% | 100% |
| elige "none" cuando nada encaja (n=52) | 69,2% | 100% | 100% |
| Verify, global (n=187) | 98,9% | 100% | 100% |

Comparativa entre las dos versiones del fine-tune, pruebas ejecutadas en la Neural Engine:

| Test | 1.0 | 1.1 |
|---|---|---|
| Encuentra el control en una captura (200) | 53 | 96 |
| Captura de una ventana (109) | 40 | 69 |
| Captura de escritorio completo (91) | 13 | 27 |
| Tipo de paso correcto, test UPad (324) | 318 | 322 |
| Preguntas sobre listas y tablas en pantalla (77) | 68 | 70 |
| Ejecuta comandos hablados no vistos (30) | 23 | 25 |
| Completa tareas en el banco de Skyfall (52) | 50 | 49 |
| Detecta pasos arriesgados (40) | 35 | 34 |
| Marca pasos inofensivos como arriesgados (40, menor es mejor) | 3 | 1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generales en la información disponible.

## Requisitos de hardware

- Almacenamiento: 3,0 GB para el bundle `.litertlm`.
- Ejecución: Mac con Apple Silicon y macOS 27 o posterior, con LiteRT-LM nightly y el Apple Core AI SDK (`litert-lm-nightly`, `ai-edge-litert-sdk-apple-coreai-nightly`).
- Aceleración: decodificador de texto en la Apple Neural Engine (`--backend=npu`), visión en GPU (`--vision-backend=gpu`), audio en CPU (`--audio-backend=cpu`).
- Primera carga: la compilación del grafo para la Neural Engine tarda unos 30 segundos en un M4 Pro y se queda en caché.
- VRAM equivalente: no disponible; el modelo está pensado para la memoria unificada del chip Apple y no se publican requisitos de GPU dedicada.
- Despliegue: LiteRT-LM; las pruebas y métricas publicadas se realizaron exclusivamente con este runtime en NPU.
- Latencia y throughput: no disponibles más allá del tiempo de compilación inicial citado.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Especialidad |
|---|---|---|---|---|---|
| Skyfall Core AI 1.1 | Gemma 4 E2B IT QAT móvil | no disponible | 4096 tokens | Apache 2.0 | Automatización macOS mediante árbol de accesibilidad |
| Gemma 4 E2B IT QAT móvil (oficial) | Propio | no disponible | no disponible | Términos de Google para Gemma | Chat general móvil; 53,1% de precisión en router según la medición del autor |
| Skyfall Core AI 1.0 | Mismo base | no disponible | 4096 tokens | Apache 2.0 | Igual que 1.1 pero sin entrenamiento con capturas |

No se han identificado otros fine-tunes comparables de agentes de escritorio nativos para Apple Neural Engine en la información disponible.

## Limitaciones y advertencias

- Es un fine-tune comunitario, no una publicación oficial de Google; el soporte y las actualizaciones dependen del autor.
- El modelo está entrenado y evaluado solo en inglés.
- Los formatos de prompt están definidos en el código fuente de Skyfall; el modelo rinde mejor con esas cadenas exactas y puede degradarse con otras plantillas.
- El contexto máximo es de 4096 tokens, insuficiente para árboles de accesibilidad muy extensos sin resumir o truncar.
- El conjunto de evaluación es propio de macOS: no hay evidencia de transferencia a otros sistemas operativos o aplicaciones no cubiertas.
- Las mejoras de la versión 1.1 fuera de la detección en capturas (detectar riesgo, terminar tareas, comandos hablados) oscilan unas pocas unidades y el propio autor las considera posibles variaciones por azar; en tareas completadas 1.1 baja de 50 a 49.
- No se informa del número de parámetros ni del coste de entrenamiento, lo que limita la reproducibilidad.
- Riesgo de alucinación en ajustes de interfaz no observados: la salida es una acción concreta y puede apuntar a un elemento equivocado si el árbol no está bien estructurado.
- La licencia Apache 2.0 se aplica al fine-tune publicado, pero conviene verificar las condiciones de Google sobre el modelo base Gemma antes de un uso comercial.
- Requiere macOS 27 y versiones nightly de Litert-LM y del SDK Core AI, por lo que la cadena de dependencias es inestable para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Shivale/gemma-4-E2B-skyfall-coreai
- Repositorio Skyfall: https://github.com/PycKamil/skyfall
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Datasets: https://huggingface.co/datasets/macpaw-research/Screen2AX-Tree, https://huggingface.co/datasets/macpaw-research/Screen2AX-Task, https://huggingface.co/datasets/macpaw-research/UPad, https://huggingface.co/datasets/OpenAssistant/oasst1
