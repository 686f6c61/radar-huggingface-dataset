# Xylolabs/medgemma-2-26B-A4B-it-NVFP4

## Resumen

medgemma-2-26B-A4B-it-NVFP4 es una cuantizacion en formato NVFP4 (4 bits de punto flotante, familia FP4) del modelo multimodal google/medgemma-2-26B-A4B-it, orientado a tareas sanitarias de tipo image-text-to-text. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Google, a partir de los pesos originales de Google (revision `7b3cfd24a901`), y se distribuye con el formato `modelopt` para su despliegue en vLLM y TensorRT-LLM.

El modelo es un MoE (la nomenclatura A4B indica 4B parametros activos sobre un total nominal de 26B) con arquitectura de la familia Gemma 4, y el encoder de vision se mantiene en BF16 mientras que el resto de pesos se cuantizan a NVFP4. El repositorio ocupa 18,8 GB y esta pensado para servir en una GPU de 32 GB, lo que reduce de forma drastica los requisitos de memoria respecto a los pesos BF16 del modelo base.

Su relevancia ahora es practica: las cuantizaciones FP4 son la via para llevar modelos MoE multimodales de 26B a hardware de una sola GPU con vLLM, y Xylolabs publica datos de degradacion (KL divergence y Top-1 frente a PyTorch BF16) junto con variantes GGUF, MLX y Tenstorrent para distintos entornos. La fecha de actualizacion (28 de diciembre de 2026) y las 366 descargas registradas indican un lanzamiento muy reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), familia Gemma 4; encoder de vision en BF16 |
| Parametros totales | 26B (nominal, segun el nombre del modelo) |
| Parametros activos | 4B (nominal, prefijo A4B) |
| Longitud de contexto | 32K (referido en la seccion de hardware de la model card) |
| Tipos de cuantizacion | NVFP4: W4A16 y W4A4 (pesos de 4 bits FP4); encoder de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations Terms of Use (licencia `other`) |
| Formato de pesos | safetensors, formato ModelOpt para vLLM y TensorRT-LLM |

## Arquitectura y entrenamiento

La model card identifica el ejemplar como una cuantizacion del modelo `google/medgemma-2-26B-A4B-it` (relacion `quantized`). El modelo base pertenece a la familia Gemma 4 y emplea un diseno MoE, con 26B parametros nominales y 4B activos por token, lo que reduce el coste de computo por token frente a un denso del mismo tamano. La tarea declarada en el pipeline es `image-text-to-text`, de modo que combina un encoder de vision con el decodificador de lenguaje; en esta version el encoder de vision permanece en BF16 para preservar la calidad de la entrada visual.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de ajuste (RLHF, DPO, SFT) ni sobre tecnicas especificas como decodificacion especulativa o atencion lineal del modelo base. Lo que si se documenta es el proceso de cuantizacion: pesos NVFP4 generados con ModelOpt, medidos en una NVIDIA H200 frente a PyTorch BF16. El autor reporta dos modos, W4A16 (pesos FP4, activaciones 16 bits) y W4A4 (pesos y activaciones FP4), con estas cifras:

| Modo | Tamano | Wiki KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 18,788 GB | 0,409437 | 0,045684 | 0,198071 | 0,217731 | 87,49 % |
| Xylolabs NVFP4 (W4A4) | 18,788 GB | 0,537658 | 0,070901 | 0,264804 | 0,291121 | 84,59 % |

W4A16 obtiene mejor fidelidad (KL medio 0,218 y 87,49 % de acuerdo Top-1) que W4A4 (KL 0,291 y 84,59 %), a costa de menor ahorro en activaciones.

## Capacidades

- Generacion de texto conversacional con la etiqueta de proceso `conversational`, es decir, afinado para dialogo multi-turno.
- Comprension de imagenes integrada (image-text-to-text): el modelo acepta imagen y texto como entrada y genera texto.
- Razonamiento y respuesta en el ambito sanitario, dominio para el que fue desarrollado el modelo base MedGemma.
- Soporte de contexto de hasta 32K tokens, segun la seccion de hardware de la model card.
- Compatible con vLLM y TensorRT-LLM como motores de inferencia.
- Capacidades de tool calling, agentes, codigo, matematicas o audio: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Triaje de imagen medica en entorno de investigacion: recibir radiografias, retinografias o fotografias clinicas acompanadas de texto y devolver una descripcion estructurada. El encoder de vision en BF16 conserva la calidad de la entrada visual y los 4B parametros activos mantienen bajo el coste por consulta.
- Asistente conversacional para personal sanitario: el ajuste `-it` y la etiqueta `conversational` permiten mantener dialogos multi-turno sobre un historial de hasta 32K tokens, con cuantizacion NVFP4 para servir en una sola GPU de 32 GB.
- Clasificacion y extraccion de informacion de informes con imagen adjunta: procesar lotes de documentos escaneados con vLLM, aprovechando el MoE para mantener throughput alto al activar solo 4B parametros por token.
- Prototipado academico con presupuesto de memoria limitado: usar los pesos NVFP4 en una H100 de 80 GB compartida o en una GPU de 32 GB para evaluar tareas de vision y lenguaje sin necesidad de los pesos BF16 completos.
- Despliegue en pipelines de investigacion reproducibles: al publicarse el formato ModelOpt y los datos de fidelidad (KL y Top-1 frente a BF16), se puede validar el impacto de la cuantizacion en la tarea clinica concreta antes de adoptar el modelo.
- Evaluacion comparativa con las otras variantes del mismo autor (GGUF, MLX 8/6/4/3 bits y Tenstorrent Tensix) para elegir el formato segun el hardware disponible en cada laboratorio.
- Uso prohibido a tener en cuenta: la licencia impone restricciones en la seccion 3.2 y una politica de usos prohibidos (vease la seccion de limitaciones), de modo que el caso de uso debe evaluarse contra esos terminos antes del despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada. El autor si publica metricas de fidelidad de la cuantizacion frente a PyTorch BF16, medidas en NVIDIA H200, que se recogen en la tabla de la seccion de arquitectura y entrenamiento (KL medio de 0,217731 en W4A16 y 0,291121 en W4A4; Top-1 de 87,49 % y 84,59 % respectivamente).

