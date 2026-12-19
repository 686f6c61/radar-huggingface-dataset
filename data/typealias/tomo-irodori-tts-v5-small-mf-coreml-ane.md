# typealias/Tomo-Irodori-TTS-v5-Small-MF-CoreML-ANE

## Resumen

Tomo-Irodori-TTS-v5-Small-MF-CoreML-ANE es un paquete de síntesis de voz (text-to-speech) en japones, empaquetado en formato Core ML y compilado a `.mlmodelc` para ejecutarse integramente en la Apple Neural Engine (ANE), sin uso de GPU ni de CPU como respaldo. Lo publica el usuario `typealias` y deriva del modelo base `Aratako/Irodori-TTS-v5-Small-MF`, combinado con el codificador de voz `Aratako/Semantic-DACVAE-Japanese-32dim` a 48 kHz. Es el paquete de voces en dispositivo de la aplicacion Tomo.

El modelo resuelve la inferencia TTS local en dispositivos Apple con aceleracion neuronal: cinco "buckets" de longitud expuestos como funciones de modelos multifuncion, decodificador DACVAE en dos etapas y un generador de marca de agua AudioSeal incluido. El repositorio ocupa 2,2 GB y el recetario de precision declarado suma 1.217 MB, con una mezcla de pesos INT8, 6 bits y FP16.

Su relevancia radica en el despliegue: permite TTS japones de 48 kHz completamente offline en hardware Apple, con cuantizacion selectiva por bloque del DiT y embeddings de vocabulario en FP16 exactos para los tokens especiales y de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con MeanFlow, codificadores de texto/estilo/prefijo y decodificador DACVAE de dos etapas; empaquetado Core ML multifuncion |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (INT8 por canal simetrico, activaciones FP16), 6-bit Curvature-LDLQ con escala por canal (g=16), W8A8 selectivo AdaLN-SmoothQuant en bloques medios/tardios, FP16 en decodificador y duration predictor, embeddings INT8 group-32 + FP16 exacto en cabecera y cola |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | Core ML compilado (`.mlmodelc`), ficheros `.npy` para embeddings y escalas, `files.json` con tamanos y SHA-256 |

## Arquitectura y entrenamiento

El sistema es un TTS de difusion basado en un DiT con MeanFlow (`dit_step` + `adaln_mf4.npy`), alimentado por un `text_encoder`, un `style_encoder` y un `prefix_encoder`, con atencion de contexto (`dit_context_kv`) y un `duration_predictor`. La salida se sintetiza mediante un decodificador DACVAE de dos etapas (`dacvae_dec_s1`, `dacvae_dec_s2`) a 48 kHz. El paquete convierte el modelo base `Aratako/Irodori-TTS-v5-Small-MF` y el codificador `Aratako/Semantic-DACVAE-Japanese-32dim` a Core ML para ejecucion 100% en ANE (0% GPU, 0% CPU fallback), con cinco buckets de longitud como funciones de modelos multifuncion.

La cuantizacion es el rasgo tecnico destacable: `text_encoder` y `dit_context_kv` usan W8A16 (40,8 dB de SNR en estados ocultos sobre transcripciones de mas de 100 tokens, +12,2 dB respecto a 6 bits); `style_encoder` y `prefix_encoder` usan 6 bits Curvature-LDLQ calibrado con voz japonesa real; `dit_step` aplica AdaLN-SmoothQuant W8A8 solo en los slots medios/tardios verificados `SAFE-10` (36,7% de los FLOPs del DiT), protegiendo en W8A16 los bloques tempranos `b0..b4`, `{b5_attn, b6_mlp, b7_attn, b9_attn}` y todas las proyecciones `{wo, w2}`. El decodificador y el predictor de duracion quedan en FP16 (>53 dB de SNR). El vocabulario usa INT8 group-32 (`int8[102414, 768]` con 24 escalas FP16 por fila) salvo los IDs `0..<1024` y `>=102400`, que se leen en FP16 exacto. No se incluyen el speaker encoder ni el DACVAE encoder: las voces se aportan como embeddings de hablante precalculados (FP32→FP16).

## Capacidades

