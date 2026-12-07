# OpenWhispr/openwhispr-text-edit-0.8b-GGUF

## Resumen

OpenWhispr Text Edit 0.8B es un modelo de lenguaje especializado en la limpieza y edición de transcripciones dictadas, desarrollado por OpenWhispr como componente del motor de dictado de su aplicación de escritorio de código abierto. Se trata de un fine-tuning de pleno parámetro del modelo base Qwen/Qwen3.5-0.8B (752.393.024 parámetros reales según safetensors), orientado exclusivamente a una tarea: tomar texto transcrito por un sistema de speech-to-text y devolver una versión limpia, corrigiendo muletillas, falsos arranques, autocorrecciones habladas y formato.

El modelo resuelve un problema concreto en pipelines de dictado: los motores ASR producen transcripciones literales con disfluencias y sin puntuación ni formato adecuados. En lugar de pedir al usuario que edite manualmente, este modelo aplica reglas de limpieza deterministas y respeta instrucciones de diccionario personalizado y tono. Es relevante porque se distribuye en GGUF cuantizado con imatrix y está pensado para ejecutarse en local con llama.cpp, sin enviar datos a la nube.

La versión publicada es la primera iteración (v1) en formato GGUF con dos cuantizaciones (Q8_0 y Q4_K_M), licencia Apache 2.0 y soporte declarado únicamente para inglés. El modelo no está diseñado como asistente general: no responde preguntas ni ejecuta comandos presentes en la transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card recomienda segmentar transcripciones de más de 600 palabras) |
| Tipos de cuantizacion | Q8_0 (811.843.616 bytes) y Q4_K_M con imatrix (529.297.728 bytes) |
| Idiomas soportados | en (inglés primario; otros idiomas pasan por la misma instrucción y el slice multilingüe del entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 752 millones de parámetros. El fine-tuning se realizó con SFT de lenguaje de pleno parámetro en bf16, seguido de RPO-DPO on-policy. Posteriormente se convirtió a GGUF y se cuantizó con `llama.cpp` usando `--imatrix`. La model card no detalla la composición arquitectónica interna del base (número de capas, dimensión oculta, cabezas de atención), por lo que esos datos no están disponibles en la información proporcionada.

El entrenamiento utilizó aproximadamente 16.900 pares de limpieza de transcripciones, sintéticos y de corpus públicos, con filtros programáticos de calidad y solapamiento cero respecto a los benchmarks de evaluación. Las fuentes incluyen el Dictation Cleanup Dataset de Abhishek Barali (CC BY 4.0), Disfl-QA de Google Research (CC BY 4.0, derivado de SQuAD 2.0) y DisfluencySpeech de AMAAI Lab (solo columnas de texto, Apache 2.0). Los pares sintéticos de disfluencias, autocorrecciones, diccionario personalizado e identificadores técnicos se generaron y verificaron con Claude (Anthropic) y Google Gemma 4 31B (Apache 2.0). No se usaron datos de usuarios de OpenWhispr.

Una innovación operativa destacable es que el modelo fue entrenado con una única forma de petición exacta (thinking desactivado, temperatura 0). La model card advierte que otros formatos de prompt degradan la precisión, lo que convierte el formato en parte del contrato de uso.

## Capacidades

- Limpieza de transcripciones dictadas: eliminación de muletillas y falsos arranques.
- Aplicación de autocorrecciones habladas del tipo "strike that" o "I mean".
- Formateo de números, identificadores técnicos, puntuación y listas.
- Respeto de instrucciones de diccionario personalizado y diccionario de equipo compartido.
- Aplicación de instrucciones de tono y estilo.
- Formateo de correos electrónicos y listas (según el conjunto de evaluación skills v3).
- Manejo de código hablado y entidades técnicas (evaluado en Voice Code Bench).
- No responde preguntas ni ejecuta comandos presentes en la transcripción (restricción de diseño).
- Soporte multilingüe limitado: el inglés es el idioma con cobertura de benchmark más amplia; otros idiomas pasan por la misma instrucción.
- No dispone de tool calling, function calling, visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Dictado en escritorio con privacidad: la aplicación OpenWhispr descarga el GGUF y lo ejecuta en local con llama.cpp, de modo que las transcripciones nunca salen del ordenador del usuario. El modelo limpia el texto antes de insertarlo en el editor.
- Limpieza por segmentos de transcripciones largas: la model card indica dividir transcripciones de más de 600 palabras en fronteras de frase y limpiar cada segmento de forma independiente, replicando el comportamiento de la app de escritorio. Adecuado para actas de reunión y notas de voz extensas.
- Aplicación de diccionarios personalizados: en entornos con jerga propia (nombres de producto, acrónimos internos, identificadores de código), el modelo aplica las entradas del Custom Dictionary y del diccionario de equipo compartido para normalizar la salida.
- Formateo de correos y listas dictados: el conjunto skills v3 cubre el formateo de correos y listas, por lo que el modelo puede convertir un dictado desestructurado en un correo con párrafos y viñetas.
- Dictado de código y entidades técnicas: con una tasa de coincidencia de entidades del 54,5% en Voice Code Bench (1.482 entidades técnicas), es útil como primera pasada en flujos donde se dictan nombres de funciones, rutas o comandos, siempre con revisión humana.
- Corrección de autocorrecciones en entrevistas y notas de campo: el modelo interpreta "strike that" o "I mean" y sustituye el fragmento anterior, lo que reduce la edición manual en transcripciones de entrevistas o investigación cualitativa.
- Integración en pipelines de CI/CD de la propia app: al ser GGUF con llama.cpp, puede servirse con `llama-server` y consumirse vía API compatible con endpoints, lo que permite probar regresiones del motor de limpieza de forma automatizada.

## Benchmarks y rendimiento

Evaluado con `llama.cpp` (build b12110) sobre cuatro conjuntos de OpenWhispr:

| Benchmark | Q8_0 | Q4_K_M |
|---|---|---|
| Frozen Test v2 (1.938 filas) | 70,9% | 71,5% |
| Newer Skills v3 (530 filas: diccionario, tono, email, listas, "strike that", código hablado) | 83,0% | 82,3% |
| Voice Code Bench, entity match (1.482 entidades técnicas) | 54,5% | 53,6% |
| Voice Arena Dictation Bench (151 clips públicos, emparejados con GPT-4o Transcribe) | 78,2% ZER / 0,447% AMEND | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 811.843.616 bytes (~0,81 GB) y el Q4_K_M 529.297.728 bytes (~0,53 GB); con overhead de contexto y KV cache, la huella real será algo superior, pero cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradas. También es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU discretas modernas e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja --reasoning-budget 0 --temp 0`), y por extensión cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| OpenWhispr Text Edit 0.8B | 752 M | no disponible | Limpieza de dictado | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Propósito general | Apache 2.0 | safetensors y derivados |
| GPT-4o Transcribe | no disponible | no disponible | ASR (referencia de evaluación) | propietaria | API |

La comparación con GPT-4o Transcribe es solo de referencia: la model card lo usa como pareja en Voice Arena Dictation Bench, pero no se trata de un modelo de limpieza de texto sino de transcripción. No se dispone de datos de otros modelos especializados en limpieza de dictado en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en edición y limpieza de texto dictado: no debe usarse como chat general, resumen ni traducción.
- Inglés primario: aunque otros idiomas pasan por la instrucción, la cobertura de benchmark es casi toda en inglés.
- Dependencia estricta del formato de prompt: entrenado con una única forma de petición (thinking desactivado, temperatura 0); otros formatos degradan la precisión.
- Riesgo de alucinación en la reescritura: al reformatear números, identificadores y correcciones, puede introducir cambios no presentes en la transcripción original.
- Tasa de coincidencia de entidades técnicas moderada (54,5% en Q8_0): no es fiable como única pasada para dictado de código sin revisión.
- Contexto efectivo no documentado: la recomendación de segmentar a 600 palabras sugiere límites prácticos para transcripciones largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo incorpora datos derivados de terceros (Disfl-QA sobre SQuAD 2.0, DisfluencySpeech, Dictation Cleanup Dataset) cuyas condiciones de atribución conviene revisar.
- No se han publicado datos de sesgos; al estar entrenado mayoritariamente con datos sintéticos y corpus públicos en inglés, puede reflejar sesgos de esas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/OpenWhispr/openwhispr-text-edit-0.8b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Web de OpenWhispr: https://openwhispr.com/
- Repositorio GitHub de la app: https://github.com/OpenWhispr/openwhispr
- Organización en GitHub: https://github.com/OpenWhispr
- Dictation Cleanup Dataset: https://github.com/AbhishekBarali/dictation-cleanup-dataset
- Disfl-QA: https://github.com/google-research-datasets/Disfl-QA
- DisfluencySpeech: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech
