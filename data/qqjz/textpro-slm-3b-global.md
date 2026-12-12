# qqjz/TextPro-SLM-3B-Global

## Resumen

TextPro-SLM-3B-Global es un modelo de lenguaje de habla (speech LLM) desarrollado por el autor qqjz que combina un backbone de texto Qwen2.5-3B-Instruct totalmente afinado con el codificador de voz WhisperPro para producir respuestas de texto a partir de audio. Su propuesta central es reducir la brecha de modalidad desde el lado de la entrada: en lugar de inyectar representaciones acústicas densas, el modelo recibe los tokens de la transcripción y antepone un unico vector global de prosodia extraido de la capa 16 del decodificador de WhisperPro. Asi, el LLM conserva sus capacidades semanticas nativas mientras aprende comprension paralinguistica con aproximadamente 1.000 horas de audio de entrenamiento.

El checkpoint publicado corresponde a la etapa 2 original con fusion de anteposicion global (global prepending), en el paso 1272, y acepta clips de audio de hasta 30 segundos. Con 3.000 millones de parametros y una ventana de contexto de 32.768 tokens, esta pensado para investigacion sobre modelos de habla que razonan sobre el contenido linguistico y el tono de la voz sin renunciar a las destrezas de un LLM de texto convencional.

Es relevante ahora porque propone una arquitectura de fusion mucho mas ligera que las aproximaciones de intercalado o de proyeccion token a token, y porque publica pesos, proyector, tokenizer y configuracion de fusion verificados por equivalencia de artefactos. La licencia heredada Qwen Research limita el uso comercial sin autorizacion adicional de Alibaba Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (Qwen2.5-3B-Instruct) + codificador de voz WhisperPro con proyector MLP y fusion por anteposicion global |
| Parametros totales | 3B (backbone de texto) mas proyector y codificador de voz; total exacto no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (other); uso comercial requiere licencia aparte de Alibaba Cloud |
| Formato de pesos | safetensors (llm/ y projector.safetensors), mas tokenizer y textpro_config.json |
| Entrada de audio | mono, 16 kHz, maximo 30 segundos |
| Proyector | 1280 a 2048 a 2048, activacion GELU, BF16 |
| Marcador de prosodia | token con ID 151663 |
| Tamano del repositorio | 6,2 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema de factorizacion en la entrada. La transcripcion del audio se tokeniza como texto normal y se introduce en el backbone Qwen2.5-3B-Instruct, que se afina por completo. En paralelo, WhisperPro extrae caracteristicas de prosodia de la capa 16 de su decodificador, que un proyector MLP de dos capas (1280 a 2048 a 2048, GELU, BF16) comprime en un unico vector global. Ese vector se antepone a los tokens de la transcripcion mediante el marcador de prosodia con ID 151663, de modo que el LLM recibe contenido linguistico y una senal acustica complementaria en su formato nativo.

El entrenamiento se realizo con aproximadamente 1.000 horas de audio para el LLM, segun la model card, y el checkpoint publicado es la etapa 2 en el paso 1272. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de texto ni si se aplicaron fases de RLHF o DPO mas alla del ajuste instructivo heredado de Qwen2.5-3B-Instruct. La innovacion destacable es la fusion por anteposicion global, que evita el intercalado de tokens acusticos y preserva las capacidades semanticas del backbone de texto; la familia incluye variantes con intercalado 5:1 y con segmentacion para audio largo (30Plus).

## Capacidades

- Generacion de respuestas de texto condicionadas por audio de habla, con comprension del contenido linguistico de la transcripcion.
- Comprension paralinguistica basica a partir de un vector global de prosodia (tono, energia y otras caracteristicas acusticas agregadas).
- Razonamiento y generacion de texto heredados del backbone Qwen2.5-3B-Instruct.
- Procesamiento de audio de hasta 30 segundos por clip en esta variante Global.
- Soporte multilingue limitado al ingles segun la model card.
- No se documenta en la informacion disponible soporte de tool calling, function calling ni modos de agente multi-paso especificos de este checkpoint.
- No se documenta modo thinking ni salida de audio sintetizado; la salida es exclusivamente texto.

## Casos de uso

