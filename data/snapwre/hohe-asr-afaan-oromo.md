# snapwre/hohe-asr-afaan-oromo

## Resumen
Hohe ASR Afaan Oromoo (v0.2) es un modelo de reconocimiento automático del habla (ASR) especializado en afaan oromoo, desarrollado por Snapwre en el marco de la familia Hohe de Hohe Labs y Dataset.ET. Se trata de un ajuste fino del modelo base `badrex/Ethio-ASR-multilingual-600M`, con arquitectura Wav2Vec2-BERT de 600 millones de parámetros y una cabeza CTC para decodificación en una sola pasada. El modelo acepta audio mono a 16 kHz y devuelve texto en afaan oromoo.

El modelo es relevante porque cubre una lengua con recursos limitados (afaan oromoo, código `om`), una de las principales lenguas de Etiopía, y lo hace con una licencia permisiva (CC BY 4.0) que permite uso comercial. Al ser un modelo CTC, no genera texto palabra por palabra y no alucina frases sobre silencios, lo que reduce el riesgo de salidas inventadas en comparación con modelos generativos. Se publica la versión v0.2 de forma abierta, mientras que una versión más reciente se sirve en el servicio alojado de Hohe Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT 600M con cabeza CTC |
| Parametros totales | 606.104.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo CTC de audio; entrada a 16 kHz mono) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | afaan oromoo (`om`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento
El modelo es un Wav2Vec2-BERT de 600 millones de parámetros con una cabeza de clasificación CTC, ajustado a partir de `badrex/Ethio-ASR-multilingual-600M` (también CC BY 4.0). La decodificación CTC permite leer el audio en una sola pasada y produce etiquetas por fotograma, sin generación autorregresiva. Se incluye un modelo de lenguaje de 5-gramas en `lm/` para decodificación con búsqueda por haz (beam search), con configuración en `lm/decoder.json` (alpha 0.4, beta 0, beam 64) ajustada sobre 1.200 clips de desarrollo.

El entrenamiento utilizó aproximadamente 340 horas de audio en afaan oromoo, repartidas en tres categorías: unas 197 horas de habla leída con transcripciones procedentes de corpus públicos; unas 18 horas de grabaciones comunitarias aceptadas de contribuyentes de Dataset.ET (incluido el dataset público `snapwre/afaan-oromoo-speech`); y unas 125 horas de audio etiquetado automáticamente por una versión anterior del modelo, conservado solo cuando un modelo independiente coincidía con la etiqueta. La selección de checkpoints se hizo sobre un conjunto de desarrollo, nunca sobre test. No se documenta el uso de RLHF ni DPO, algo coherente con un modelo CTC supervisado.

## Capacidades
- Reconocimiento automático del habla en afaan oromoo a partir de audio mono a 16 kHz.
- Decodificación CTC en una sola pasada, sin generación autorregresiva, lo que evita inventar frases sobre silencios.
- Decodificación con modelo de lenguaje de 5-gramas opcional (pyctcdecode) que reduce el WER en habla leída en torno a dos puntos.
- Salida en texto plano en minúsculas, con una etiqueta `[ORM]` al inicio que debe eliminarse.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR puro).
- No es multimodal: no procesa visión, audio de otra naturaleza ni texto como entrada principal.
- Monolingüe: solo afaan oromoo.

## Casos de uso
- Transcripción de habla leída en afaan oromoo: el modelo está entrenado principalmente con habla leída y transcripciones, por lo que es adecuado para convertir grabaciones de lectura, locuciones o material educativo en texto.
- Subtitulado y archivado de contenido en afaan oromoo: con 16 kHz mono y decodificación CTC, se puede integrar en pipelines de transcripción por lotes para generar subtítulos o índices de audio.
- Accesibilidad y documentación lingüística: permite digitalizar grabaciones comunitarias en afaan oromoo, aprovechando que el modelo se entrenó con clips de contribuyentes de Dataset.ET.
- Búsqueda por voz en aplicaciones locales: al ser un modelo de 600 millones de parámetros con licencia CC BY 4.0, se puede desplegar en servidores propios para transcribir consultas de voz en afaan oromoo.
- Evaluación de calidad de ASR en lenguas de bajos recursos: el modelo sirve como referencia o línea base para investigadores que comparan sistemas ASR en afaan oromoo, con métricas WER y CER documentadas.
- Integración en asistentes de voz de dominio acotado: para comandos o dictado en habla leída, el modelo CTC ofrece salidas estables y sin alucinaciones sobre silencios, lo que simplifica la validación posterior.
- Generación de datos etiquetados: el propio modelo se usó para etiquetar audio sin transcripción en su entrenamiento, por lo que puede emplearse en procesos de etiquetado asistido con verificación por un segundo modelo.

