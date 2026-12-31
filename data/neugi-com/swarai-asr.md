# neugi-com/swarai-asr

## Resumen

SWARAI ASR es un ajuste fino completo (full fine-tune) de Whisper large-v3, con 1.543 millones de parámetros, desarrollado por NeuGI (laboratorio de IA con sede en Yakarta) para la transcripción de narración en indonesio. El modelo parte de `openai/whisper-large-v3` y se entrena durante 3 épocas sobre 14,63 horas de audio de narración en indonesio, con el objetivo de mejorar la precisión en ese dominio concreto frente al modelo base.

La propuesta es especializada: en el conjunto de evaluación dentro del dominio (225 líneas de narración de un mismo narrador y un mismo libro), el modelo reporta un WER del 9,73 % frente al 12,36 % de Whisper large-v3, lo que supone una mejora relativa del 21,3 %. Sin embargo, fuera de ese dominio el modelo base es mejor: en FLEURS indonesio, SWARAI ASR obtiene un 9,62 % de WER frente al 5,85 % del base. Es, por tanto, una herramienta de nicho para narración en indonesio, no un sustituto general de Whisper large-v3.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato safetensors y un tamaño de repositorio de 6,2 GB. Forma parte del stack privado de IA indonesia de NeuGI (MotherShip como contenedor, SMAR como cerebro y SWARAI como voz), pensado para ejecutarse en la máquina del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), ajuste fino de openai/whisper-large-v3 |
| Parametros totales | 1.543.490.560 (aproximadamente 1,55B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (Whisper large-v3 procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en fp32 |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SWARAI ASR hereda la arquitectura de Whisper large-v3: un transformer encoder-decoder diseñado para reconocimiento automático del habla, con 1,55B de parámetros. El ajuste es completo (full fine-tune), no un adaptador, y se realizó durante 3 épocas sobre 14,63 horas de audio de narración en indonesio procedente de un único narrador y un único libro.

La model card indica que el entrenamiento se verificó mediante una remedición independiente el 1 de diciembre de 2026, publicada en el repositorio, con decodificación greedy, fp32 y WER normalizado. No se documentan detalles sobre el uso de RLHF, DPO ni otras técnicas de alineación, ni la composición exacta del dataset más allá de las horas y el dominio descritos. Tampoco se documenta la procedencia upstream del corpus de narración, algo que el propio autor reconoce explícitamente.

## Capacidades

- Transcripción de voz a texto (ASR) en indonesio, orientada a narración y material de lectura en voz alta.
- Decodificación greedy con el pipeline estándar de Whisper (`WhisperForConditionalGeneration` + `WhisperProcessor`).
- Entrada de audio a 16 kHz mono.
- Tarea de transcripción (`transcribe`); no se documenta soporte de traducción ni de otras tareas de Whisper.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio.
- Capacidad multilingüe limitada al indonesio según los metadatos del modelo.

## Casos de uso

- Transcripción de audiolibros y narración en indonesio: es el caso para el que se entrenó el modelo; en ese dominio concreto reduce el WER un 21,3 % frente a Whisper large-v3, por lo que es adecuado para pipelines de producción de audiolibros con narradores similares al del corpus de entrenamiento.
- Subtitulado de contenido narrado en indonesio: el modelo puede generar transcripciones con marcas de tiempo usando el pipeline estándar de Whisper, útil para vídeos educativos o documentales narrados.
- Archivado y búsqueda de material de lectura en voz alta: transcripción offline en la máquina del usuario, coherente con el enfoque de privacidad de NeuGI (los datos de voz no salen del equipo).
- Evaluación de pipelines de fine-tuning: el repositorio incluye receta de entrenamiento, protocolo de evaluación e informe de verificación, por lo que sirve como referencia reproducible para investigadores que quieran replicar el proceso.
- Integración en el stack MotherShip de NeuGI: el modelo actúa como "oído" especializado dentro de un sistema local de IA indonesia, junto a SMAR y SWARAI Nano.
- Benchmark de dominio para ASR en indonesio: útil como punto de comparación en estudios sobre degradación fuera de dominio, dado que el propio autor publica los resultados en FLEURS.

## Benchmarks y rendimiento

| Metrica | SWARAI ASR | Whisper large-v3 (base) |
|---|---|---|
| WER en dominio (225 líneas de narración) | 9,73 % | 12,36 % |
| Mejora relativa en dominio | 21,3 % | — |
| Líneas perfectas (en dominio) | 40/225 | 20/225 |
| WER en FLEURS indonesio | 9,62 % | 5,85 % |

Los datos en dominio corresponden a una medición del 1 de diciembre de 2026 con decodificación greedy, fp32 y WER normalizado, sobre 225 líneas de narración del dominio de entrenamiento (un narrador, un libro, 14,63 horas de entrenamiento). Los resultados de FLEURS muestran que el modelo base es claramente superior fuera de dominio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 6,2 GB de pesos más overhead de activaciones; en la práctica, alrededor de 8-10 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 8-10 GB de VRAM para fp32; A100, H100 o RTX 4090 ofrecen margen sobrado. En consumer GPU, una RTX 3080/3090 o RTX 4070/4080 en adelante son adecuadas.
- Cuantización: la model card no documenta versiones cuantizadas de este modelo; el tier Nano de NeuGI (Whisper tiny q5_1) cubre el caso de hardware más limitado.
- Opciones de despliegue: Transformers (`WhisperForConditionalGeneration` + `WhisperProcessor`) es la vía documentada; al ser un Whisper estándar en safetensors, es compatible con frameworks habituales de ASR (por ejemplo, vLLM o TGI para Whisper, aunque no se documentan en la model card).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en indonesio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWARAI ASR | 1,55B | Ventanas de 30 s (Whisper) | WER 9,73 % en dominio; 9,62 % en FLEURS | Apache 2.0 | Hugging Face |
| Whisper large-v3 | 1,55B | Ventanas de 30 s (Whisper) | WER 12,36 % en dominio; 5,85 % en FLEURS | Apache 2.0 (MIT en código) | Hugging Face / OpenAI |
| SWARAI ASR Nano | No disponible (Whisper tiny q5_1) | Ventanas de 30 s (Whisper) | No disponible | No disponible en la información | Stack NeuGI |

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy estrecho: narración en indonesio de un único narrador y un único libro. Fuera de ese dominio rinde peor que Whisper large-v3 (9,62 % frente a 5,85 % en FLEURS indonesio).
- La procedencia upstream del corpus de entrenamiento no está documentada; la licencia Apache 2.0 cubre los pesos, no los datos de entrenamiento. Los titulares de derechos pueden contactar con el autor para corrección o retirada.
- Riesgo de alucinación propio de los modelos Whisper en audio con ruido, silencios o música; no se documentan mitigaciones específicas.
- Solo soporta indonesio; no se documenta soporte multilingüe ni de traducción.
- No se documentan versiones cuantizadas ni benchmarks de latencia/throughput.
- El número de descargas (64) y likes (2) es muy bajo, lo que indica poca validación comunitaria independiente más allá del informe de verificación del propio autor.
- Para uso comercial, la licencia Apache 2.0 es permisiva, pero conviene revisar la procedencia de los datos de entrenamiento antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/neugi-com/swarai-asr
- Web de NeuGI: https://neugi.com
- MotherShip: https://www.neugi.com/#mothership
- Modelos de NeuGI: https://www.neugi.com/models
- Contacto: rangga@neugi.com
- Modelo base: https://huggingface.co/openai/whisper-large-v3
