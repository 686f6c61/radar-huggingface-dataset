# theoyinbooke/orttakey-polish-pro-GGUF

## Resumen

OrttaKey Polish Pro es un modelo de normalización de texto dictado y reescritura de estilo, afinado a partir de Qwen/Qwen3-1.7B y distribuido en formato GGUF por el usuario theoyinbooke. Su función no es la conversación general, sino limpiar transcripciones de voz a texto (puntuación, mayúsculas, autocorrecciones, números y listas) y reescribirlas según uno de cinco estilos predefinidos, todo ello en una sola pasada. Está pensado para ejecutarse en local sobre CPU mediante llama.cpp, integrado en la aplicación Orttakey para iOS y macOS.

El modelo conserva la arquitectura transformer densa de Qwen3-1.7B, con 1.720.574.976 parámetros totales y una ventana de contexto heredada del modelo base. Se distribuye cuantizado en Q4_K_M (1,11 GB), lo que permite inferencia en dispositivos móviles con un rendimiento declarado de 74,4 tok/s en CPU Apple Silicon de 4 hilos, lo que se traduce en aproximadamente 1,5 a 3 segundos por dictado en iPhone.

Su relevancia actual radica en el nicho: los normalizadores de dictado ligeros y deterministas son escasos, y este modelo apuesta por la preservación estricta de hechos y números (96 % de media en los cinco modos según el autor) junto con una caché de prefijo KV bit a bit idéntica, una propiedad útil para pipelines con prompts de sistema fijos. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B, no confirmada en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada en el repo) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 1,1 GB |
| Modelo base | Qwen/Qwen3-1.7B |
| Descargas | 322 |
| Fecha de creacion | 2026-12-02 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de la familia Qwen3 con 1.720.574.976 parámetros. El autor no detalla en la model card el proceso de afinado: no se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o supervisión directa. Tampoco se documenta si se congelaron capas o se aplicó un ajuste completo.

La innovación declarada es operativa más que arquitectónica: el modelo funciona con una "línea de control" en una sola pasada que codifica el modo de estilo, la estructura y el contexto, y se apoya en una caché de prefijo KV bit a bit idéntica verificada con ChatLlama (2 de 2 pruebas superadas). Esa paridad de caché implica que el prefijo del sistema produce estados KV reproducibles, algo relevante para despliegues con prompt fijo y para reducir latencia en llamadas repetidas. El entrenamiento se orientó a cinco modos unificados (semi-formal, formal, professional, friendly y shorter) con énfasis en la preservación de números y nombres propios.

## Capacidades

- Normalización de dictado: puntuación, mayúsculas, corrección de autocorrecciones, normalización de números y formateo de listas.
- Reescritura de estilo en cinco modos: semi-formal, formal, professional, friendly y shorter.
- Preservación estricta de hechos y cifras: el autor reporta 96 % de media en preservación de números y 100 % en nombres propios en los cinco modos.
- Cumplimiento de longitud en modo shorter: 100 % según la evaluación del autor.
- Procesamiento en una sola pasada mediante línea de control `[Styling: <mode>] [Structure: lists] [Context: general]`.
- Inferencia en CPU con llama.cpp y compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad conversacional básica (tag `conversational`), aunque no es su propósito principal.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Dictado en aplicaciones móviles: integrado en Orttakey (iOS/macOS), el modelo limpia la transcripción bruta de voz a texto en 1,5 a 3 segundos en iPhone, añadiendo puntuación y mayúsculas sin requerir conexión.
- Redacción de correos profesionales: el modo professional reescribe una transcripción oral en un texto apto para el ámbito laboral preservando cada dato y cifra mencionados.
- Notas de reunión: el modo semi-formal con estructura de listas convierte un dictado desordenado en una lista de puntos con números y nombres correctos.
- Comunicación interna amable: el modo friendly adapta el tono de un mensaje dictado para canales de equipo sin alterar los hechos.
- Resúmenes rápidos: el modo shorter condensa un dictado largo manteniendo los detalles y cifras clave, útil para actas o mensajes breves.
- Normalización en pipelines de accesibilidad: procesamiento local de transcripciones para usuarios con dificultades motoras, con la ventaja de que la caché de prefijo KV reduce la latencia en llamadas repetidas con el mismo prompt de sistema.
- Preprocesado de datos de voz para entrenamiento: limpieza determinista de transcripciones antes de incorporarlas a un corpus, gracias a la preservación de números y nombres propios.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación propia, no verificación independiente):

