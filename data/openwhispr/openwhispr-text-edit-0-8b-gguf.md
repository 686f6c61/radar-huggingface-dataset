# OpenWhispr/openwhispr-text-edit-0.8b-GGUF

## Resumen

OpenWhispr Text Edit 0.8B es un modelo de lenguaje especializado en la edición de transcripciones de voz, desarrollado por OpenWhispr para su uso en herramientas de dictado en tiempo real. Se trata de un ajuste fino (fine-tune) de Qwen3.5-0.8B orientado a una tarea muy concreta: tomar la salida cruda de un sistema de reconocimiento automático del habla (ASR, como Whisper o el propio OpenWhispr Ribbon 1) y limpiarla, eliminando muletillas, tartamudeos y falsos arranques, resolviendo autocorrecciones y aplicando formatos de números, fechas, listas y diccionarios personalizados.

El modelo emplea la arquitectura híbrida de Qwen3.5, que combina capas Gated DeltaNet con atención GQA (24 capas en total: 18 DeltaNet y 6 de atención completa), con 752 millones de parámetros reales. Su ventana de contexto nominal es de 262.144 tokens, aunque el entrenamiento se ha centrado en turnos de dictado fragmentados en frases de hasta 600 palabras. Se distribuye en formato GGUF para llama.cpp, con cuantizaciones Q8_0 (811,8 MB) y Q4_K_M (529,3 MB), y está pensado para ejecutarse en portátiles con 8 GB de RAM con latencias de 50 a 120 ms en dictados cortos.

Su relevancia actual radica en que aborda un problema práctico de los pipelines de voz a texto en producción: la salida verbatim del ASR no es directamente utilizable como texto final. El modelo resuelve esa capa de post-procesado de forma local, determinista (temperature 0, thinking desactivado) y con un contrato de prompt compacto que evita que el modelo obedezca instrucciones dictadas, tratándolas siempre como texto a editar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 híbrida Gated DeltaNet + GQA (24 capas: 18 DeltaNet + 6 atención completa) |
| Parámetros totales | 752.393.024 (0,8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (entrenado para turnos de ≤600 palabras) |
| Tipos de cuantización | Q8_0 (recomendada, 811,8 MB) y Q4_K_M con imatrix (529,3 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | GNU AGPL v3.0; licencia comercial disponible a través de OpenWhispr |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, una arquitectura híbrida que intercala 18 capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) con 6 capas de atención completa con GQA. Esta combinación reduce el coste computacional y de memoria en secuencias largas manteniendo la capacidad de atención global en puntos clave de la red. El ajuste se realizó con SFT de parámetros completos en bf16 sobre la tarea de edición de transcripciones, seguido de un entrenamiento on-policy con RPO-DPO para alinear las salidas con las preferencias de limpieza y formato. Posteriormente se cuantizó con `--imatrix` para llama.cpp.

El entrenamiento se apoya en cuatro conjuntos de evaluación disjuntos que también sirven de referencia sobre la composición de datos: un test de dictado congelado (1.938 filas con transcripciones ASR reales, corpus de disfluencias como Disfl-QA y DisfluencySpeech, números, autocorrecciones y trampas de inyección de prompt), un conjunto de habilidades de producto (530 filas con diccionarios personalizados y de equipo de 90 términos, perfiles de tono por aplicación y formato de correos y listas), VoiceCodeBench (1.482 entidades técnicas para identificadores, flags y rutas) y Voice Arena (151 clips públicos). El prompt de sistema es determinista y compacto, con `temperature: 0` y thinking desactivado; el modelo está diseñado para no responder nunca a instrucciones contenidas en las etiquetas transcript.

## Capacidades

- Edición de transcripciones ASR: eliminación de muletillas, tartamudeos y falsos arranques preservando el vocabulario y la voz del hablante.
- Resolución de autocorrecciones a mitad de frase (por ejemplo, "martes, no, espera, jueves a las 3").
- Formateo de números, fechas, divisas, listas, diseños de correo electrónico e identificadores técnicos (`snake_case`, flags de CLI, rutas de archivo, símbolos).
- Aplicación de diccionarios personalizados y diccionarios compartidos de equipo, así como perfiles de tono y estilo por aplicación.
- Resistencia a inyección de prompt: no responde ni ejecuta instrucciones dictadas dentro de las etiquetas transcript, las edita como texto.
- Generación de texto conversacional básica heredada del modelo base, aunque no es su uso previsto.
- No dispone de capacidades de visión, audio nativo ni tool calling documentadas.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Dictado en tiempo real en aplicaciones de escritorio: el modelo se ejecuta localmente en llama.cpp con latencias de 50 a 120 ms en dictados cortos, adecuado para inserción de texto mientras el usuario habla en portátiles de 8 GB de RAM.
- Post-procesado de transcripciones de reuniones: limpieza de salidas de Whisper o de otros ASR antes de almacenarlas o enviarlas por correo, resolviendo autocorrecciones y formateando listas y fechas.
- Edición de comandos de voz para desarrolladores: VoiceCodeBench evalúa la coincidencia exacta de identificadores, flags y rutas, lo que permite dictar comandos de CLI o nombres de paquetes con formato correcto.
- Atención al cliente con dictado asistido: los perfiles de tono y estilo por aplicación permiten adaptar el registro del texto editado al canal (correo formal, chat interno, notas).
- Documentación técnica por voz: formateo de fragmentos de código, nombres de archivo y símbolos dictados, con diccionarios de equipo que garantizan terminología consistente.
- Accesibilidad: sustitución de la escritura por dictado limpio en entornos con recursos limitados, gracias a las cuantizaciones Q4_K_M y Q8_0 y al soporte de Metal, Vulkan y CUDA.
- Integración en pipelines de CI/CD de producto: al ser determinista (temperature 0, thinking desactivado) y con un contrato de prompt fijo, es adecuado para pruebas automatizadas de calidad de transcripción.

## Benchmarks y rendimiento

| Modelo | Cuantización | Frozen Test v2 ↑ | Product Skills v3 ↑ | VoiceCodeBench CTEM ↑ | Voice Arena (ZER ↑ / AMEND ↓) | Latencia dictado corto (M-Series Metal + KV caliente + ngram-cache) |
|---|---|---|---|---|---|---|
| Text Edit 0.8B | Q8_0 | 70,9% (71,5% Q4) | 83,0% (82,3% Q4) | 54,5% | 78,2% / 0,447% | ~50–120 ms |
| Text Edit 2B | Q4_K_M | 73,1% | 85,3% | 54,6% | 78,8% / 0,486% | ~85–200 ms |
| Text Edit 4B | Q4_K_M | 73,1% | 89,4% | 67,8% | 79,5% / 0,525% | ~180–380 ms |

Los datos proceden de la model card del autor, evaluados con llama.cpp b12110, temperature 0 y thinking desactivado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q8_0 requiere aproximadamente 0,81 GB de pesos más overhead de contexto; Q4_K_M ronda los 0,53 GB. Cabe holgadamente en equipos con 8 GB de RAM.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon), Vulkan o CUDA; no requiere GPU de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp (versión b12110 o superior), con `llama-server`, `--jinja`, `-ngl 99` y decodificación especulativa `--spec-type ngram-cache --spec-draft-n-max 32`, que aporta una aceleración de decodificación de 1,6x a 1,75x a temperature 0.
- Latencia y throughput: 50–120 ms por dictado corto en Apple Metal con KV precalentado y ngram-cache; el modelo está diseñado para decodificación determinista, no para alto throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenWhispr Text Edit 0.8B | 0,8B | 262.144 | Edición de transcripciones ASR | AGPL-3.0 (comercial disponible) | GGUF en Hugging Face |
| OpenWhispr Text Edit 2B | 2B | No disponible | Edición de transcripciones ASR (equilibrio por defecto) | AGPL-3.0 | GGUF en Hugging Face |
| OpenWhispr Text Edit 4B | 4B | No disponible | Edición de transcripciones ASR (máxima precisión) | AGPL-3.0 | GGUF en Hugging Face |