## Benchmarks y rendimiento
Métricas de error a nivel de corpus con normalización estricta de afaan oromoo (minúsculas, sin puntuación; CER sin espacios). "Greedy" es el modelo solo; "+LM" usa el 5-grama de `lm/`.

| Conjunto de test | Clips | WER greedy | CER greedy | WER +LM | CER +LM |
|---|---:|---:|---:|---:|---:|
| WAXAL Afaan Oromoo, test | 3.782 | 23,16 | 5,92 | 21,13 | 5,82 |
| Subconjunto de 150 clips del anterior | 150 | 23,88 | 6,87 | 21,85 | 6,89 |
| Habla leída, Dataset.ET test | 316 | 45,03 | 12,03 | 40,62 | 15,34 |
| FLEURS om_et, test (solo reportado) | 41 | 64,49 | 18,73 | 59,80 | 18,19 |

Los mismos resultados están en `eval/results.json` del repositorio.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo tiene 606 millones de parámetros; en fp32 ocupa unos 2,4 GB de pesos y en fp16/bf16 unos 1,2 GB, más el overhead de activaciones y del procesador de audio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en fp16 es suficiente; A100, H100 o RTX 4090 ofrecen margen amplio para procesamiento por lotes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores con 4-6 GB de VRAM en fp16.
- Opciones de despliegue: `transformers` con `AutoModelForCTC` y `AutoProcessor`; decodificación con `pyctcdecode` para el 5-grama; el repositorio incluye el tag `endpoints_compatible`. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snapwre/hohe-asr-afaan-oromo | 606 M | audio 16 kHz mono, CTC | WER 21,13 en WAXAL om (con LM) | CC BY 4.0 | Hugging Face |
| badrex/Ethio-ASR-multilingual-600M | ~600 M | audio 16 kHz mono, CTC | no disponible | CC BY 4.0 | Hugging Face (modelo base) |
| Versión más reciente de Hohe Labs | no disponible | no disponible | no disponible | no disponible | servicio alojado de Hohe Labs |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Solo habla leída y con indicaciones: no hay audio telefónico y hay poca conversación espontánea en el entrenamiento; el rendimiento será mucho peor en llamadas, pódcast y salas ruidosas que en el conjunto WAXAL.
- Ortografía: alrededor del 30 % de los errores de palabra son variantes ortográficas, principalmente longitud vocálica y geminación; el texto puede ser correcto para un oyente y contar igualmente como error.
- El modelo de lenguaje de 5-gramas puede eliminar palabras en clips largos de noticias; en el test de habla leída reduce el WER pero aumenta el CER. Si se observan palabras faltantes, conviene usar decodificación greedy.
- Conjuntos de test pequeños: la fila de FLEURS tiene 41 clips y es solo una guía aproximada.
- Solo afaan oromoo: audio en amhárico o inglés producirá texto con apariencia de oromo en lugar de un error.
- Números, puntuación y mayúsculas: la salida son palabras en minúsculas y los dígitos suelen aparecer divididos o corruptos; el modelo escribe una etiqueta `[ORM]` al inicio que hay que eliminar.
- Licencia: CC BY 4.0 permite uso comercial con atribución; se debe citar el origen y aplicar también la atribución que solicita el modelo base `badrex/Ethio-ASR-multilingual-600M`. El audio de entrenamiento no se publica con el modelo y no está cubierto por esta licencia.
- Antes de decodificar con el modelo de lenguaje hay que plegar la puntuación (excepto el apóstrofo) y las columnas de etiquetas `[XXX]` al token en blanco, según indica `decoder.json`; la decodificación greedy no requiere este paso.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/snapwre/hohe-asr-afaan-oromo
- Modelo base: https://huggingface.co/badrex/Ethio-ASR-multilingual-600M
- Dataset público de habla: https://huggingface.co/datasets/snapwre/afaan-oromoo-speech
- Hohe Labs: https://hohelabs.com
- Dataset.ET: https://dataset.et
