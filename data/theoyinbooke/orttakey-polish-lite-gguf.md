# theoyinbooke/orttakey-polish-lite-GGUF

## Resumen

OrttaKey Polish Lite (0.6B, v2) es un modelo de lenguaje especializado en la normalización y el reescrito estilístico de transcripciones de voz a texto, desarrollado por el usuario theoyinbooke para la aplicación Orttakey (iOS y macOS). Se trata de un fine-tuning del modelo base superwhisper/s1-mini, que a su vez deriva de Qwen3-0.6B con licencia Apache 2.0. El modelo resuelve un problema muy concreto: convertir transcripciones de dictado en bruto (con muletillas, autocorrecciones, falta de puntuación y números mal transcritos) en texto limpio y con un estilo determinado, todo ello en local y en CPU.

La relevancia de este modelo radica en su enfoque de despliegue en dispositivo: se distribuye en formato GGUF con cuantización Q4_K_M (397 MB) y funciona mediante llama.cpp en CPU, con un rendimiento declarado de 172 tokens por segundo en un procesador Apple Silicon de 4 hilos, lo que se traduce en latencias de entre 0,5 y 1,5 segundos en un iPhone. Incorpora una innovación práctica poco habitual: una línea de control en el propio prompt que selecciona uno de cinco modos de reescrito (semi-formal, formal, professional, friendly y shorter) en una sola pasada, además de caché de prefijo KV con paridad bit a bit.