No se dispone de información sobre modelos de terceros comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado para otros idiomas.
- Diseñado exclusivamente para la tarea de edición de transcripciones; el uso como chat genérico o con prompts multi-párrafo degrada la precisión y la latencia.
- Requiere temperature 0 y thinking desactivado; activar el razonamiento en cadena empeora los resultados.
- El contexto de entrenamiento se limita a turnos de hasta 600 palabras, aunque la ventana nominal sea de 262.144 tokens; las transcripciones largas deben fragmentarse.
- Riesgo de alucinación inherente a un modelo de 0,8B, especialmente en diccionarios grandes o identificadores técnicos poco frecuentes (CTEM del 54,5%).
- Licencia AGPL-3.0: el uso comercial en productos derivados exige cumplir la licencia o negociar una licencia comercial con OpenWhispr.
- El modelo base Qwen3.5-0.8B puede arrastrar sesgos presentes en sus datos de entrenamiento; no se documentan evaluaciones de sesgo específicas.
- La decodificación especulativa con ngram-cache y el precalentamiento de KV son necesarios para alcanzar las latencias anunciadas; sin ellos el rendimiento puede ser notablemente inferior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenWhispr/openwhispr-text-edit-0.8b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo hermano 2B: https://huggingface.co/OpenWhispr/openwhispr-text-edit-2b-GGUF
- Modelo hermano 4B: https://huggingface.co/OpenWhispr/openwhispr-text-edit-4b-GGUF
- Sitio del autor: https://openwhispr.com
- Repositorio del proyecto: https://github.com/OpenWhispr/openwhispr
- Perfiles de prompt de limpieza: https://github.com/OpenWhispr/openwhispr/blob/main/src/config/cleanupPromptProfiles.ts
