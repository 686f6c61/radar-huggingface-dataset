# shivrajgurjar/Wrythm-Echo-0

## Resumen

Wrythm Echo-0 es un motor de síntesis de voz (text-to-speech) desarrollado por Wrythm Labs y publicado por el usuario shivrajgurjar en Hugging Face. Se presenta como un modelo autónomo de 49,6 MB que genera audio nativo a 48 kHz manteniendo las 12 capas del transformer y los 16 codebooks acústicos RVQ del modelo base, OpenMOSS-Team/MOSS-TTS-Nano-100M. Su propuesta principal es la eliminación total del codificador de audio en tiempo de ejecución, sustituido por 14 estados emocionales precalculados, lo que reduce el peso y permite inferencia completamente offline.

El modelo se orienta a despliegues en el borde (edge AI) y a entornos con recursos limitados, donde un TTS de menos de 50 MB con calidad de audio a 48 kHz resulta atractivo. Emplea cuantización GPTQ sobre centroides gaussianos y codificación Huffman canónica para comprimir los pesos, además de un decodificador de forma de onda de 127 niveles y 9,26 MB.

La relevancia actual del modelo reside en su tamaño reducido y su licencia Apache-2.0, que facilita la integración comercial. No obstante, la información pública disponible es escasa: el repositorio de Hugging Face figura con 0,0 GB y 0 descargas, y la model card no detalla la composición del dataset de entrenamiento ni los datos de preentrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codebooks acústicos RVQ (16 codebooks), basado en MOSS-TTS-Nano-100M; decodificador de forma de onda de 127 niveles |
| Parametros totales | no disponible (peso del paquete: 49,6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ-ECSQ (Block-Cholesky Hessian), codificación Huffman canónica de 2 símbolos (~2,8 bits/peso), alineación FP16 de escalas y normas |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (paquete propio distribuido vía SDK de Python; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

Wrythm Echo-0 parte del modelo OpenMOSS-Team/MOSS-TTS-Nano-100M, un TTS de aproximadamente 100M de parámetros. La adaptación conserva las 12 capas del transformer y los 16 codebooks RVQ, pero elimina el codificador de audio de 10,45M parámetros (`encoder = None`). En su lugar, el sistema utiliza 14 estados emocionales RVQ nativos a 48 kHz precalculados para dos voces, ADAM y EVE, almacenados en un "persona vault" de 56 KB. Esto evita codificar una referencia de audio en tiempo de ejecución.

La compresión se realiza mediante GPTQ en orden de activación con descomposición Block-Cholesky de la Hessiana, proyectando los pesos sobre centroides gaussianos analíticos con zona muerta y aplicando después codificación Huffman canónica conjunta de 2 símbolos. El decodificador de forma de onda de 127 niveles ocupa 9,26 MB. La model card menciona también un ajuste QAT-Heal de alineación FP16 sin bytes adicionales sobre las 16 cabeceras RVQ (con `ln_f_cos = 0.9934`), una reducción del vocabulario inglés a 6.006 filas activas y un mecanismo de CFG dividido por codebooks (`Wrythm-NaturalCFG`), donde los codebooks RVQ 0..3 reciben guiado y los RVQ 4..15 se dejan intactos. No se detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz en inglés a 48 kHz nativos con inferencia completamente offline.
- Dos voces predefinidas: `adam` y `eve`.
- Ocho estados emocionales por voz: `natural`, `jarvis`, `cry`, `whisper`, `laugh`, `sigh`, `electric` y `pivot`.
- Control de prosodia situacional y pausas por cláusulas dependientes del texto.
- Protección automática contra desbordamiento de EOS ("anti-babble EOS guard").
- Generación de audio a velocidad en tiempo real o superior (1,09x–1,17x RT en GPU T4 según la model card).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de entrada ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Asistentes de voz embebidos: el paquete de 49,6 MB cabe en dispositivos con almacenamiento y memoria reducidos, y la inferencia offline permite generar respuestas habladas sin conexión ni servicios en la nube.
- Lectura de notificaciones y accesibilidad: integración en aplicaciones de escritorio o móviles para convertir texto en voz a 48 kHz con prosodia natural, útil para lectores de pantalla y sistemas de accesibilidad.
- Videojuegos y experiencias interactivas: las dos voces y los ocho estados emocionales permiten dotar a personajes no jugadores de respuestas habladas con variación expresiva sin cargar un motor TTS pesado.
- Audioguías y contenido pregrabado dinámico: generación de locuciones en inglés para museos, kioscos o aplicaciones turísticas donde el contenido cambia con frecuencia y se requiere audio de calidad.
- Prototipado rápido de interfaces conversacionales: el SDK de Python y la CLI `wrythm-tts` permiten validar flujos de voz en pocas líneas de código antes de invertir en infraestructura mayor.
- Sistemas de domótica y robótica de bajo consumo: la velocidad de inferencia superior al tiempo real en una T4 y la ausencia de codificador en tiempo de ejecución facilitan respuestas habladas en dispositivos con GPU modesta o aceleradores de borde.
- Generación de avisos automatizados en inglés: mensajes de estado, alertas o confirmaciones con entonación controlada mediante los estados emocionales predefinidos.

## Benchmarks y rendimiento

La model card incluye resultados de calidad de audio y velocidad medidos sobre seis pistas de 48 kHz no vistas, con el paquete autónomo de 49,6 MB:

| Pista | Voz y emoción | UTMOS (/5,0) | WER Whisper | WavLM Lock | Velocidad (T4) |
|---|---|---|---|---|---|
| ADAM J.A.R.V.I.S. | `adam` · `jarvis` | 4,303 | 0,0% | 0,985 | 1,09x RT |
| ADAM Natural | `adam` · `natural` | 4,319 | 0,0% | 0,974 | 1,10x RT |
| ADAM Emotional Cry | `adam` · `cry` | 4,368 | 0,0% | 0,965 | 1,12x RT |
| EVE Intimate Whisper | `eve` · `whisper` | 4,246 | 0,0% | 0,969 | 1,14x RT |
| EVE Electric | `eve` · `electric` | 4,240 | 0,0% | 0,967 | 1,11x RT |
| EVE Laugh | `eve` · `laugh` | 4,253 | 0,0% | 0,962 | 1,17x RT |
| Promedio (6 pistas) | 49,6 MB · sin codificador | 4,288 | 0,0% | 0,970 | 1,12x RT |

La model card indica además un UTMOS maestro de 4,415 frente al techo FP32 de 4,456 para el decodificador de forma de onda. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete pesa 49,6 MB y la model card reporta ejecución en una GPU T4, por lo que el consumo de memoria debería ser muy reducido.
- GPU recomendadas: NVIDIA T4 es la única referencia medida (1,09x–1,17x RT). No se documentan pruebas en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no se confirma oficialmente, pero el tamaño del paquete sugiere que cabría en GPUs de consumo; no hay datos verificados.
- Opciones de despliegue: SDK de Python (`wrythm_echo0`) y CLI `wrythm-tts` distribuidos desde el repositorio de GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: velocidad superior al tiempo real en T4 (1,09x–1,17x RT según la emoción). No se aportan cifras de latencia absoluta ni de throughput en otros hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrythm Echo-0 | no disponible (49,6 MB de pesos) | no disponible | UTMOS 4,288; WER 0,0%; 1,12x RT en T4 | Apache-2.0 | Hugging Face y GitHub |
| OpenMOSS-Team/MOSS-TTS-Nano-100M | ~100M | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face |
| Otras alternativas TTS de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de otros modelos TTS comparables en la información proporcionada, por lo que la comparativa queda limitada al modelo base.

## Limitaciones y advertencias

- Solo admite inglés; no se documenta soporte multilingüe.
- El repositorio de Hugging Face figura con 0,0 GB y 0 descargas, lo que plantea dudas sobre la disponibilidad real de los pesos en el hub; la instalación se realiza vía SDK desde GitHub.
- No se detalla la composición del dataset de entrenamiento ni los datos del modelo base, lo que dificulta evaluar sesgos.
- El WER del 0,0% reportado procede de una evaluación con Whisper sobre seis pistas concretas; no debe interpretarse como una garantía general de inteligibilidad en todos los dominios.
- Las emociones disponibles son un conjunto cerrado de ocho estados precalculados; no hay clonación de voz ni control fino de prosodia más allá de las pausas por cláusulas.
- La eliminación del codificador implica que no se puede usar una referencia de audio arbitraria en tiempo de ejecución.
- No se especifican los formatos de pesos ni la compatibilidad con herramientas estándar de inferencia (vLLM, llama.cpp, etc.).
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base MOSS-TTS-Nano-100M antes de un uso comercial.
- Riesgo de alucinación acústica o artefactos en textos largos o fuera del dominio inglés, aunque la model card menciona una protección anti-babble EOS.

## Enlaces

- Hugging Face: https://huggingface.co/shivrajgurjar/Wrythm-Echo-0
- Repositorio GitHub y SDK: https://github.com/theshivrajgurjar/wrythm-echo-0
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M
