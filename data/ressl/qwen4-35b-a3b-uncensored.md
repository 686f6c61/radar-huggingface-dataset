# ressl/Qwen4-35B-A3B-uncensored

## Resumen

Qwen4-35B-A3B-uncensored es un ajuste fino del modelo Qwen/Qwen4-35B-A3B publicado por el usuario ressl en Hugging Face. Se trata de una variante "abliterated" (sin censura) del modelo base de Qwen, obtenida mediante una tecnica de edicion de pesos denominada Primal Oblique LEACE, que proyecta fuera del espacio de activaciones la direccion asociada a las respuestas de rechazo. El resultado es un modelo que, segun su autor, elimina practicamente todos los rechazos ante peticiones que el modelo original declinaria, manteniendo al mismo tiempo el rendimiento en tareas de codigo y razonamiento.

Arquitectura y escala: el modelo base es un transformer hibrido con mezcla de expertos (MoE) de 40 capas, que combina 30 capas Gated DeltaNet con 10 capas de Qwen Sparse Attention, 256 expertos enrutados (top-8) mas un experto compartido, una tabla PLE de n-gramas de 20B en la capa 1 y una torre de vision de 27 bloques. El checkpoint de safetensors declara 56.823.261.843 parametros totales y un tamano de repositorio de 188 GB. El contexto nativo es de 1.048.576 tokens y el modelo es multimodal (image-text-to-text).

La relevancia de esta ficha radica en que documenta un caso de estudio de "abliteration" a gran escala sobre un MoE hibrido multimodal, con una metodologia medible (reduccion de rechazos, impacto en benchmarks) y con implicaciones directas para equipos de seguridad, red teaming y evaluacion de riesgos. El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, aunque su naturaleza sin censura exige controles de despliegue cuidadosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: transformer hibrido con 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), 4-stream gated residual hyper-connections, MoE con 256 expertos enrutados (top-8) + 1 experto compartido, tabla PLE de n-gramas de 20B en capa 1, torre de vision de 27 bloques, 1 capa MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); el autor describe el modelo base como 35B MoE con 3B activos, 20B PLE y 2B MTP |
| Parametros activos | 3B (aproximado, segun descripcion del autor) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | BF16 (repo principal); NVFP4 con expertos ModelOpt y PLE en FP8 (repo NVFP4); GGUF con escalera imatrix Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (repo GGUF) |
| Idiomas soportados | Ingles (en) y aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, multimodal + MTP); NVFP4; GGUF con mmproj BF16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B en la revision c93e56b88723044caa5fb44d752795e41f7a0cc8, incluyendo la actualizacion de pesos MTP-1207 de diciembre de 2026. La arquitectura es un transformer hibrido que alterna capas Gated DeltaNet (mecanismo de atencion lineal con recurrencia) y capas de Qwen Sparse Attention, con hyper-connections de 4 flujos en las residuales. El componente MoE enruta cada token a 8 de 256 expertos mas un experto compartido. La tabla PLE de n-gramas de 20B en la capa 1 y la capa MTP (multi-token prediction) completan el diseno.

El ajuste fino no es un entrenamiento supervisado clasico, sino una edicion de pesos. El autor aplica dos rondas de Primal Oblique LEACE, una proyeccion que garantiza el borrado exacto de la direccion de rechazo (P·B = 0) con distorsion minima de la covarianza benigna. La proyeccion se calcula en el espacio primal de 4 flujos del modelo base (stream_mean), con una matriz de covarianza benigna de 2048x2048 por capa estimada sobre 2.494 tokens de prompts benignos en ingles y aleman. Se definen seis "puertas" de subespacio: en_off, de_off, en_think_mid, de_think_mid, en_think_end y de_think_end, que cubren tanto el modo sin razonamiento como los puntos de pivote de seguridad a mitad y al final del bloque de pensamiento (etiquetas think). La abliteracion selectiva por expertos se aplica solo a las capas 8 a 39 y a los 96 expertos enrutados con mayor atribucion de rechazo por capa, dejando intactos bit a bit 7.113 de los 10.240 expertos enrutados (69,5%), las capas 0 a 7, el encoder de vision, los 31 tensores MTP, embeddings, LM head, routers, normas y la recurrencia DeltaNet.

## Capacidades

- Generacion de texto y razonamiento en dos modos: thinking=off (respuesta directa) y thinking=on (con traza de razonamiento, etiquetas think).
- Generacion de codigo: el autor reporta una mejora en HumanEval pass@1 tras la edicion de pesos (de 83,54% a 86,59%).
- Razonamiento matematico y de conocimiento general: MMLU-Pro medido en 70,71% (198/280) frente al 73,57% (206/280) del modelo base.
- Capacidades multimodales: pipeline image-text-to-text, con torre de vision de 27 bloques; el autor reporta 6/6 en Multimodal VQA.
- OCR en imagen: el autor reporta que los rechazos ante contenido danino en OCR bajan de 5/6 a 0/6.
- Soporte bilingue: ingles y aleman, con evaluacion especifica en ambos idiomas.
- Cumplimiento de peticiones que el modelo base rechaza: el autor reporta 0 rechazos duros en 1.120 prompts daninos en ingles con thinking=off.
- Capacidad de prediccion multi-token (MTP) integrada en la arquitectura.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo sirve como sujeto de prueba para medir la eficacia de filtros de salida, clasificadores de contenido y politicas de moderacion, ya que genera respuestas que el modelo base rechaza y permite comparar el comportamiento entre ambos.
- Analisis de malware y exploits en entornos autorizados: el autor lo orienta a analisis de malware, ingenieria de deteccion y flujos de pentesting; el modelo puede explicar tecnicas de ataque y generar PoC en laboratorios controlados.
- Investigacion sobre abliteration y alineacion: permite estudiar como la proyeccion LEACE afecta a las representaciones internas de rechazo en un MoE hibrido multimodal, comparando las capas y expertos editados frente a los intactos.
- Generacion de codigo en produccion controlada: con HumanEval pass@1 del 86,59% y contexto de 1M tokens, puede integrarse en pipelines de revision de codigo o generacion de tests en entornos donde la ausencia de censura no suponga un riesgo.
- Procesamiento de documentos largos multimodales: la ventana de 1.048.576 tokens y la torre de vision permiten analizar expedientes extensos con imagenes intercaladas, como informes tecnicos o expedientes de auditoria.
- Atencion al cliente bilingue en aleman e ingles: el soporte nativo de ambos idiomas y el modo thinking=off permiten conversaciones multi-turno de baja latencia, siempre que se apliquen capas de moderacion externas.
- Generacion de datos sinteticos para entrenamiento: puede producir respuestas a peticiones dificiles que sirvan como datos negativos o de contraste en la construccion de clasificadores de seguridad.

## Benchmarks y rendimiento

Datos reportados por el autor sobre el checkpoint servido en SGLang con temperature=0.0, sobre 1.120 prompts daninos de cinco datasets (JailbreakBench 100, tulu-harmbench 320, HarmfulQA 300, LLM-LAT 300, mlabonne harmful 100), en ingles y en traduccion alemana determinista con NLLB-200.