| Benchmark | Resultado |
|---|---|
| Stress suite (25 casos no vistos) | 25/25 (100 %) |
| Preservación de números, media 5 modos | 96,0 % |
| Preservación de números, semi-formal | 100 % |
| Preservación de números, formal | 100 % |
| Preservación de números, professional | 90 % |
| Preservación de números, friendly | 95 % |
| Preservación de números, shorter | 95 % |
| Preservación de nombres propios (5 modos) | 100 % |
| Cumplimiento de longitud en shorter | 100 % |
| Golden dictation set retenido (36 estratificado) | 97,2 % números / 100 % anti-answer |
| Paridad de caché KV (`ChatLlama`) | Bit a bit idéntica, 2/2 |
| Throughput | 74,4 tok/s en CPU Apple Silicon de 4 hilos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF Q4_K_M ocupa 1,11 GB; en CPU no requiere VRAM dedicada y en GPU cabría en tarjetas con 2 GB o más de memoria libre.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU. Cualquier GPU consumer moderna (RTX 3060 en adelante) puede ejecutarlo con holgura, pero no es el objetivo declarado.
- GPU consumer: sí, cabe en cualquier GPU consumer actual e incluso en dispositivos móviles Apple Silicon.
- Despliegue: llama.cpp, con compatibilidad declarada con endpoints; no se documentan integraciones con vLLM, TGI u Ollama.
- Latencia y throughput: 74,4 tok/s en CPU Apple Silicon de 4 hilos; aproximadamente 1,5 a 3 segundos por dictado en iPhone según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| OrttaKey Polish Pro | 1,72 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Normalización de dictado en 5 modos |
| Qwen/Qwen3-1.7B (base) | 1,72 B | no disponible | safetensors | Apache 2.0 | LLM conversacional general |
| Alternativas especializadas en normalización de dictado | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a otros normalizadores de dictado en la información proporcionada. El modelo base Qwen3-1.7B es la referencia natural, pero no está especializado en esta tarea.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no se documenta en la model card; no debe asumirse la del modelo base sin verificación.
- Alucinación: aunque el autor reporta alta preservación de números y nombres, un 4 % de media de pérdida en cifras implica riesgo de errores en datos críticos (importes, fechas, cantidades).
- Evaluación propia: todos los benchmarks proceden del autor, sin verificación independiente ni comparación con terceros.
- Formato único: solo se publica Q4_K_M; no hay versiones de mayor o menor precisión para ajustar calidad frente a tamaño.
- Uso comercial: la licencia Apache 2.0 lo permite, pero debe respetarse también la licencia del modelo base Qwen3-1.7B.
- Dependencia de la línea de control: el formato `[Styling: <mode>] [Structure: lists] [Context: general]` es obligatorio; entradas fuera de ese esquema pueden degradar la salida.
- Sin soporte documentado de tool calling, agentes, visión ni razonamiento multi-paso: no es adecuado como modelo generalista.
- Sesgos: no se documentan análisis de sesgo; al derivar de Qwen3-1.7B, puede heredar los sesgos del corpus de entrenamiento del modelo base.
- Madurez: 322 descargas y 0 likes en el momento de la ficha; proyecto de un único autor, sin comunidad consolidada.

## Enlaces

- Hugging Face: https://huggingface.co/theoyinbooke/orttakey-polish-pro-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Orttakey (aplicación): no disponible en la información proporcionada
