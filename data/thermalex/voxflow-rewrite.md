# ThermalEX/voxflow-rewrite

## Resumen

VoxFlow Rewrite es un modelo de 2B parámetros derivado de Qwen3.5-2B mediante un ajuste fino con LoRA, orientado a una tarea muy concreta: convertir el texto crudo que produce un sistema de reconocimiento de voz en el texto que el usuario realmente quería escribir. Elimina muletillas, aplica autocorrecciones habladas del tipo "el viernes, no, el sábado", obedece comandos dictados en línea ("tradúcelo al inglés", "hazlo más formal") y propone hasta tres reescrituras alternativas. Desde su versión v6 también cubre funciones de memoria: extrae nombres, términos y planes que merece la pena recordar, completa un texto con datos que la memoria aporta y resume un día de dictado.

Lo desarrolla ThermalEX como componente local de VoxFlow, una aplicación de entrada por voz para Windows, y se distribuye en formato GGUF para llama.cpp con licencia Apache 2.0. El modelo base aporta el conocimiento lingüístico; el ajuste fino aporta el formato de cinco tareas diferenciadas por prompt de sistema, con salidas estructuradas en JSON para las tareas de sugerencias y memoria. Su interés práctico está en que resuelve la "última milla" del dictado por voz en local, sin depender de la nube, con una latencia de unos 0,14 segundos por frase en un portátil con 6 GB de VRAM.

El repo ocupa 17,6 GB porque incluye todas las versiones históricas (v1 a v6) y binarios de llama.cpp para Windows, no porque el modelo en sí sea grande: los pesos cuantizados pesan entre 1,2 GB (Q4_K_M) y 1,9 GB (Q8_0). Los idiomas declarados son chino e inglés, y el entrenamiento se hizo íntegramente con datos sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-2B), ajuste fino con LoRA |
| Parametros totales | 1.942.653.248 (~1,94B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración de referencia en llama-server) |
| Tipos de cuantizacion | Q8_0 (1,9 GB), Q4_K_M (1,2 GB) |
| Idiomas soportados | chino (zh), inglés (en); admite mezcla intra-frase zh/en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder-only de aproximadamente 1,94 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA en bf16, rango 16, tasa de aprendizaje 2e-4, dos épocas y 914 pasos, usando Unsloth sobre una RTX 3060 Laptop de 6 GB; el entrenamiento completo duró unos 42 minutos con un pico de 4,4 GB de VRAM. Los pesos resultantes se fusionaron y se exportaron a GGUF en dos cuantizaciones.

Los datos de entrenamiento son 1.833 semillas escritas a mano (1.097 de limpieza y reescritura, 426 de sugerencias, 310 de tareas de memoria), ampliadas mediante inyección programática de muletillas y repeticiones hasta 3.650 ejemplos de entrenamiento y 163 de validación. La tarea de limpieza cubre 14 fenómenos del habla: muletillas, repeticiones, autocorrecciones inmediatas, borrados o sustituciones retroactivos, correcciones con justificación, formato dictado, instrucciones de traducción y tono, y contraejemplos que deben conservarse intactos. Todo el corpus es sintético, sin datos reales de usuarios. La innovación principal no es arquitectónica sino de empaquetado: cinco tareas servidas por un único modelo pequeño, con prompts de sistema fijos que deben reproducirse literalmente en inferencia, y modo de razonamiento desactivado obligatoriamente.

## Capacidades

- Limpieza de texto dictado: eliminación de muletillas, repeticiones y falsos arranques, con aplicación de autocorrecciones habladas.
- Ejecución de comandos de voz en línea: traducción, cambio de tono (más formal, más educado), borrado de frases por posición ("borra la primera frase").
- Generación de 0 a 3 sugerencias de reescritura en JSON con etiqueta y texto.
- Extracción de memoria estructurada en JSON: eventos, personas y términos con su tiempo tal como se dijo.
- Completado de texto a partir de memoria previa, respetando el principio de no inventar cuando la memoria no aplica.
- Resumen diario de dictado en tres bloques (agenda, tareas, personas y asuntos) con límite de 300 caracteres.
- Manejo de mezcla chino-inglés dentro de una misma frase, preservando el texto original cuando corresponde.
- Transcripción de nombres chinos a pinyin con orden "nombre apellido" (Zhang San → San Zhang).
- No soporta tool calling genérico, agentes multi-paso, visión ni audio; es un modelo texto-a-texto especializado.

## Casos de uso

- Dictado por voz en escritorio: integrado en la aplicación VoxFlow, recibe la salida del ASR y devuelve el texto limpio antes de insertarlo en el campo activo, con 0,14 s de latencia mediana que lo hace imperceptible en la escritura.
- Corrección de notas de reunión: convierte transcripciones con titubeos y correcciones en actas legibles, aplicando borrados retroactivos y sustituciones dictadas durante la propia reunión.
- Traducción dictada: el usuario habla en chino y pide "tradúcelo al inglés" en la misma locución; el modelo devuelve la traducción con chrF de 60,0 en la evaluación interna.
- Asistente de memoria personal: extrae de cada dictado eventos, personas y plazos, que la aplicación almacena y reinyecta después para completar recordatorios ("recuérdame la reunión" → "recuérdame la reunión del miércoles a las tres").
- Resumen diario de actividad: al final de la jornada, procesa el histórico de dictados y produce un resumen de agenda, pendientes y personas mencionadas, útil para diarios de trabajo o partes de actividad.
- Reescritura de tono en comunicaciones: a partir de un borrador hablado, genera hasta tres variantes (más formal, más breve, más educada) que el usuario elige antes de enviar un correo o mensaje.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp y no requerir red, encaja en flujos donde el texto dictado no puede salir del equipo (sanidad, legal, administración pública).