- Analisis de atencion al cliente: procesar grabaciones de llamadas de hasta 30 segundos para extraer intencion y tono emocional del cliente, aprovechando el vector de prosodia para detectar frustracion que la transcripcion no refleja.
- Moderacion de contenido en audio: clasificar clips cortos de voz en plataformas de mensajeria y detectar agresividad o sarcasmo combinando senal acustica y texto transcrito.
- Investigacion en modelos de habla: servir de baseline reproducible para estudiar la fusion por anteposicion global frente a intercalado, con pesos y configuracion de fusion publicados.
- Asistentes de voz para dominios acotados: responder preguntas sobre un clip de voz corto en tareas de soporte interno o FAQ, con contexto de 32.768 tokens para incluir instrucciones extensas.
- Evaluacion de prosodia en entornos clinicos o de bienestar: analizar caracteristicas acusticas agregadas en muestras de voz cortas para estudios exploratorios, siempre con supervision experta.
- Prototipado de pipelines audio-texto: integrar el modelo en experimentos de investigacion que necesiten un LLM de texto enriquecido con prosodia sin reentrenar un codificador acustico completo.
- Analisis de entrevistas y encuestas: resumir respuestas habladas cortas y anotar el tono del hablante para estudios de opinion, con la cautela de que solo admite ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las comprobaciones realizadas son de equivalencia de artefactos (hashes de parametros, proyecciones con entradas sinteticas, embeddings inyectados, logits de siguiente token y generaciones con semilla fija) y no nuevas mediciones de rendimiento. Los resultados experimentales se remiten al paper.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6-7 GB solo para el backbone de 3B, mas el codificador WhisperPro y el proyector; el total exacto no esta disponible.
- En cuantizacion de 8 bits cabria en GPUs consumer de 8-12 GB; en 4 bits, en GPUs de 6-8 GB, aunque no se documentan pesos cuantizados oficiales.
- GPU recomendadas para BF16: A100, H100, L40S o RTX 4090 (24 GB) con margen amplio para audio y contexto.
- Cabe en GPUs consumer: si, en RTX 3090, RTX 4090 y tarjetas de 12 GB o mas en BF16; en 8 GB requeriria cuantizacion no publicada.
- Opciones de despliegue: el repositorio solo contiene pesos, configuracion y tokenizer; el codigo de inferencia se prepara en el repositorio de GitHub del proyecto. No se documenta soporte oficial de vLLM, llama.cpp, Ollama o TGI para la fusion de prosodia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TextPro-SLM-3B-Global | 3B (backbone) | 32.768 tokens | Audio hasta 30 s + texto | qwen-research | Pesos en Hugging Face |
| TextPro-SLM-7B-Global | 7B (backbone) | no disponible | Audio hasta 30 s + texto | qwen-research | Pesos en Hugging Face |
| TextPro-SLM-7B-Interleaving | 7B (backbone) | no disponible | Audio hasta 30 s + texto | qwen-research | Pesos en Hugging Face |
| TextPro-SLM-7B-30Plus | 7B (backbone) | no disponible | Audio segmentado largo | qwen-research | Pesos en Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con otros speech LLM, por lo que la comparativa se limita a parametros, contexto y licencia dentro de la propia familia.

## Limitaciones y advertencias

- Los errores de transcripcion se propagan a la respuesta, ya que el contenido linguistico llega como texto.
- El rendimiento varia con el idioma, las condiciones de grabacion, las caracteristicas del hablante y el dominio; solo se declara soporte de ingles.
- El pooling de prosodia comprime el detalle temporal, por lo que se pierden matices acusticos finos.
- Las respuestas generadas pueden contener alucinaciones.
- La variante Global acepta como maximo 30 segundos de audio; el audio largo requiere los checkpoints 30Plus, que son artefactos separados.
- La salida es texto, no voz sintetizada.
- La licencia qwen-research cubre investigacion y evaluacion no comerciales; el uso comercial exige una licencia separada de Alibaba Cloud.
- Cargar solo el backbone de texto no realiza inferencia de habla con prosodia; es necesario preservar el tokenizer y la configuracion de fusion de textpro_config.json.
- El codigo de inferencia no esta incluido en el repositorio y se prepara por separado, lo que complica la reproducibilidad inmediata.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion externa es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/qqjz/TextPro-SLM-3B-Global
- Paper (OpenReview): https://openreview.net/forum?id=Jsjmo8eX29
- Hugging Face Paper: https://huggingface.co/papers/2605.05927
- GitHub del proyecto: https://github.com/dreamtheater123/TextPro-SLM
- WhisperPro: https://huggingface.co/qqjz/WhisperPro
- WhisperPro-30Plus: https://huggingface.co/qqjz/WhisperPro-30Plus
- TextPro-SLM-7B-Global: https://huggingface.co/qqjz/TextPro-SLM-7B-Global
- TextPro-SLM-7B-Interleaving: https://huggingface.co/qqjz/TextPro-SLM-7B-Interleaving
- TextPro-SLM-7B-30Plus: https://huggingface.co/qqjz/TextPro-SLM-7B-30Plus
- Licencia: https://huggingface.co/qqjz/TextPro-SLM-3B-Global/blob/main/LICENSE