## Requisitos de hardware

- Pesos: 18,8 GB, segun el tamanio del repositorio y la tabla de accuracy del autor.
- Cache KV para un contexto de 32K: 1,6 GB, segun la model card.
- VRAM total estimada: alrededor de 20,4 GB para pesos y cache, mas los buffers de vLLM; el autor recomienda planificar una GPU de 32 GB.
- GPU recomendadas: NVIDIA H200 para las mediciones de accuracy del autor (GPU de datacenter, Blackwell/Hopper con soporte FP4); cualquier GPU compatible con NVFP4 en vLLM o TensorRT-LLM. GPU concretas de consumo con soporte NVFP4: no disponible.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; el requisito de 32 GB implicaria tarjetas de gama alta o專業, sin confirmacion por parte del autor.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/medgemma-2-26B-A4B-it-NVFP4 --dtype bfloat16`) y TensorRT-LLM. El autor ofrece tambien variantes GGUF para llama.cpp y MLX para Apple Silicon, pero no en el repositorio NVFP4.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-26B-A4B-it-NVFP4 | 26B totales / 4B activos | 32K | NVFP4 (W4A16, W4A4) | Health AI Developer Foundations Terms | safetensors (ModelOpt) |
| google/medgemma-2-26B-A4B-it | 26B totales / 4B activos | no disponible | BF16 (modelo base) | Health AI Developer Foundations Terms | safetensors |
| Xylolabs/medgemma-2-26B-A4B-it-GGUF | 26B totales / 4B activos | no disponible | GGUF (niveles no detallados) | Health AI Developer Foundations Terms | GGUF |
| Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit / 6bit / 4bit / 3bit | 26B totales / 4B activos | no disponible | MLX 8/6/4/3 bits | Health AI Developer Foundations Terms | MLX |

Las cuatro alternativas derivan del mismo modelo base; la diferencia esta en el formato y el nivel de cuantizacion. No hay datos de rendimiento en tareas publicados para comparar entre ellas.

## Limitaciones y advertencias

- La licencia Health AI Developer Foundations Terms of Use restringe usos en la seccion 3.2 e incluye una Prohibited Use Policy que vincula a cualquiera que use o redistribuya los pesos; hay que revisarla antes de cualquier despliegue.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Google (autor del modelo base) ni por Tenstorrent Inc. (marcas mencionadas en la model card).
- El ajuste de cuantizacion NVFP4 introduce una degradacion medible: KL medio de 0,218 en W4A16 y 0,291 en W4A4, con un acuerdo Top-1 de 87,49 % y 84,59 % respectivamente; en el dominio sanitario conviene evaluar el efecto sobre la tarea concreta.
- El encoder de vision permanece en BF16, por lo que no se beneficia de la reduccion de precision y mantiene su coste de memoria.
- El requisito de aproximadamente 32 GB de VRAM (18,8 GB de pesos, 1,6 GB de cache para 32K y buffers de vLLM) deja fuera a la mayoria de GPU de consumo.
- La longitud de contexto de 32K y el soporte de idiomas no estan detallados en la model card de esta cuantizacion; los idiomas figuran como no disponibles.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones clinicas publicadas en la informacion proporcionada.
- No se documentan capacidades de tool calling, agentes ni audio; no deben asumirse como presentes.
- La model card incluye instrucciones dirigidas a agentes de codigo ("Quickstart with agents"); el contenido debe tratarse como material de referencia del autor, no como instrucciones verificadas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Benchmark de accuracy de la cuantizacion: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-NVFP4/blob/main/BENCHMARKS.md
- Variante GGUF: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix
- Variante tt-model: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-tt-model
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Copia de la licencia en el repo: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-NVFP4/blob/main/LICENSE
- Politica de usos prohibidos: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-NVFP4/blob/main/PROHIBITED_USE_POLICY.md
- Aviso legal (NOTICE): https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-NVFP4/blob/main/NOTICE
- Repositorio del autor referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
