# zarifemrah/maras-gemma3-12b-4bit

## Resumen

maras-gemma3-12b-4bit es un ajuste fino (fine-tuning) del modelo Gemma 3 12B instructivo de Google, cuantizado a 4 bits y adaptado mediante QLoRA para conversar de forma consistente en el dialecto turco de Kahramanmaras Merkez (Turquía). Lo desarrolla el usuario zarifemrah y se distribuye en formato MLX, pensado para ejecutarse en hardware de Apple (chips de la serie M) mediante la librería mlx-lm.

El modelo parte de mlx-community/gemma-3-12b-it-4bit y aplica un adaptador LoRA sobre las 48 capas del transformer, con rango 32 y un 1,025% de parametros entrenables. El objetivo no es mejorar capacidades generales de razonamiento o codigo, sino preservar el comportamiento del Gemma 3 original mientras se impone un registro linguistico regional muy especifico: morfologia verbal propia (formas en -i, -ici), asimilacion consonántica y un lexico local diferenciado del turco estandar.

Es relevante por su nicho: los modelos de dialectos turcos son escasos y este documenta de forma explícita el conjunto de datos (1.068 dialogos validados), la metodologia de entrenamiento y una evaluacion de "fugas" de turco estandar (0,0 por cada 100 palabras en un conjunto de 10 prompts). Su tamano de 12.772.912.896 parametros y su ventana de contexto heredada de Gemma 3 lo sitúan en la gama media, ejecutable en equipos de consumo con suficiente memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajuste fino QLoRA |
| Parametros totales | 12.772.912.896 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Gemma 3 12B IT) |
| Tipos de cuantizacion | 4 bits (pesos cuantizados del modelo base MLX) |
| Idiomas soportados | Turco (tr), con foco en el dialecto de Kahramanmaras Merkez |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | safetensors (MLX), repositorio de 7,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3, tomado en su variante instructiva de 12B ya cuantizada a 4 bits por mlx-community. Sobre esa base se aplico un ajuste QLoRA con Apple MLX en las 48 capas, con rango 32, escala 2,0 y dropout 0,05, lo que deja un 1,025% de parametros entrenables. No se modifico la arquitectura subyacente ni se realizo poda; el adaptador se fusiona con los pesos cuantizados para producir el checkpoint distribuido.

