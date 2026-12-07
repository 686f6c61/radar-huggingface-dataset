# OpenWhispr/openwhispr-text-edit-4b-GGUF

## Resumen

OpenWhispr Text Edit 4B es un modelo de lenguaje especializado en la limpieza y edición de transcripciones dictadas, desarrollado por OpenWhispr como componente local de su aplicación de dictado de código abierto. Parte del modelo base Qwen/Qwen3.5-4B, sobre el que se aplica un ajuste fino mediante LoRA de rango 64 con DeltaNet all-linear (fusionado) y posteriormente un entrenamiento on-policy RPO-DPO. El resultado se distribuye en formato GGUF cuantizado con imatrix para su ejecución con llama.cpp.

El modelo resuelve un problema muy concreto: convertir texto dictado por voz, lleno de muletillas, arranques en falso, autocorrecciones habladas y números o identificadores técnicos mal transcritos, en texto limpio y bien formateado. No responde preguntas ni ejecuta comandos presentes en la transcripción, sino que se limita a editarla. Con 4.205.751.296 parámetros totales y una licencia Apache 2.0, está pensado para ejecutarse íntegramente en el dispositivo del usuario, sin enviar datos a servidores externos.

Su relevancia actual radica en que demuestra un caso de uso de modelos pequeños y altamente especializados, desplegables en hardware de consumo, que sustituyen tareas de post-procesado que antes requerían modelos mucho mayores o servicios en la nube. La integración con la aplicación OpenWhispr y su formato de prompt fijo lo convierten en una pieza de infraestructura más que en un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-4B, ajustada con LoRA rango 64 DeltaNet all-linear (fusionada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M con imatrix (único fichero publicado) |
| Idiomas soportados | inglés (principal); otros idiomas pasan por la misma instrucción y la porción multilingüe del entrenamiento |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B y se especializa mediante un ajuste fino en dos fases: primero un LoRA de rango 64 con DeltaNet all-linear que se fusiona en los pesos, y después un entrenamiento on-policy RPO-DPO para alinear las salidas con el comportamiento de limpieza deseado. Los pesos finales se convierten a GGUF y se cuantizan a Q4_K_M usando una matriz de importancia (`--imatrix`) generada con llama.cpp, lo que reduce el tamaño a aproximadamente 2,7 GB.

El entrenamiento se realizó sobre unas 16.900 parejas de transcripción-limpiieza, de origen sintético y de corpus públicos, con filtros programáticos de calidad y solapamiento cero respecto a los conjuntos de evaluación. Las fuentes incluyen el *Dictation cleanup dataset* de Abhishek Barali (CC BY 4.0), Disfl-QA de Google Research (CC BY 4.0, derivado de SQuAD 2.0), las columnas de texto de DisfluencySpeech de AMAAI Lab (Apache 2.0) y pares sintéticos de desfluencias, autocorrecciones, diccionario personalizado e identificadores técnicos generados y verificados con Claude y Gemma 4 31B. No se utilizaron datos de usuarios de OpenWhispr. El modelo se entrenó con una única forma de petición (thinking desactivado, temperatura 0) y el autor advierte que otros formatos de prompt degradan la precisión.

## Capacidades

- Limpieza de transcripciones dictadas: eliminación de muletillas y arranques en falso.
- Aplicación de autocorrecciones habladas del tipo "strike that" o "I mean".
- Formateo de números, identificadores técnicos, puntuación y listas.
- Seguimiento de instrucciones de diccionario personalizado y de diccionario compartido de equipo.
- Ajuste de tono y estilo según las líneas de Tone & Style del prompt de sistema.
- Formateo de correos electrónicos y de listas dentro del texto dictado.
- Procesamiento de código dictado (identificadores técnicos hablados).
- No responde preguntas ni ejecuta comandos presentes en la transcripción.
- No soporta tool calling ni function calling (no documentado).
- No está diseñado como agente multi-paso ni como chat generalista.
- Capacidad multilingüe limitada: el inglés es el idioma con cobertura de benchmark más amplia.

## Casos de uso

- Dictado en la aplicación OpenWhispr: el modelo se descarga desde el repositorio y se ejecuta localmente con llama.cpp para limpiar la transcripción antes de mostrarla al usuario, sin que el texto salga del ordenador.
- Post-procesado de notas de reunión: tras la transcripción automática, el modelo elimina desfluencias y aplica puntuación, dejando actas legibles para revisión humana.
- Limpieza de correos dictados: aplica formato de email y tono configurado, adecuado para redactar mensajes rápidos por voz en entornos profesionales.
- Normalización de identificadores técnicos: convierte nombres de funciones, variables o comandos dictados oralmente en su forma correcta, útil en flujos de desarrollo que se documentan por voz.
- Aplicación de diccionarios de equipo: en organizaciones con jerga propia, el prompt de sistema incluye un diccionario compartido que el modelo respeta al limpiar la transcripción.
- Segmentación de transcripciones largas: el autor recomienda dividir textos de más de 600 palabras en fronteras de frase y limpiar cada segmento por separado, lo que permite procesar dictados extensos en hardware modesto.
- Integración en pipelines de accesibilidad: limpieza de texto dictado para usuarios con movilidad reducida, ejecutándose en local para preservar la privacidad.

## Benchmarks y rendimiento

Evaluado con llama.cpp (b12110) sobre el conjunto congelado de pruebas de limpieza de dictado v2 (1.938 filas), las nuevas habilidades v3 (530 filas con diccionario personalizado, tono, formato de email, listas, "strike that" y código hablado), Voice Code Bench de coincidencia de entidades (1.482 entidades técnicas) y Voice Arena Dictation Bench (151 clips públicos emparejados con GPT-4o Transcribe):

| Frozen Test v2 | Newer Skills v3 | Voice Code Bench (Entity Match) | Voice Arena Dictation Bench |
|---|---|---|---|
| 73,1 % | 89,4 % | 67,8 % | 79,5 % ZER / 0,525 % AMEND |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 3 GB con la cuantización Q4_K_M publicada (2,7 GB de pesos más overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. También puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja --reasoning-budget 0 --temp 0`), y cualquier frontend compatible con GGUF que respete el formato de prompt.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| OpenWhispr Text Edit 4B | 4,2 B | no disponible | Limpieza de dictado | Apache 2.0 | GGUF |
| Qwen3.5-4B (base) | 4,2 B | no disponible | Propósito general | Apache 2.0 | safetensors, GGUF |
| Modelos generalistas de 4 B | ~4 B | variable | Chat, razonamiento, código | variable | varios |

La comparación directa con alternativas especializadas en limpieza de dictado no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la especialización: OpenWhispr Text Edit 4B está entrenado para una única tarea y formato de prompt, mientras que Qwen3.5-4B es un modelo generalista.

## Limitaciones y advertencias

- Modelo de propósito único: no debe usarse como chat general, resumidor ni traductor.
- El prompt debe seguir exactamente la forma entrenada (thinking desactivado, temperatura 0); otros formatos degradan la precisión.
- Idioma principal inglés; el rendimiento en otros idiomas no está respaldado por benchmarks amplios.
- Riesgo de alucinación en la edición: puede introducir cambios no deseados en el texto si la transcripción se aleja de los patrones de entrenamiento.
- Solo se publica una cuantización (Q4_K_M); no hay versiones de mayor precisión en el repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en dominios no cubiertos por el entrenamiento.
- El modelo no ejecuta comandos ni responde preguntas por diseño; cualquier uso que espere esas capacidades fallará.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/OpenWhispr/openwhispr-text-edit-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Web de OpenWhispr: https://openwhispr.com/
- Repositorio GitHub de OpenWhispr: https://github.com/OpenWhispr/openwhispr
- Organización en GitHub: https://github.com/OpenWhispr
- Dictation cleanup dataset: https://github.com/AbhishekBarali/dictation-cleanup-dataset
- Disfl-QA: https://github.com/google-research-datasets/Disfl-QA
- DisfluencySpeech: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech
