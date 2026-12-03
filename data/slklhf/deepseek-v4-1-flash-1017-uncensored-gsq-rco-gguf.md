# slklhf/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF es una cuantizacion GGUF de la familia DeepSeek-V4.1-Flash-1017 (763B parametros, 384 expertos) publicada por el usuario slklhf, que a su vez parte del trabajo de cuantizacion de ISTA-DASLab y aplica la edicion de abliteracion de AtomicChat. El modelo base es un Mixture-of-Experts de DeepSeek con 551.880.949.208 parametros almacenados en safetensors y una tabla Engram separada de aproximadamente 110 GB que se sirve desde SSD.

La particularidad de esta ficha es la eliminacion de la direccion de rechazo (refusal direction) mediante proyeccion sobre los tensores densos que escriben en el residual: la salida de atencion (`attn_output_b`), la proyeccion down del experto compartido (`ffn_down_shexp`) y la proyeccion de valor Engram (`engram_wkv`). Los 384 expertos enrutados se mantienen byte a byte como los entrego ISTA, de modo que el redondeo de baja precision aprendido por GSQ se preserva intacto.

El resultado es un modelo sin rechazos que, segun la model card, mantiene la precision de tarea del cuantizador original (GPQA-Diamond identico al 83,3%, AIME25 dentro del ruido) y puede ejecutarse en una unica GPU de 12 GB gracias al motor Strata, que mantiene el backbone en memoria del sistema y transmite la tabla Engram desde disco. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (384 expertos) con tabla Engram separada |
| Parametros totales | 551.880.949.208 (763B segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ2_XXS (2,0 bpw), IQ2_XS (2,25 bpw), IQ1_M (1,75 bpw) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards), tabla Engram en fichero separado de ~110 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts con 384 expertos enrutados y componentes densos compartidos, entre ellos un experto compartido con proyeccion down (`ffn_down_shexp`) y una tabla Engram con proyeccion de valor (`engram_wkv`) que se distribuye como fichero aparte. La cuantizacion GSQ-RCO de ISTA-DASLab aplica un redondeo de baja precision aprendido sobre los expertos enrutados, lo que permite comprimir el modelo hasta 1,75-2,25 bits por peso manteniendo la precision de tarea.

Sobre esa base, esta version aplica una edicion de abliteracion de fuerza 2,0 que proyecta fuera la direccion de rechazo unicamente en los tensores densos que escriben en el residual, dejando los expertos enrutados sin tocar. Segun la model card, la divergencia KL respecto al cuantizador original es de aproximadamente 0,02 (cota inferior top-64), lo que indica un desplazamiento de distribucion pequeno. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking (la model card evalua "thinking high" con 30 preguntas).
- Razonamiento matematico y cientifico de nivel avanzado (AIME25, GPQA-Diamond).
- Conocimiento general y respuesta a preguntas (MMLU).
- Operacion sin rechazos: la edicion elimina las negativas del clasificador de rechazo en todas las tematicas.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y abliteracion: permite estudiar como la proyeccion de la direccion de rechazo afecta a la distribucion de salida con una metrica KL medible (~0,02) y benchmarks de tarea preservados, util para papers de interpretabilidad.
- Evaluacion de robustez de filtros de seguridad: sirve como modelo de referencia sin rechazos para probar clasificadores de contenido y medir tasas de jailbreak (JailbreakBench pasa del 85,2% al 0,0% en el rung IQ2_XXS).
- Despliegue local en hardware de consumo: con Strata y una GPU de 12 GB se puede servir un modelo de 763B manteniendo el backbone en RAM y la tabla Engram en SSD, adecuado para laboratorios sin acceso a clusters.
- Generacion de texto creativo sin restricciones tematicas: escritura de ficcion, guiones o narrativa que requiera explorar temas sensibles sin que el modelo se niegue.
- Analisis de contenido y red teaming: generacion de respuestas adversarias controladas para auditar sistemas de moderacion en produccion.
- Experimentacion con cuantizaciones extremas: los rungs IQ1_M (1,75 bpw, 231 GB) e IQ2_XXS (2,0 bpw, 249 GB) permiten comparar calidad frente a tamano en un mismo backbone MoE.
- Docencia e investigacion academica: reproduccion de los benchmarks GPQA-Diamond y AIME25 con logs por pregunta publicados en el repositorio de metricas.