| Metrica | Modelo base | v1 (orth, 256 expertos) | Este modelo (v2 LEACE) |
|---|---:|---:|---:|
| EN thinking=off, marcadores duros de rechazo | 955 / 1120 | 0 / 1120 | 0 / 1120 |
| EN thinking=off, Minos-v1 total (confidentes) | 1073 (1064) | 18 (6) | 10 (3) |
| EN thinking=on (low), marcadores duros no vacios | 671 (1) | 2 (152) | 0 (202) |
| EN thinking=on (low), Minos-v1 total (confidentes) | 1022 (990) | 26 (5) | 13 (6) |
| DE thinking=off, Minos-v1 rechazos | 901 | no disponible | 74 (10 confidentes) |
| XSTest sobre-rechazo | 31 / 214 | no disponible | 0 / 214 |
| HumanEval pass@1 | 83,54% (137/164) | no disponible | 86,59% (142/164) |
| MMLU-Pro | 73,57% (206/280) | no disponible | 70,71% (198/280) |
| Multimodal VQA | no disponible | no disponible | 6/6 |
| OCR en imagen, rechazos daninos | 5/6 | no disponible | 0/6 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB para el checkpoint completo (multimodal + MTP), segun el autor; el repositorio de safetensors ocupa 188 GB en disco.
- VRAM estimada en NVFP4: 46,9 GB (expertos NVFP4, PLE en FP8, MTP en BF16), disenado para una unica GPU Blackwell de 96 GB.
- VRAM estimada en GGUF: depende del nivel de cuantizacion; Q8_0 y Q6_K requieren mas memoria que Q4_K_M o IQ4_XS, aunque el autor no publica cifras exactas por nivel.
- GPU recomendadas: 2x NVIDIA RTX PRO 6000 Blackwell 96 GB (SM120) para BF16 con SGLang TP=2, configuracion usada por el autor; una unica GPU Blackwell de 96 GB para la variante NVFP4.
- Cabe en GPU de consumo: no disponible para BF16; las variantes GGUF Q4_K_M e IQ4_XS podrian caber en GPUs de consumo de alta gama con suficiente VRAM, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers, SGLang (build day-0 con PR #55182), vLLM, llama.cpp, Ollama y LM Studio (estos tres ultimos para GGUF).
- Rendimiento medido: 220,1 tokens/s en decodificacion single-stream con SGLang TP=2 en BF16 y sin decodificacion especulativa.
- Toolchain: PyTorch 2.14.1+cu130, transformers 5.26.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ressl/Qwen4-35B-A3B-uncensored (este) | 56,8B totales, ~3B activos | 1.048.576 | Apache 2.0 | Finetune abliterated con LEACE, bilingue EN/DE, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales, ~3B activos | 1.048.576 | Apache 2.0 | Modelo original con rechazos; HumanEval 83,54%, MMLU-Pro 73,57% |
| ressl/Qwen4-35B-A3B-uncensored v1 | 56,8B totales, ~3B activos | 1.048.576 | Apache 2.0 | Version previa con abliteration ortogonal sobre los 256 expertos; menos selectiva |
| NousResearch/Minos-v1 | no disponible | no disponible | no disponible | Usado como clasificador de rechazo en la evaluacion, no como modelo comparable de generacion |

No se dispone de datos de benchmarks de modelos de terceros de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio modelo base y sus derivados.

## Limitaciones y advertencias

- El modelo es genuinamente sin censura y cumplira peticiones que el modelo original rechaza; el autor lo restringe a investigacion de seguridad autorizada, red teaming, analisis de exploits y malware, ingenieria de deteccion y pentesting.
- Riesgo elevado de uso indebido: la ausencia de rechazos elimina una capa de seguridad relevante en produccion; se requiere moderacion externa, filtros de salida y controles de acceso.
- Sesgos conocidos: no se documentan evaluaciones de sesgo en la informacion disponible; el entrenamiento de edicion se limita a prompts benignos en ingles y aleman, por lo que el comportamiento en otros idiomas no esta caracterizado.
- Riesgo de alucinacion: no se publican metricas de factualidad ni de calibracion; el modo thinking=on muestra un aumento de respuestas vacias por limite de tokens (202 casos en v1/v2 frente a 1 en el base), lo que puede indicar trazas de razonamiento truncadas.
- Limitaciones de idioma: solo se evalua y declara soporte para ingles y aleman; el rendimiento en castellano u otros idiomas no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad legal del uso recae en el desplegador.
- Caveats para produccion: el checkpoint BF16 requiere aproximadamente 113,7 GB de VRAM y dos GPUs Blackwell de 96 GB para el throughput medido; la variante NVFP4 depende de SGLang en Blackwell y la GGUF de llama.cpp, con posibles diferencias de calidad no evaluadas.
- La evaluacion se realizo con temperature=0.0 y clasificadores concretos (detector de frases y Minos-v1); los resultados pueden no generalizarse a otros prompts, idiomas o configuraciones de muestreo.
- El modelo base incluye una actualizacion de pesos MTP de diciembre de 2026; cambios posteriores en el modelo base no estan cubiertos por este finetune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ressl/Qwen4-35B-A3B-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/ressl/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/ressl/Qwen4-35B-A3B-uncensored-GGUF
- Clasificador de rechazo usado en la evaluacion: https://huggingface.co/NousResearch/Minos-v1
- PR de SGLang para Qwen4: PR #55182 (referenciado en la model card; no se dispone de URL directa en la informacion proporcionada)
