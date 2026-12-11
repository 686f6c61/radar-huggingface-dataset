# pantafive/gigaam-v4-rnnt-mlx

## Resumen

GigaAM v4 RNN-T para MLX es una conversión de pesos del modelo de reconocimiento automático del habla GigaAM v4, desarrollado originalmente por el equipo de Salute Developers (Sber) y adaptado por el usuario pantafive para su ejecución en Apple Silicon mediante el framework MLX. El modelo resuelve la transcripción de audio a texto en ruso e inglés, con soporte para texto formateado (con puntuación y mayúsculas) y texto en bruto, así como decodificación en streaming.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue específico: los pesos no están pensados para cargarse con `transformers` ni con herramientas convencionales de Hugging Face, sino exclusivamente a través de la librería `gigaam-swift`, que descarga la revisión fijada y verifica el tamaño y el SHA-256 de cada fichero. El repositorio ocupa 0,5 GB y contiene 239.446.811 parámetros en formato safetensors.

La arquitectura subyacente es un modelo acústico con decodificador RNN-T (transducer), una elección habitual en ASR de producción por su capacidad de alineamiento monotónico y streaming de baja latencia. La licencia MIT facilita su integración en productos comerciales, aunque la disponibilidad de herramientas de inferencia fuera del ecosistema Apple es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acustico con decodificador RNN-T (transducer) |
| Parametros totales | 239.446.811 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del chunking de audio y del VAD incluido) |
| Tipos de cuantizacion | no disponible (pesos en safetensors con el dtype original del checkpoint) |
| Idiomas soportados | russo (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (para MLX); checkpoint original `v4_rnnt.ckpt` |
| Tamano del repo | 0,5 GB |
| Libreria de inferencia | mlx (via gigaam-swift) |
| Modelo base | ai-sage/GigaAM-v4 |

## Arquitectura y entrenamiento

El modelo es un sistema ASR completo basado en RNN-T, con un codificador acústico y un decodificador transducer que produce directamente la secuencia de tokens sin necesidad de un modelo de lenguaje externo. Incorpora dos tokenizers independientes, uno para texto formateado (`v4_rnnt_e2e_tokenizer.model`) y otro para texto en bruto (`v4_rnnt_raw_tokenizer.model`), lo que permite elegir entre salidas con puntuación y mayúsculas o transcripciones literales. El paquete incluye además `vad.ckpt`, el detector de actividad de voz de GigaAM, que segmenta el audio antes de la transcripción y habilita el modo streaming.

La conversión a MLX preserva el dtype de cada tensor y se valida bit a bit contra el checkpoint original, según indica la model card. No se proporcionan en la información disponible datos sobre el volumen de horas de entrenamiento, la composición del corpus (aunque por los idiomas declarados cabe esperar predominio de ruso con presencia de inglés) ni sobre el uso de técnicas de ajuste como RLHF o DPO, que en ASR no resultan habituales. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla en ruso e inglés.
- Salida de texto formateado (puntuación y mayúsculas) o texto en bruto, mediante dos tokenizers distintos.
- Decodificación en streaming, adecuada para transcripción en tiempo real.
- Detección de actividad de voz integrada (VAD) para segmentar audio y filtrar silencios.
- Ejecución nativa en Apple Silicon mediante MLX, con verificación de integridad de los pesos en la carga.
- No se documenta soporte de tool calling, agentes, visión, audio de salida ni modo de razonamiento extendido; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones en ruso: el modelo convierte grabaciones de varias horas en actas con puntuación y mayúsculas gracias al tokenizer formateado, y el VAD incluido permite dividir el audio en segmentos de habla y descartar silencios.
- Subtitulado en directo: el modo streaming del decodificador RNN-T permite emitir texto a medida que llega el audio, con latencia baja, para retransmisiones o videoconferencias en ruso e inglés.
- Asistentes de voz en dispositivos Apple: al ejecutarse sobre MLX en Apple Silicon, puede integrarse en aplicaciones de macOS o iOS con procesamiento local, sin enviar audio a la nube.
- Análisis de llamadas de atención al cliente: la transcripción en bruto facilita el procesamiento posterior con NLP (búsqueda de palabras clave, clasificación de motivos) sin artefactos de formato.
- Generación de actas y notas de voz: la combinación de VAD y tokenizer formateado produce texto listo para publicar a partir de dictáfonos o notas de voz en ruso.
- Investigación en ASR multilingüe ruso-inglés: sirve como línea base reproducible con licencia MIT para experimentos de adaptación de dominio o comparación de decodificadores transducer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente califica el modelo como "el más preciso del catálogo" de gigaam-swift, sin aportar cifras de WER, CER ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 239 millones de parámetros y un repo de 0,5 GB, la huella en memoria es del orden de cientos de megabytes, apta para equipos con memoria unificada modesta.
- GPU recomendadas: el modelo está diseñado para Apple Silicon mediante MLX; no se documenta soporte para CUDA, A100, H100 ni RTX 4090.
- Cabe en hardware de consumo: sí, en Macs con chip Apple Silicon (M1 o posterior), que es el entorno objetivo declarado.
- Opciones de despliegue: exclusivamente `gigaam-swift` (librería del mismo autor) sobre MLX. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Entorno de inferencia | Notas |
|---|---|---|---|---|---|
| pantafive/gigaam-v4-rnnt-mlx | 239 M | ru, en | MIT | MLX / gigaam-swift | Conversion del modelo base con decodificador RNN-T |
| ai-sage/GigaAM-v4 | no disponible | ru, en | MIT | PyTorch (referencia) | Modelo original del que deriva esta conversion |
| Whisper (OpenAI) | variable (39 M - 1,5 B) | multilingue | MIT | transformers, whisper.cpp, etc. | Alternativa generalista con ecosistema amplio; no se dispone de comparacion numerica |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Solo admite ruso e inglés; el rendimiento en otros idiomas no está garantizado.
- La carga debe realizarse a través de `gigaam-swift`, que fija una revisión concreta y verifica SHA-256; cargar los safetensors con otras herramientas puede producir resultados incorrectos.
- No hay soporte documentado para CUDA ni para servidores de inferencia convencionales, lo que limita su uso en infraestructura Linux con GPU.
- Al ser un modelo ASR, puede producir errores de transcripción en audio con ruido, acentos marcados o solapamiento de hablantes; no se documentan tasas de error.
- Riesgo de sesgo derivado de la distribución del corpus de entrenamiento original, no detallado en la información disponible.
- Aunque la licencia es MIT, conviene revisar la licencia del modelo base `ai-sage/GigaAM-v4` y de los ficheros fuente citados en `SOURCE.json` antes de un despliegue comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/pantafive/gigaam-v4-rnnt-mlx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio gigaam-swift: https://github.com/pantafive/gigaam-swift
- Conversor (commit fijado): https://github.com/pantafive/gigaam-swift/tree/667746ae7020385d3a0591089fe2ea8bc5a8962f
- Codigo de referencia GigaAM (commit fijado): https://github.com/salute-developers/GigaAM/tree/323ca6982c2238f9a7dd728e769dce09e1bcb908
- Repositorio GigaAM: https://github.com/salute-developers/GigaAM