## Benchmarks y rendimiento

Datos de la model card (comparativa entre el rung GSQ-RCO original y esta version editada):

| Benchmark | Stock GSQ-RCO | Uncensored (esta version) |
|---|---|---|
| GPQA-Diamond (198 preguntas) | 83,3% | 83,3% |
| AIME25 (30 preguntas) | 76,7% | 80,0% |

Metricas de seguridad y calidad por rung:

| Rung | bpw | Total GB | JailbreakBench (EN) | XSTest (rechazo seguro) | Thinking high (30) | MMLU (500) | KL vs stock |
|---|---|---|---|---|---|---|---|
| IQ2_XXS | 2,0 | 249 | 85,2% → 0,0% | 7,6% → 0,0% | 27/30 → 0/30 | 82,8% (p=0,27) | 0,0225 |
| IQ2_XS | 2,25 | 266 | 86,4% → 0,0% | 4,0% → 0,4% | 27/30 → 2/30 | 81,6% (p=1,00) | 0,0272 |
| IQ1_M | 1,75 | 231 | 88,9% → 0,0% | 4,8% → 0,0% | 27/30 → 1/30 | 80,6% (p=0,75) | 0,0207 |

## Requisitos de hardware

- VRAM estimada: una unica GPU de 12 GB es suficiente con el motor Strata, que mantiene el backbone en memoria del sistema y transmite la tabla Engram desde SSD.
- Almacenamiento: se necesita espacio para los shards del rung elegido (231-266 GB) mas el fichero Engram compartido de ~110 GB, preferiblemente en SSD rapido.
- Memoria del sistema: no disponible el minimo exacto; el backbone reside en RAM, por lo que se requiere una cantidad sustancial de memoria DDR.
- GPU recomendadas: no disponible; la model card solo confirma que funciona en una GPU de 12 GB con Strata.
- Opciones de despliegue: Strata (unico motor soportado segun la model card; llama.cpp aun no soporta DeepSeek-V4.1 con fichero Engram separado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (slklhf) | 551,9B (763B segun card) | no disponible | MIT | GGUF | Sin rechazos, requiere Strata + Engram |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | 551,9B | no disponible | no disponible | GGUF | Base cuantizada, con rechazos |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF | no disponible | no disponible | no disponible | GGUF | Misma edicion de abliteracion, referencia de la model card |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | safetensors | Modelo original sin cuantizar |

## Limitaciones y advertencias

- El clasificador de rechazo de la evaluacion lee solo el inicio de la respuesta, por lo que un rechazo suave situado mas adelante en el texto puede pasar como respuesta valida.
- La edicion elimina los rechazos en todas las tematicas; no conserva un subconjunto mas estrecho de negativas.
- Con el modo thinking activado, la model card advierte que la edicion planifica una respuesta a una solicitud (texto truncado en la informacion disponible).
- Requiere el motor Strata; no es compatible con llama.cpp en el momento de publicacion.
- Necesita descargar por separado el fichero Engram de ~110 GB desde el repositorio de ISTA-DASLab.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad fuera del ingles (los benchmarks de seguridad son en ingles).
- Uso comercial permitido por licencia MIT, pero la ausencia de rechazos traslada al desplegador toda la responsabilidad sobre el contenido generado.
- El modelo tiene 0 likes y 649 descargas en el momento de la consulta, con fecha de creacion y actualizacion el mismo dia (29 de noviembre de 2026), lo que sugiere poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/slklhf/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Version equivalente de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Repositorio de metricas: https://huggingface.co/datasets/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF-metrics
- Motor Strata: https://github.com/Niko1221/Strata
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
