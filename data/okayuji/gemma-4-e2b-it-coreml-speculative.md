# okayuji/Gemma-4-E2B-it-coreml-speculative

## Resumen

Gemma 4 E2B IT Core ML Speculative es una distribución de pesos del modelo Gemma 4 E2B IT de Google, convertida a formato Core ML y optimizada para ejecutarse en la Apple Neural Engine (ANE) de dispositivos iPhone y Macs con Apple Silicon. El autor de la conversión es el desarrollador independente okayuji, y el paquete se publica bajo licencia Apache 2.0. El modelo base es google/gemma-4-E2B-it, un transformer multimodal de la familia Gemma 4 con capacidades de texto, visión y reconocimiento automático de voz.

La propuesta de valor de este bundle no es el modelo en sí, sino el runtime: incluye una implementación de decodificación especulativa por búsqueda en el prompt (prompt-lookup speculation) que el autor denomina "lossless", es decir, que produce salidas byte a byte idénticas a la decodificación convencional, solo que más rápido cuando el texto generado copia fragmentos del prompt (nombres, fechas, entidades). El paquete ocupa 5,8 GB e incluye codificadores de imagen y audio, y requiere iOS 26 o macOS 26 o superior.

Es relevante ahora porque demuestra inferencia local multimodal sobre la Neural Engine de Apple con aceleración especulativa verificada en dispositivo, un nicho poco cubierto por las distribuciones habituales de GGUF o MLX. No obstante, no es una aplicación lista para instalar: necesita el runtime Swift complementario del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), convertido a Core ML con grafo multifunción |
| Parametros totales | no disponible (modelo base Gemma 4 E2B; "E2B" sugiere ~2B efectivos, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona contextos de 323 tokens en pruebas y limitaciones en telefonos de 6 GB; no se declara el maximo) |
| Tipos de cuantizacion | Cuantizado (tag `quantized`); cabecera de verificacion int8 y cabecera `pal6`; detalles de bits no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (paquete `.mlpackage` / bundle Core ML; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B IT, un transformer multimodal de Google entrenado para texto, visión y audio (reconocimiento automático de voz). Sobre esa base, el autor ha realizado una conversión a Core ML que compila un grafo multifunción ejecutable en la Apple Neural Engine, con un runtime host-side (`ChunkedSpeculativeChain`) que gestiona la caché KV fuera del grafo. Se incluyen codificadores separados de imagen y audio que alimentan soft tokens a la cadena de decodificación.

La innovación técnica destacable es la decodificación especulativa por búsqueda en el prompt (prompt-lookup decoding): el runtime propone fragmentos copiados del prompt como tokens candidatos y el modelo los verifica en un solo paso. El autor reporta que el resultado es bit-exacto respecto a la decodificación sin especulación (mismos hashes SHA-256), con aceleraciones de ×1,22 en tareas extractivas y prácticamente neutras en prosa libre. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones (variante IT).
- Comprensión de imágenes mediante codificador visual integrado.
- Transcripción de voz (reconocimiento automático de voz) mediante codificador de audio.
- Extracción de información estructurada (por ejemplo, JSON con entidades y fechas) a partir de texto.
- Decodificación especulativa sin pérdida de calidad (salida idéntica a la decodificación estándar).
- Reutilización de caché KV entre turnos de conversación (hasta un 96 % de reutilización reportado).
- Ejecución en dispositivo (on-device) en iPhone y Mac con Apple Silicon, sin conexión a servidores.
- Soporte de cámara en vivo para generar leyendas (Live Camera captions) a través de la app complementaria.
- Guardado y restauración de la caché de conversación.
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso con agentes.

## Casos de uso

- Extracción de entidades en local: el modelo convierte notas de texto libre en JSON estructurado (personas, lugares, fechas) sin salir del dispositivo, lo que resulta adecuado para datos sensibles y para escenarios sin conectividad.
- Asistente conversacional offline en iPhone: con reutilización de caché KV (96 % en el tercer turno, TTFT de 1,28 s en iPhone 15), permite conversaciones multi-turno fluidas sin red.
- Descripción de imágenes en tiempo real: el codificador visual y la app complementaria permiten generar leyendas de la cámara en vivo, útil para accesibilidad o catalogación rápida.
- Transcripción de audio a texto en el dispositivo: el codificador de ASR integrado permite dictado o notas de voz sin enviar audio a la nube.
- Prototipado de runtimes Core ML: desarrolladores de iOS pueden estudiar una implementación funcional de grafo multifunción, caché KV host-side y especulación verificada, reutilizable en sus propias apps.
- Automatización de respuestas extractivas: tareas donde la salida copia fragmentos del prompt (rellenar formularios, resumir con citas literales) se benefician de la especulación ×1,22 reportada.
- Evaluación de viabilidad en hardware Apple: equipos que valoran desplegar un LLM multimodal en flota de iPhones pueden medir latencia, carga inicial (120,4 s en A16, 88,9 s en A19) y consumo antes de comprometerse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de rendimiento en dispositivo:

| Medicion | iPhone 15 (A16 / 6 GB) | iPhone 17 Pro (A19 Pro / 12 GB) | Mac M4 Max (cpuOnly) |
|---|---|---|---|
| Decodificacion sin especulacion | 11,9 tok/s (83 ms/tok) | no disponible | 19,0 tok/s (52,5 ms/tok) |
| Decodificacion con especulacion | no disponible (aceptacion 0,74–0,775) | ~16 tok/s (60–64 ms/tok) | 23,1 tok/s (43,3 ms/tok) |
| TTFT con cache KV reutilizada | 1,28 s (96 % reutilizado, 323 tokens) | 1,04 s (83 % reutilizado) | 1,52–1,58 s |
| Carga inicial del modelo | 120,4 s | 88,9 s | no disponible |
| Verificacion de lossless | byte-identico (138 B), 26/35 aceptados | no disponible | byte-identico (212 B), SHA-256 igual |

## Requisitos de hardware

- Almacenamiento: ~5,9 GB en disco con codificadores de imagen y audio.
- VRAM/unified memory: no se especifica; el iPhone 15 con 6 GB de RAM ejecuta el modelo, aunque el autor advierte que el prefill de prompts largos no es viable en teléfonos de 6 GB.
- Dispositivos verificados: iPhone 15 (A16) e iPhone 17 Pro (A19 Pro) con iOS 26; Macs con Apple Silicon en macOS 26 o superior (probado en M4 Max de 128 GB).
- GPU/ANE: usa la Apple Neural Engine con `--compute all`; `cpuOnly` sirve para verificar salidas sin el coste de especialización de kernels.
- Despliegue: runtime Swift propio (`CoreLLMKit`, CLI `corellm-chat`) y app de ejemplo `CoreMLSamples-iOS`; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 43–83 ms/token según dispositivo y modo; la primera ejecución en ANE especializa kernels una vez por lanzamiento, lo que añade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Gemma 4 E2B IT Core ML Speculative (este) | no disponible (~2B efectivos segun nombre) | no disponible | Core ML | Apache 2.0 | On-device Apple, multimodal, especulacion |
| Gemma 4 E2B IT (base, google) | no disponible | no disponible | safetensors | Gemma license (segun modelo base) | Modelo original, sin conversion |
| Distribuciones GGUF de Gemma (llama.cpp) | variable | variable | GGUF | segun modelo base | Inferencia en CPU/GPU generica |
| Formatos MLX para Apple Silicon | variable | variable | MLX | segun modelo base | Inferencia en GPU unificada de Apple |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es una app lista para instalar: requiere el runtime Swift complementario, Xcode 26 y firma de codigo.
- El prefill de prompts largos no es viable en telefonos de 6 GB; los contextos largos solo se recuperan mediante restauracion de KV.
- La especulacion solo aporta ganancias en tareas extractivas (×1,22); en prosa libre es practicamente neutra.
- La carga inicial del modelo es lenta (120,4 s en A16), aunque ocurre una sola vez.
- La primera ejecucion en ANE especializa kernels, lo que introduce latencia adicional por lanzamiento.
- El autor documenta un fallo numerico en la Neural Engine relacionado con la entrada de audio; conviene revisar las notas de audio antes de usarlo en produccion.
- No se documentan sesgos conocidos, pero al ser una conversión del modelo base, hereda los de Gemma 4 E2B IT, no detallados aquí.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fidelidad.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingue concreto.
- La licencia Apache 2.0 del bundle no sustituye necesariamente las condiciones del modelo base de Google; conviene verificar la licencia de Gemma 4 E2B IT para uso comercial.
- El repositorio tiene 0 descargas y 3 likes, por lo que la validación por parte de la comunidad es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/okayuji/Gemma-4-E2B-it-coreml-speculative
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Runtime Swift y app: https://github.com/oka-yuji/coreml-llm-samples
- Guia de configuracion en iPhone: https://github.com/oka-yuji/coreml-llm-samples/blob/main/docs/e2b-speculative-device.md