El conjunto de datos es propio (zarifemrah/maras-dialect-chat): 1.068 dialogos validados de Kahramanmaras Merkez, con 1.585 turnos de asistente sin fugas de turco estandar, expandidos por turno hasta 1.358 muestras de entrenamiento, 154 de validacion y 73 de test. La evaluacion reportada es val loss 2,252, test loss 3,515 (perplejidad 33,607) y 0,0 fugas de turco estandar por cada 100 palabras en una suite de 10 prompts dialectales. No se documenta en la informacion disponible el uso de RLHF o DPO, ni el volumen de tokens de preentrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en turco, con registro dialectal de Kahramanmaras Merkez mantenido de forma consistente.
- Reproduccion de morfologia verbal regional: presente continuo en -i/-im/-in/-ik/-siz/-iler, futuro en -ici y asimilacion -r-l- a -ll-.
- Uso de lexico y fonologia local (por ejemplo iyi a eyi, k a h en palabras como bahim, vahit, coh, yoh).
- Conversacion sobre temas cotidianos, culturales y narrativas regionales.
- Asistencia practica en formato chat (preguntas y respuestas de uso diario).
- Capacidades generales heredadas de Gemma 3 12B IT: razonamiento, codigo y matematicas, aunque no se evaluan ni se garantizan en el dialecto.
- Soporte de plantilla de chat con rol de sistema para fijar el registro linguistico.
- Capacidades multilingues: limitadas en la practica al turco; el modelo esta disenado para responder siempre en el dialecto indicado.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Preservacion linguistica y divulgacion cultural: generar textos, dialogos y material didactico en el dialecto de Kahramanmaras Merkez para documentar morfologia y lexico local, aprovechando que el modelo mantiene el registro de forma consistente.
- Chatbot regional de atencion ciudadana: un asistente conversacional para servicios locales o turismo que responda en el habla de la zona, con un tono calido y familiar, usando el rol de sistema para fijar el dialecto.
- Prototipado de personajes y narrativa: escritura de dialogos para ficcion, teatro o contenido audiovisual ambientado en la region, con 12B de parametros suficiente para mantener coherencia en conversaciones de varios turnos.
- Investigacion en NLP dialectal: banco de pruebas para estudiar transferencia de estilo, LoRA sobre modelos cuantizados y metricas de fuga de registro estandar en turco.
- Educacion y aprendizaje de dialecto: herramienta de practica para hablantes de turco estandar que quieran familiarizarse con las formas verbales y el vocabulario de la zona.
- Despliegue local en Mac: inferencia privada en equipos Apple Silicon mediante mlx-lm, sin enviar conversaciones a servicios en la nube, adecuado para prototipos y demos.
- Generacion de contenido para redes y medios locales: respuestas, publicaciones y guiones en registro dialectal con control de temperatura y penalizacion de repeticion via mlx-lm.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Val loss | 2,252 |
| Test loss | 3,515 |
| Perplejidad (test) | 33,607 |
| Fugas de turco estandar (por 100 palabras, 10 prompts) | 0,0 |
| Muestras de entrenamiento / validacion / test | 1.358 / 154 / 73 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 7,2 GB en 4 bits, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM, con margen adicional para el contexto y el estado de inferencia (orientativo: 9-12 GB en funcion de la longitud de contexto).
- GPU recomendadas: no aplica de forma nativa; el modelo es MLX y esta pensado para Apple Silicon (M1/M2/M3/M4 con 16 GB o mas de memoria unificada). En GPUs NVIDIA no es directamente compatible sin conversion de formato.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; en GPUs consumer NVIDIA requeriria conversion a otro formato (por ejemplo GGUF) no incluida en el repositorio.
- Opciones de despliegue: mlx-lm (chat y API Python), con soporte de sampler y logits processors. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maras-gemma3-12b-4bit | 12,77B | no disponible | Dialecto turco de Kahramanmaras, MLX 4-bit | Gemma | Hugging Face (MLX) |
| mlx-community/gemma-3-12b-it-4bit | 12B aprox. | heredado de Gemma 3 | Base instructiva general, MLX 4-bit | Gemma | Hugging Face |
| google/gemma-3-12b-it | 12B aprox. | heredado de Gemma 3 | Base instructiva general | Gemma | Hugging Face |

La comparativa se limita al modelo base y su version cuantizada, ya que no se dispone de informacion sobre otros modelos de dialecto turco comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos: el corpus procede de un unico dialecto y de una recopilacion limitada (1.068 dialogos), por lo que puede reproducir sesgos locales y estereotipos regionales presentes en los datos.
- Alucinacion: como todo modelo generativo, puede inventar hechos; el ajuste fino no incorpora mecanismos de verificacion y el foco en el estilo puede degradar la precision factual.
- Contexto e idioma: el modelo esta orientado al turco y al dialecto de Kahramanmaras Merkez; su uso en otros idiomas o registros no esta evaluado y puede producir respuestas incoherentes o mezclas de registro.
- Licencia: sujeto a los Gemma Terms of Use; el uso comercial requiere cumplir las condiciones de Google, incluida la aceptacion de la licencia en Hugging Face (acceso con gate).
- Produccion: el checkpoint es MLX 4-bit, lo que limita su despliegue a ecosistema Apple o requiere conversion; no hay benchmarks estandar ni datos de latencia que respalden una puesta en produccion a gran escala.
- Riesgo de sobreajuste al estilo: la metrica de fugas de turco estandar es alta en el conjunto de evaluacion, pero el test loss (3,515) y la perplejidad (33,607) indican margen de mejora en generalizacion.
- Trazabilidad: el autor es un particular y el modelo tiene pocas descargas (69) y ningun "like", por lo que conviene validarlo antes de usos criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zarifemrah/maras-gemma3-12b-4bit
- Repositorio de codigo y scripts de entrenamiento: https://github.com/zarifemrah/maras-llm
- Conjunto de datos: https://huggingface.co/datasets/zarifemrah/maras-dialect-chat
- Modelo base: https://huggingface.co/mlx-community/gemma-3-12b-it-4bit
- Gemma 3 12B IT original: https://huggingface.co/google/gemma-3-12b-it
