# sanggusti/gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1

## Resumen

`sanggusti/gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1` es un modelo de generacion de texto derivado de la familia Qwen 3.5 (tag `qwen3_5_text`), afinado mediante supervisado (SFT) con la libreria TRL. El identificador sugiere un entrenamiento orientado a razonamiento matematico sobre el dataset GSM8K en ingles, con una variante de dificultad "medium" y semilla "s01m", y con el sufijo "r1" que apunta a un formato de respuesta estilo razonamiento. El autor es el usuario de Hugging Face `sanggusti`.

El modelo cuenta con 1.881.825.088 parametros totales (aproximadamente 1,88 mil millones) segun los pesos en safetensors, y el repositorio ocupa 7,7 GB. Se distribuye en formato safetensors para la libreria transformers y es compatible con endpoints. La model card esta generada automaticamente por la plataforma y no contiene informacion sustantiva sobre datos de entrenamiento, hiperparametros ni evaluacion.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: se trata de un experimento de fine-tuning de un unico autor, sin descargas ni valoraciones, sin licencia declarada y sin documentacion tecnica. Resulta util como referencia de un pipeline SFT sobre un modelo base pequeno de la familia Qwen 3.5, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tag `qwen3_5_text`); detalles no disponibles |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponibles (el nombre del modelo sugiere entrenamiento en ingles sobre GSM8K) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen 3.5, segun el tag `qwen3_5_text` del repositorio. El modelo se ha afinado mediante SFT (supervised fine-tuning) usando TRL, tal y como indican los tags `trl` y `sft`. El identificador del modelo sugiere que el conjunto de entrenamiento es GSM8K en ingles, con una configuracion etiquetada como "language_medium" y una semilla "s01m", y que el formato de salida sigue un estilo de razonamiento ("r1").

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modos de pensamiento, etc.). La model card no aporta hiperparametros, regimen de precision ni detalles del proceso de preprocesamiento. Todo ello debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` del repositorio.
- Razonamiento matematico orientado a problemas tipo GSM8K, a juzgar por el nombre del modelo y el sufijo "r1".
- Formato de respuesta con razonamiento previo (estilo cadena de pensamiento), inferido del sufijo "r1"; no confirmado en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el entrenamiento parece centrado en ingles.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponibles.

## Casos de uso

- Experimentacion academica con SFT: el modelo sirve como punto de partida para reproducir o comparar pipelines de fine-tuning supervisado sobre un modelo base pequeno de Qwen 3.5, usando TRL como framework.
- Evaluacion de razonamiento matematico en ingles: adecuado para probar la calidad de respuestas en problemas tipo GSM8K y comparar el efecto del SFT frente al modelo base.
- Prototipado de asistentes conversacionales ligeros: con aproximadamente 1,88 mil millones de parametros, puede desplegarse en entornos de desarrollo con recursos modestos para validar flujos conversacionales.
- Generacion de cadenas de razonamiento para investigacion: util para estudiar como el formato de respuesta con razonamiento previo afecta a la precision en tareas aritmeticas.
- Base para ablaciones de hiperparametros: al ser un checkpoint con semilla identificable ("s01m") y dificultad etiquetada ("medium"), permite comparar variantes del mismo autor en condiciones controladas.
- Docencia y formacion: ejemplo practico de publicacion de un modelo afinado en Hugging Face con safetensors y compatibilidad con endpoints, para ilustrar el ciclo completo de SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos (1,88 mil millones de parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,9 GB para pesos; en 4 bits, aproximadamente 1 GB, aunque no se distribuyen pesos cuantizados en el repositorio.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) deberia poder ejecutar el modelo en fp16; para cuantizaciones de 4 bits bastaria con 4-6 GB.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas, siempre que se gestione la longitud de contexto.
- Opciones de despliegue: transformers (libreria declarada), TRL para reentrenamiento, y potencialmente vLLM, TGI o llama.cpp si se generan conversiones (no documentadas en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1 | 1,88 mil millones | no disponible | no disponible | Hugging Face, 0 descargas | Fine-tuning SFT sobre Qwen 3.5, sin documentacion |
| Qwen2.5-1.5B-Instruct | 1,54 mil millones | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 (segun documentacion publica) | Hugging Face, ampliamente usado | Modelo base oficial con model card completa |
| Qwen2.5-3B-Instruct | 3,09 mil millones | 32.768 tokens (segun documentacion publica de Qwen) | Qwen license (segun documentacion publica) | Hugging Face, ampliamente usado | Alternativa de mayor tamano en la misma familia |
| SmolLM2-1.7B-Instruct | 1,71 mil millones | 8.192 tokens (segun documentacion publica) | Apache 2.0 (segun documentacion publica) | Hugging Face, ampliamente usado | Modelo pequeno con documentacion completa |

La comparativa con modelos oficiales de la familia Qwen se ofrece como referencia de categoria; los datos de esos modelos provienen de su documentacion publica y no de la informacion proporcionada en esta ficha. El modelo objeto de esta ficha carece de datos verificables de rendimiento, contexto o licencia, por lo que la comparacion debe tomarse con cautela.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card esta generada automaticamente y no contiene informacion sobre datos, hiperparametros ni evaluacion.
- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribucion; es imprescindible contactar con el autor antes de cualquier uso en produccion.
- Riesgo de alucinacion: sin datos de evaluacion ni de alineamiento (RLHF/DPO documentado), el modelo puede generar respuestas plausibles pero incorrectas, especialmente en matematicas fuera del dominio de entrenamiento.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos de genero, idioma o dominio.
- Limitaciones de idioma: el entrenamiento parece centrado en ingles (GSM8K en ingles); el rendimiento en castellano es incierto.
- Contexto desconocido: se desconoce la longitud maxima de contexto soportada, lo que impide planificar cargas de trabajo con entradas largas.
- Sin senales de adopcion: 0 descargas y 0 valoraciones en el momento de la consulta, lo que reduce la confianza en su calidad y mantenimiento.
- Fecha de creacion futura (2026-12-05) en los metadatos: conviene verificar la integridad del repositorio antes de usarlo.
- No se distribuyen pesos cuantizados: el despliegue en entornos con poca VRAM requerira conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://ml2co2.github.io/impact
- Repositorio TRL: https://github.com/huggingface/trl
- Documentacion de transformers: https://huggingface.co/docs/transformers
