# sominseo06/wku-chatbot-run07

## Resumen

wku-chatbot-run07 es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario sominseo06 en el marco de un proyecto academico de la Universidad Wonkwang (원광대학교). El modelo no es un asistente conversacional general, sino un componente especializado que responde preguntas sobre la citada universidad devolviendo un JSON corto con tres claves (`answers`, `sources`, `abstain`) a partir de un conjunto fijo de documentos de referencia proporcionados por el arnes del proyecto.

La relevancia del modelo es acotada y de caracter docente: demuestra el flujo completo de ajuste LoRA sobre un modelo base pequeno (494 millones de parametros), fusion con el modelo original, conversion a GGUF en f16 y despliegue en Ollama. No obstante, su utilidad fuera del entorno del curso es practicamente nula, ya que depende de instrucciones de sistema y documentos de contexto inyectados por el arnes `src/student_bot` y esta entrenado sobre un corpus de solo cinco documentos internos.

El modelo se publica bajo licencia Apache-2.0, heredada del modelo base, y esta etiquetado unicamente para el idioma coreano. Su tamano reducido (994 MB en GGUF f16) permite ejecutarlo en hardware muy modesto, pero sus capacidades estan estrictamente limitadas al dominio de la universidad y al contrato de respuesta JSON definido por el proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste LoRA fusionado |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (GGUF publicado); otras no disponibles |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`wku-run-07.gguf`, 994 MB); adaptador LoRA fusionado con el base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct (revision `7ae557604adf67be50417f59c2c2f167def9a775`), un transformer decoder-only de 0,5 mil millones de parametros. Sobre el se entreno un adaptador LoRA de rango 16 aplicado a siete capas lineales, que posteriormente se fusiono con el modelo base y se convirtio a GGUF en precision f16. El entrenamiento consistio en 5 epocas (110 pasos) con tasa de aprendizaje 0,0002 sobre GPU CUDA, con una duracion total de 170,8 segundos y una perdida media de 0,0569.

El conjunto de entrenamiento es muy reducido: 85 preguntas (50 de tipo fact, 15 composite y 20 unknown), construidas a partir de 40 ejemplos base del proyecto y ampliadas manualmente contra cinco documentos del corpus (`wku-location`, `wku-values`, `wku-symbols`, `wku-history`, `wku-services`). Los borradores de preguntas se generaron con ayuda de herramientas de IA y se revisaron contra el texto de referencia. No se menciona uso de RLHF ni DPO; el ajuste es puramente supervisado sobre pares pregunta-respuesta en formato JSON. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de respuestas factuales en formato JSON estricto con las claves `answers`, `sources` y `abstain`.
- Respuesta a preguntas simples (fact) sobre la Universidad Wonkwang: ubicacion, historia, simbolos, valores y servicios.
- Respuesta a preguntas compuestas (composite) que requieren combinar informacion de varios documentos de referencia.
- Abtencion controlada (unknown): el modelo esta entrenado para devolver `abstain: true` cuando la respuesta no figura en los documentos proporcionados.
- Citacion de fuentes: devuelve los identificadores de los documentos del corpus que respaldan la respuesta.
- No soporta tool calling ni function calling mas alla del contrato JSON fijo.
- No soporta razonamiento multi-paso general ni modo thinking.
- No tiene capacidades de vision, audio ni generacion de codigo.
- Capacidad multilingue practicamente inexistente: solo coreano.

## Casos de uso

- Demostracion academica de ajuste LoRA: sirve como ejemplo reproducible del flujo completo (entrenamiento, fusion, conversion a GGUF, despliegue en Ollama 0.40.21) para estudiantes que aprenden tecnicas de ajuste fino.
- Chatbot de FAQ universitario en un entorno controlado: integrado en el arnes `src/student_bot`, responde preguntas sobre ubicacion, historia y servicios de la Universidad Wonkwang citando las fuentes del corpus.
- Evaluacion de contratos de respuesta estructurada: util para estudiar como un modelo de 0,5B puede aprender a emitir JSON valido con claves fijas y a abstenerse cuando corresponde.
- Pruebas de abtencion y calibracion: el conjunto de preguntas unknown permite analizar la tendencia del modelo a alucinar frente a abstenerse (en la evaluacion publica acerto el 100 % de las unknown, pero fallo una unknown en valid).
- Despliegue en hardware de bajos recursos: con 994 MB en f16 puede ejecutarse en CPU o GPU integrada mediante Ollama o llama.cpp para demos locales sin infraestructura dedicada.
- Banco de pruebas para comparar estrategias de cuantizacion: al ser un modelo pequeno, permite medir el impacto de distintas cuantizaciones en la calidad del JSON generado.

## Benchmarks y rendimiento

Los unicos datos disponibles son las puntuaciones del evaluador del curso (sobre 100 puntos), no benchmarks estandar como MMLU o HumanEval.

| Conjunto | Preguntas | Total | fact | composite | unknown |
|---|---:|---:|---:|---:|---:|
| valid | 20 | 88,50 | 90,00 | 97,50 | 75,00 |
| public | 20 | 92,80 | 90,00 | 94,00 | 100,00 |

Errores principales en valid: 1 abtencion incorrecta (valid-20), 1 rechazo indebido (valid-08) y 2 fallos de fuente (valid-10, valid-14). En public: 1 respuesta factual erronea (public-01, respondio "Jeonbuk" en lugar de "Iksan") y 3 fallos de fuente (public-09, public-14, public-16). No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en f16 para los pesos; con overhead de contexto, entorno de ejecucion tipico de 1,5-2 GB.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050 Ti, RTX 3050, RTX 4090, etc.) e incluso en graficas integradas.
- Opciones de despliegue: Ollama 0.40.21 (version usada por el autor), llama.cpp y cualquier runtime compatible con GGUF. vLLM y TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponibles; el entrenamiento completo duro 170,8 segundos en CUDA, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wku-chatbot-run07 | 494 M | no disponible | LoRA sobre Qwen2.5-0.5B, dominio universitario | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32 768 tokens (segun documentacion del base) | Asistente general | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32 768 tokens (segun documentacion del base) | Asistente general | Apache-2.0 | Hugging Face |

El modelo solo es comparable al base del que parte en terminos de arquitectura y tamano; su especializacion lo hace no intercambiable con asistentes generales. No se dispone de comparaciones con otros ajustes de dominio similar en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional general: requiere las instrucciones de sistema y los documentos de referencia que inyecta el arnes `src/student_bot` para producir el JSON esperado.
- Riesgo de alucinacion y de respuestas incorrectas incluso con contexto: en la evaluacion fallo preguntas como public-01 (respondio la provincia en lugar de la ciudad) y valido-20 (respondio cuando debia abstenerse).
- Errores frecuentes de atribucion de fuentes: en varios casos devuelve el documento equivocado (por ejemplo, `wku-values` en lugar de `wku-history`).
- Cobertura limitada a cinco documentos internos sobre la Universidad Wonkwang; fuera de ese dominio no es fiable.
- Entrenado y evaluado solo en coreano; no se garantiza comportamiento en castellano ni en otros idiomas.
- Conjunto de entrenamiento muy pequeno (85 ejemplos), lo que limita la generalizacion y favorece el sobreajuste a las preguntas del curso.
- Licencia Apache-2.0 permite uso comercial, pero la utilidad practica fuera del proyecto academico es minima; conviene revisar tambien las condiciones del modelo base.
- No se documentan sesgos especificos, pero al derivar de Qwen2.5-0.5B-Instruct puede heredar los sesgos del base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sominseo06/wku-chatbot-run07
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Ollama (runtime usado por el autor): https://ollama.com