Con 596 millones de parámetros totales y un tamaño de repositorio de 0,4 GB, es un modelo deliberadamente pequeño y ligero, orientado a una tarea acotada y no a propósito general. Su licencia Apache 2.0 facilita la integración comercial, y su soporte declarado de endpoints compatibles lo hace apto para despliegues locales en aplicaciones de dictado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-0.6B via superwhisper/s1-mini) |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (397 MB / 378 MiB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de aproximadamente 0,6B de parámetros, heredado de la familia Qwen3 a través del modelo base superwhisper/s1-mini. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO durante el fine-tuning. La model card únicamente documenta el resultado del ajuste: un normalizador de dictado unificado de cinco modos que opera en una sola pasada mediante una línea de control insertada al inicio del prompt de sistema.

La innovación técnica destacable es el uso de una línea de control estructurada (`[Styling: <mode>] [Structure: lists] [Context: general]`) que permite seleccionar el estilo de reescrito sin cambiar de modelo ni de prompt de sistema, combinada con una caché de prefijo KV con paridad bit a bit verificada sobre `ChatLlama` (2 de 2 pruebas superadas). Esta caché es clave para el despliegue en dispositivo, ya que evita recomputar el prefijo del prompt en cada invocación sucesiva. El modelo está diseñado para ejecutarse en CPU mediante llama.cpp, sin necesidad de GPU.

## Capacidades

- Normalización de dictado: corrige puntuación, mayúsculas, autocorrecciones, números y listas en transcripciones de voz a texto.
- Cinco modos de reescrito en una sola pasada: semi-formal (normalización limpia), formal (gramática y ortografía estrictas), professional (reescrito apto para el trabajo), friendly (tono cálido y cercano) y shorter (versión más concisa).
- Preservación de hechos y números: los modos professional, friendly y shorter mantienen explícitamente todos los datos y cifras del original.
- Preservación de nombres propios: el 100% en los cinco modos según la evaluación del autor.
- Estructuración de listas: soporte de la opción `[Structure: lists]` en la línea de control.
- Ejecución en dispositivo: inferencia en CPU vía llama.cpp, sin GPU.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible`.
- No dispone de capacidades de visión, audio, tool calling ni razonamiento multi-paso documentadas.

## Casos de uso

- Dictado en aplicaciones móviles: el modelo convierte la transcripción en bruto del reconocimiento de voz en texto limpio con puntuación y mayúsculas correctas, con latencias de 0,5 a 1,5 segundos en iPhone gracias a su tamaño de 397 MB y su ejecución en CPU.
- Redacción de correos profesionales: usando el modo `professional`, el usuario dicta un mensaje informal y el modelo lo reescribe en un registro apto para el trabajo preservando cifras y nombres propios, lo que lo hace adecuado para entornos corporativos.
- Resumen de notas de voz: el modo `shorter` condensa una transcripción larga manteniendo todos los detalles y números clave, útil para convertir reuniones dictadas en notas breves.
- Normalización de actas y listas: la opción `[Structure: lists]` permite transformar un dictado desordenado en listas estructuradas, adecuada para tareas de organización personal o gestión de proyectos.
- Comunicación personal: el modo `friendly` adapta el tono de un mensaje dictado para que resulte cálido y cercano, útil en mensajería y correo personal.
- Corrección gramatical estricta: el modo `formal` aplica reglas estrictas de gramática, ortografía y puntuación, apropiado para documentos que requieren corrección lingüística sin reescrito estilístico.
- Integración en pipelines de dictado locales: al ser GGUF y funcionar con llama.cpp, puede incrustarse en aplicaciones de escritorio o móviles sin conexión a servicios en la nube, lo que resulta relevante para escenarios con requisitos de privacidad.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Stress suite (25 casos no vistos) | 23/25 (92%) |
| Preservación de números, media de 5 modos | 92,0% (100% semi-formal, 95% formal, 85% professional, 95% friendly, 85% shorter) |
| Preservación de nombres propios (5 modos) | 100% |
| Cumplimiento de longitud en modo shorter | 95% |
| Conjunto golden de dictado retenido (36 estratificados) | 100% números / 100% longitud / 100% anti-respuesta |
| Paridad de caché de prefijo KV (ChatLlama) | Bit a bit, 2/2 superadas |
| Throughput | 172 tok/s en CPU Apple Silicon de 4 hilos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para GPU; el modelo está pensado para CPU. El archivo GGUF Q4_K_M ocupa 397 MB, por lo que la memoria RAM necesaria es del orden de 0,5 a 1 GB incluyendo el contexto.
- GPU recomendadas: no disponibles; el modelo no está orientado a GPU.
- Cabe en cualquier dispositivo consumer: iPhone, Mac con Apple Silicon y equipos de escritorio modestos, dado su tamaño inferior a 0,5 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), con soporte de `ChatLlama` y caché de prefijo KV; etiquetado como `endpoints_compatible`.
- Latencia y throughput: 172 tok/s en CPU Apple Silicon de 4 hilos; 0,5 a 1,5 segundos por invocación en iPhone según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| OrttaKey Polish Lite | ~0,6B | no disponible | Apache 2.0 | GGUF | Normalización de dictado, 5 modos |
| Qwen3-0.6B (base) | ~0,6B | no disponible | Apache 2.0 | safetensors, GGUF | Propósito general |
| superwhisper/s1-mini (base) | no disponible | no disponible | no disponible | no disponible | Modelo base del fine-tuning |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado para castellano ni otros idiomas.
- Modelo de propósito muy acotado: no es adecuado para generación de texto general, código, matemáticas o razonamiento complejo.
- Riesgo de alucinación: aunque el autor reporta un 100% de preservación de nombres propios y un 92% de números, existe un 8% de fallos en preservación numérica en la media de los cinco modos, con los modos professional y shorter en el 85%.
- El modo shorter solo cumple la restricción de longitud en el 95% de los casos.
- No se documentan sesgos conocidos ni datos sobre la composición del dataset de entrenamiento.
- Longitud de contexto no disponible; el rendimiento podría degradarse con transcripciones muy largas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base superwhisper/s1-mini, cuya licencia no se detalla en la información disponible.
- Dependencia de la línea de control en el prompt: un formato incorrecto de la misma puede degradar la calidad de la salida.
- No dispone de tool calling, visión ni modo de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theoyinbooke/orttakey-polish-lite-GGUF
- Modelo base: https://huggingface.co/superwhisper/s1-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Qwen3: https://huggingface.co/Qwen/Qwen3-0.6B
