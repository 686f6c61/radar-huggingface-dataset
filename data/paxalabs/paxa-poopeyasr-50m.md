# paxalabs/paxa-poopeyasr-50m

## Resumen

Paxa PoopeyASR-50M es un modelo de reconocimiento automático del habla (ASR) desarrollado por paxalabs, diseñado específicamente para transcripción de tailandés e inglés con soporte para code-switching entre ambos idiomas. Con 50,5 millones de parámetros, es un modelo compacto orientado a inferencia en CPU y dispositivos de borde, lo que lo hace adecuado para aplicaciones de transcripción en tiempo real sin necesidad de GPU.

El modelo emplea una arquitectura CTC (Connectionist Temporal Classification) entrenada mediante destilación de conocimiento, lo que permite obtener un rendimiento competitivo con un tamaño reducido. Soporta transcripción con marcas de tiempo, modo streaming y reconocimiento de variedades dialectales como el isan (tailandés nororiental), además de escenarios de reuniones con micrófono cercano y lejano.

Su relevancia actual radica en la escasez de modelos ASR ligeros y especializados en tailandés que funcionen en hardware modesto, cubriendo casos de uso como subtitulado en vivo, asistentes de voz y transcripción de reuniones en entornos con recursos limitados. La licencia CC BY-SA 4.0 permite uso comercial con atribución y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) con destilacion de conocimiento |
| Parametros totales | 50.531.787 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Tailandes (th), ingles (en), code-switching tailandes-ingles, dialecto isan |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura basada en CTC, un enfoque clásico para ASR que permite alineamiento secuencial sin necesidad de un modelo de lenguaje externo. Según los tags de la model card, el entrenamiento se realizó mediante destilación de conocimiento, lo que sugiere que un modelo profesor de mayor tamaño guió el aprendizaje del modelo compacto de 50M de parámetros. Esta técnica permite que un modelo pequeño capture capacidades de reconocimiento cercanas a las de modelos más grandes.

El modelo está entrenado para soportar code-switching tailandés-inglés, un fenómeno común en el habla cotidiana en Tailandia, así como el dialecto isan. Los tags indican soporte para transcripción con marcas de tiempo, modo streaming y reconocimiento en tiempo real. No se dispone de información detallada sobre el número de tokens de audio, la composición exacta del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o ajuste fino supervisado adicional.

## Capacidades

- Reconocimiento automático del habla (ASR) para tailandés e inglés, incluyendo code-switching entre ambos idiomas.
- Transcripción con marcas de tiempo (timestamps).
- Modo streaming y reconocimiento en tiempo real.
- Reconocimiento del dialecto isan (tailandés nororiental).
- Inferencia en CPU y dispositivos de borde (on-device) gracias a su tamaño reducido.
- Manejo de escenarios de reuniones con micrófono cercano y lejano.
- No se ha documentado soporte de tool calling, function calling ni capacidades de agente.
- No se ha documentado soporte de visión ni audio más allá del ASR.

## Casos de uso

- Subtitulado en vivo para retransmisiones y videoconferencias: el modelo puede generar transcripciones con marcas de tiempo en modo streaming, adecuado para aplicaciones que requieren baja latencia en tailandés e inglés.
- Transcripción de reuniones: con CER de 16,58 en micrófono cercano y 45,45 en micrófono lejano, es útil para actas automáticas en entornos controlados, aunque el rendimiento cae con micrófonos lejanos.
- Asistentes de voz en dispositivos móviles: sus 50M de parámetros permiten ejecución en CPU y dispositivos de borde, ideal para dictado por voz y comandos sin conexión.
- Atención al cliente automatizada en tailandés: permite transcribir llamadas o mensajes de voz para su posterior procesamiento por un sistema de NLP o un chatbot.
- Transcripción de contenido audiovisual tailandés: útil para generar subtítulos en plataformas de vídeo, incluyendo contenido con mezcla de inglés y tailandés.
- Herramientas de accesibilidad: transcripción en tiempo real para personas con discapacidad auditiva en entornos de habla tailandesa, ejecutable en hardware de bajo coste.
- Procesamiento de audio en entornos con recursos limitados: al no requerir GPU, puede desplegarse en servidores modestos o dispositivos embebidos para transcripción por lotes.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| Thai ASR Leaderboard (clips completos) | Weighted CER (index) | 13,33 |
| Thai ASR Leaderboard (streaming) | Weighted CER (index) | 13,84 |
| FLEURS Thai | CER | 7,27 |
| Isan | CER | 5,49 |
| TVSpeech | CER | 5,28 |
| GigaSpeech 2 Thai | CER | 10,29 |
| Reuniones, microfono cercano | CER | 16,58 |
| Reuniones, microfono lejano | CER | 45,45 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (50M de parámetros, aproximadamente 200 MB en fp32); puede reducirse aún más con cuantización, aunque no se documentan formatos de cuantización específicos.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en cualquier GPU consumer y en dispositivos de borde (Raspberry Pi, móviles de gama media) según los tags del modelo.
- Opciones de despliegue: PyTorch nativo; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a modelos de lenguaje, no a ASR CTC).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paxa PoopeyASR-50M | 50,5M | th, en, isan | no disponible | CC BY-SA 4.0 | Gated en Hugging Face |
| Whisper (small) | 244M | Multilingue (99 idiomas) | 30 s de audio | MIT | Abierto |
| Whisper (tiny) | 39M | Multilingue (99 idiomas) | 30 s de audio | MIT | Abierto |
| Wav2Vec2 (base) | 95M | Multilingue (preentrenado) | no disponible | MIT/Apache 2.0 | Abierto |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, idiomas y licencia.

## Limitaciones y advertencias

- El acceso al modelo está restringido (gated): requiere aceptar condiciones en Hugging Face antes de su descarga.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false).
- El rendimiento cae significativamente en escenarios de micrófono lejano (CER de 45,45), lo que limita su uso en entornos ruidosos o con distancia al hablante.
- El modelo está especializado en tailandés e inglés; no se ha documentado soporte para otros idiomas.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos no cubiertos o code-switching complejo.
- La licencia CC BY-SA 4.0 permite uso comercial pero exige atribución y compartir las obras derivadas bajo la misma licencia.
- No se documentan sesgos específicos, pero al estar entrenado principalmente en tailandés e inglés, puede presentar sesgos hacia variedades dialectales no representadas.
- No se dispone de información sobre el dataset de entrenamiento, lo que dificulta evaluar posibles sesgos demográficos o geográficos.
- El modelo es de tipo CTC sin modelo de lenguaje externo, lo que puede afectar a la fluidez y corrección gramatical en comparación con sistemas basados en secuencias completas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