## Benchmarks y rendimiento

Evaluación interna del autor sobre un conjunto de prueba de 152 ejemplos (idéntico para v4 y v6), cuantización Q8:

| Métrica | Qwen3.5-2B sin ajustar* | v4 | v6 |
|---|---|---|---|
| Tasa de error de caracteres | 0,74 | 0,198 | 0,202 |
| Residuos de instrucción sin borrar | 31,9% | 0% | 0% |
| Frases que deben quedar intactas y se respetan | 81% | 95% | 95% |
| chrF de traducción | 39,5 | 64,8 | 60,0 |
| JSON de sugerencias válido / conforme a reglas | 100% / 93% | 100% / 100% | 100% / 100% |
| Latencia mediana por frase | no disponible | 0,14 s | 0,14 s |

\* Medido sobre un conjunto de prueba anterior de 132 ejemplos; no es directamente comparable.

Tareas de memoria (conjunto manual: 36 de extracción, 20 de completado, 5 días de resumen, fuera de entrenamiento):

| Métrica | v4 (solo prompt) | v6 |
|---|---|---|
| Extracción: recall / precisión | 54% / 61% | 94% / 81% |
| No registrar charla trivial | 38% | 88% |
| Hora de los eventos correcta | 54% | 85% |
| Completado: información omitida recuperada | 58% | 100% |
| Completado: texto que no debe tocarse, intacto | 63% | 88% |
| Cobertura de puntos en el resumen | 81% | 96% |
| Cifras inventadas | 0 | 0 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 2,5 GB con Q8_0 y aproximadamente 1,5-2 GB con Q4_K_M, incluyendo overhead de contexto.
- Cabe holgadamente en GPU de consumo: GTX 1660, RTX 3060, RTX 4060 y superiores; el autor lo entrenó y probó en una RTX 3060 Laptop de 6 GB.
- Despliegue recomendado con llama.cpp (llama-server), que el repo incluye en versión b11596 para Windows (Vulkan genérico y CUDA para NVIDIA).
- Compatible con la API de chat de OpenAI en `http://127.0.0.1:8765/v1/chat/completions`, lo que permite sustituirlo en cualquier cliente existente.
- Temperatura 0 y `enable_thinking=false` obligatorios; con el modo de razonamiento activo el modelo emite trazas internas antes de la respuesta.
- Contexto de referencia de 4096 tokens, suficiente para una frase o un párrafo corto de dictado; no está pensado para documentos largos.
- Throughput no publicado; la latencia de 0,14 s por frase en una GPU de portátil sugiere un rendimiento holgado para uso interactivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxFlow Rewrite v6 | 1,94B | 4096 | Limpieza de dictado y memoria, 5 tareas | Apache 2.0 | GGUF en HF |
| Qwen3.5-2B | 1,94B | no disponible | Modelo generalista base | Apache 2.0 | HF |
| Modelos de reescritura genéricos (p. ej. T5/Gemma pequeños ajustados) | 0,3B-2B | variable | Reescritura de texto, sin comandos de voz | variable | variable |

La comparación más directa es con su propio modelo base sin ajustar: VoxFlow Rewrite reduce la tasa de error de caracteres de 0,74 a 0,20 y elimina por completo los residuos de instrucción (31,9% → 0%), a costa de especializarse y perder capacidades generalistas. No se dispone de datos publicados de otros modelos especializados en limpieza de dictado con los que comparar métricas de forma directa.

## Limitaciones y advertencias

- El cálculo de tiempos relativos puede fallar: "empieza a las nueve, retrasado una hora y media" se resuelve como las once en lugar de las diez y media.
- Un "entonces" o "o sea" con valor semántico real al inicio de frase puede eliminarse como si fuera muletilla.
- Las reescrituras de tono (más educado, más formal) pueden alterar el significado original en casos límite.
- La transcripción al pinyin de nombres chinos con caracteres poco frecuentes o polifónicos puede ser incorrecta.
- En la extracción de memoria se pierden ocasionalmente tratamientos ("director Zhang") o se añade un hecho relacionado de más (precisión del 81%).
- El modelo solo cubre chino e inglés; no hay soporte declarado para castellano ni otras lenguas.
- El corpus de entrenamiento es 100% sintético, por lo que el comportamiento ante jerga, acentos o dominios muy específicos no está validado con datos reales.
- Los prompts de sistema deben usarse exactamente como en el entrenamiento; cualquier variación degrada la calidad de forma no medida.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está pensado como componente de una aplicación concreta y no como asistente general.
- Los binarios de llama.cpp incluidos en `runtime/` son de terceros (MIT) y no forman parte del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThermalEX/voxflow-rewrite
- Repositorio de la aplicación VoxFlow: https://github.com/ThermalEX/VoxFlow
- Prompts de sistema de las tareas: https://github.com/ThermalEX/VoxFlow/blob/main/voxflow/rewrite_prompts.py
- Registro de investigación y análisis por versión: https://github.com/ThermalEX/VoxFlow/blob/main/docs/research-log.md
- Versión v6 (recomendada): https://huggingface.co/ThermalEX/voxflow-rewrite/tree/main/v6
- Versión v4: https://huggingface.co/ThermalEX/voxflow-rewrite/tree/main/v4
- Versión v5 (deprecada, sin pesos): https://huggingface.co/ThermalEX/voxflow-rewrite/tree/main/v5
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b11596: https://github.com/ggml-org/llama.cpp/releases/tag/b11596
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
