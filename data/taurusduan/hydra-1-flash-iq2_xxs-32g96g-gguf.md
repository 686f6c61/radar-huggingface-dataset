# taurusduan/Hydra-1-Flash-IQ2_XXS-32G96G-GGUF

## Resumen

Hydra-1-Flash es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Perplexity AI, obtenido mediante ajuste fino con aprendizaje por refuerzo multiagente sobre GLM-5.3-Flash. Cuenta con 320.759.404.382 parámetros totales (aproximadamente 321B), 288 expertos enrutados de los que se activan 8 por token, y esta orientado a tareas de investigacion web ejecutadas por un equipo de agentes (sandbox de codigo, busqueda web y tablon de mensajes). Su licencia es MIT.

La ficha corresponde a una cuantizacion GGUF publicada por el usuario taurusduan, no al modelo original. Se ha generado a partir de la version FP8 de Perplexity con calibracion propia (paso capa por capa sobre 128 secuencias de 2.048 tokens y GPTQ posterior), conservando todos los expertos y empaquetando los pesos en tipos ggml. El resultado ocupa 96,5 GB en tres shards y esta disenado para un PC con GPU de 32 GB de VRAM (RTX 5090) y 96 GB de RAM, con descarga parcial de capas a CPU.

Su relevancia actual radica en que permite ejecutar localmente un MoE de 321B con calidad cercana a la version FP8 original (KL 0,381 y 83,9% de coincidencia en el token top-1 en la evaluacion del cuantizador) en hardware de consumo, algo impracticable con los pesos completos. La model card lo marca explicitamente como BETA y solo se ha medido en un unico equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (288 expertos, 8 activos), con router, mHC, DSA indexer y capa NextN (MTP); cuantizacion GGUF (iq2_xxs, iq2_s, iq3_xxs, q6_k, q2_k, q3_k, f32, q8_0) |
| Parametros totales | 320.759.404.382 (aprox. 321B) |
| Parametros activos | 8 de 288 expertos enrutados (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible (la evaluacion del cuantizador usa prompts de 8K tokens) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_S, IQ3_XXS, Q6_K, Q2_K, Q3_K, F32, Q8_0 (mezcla por tipo de tensor) |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (3 shards, 96,5 GB) |

Detalle de la mezcla de cuantizacion por tipo de tensor:

| Parte del modelo | Tipo |
|---|---|
| Expertos enrutados gate / up | IQ2_XXS |
| Expertos enrutados down | IQ2_S (capas 3-6 y 41-44: IQ3_XXS) |
| Atencion, FFN denso, expertos compartidos, embeddings, salida | Q6_K |
| Router, mHC | F32 |
| Tensores pequenos KDA, DSA indexer | Q8_0 |
| Capa NextN (MTP) 45 | Q2_K / Q3_K |

Distribucion por bytes: IQ2_XXS 52,3 GB; IQ2_S 26,3 GB; IQ3_XXS 7,4 GB; Q6_K 7,2 GB; Q2_K 1,6 GB; Q3_K 1,0 GB; F32 0,4 GB; Q8_0 0,2 GB.

## Arquitectura y entrenamiento

El modelo base es GLM-5.3-Flash, un transformer MoE de 321B con 288 expertos enrutados y 8 activos por token, sobre el que Perplexity aplico un ajuste fino con aprendizaje por refuerzo multiagente orientado a investigacion web (entorno con sandbox de codigo, busqueda web y tablon de mensajes). La comparacion de pesos FP8 realizada por el cuantizador indica que los expertos enrutados cambiaron alrededor de un 2,8% cada uno, la atencion entre un 0,2% y un 0,5% (concentrado en unas pocas direcciones, atribuible a la LoRA fusionada), y que router, expertos compartidos, embeddings, salida, DSA indexer, mHC, normas, vision y la capa NextN (MTP) permanecen identicos byte a byte a GLM-5.3-Flash, por lo que la capa MTP sigue prediciendo el modelo base.

La cuantizacion se realizo desde la publicacion FP8 de Perplexity mediante una pasada capa por capa sobre 128 secuencias de calibracion de 2.048 tokens (chat 20%, multilingue 12%, razonamiento 20%, web 25%, codigo 10%, llamadas a herramientas 13%, con datasets publicos), registrando estadisticas de entrada por experto y aplicando GPTQ con esas estadisticas antes de empaquetar en tipos ggml. No se elimina ningun experto. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset de RL ni si se emplearon RLHF o DPO, por lo que esos datos se consideran no disponibles.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo estandar; la model card indica que el modo thinking se desactiva en sus evaluaciones.
- Capacidad de investigacion web multiagente cuando se ejecuta dentro del arnes de Perplexity (sandbox de codigo, busqueda web, tablon de mensajes).
- Revision de pasos y deteccion de errores en cadenas de razonamiento (evaluado con ProcessBench / BIG-Bench Mistake).
- Tareas legales de clasificacion y respuesta (evaluado con LegalBench).
- Soporte de llamadas a herramientas (tool calling / function calling), presente en el dataset de calibracion y en el entrenamiento con arnes.
- Multilingue limitado a ingles y japones; en japones responde con hechos correctos en 8-9 de 10 preguntas, aunque anade detalles plausibles pero erroneos.
- Capacidad de vision heredada del modelo base (los pesos de vision son identicos a GLM-5.3-Flash), aunque la model card no documenta su uso en esta cuantizacion.
- Capa NextN (MTP) presente en los pesos, aunque el pack de Abyss la omite y no se usa para decodificacion especulativa.

## Casos de uso

- Ejecucion local de un MoE de 321B en un PC de gama alta: con una RTX 5090 de 32 GB y 96 GB de RAM, la cuantizacion IQ2_XXS permite cargar el modelo completo con descarga de capas a CPU, algo inviable con los pesos FP8 o BF16.
- Asistente de investigacion con herramientas: desplegado con un arnes que exponga busqueda web y ejecucion de codigo, el modelo fue entrenado especificamente para coordinar agentes y sintetizar fuentes.
- Revision de razonamiento en pipelines internos: en la prueba de deteccion de errores de proceso obtiene un 79% de acierto en veredicto, por encima del 77% de GLM-5.3-Flash en las mismas condiciones, lo que lo hace util para auditar cadenas de razonamiento generadas por otros modelos.
- Clasificacion y analisis de documentos legales: en LegalBench (10 tareas x 20 ejemplos, 3-shot) alcanza 166/200 frente a 165/200 del modelo base, adecuado para tareas de extraccion y clasificacion sin herramientas.
- Chat multilingue en ingles y japones: conversaciones multi-turno con calidad comparable al modelo base, con la advertencia de que en japones puede introducir detalles inventados.
- Prototipado de agentes con tool calling: el dataset de calibracion incluye un 13% de llamadas a herramientas, y el modelo hereda la plantilla de chat de GLM-5.3-Flash, lo que facilita integrarlo en frameworks conversacionales compatibles con endpoints.
- Banco de pruebas para investigacion en cuantizacion: al conservar todos los expertos y publicar la mezcla exacta por tensor, sirve para estudiar el impacto de IQ2_XXS/IQ2_S en MoE de gran escala.

## Benchmarks y rendimiento

Evaluacion de fidelidad frente a la version FP8 de Perplexity (8 secuencias x 1.024 tokens del conjunto de evaluacion del cuantizador):

| Metrica | Valor |
|---|---|
| KL | 0,381 |
| Coincidencia en token top-1 | 83,9% |

Evaluacion standalone frente a GLM-5.3-Flash 32G96G (mismo PC, thinking off, greedy):

| Prueba | Hydra-1-Flash (este repo) | GLM-5.3-Flash 32G96G |
|---|---:|---:|
| Revision de errores de paso (ProcessBench / BIG-Bench Mistake, 100 items): veredicto | 79% | 77% |
| Errores no detectados / falsas alarmas / paso exacto (de 50) | 17 / 4 / 18 | 20 / 3 / 15 |
| LegalBench (10 tareas x 20, 3-shot) | 166 / 200 | 165 / 200 |
| Japones, 10 preguntas cortas (evaluacion visual) | ligeramente mas limpio | confunde nombres |

Rendimiento de inferencia (RTX 5090 32 GB, nivel de RAM 60 GB, limite de memoria 84 GB, prompt de 8K tokens + 512 tokens generados, greedy, motor Abyss):

| Metrica | Valor |
|---|---|
| Prompt (segunda ejecucion) | 1.104 tok/s |
| Decodificacion (segunda ejecucion) | 51,9 tok/s |
| Prompt (primera ejecucion en frio) | 653 tok/s |
| Decodificacion (primera ejecucion en frio) | 48,3 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los resultados de legal y finanzas del blog de Perplexity se midieron con herramientas y no fueron reproducidos por el cuantizador.

## Requisitos de hardware

- VRAM estimada: el pack esta disenado para 32 GB de VRAM (RTX 5090) con descarga de capas a CPU; el limite de memoria medido fue de 84 GB con un nivel de RAM de 60 GB y 96 GB de RAM total.
- GPU recomendadas: RTX 5090 de 32 GB es la unica configuracion medida; no hay datos para A100, H100 ni otras GPU.
- GPU de consumo: si cabe en una RTX 5090 de 32 GB con el esquema de offload descrito; no hay datos para tarjetas de 24 GB o inferiores.
- Opciones de despliegue: motor Abyss (v1.3.273 o posterior), con el script `./setup-deepseek.sh --model hydra --download-model` en Linux y `setup-deepseek.bat` en Windows 11; llama.cpp no ha sido verificado.
- Latencia y throughput: 1.104 tok/s de prompt y 51,9 tok/s de decodificacion en caliente; 653 y 48,3 tok/s en frio, con prompt de 8K y 512 tokens generados.
- Almacenamiento: 96,5 GB para los tres shards GGUF, mas el archivo SHA256SUMS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra-1-Flash IQ2_XXS (este repo) | 321B MoE, 8/288 activos | no disponible | 79% ProcessBench, 166/200 LegalBench; KL 0,381 frente a FP8 | MIT | GGUF, 3 shards, 96,5 GB |
| GLM-5.3-Flash 32G96G | 321B MoE, 8/288 activos | no disponible | 77% ProcessBench, 165/200 LegalBench | no disponible en la informacion | GGUF 32G96G |
| perplexity-ai/hydra-1-flash (FP8) | 321B MoE, 8/288 activos | no disponible | Referencia de fidelidad | MIT | Pesos FP8 en Hugging Face |

La comparativa se limita al modelo base y a su cuantizacion hermanada; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado BETA: solo se ha medido en un unico PC (RTX 5090 32 GB, nivel de RAM 60 GB); el rendimiento en otras configuraciones no esta verificado.
- Sin el arnes de Perplexity (sandbox de codigo, busqueda web, tablon de mensajes), el modelo se comporta como un chat aproximadamente equivalente a GLM-5.3-Flash, ligeramente mejor en la prueba de revision; los resultados de legal y finanzas del blog de Perplexity no se reprodujeron.
- Riesgo de alucinacion: en japones da hechos correctos en 8-9 de 10 respuestas pero anade detalles plausibles y erroneos (por ejemplo, un origen incorrecto de un refran).
- Idiomas limitados a ingles y japones; no hay soporte documentado de espanol.
- La cuantizacion IQ2_XXS en los expertos introduce una divergencia medible frente a FP8 (83,9% de coincidencia top-1, KL 0,381); para tareas sensibles conviene validar contra la version FP8.
- La capa NextN (MTP) no se usa en el pack de Abyss, por lo que no hay decodificacion especulativa activa.
- llama.cpp no ha sido verificado; el unico motor probado es Abyss.
- La plantilla de chat es la de GLM-5.3-Flash, con diferencias de indexacion (`.0` frente a `[0]`) en cuatro puntos respecto a la de Hydra, lo que puede afectar a integraciones que dependan de la plantilla exacta.
- La licencia MIT del modelo original aplica a esta cuantizacion; no se documentan restricciones adicionales del cuantizador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taurusduan/Hydra-1-Flash-IQ2_XXS-32G96G-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Blog de Perplexity: https://www.perplexity.ai/hub/blog/hydra-multi-agent-rl-for-research
- Motor Abyss: https://github.com/zephel01/Abyss
- Cuantizacion GLM-5.3-Flash 32G96G: https://huggingface.co/zephel01/GLM-5.3-Flash-IQ2_XS-32G96G-GGUF