- Sintesis de voz en japones a 48 kHz con decodificador DACVAE de dos etapas.
- Ejecucion integra en Apple Neural Engine mediante Core ML compilado (`.mlmodelc`).
- Modelos multifuncion con cinco buckets de longitud para adaptar la inferencia a la duracion del texto.
- Control de estilo y prosodia mediante `style_encoder` y `prefix_encoder`.
- Prediccion de duracion integrada (`duration_predictor`).
- Continuacion de audio a partir de latentes generados en el dispositivo.
- Marcado de agua de audio con AudioSeal (Meta, MIT) incluido en el paquete.
- Voces mediante embeddings de hablante precalculados (sin speaker encoder en el bundle).
- No soporta tool calling, agentes, vision ni audio de entrada; es un modelo TTS puro.

## Casos de uso

- Aplicaciones iOS/macOS con lectura en voz alta offline: el paquete se ejecuta al 100% en ANE, sin GPU ni CPU de respaldo, lo que permite integrarlo en apps de lectura o accesibilidad sin conexion y con bajo consumo.
- Asistentes de voz locales en japones: el `duration_predictor` y los cinco buckets de longitud permiten generar respuestas habladas de duracion variable en el dispositivo, sin enviar texto a la nube.
- Audiolibros y contenido narrado en japones: la salida a 48 kHz con decodificador de dos etapas (>53 dB de SNR) es adecuada para narracion de calidad en dispositivos Apple.
- Voces personalizadas por hablante: al aceptar embeddings de hablante precalculados, se pueden intercambiar voces sin reentrenar el modelo, siempre que se respeten las restricciones eticas del modelo base.
- Trazabilidad de audio generado: el generador AudioSeal incluido permite insertar marcas de agua en el audio sintetizado para distinguir contenido generado.
- Prototipado de interfaces conversacionales: la inferencia local en ANE facilita iterar en apps de demostracion sin coste de API ni latencia de red.
- Continuacion de audio en tiempo real: el paquete soporta arrancar desde latentes generados en el dispositivo, util para reproduccion por fragmentos en streaming.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de cuantizacion: 40,8 dB de SNR en estados ocultos del `text_encoder` (W8A16), +12,2 dB frente a 6 bits, y >53 dB de SNR en el decodificador DACVAE en FP16.

## Requisitos de hardware

- Ejecucion exclusiva en Apple Neural Engine (ANE); el paquete declara 0% GPU y 0% CPU fallback.
- Tamano del recetario de precision: 1.217 MB; el repositorio completo ocupa 2,2 GB.
- Hardware objetivo: dispositivos Apple con Neural Engine (iPhone, iPad, Mac con chip Apple Silicon); no se especifican modelos concretos ni versiones minimas de iOS/macOS.
- No cabe en GPU consumer NVIDIA ni en entornos CUDA: el formato es Core ML compilado (`.mlmodelc`), no GGUF ni safetensors.
- Opciones de despliegue: Core ML / ANE en plataformas Apple; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tomo-Irodori-TTS-v5-Small-MF-CoreML-ANE | no disponible | no disponible | solo metricas internas de cuantizacion (40,8 dB SNR text encoder, >53 dB SNR DACVAE) | MIT | Hugging Face, formato Core ML |
| Aratako/Irodori-TTS-v5-Small-MF (modelo base) | no disponible | no disponible | no disponible | MIT (segun el paquete derivado) | Hugging Face |
| Aratako/Semantic-DACVAE-Japanese-32dim | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de parametros para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues declaradas.
- No incluye speaker encoder ni DACVAE encoder: las voces deben aportarse como embeddings de hablante precalculados y la continuacion parte de latentes generados en el dispositivo.
- Restricciones eticas del modelo base: prohibido su uso para suplantacion de identidad o desinformacion.
- La cuantizacion introduce perdida: los bloques tempranos del DiT y las proyecciones `{wo, w2}` se mantienen en W8A16 precisamente para limitar el impacto, pero no hay evaluacion publica de calidad perceptual.
- Dependencia total del ecosistema Apple: no es desplegable en CUDA, Linux ni GPUs consumer NVIDIA.
- Riesgo de alucinacion no aplica en el sentido de texto generado, pero no hay datos sobre fidelidad de pronunciacion ni sobre manejo de texto fuera de dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.
- Licencias de componentes: Irodori-TTS (MIT), Semantic-DACVAE (MIT), ModernBERT-ja-310m (MIT) y AudioSeal (MIT); todas permiten uso comercial, sujetas a las restricciones eticas del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/typealias/Tomo-Irodori-TTS-v5-Small-MF-CoreML-ANE
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Codificador de voz: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
