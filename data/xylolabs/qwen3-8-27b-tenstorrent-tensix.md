# Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix

## Resumen

Qwen3.8-27B-Tenstorrent-Tensix es una version cuantizada del modelo multimodal Qwen3.8-27B de Alibaba Qwen, redistribuida por Xylolabs y optimizada especificamente para su ejecucion en aceleradores NPU Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base es un transformer multimodal de tipo image-text-to-text con 27.000 millones de parametros, y esta adaptacion aplica cuantizacion en bloque de coma flotante (block floating point, BFP) en formatos bfloat4_b y bfloat8_b sobre las capas de atencion, DeltaNet y MLP, manteniendo la LM head en bfloat8_b y el resto en bf16.

La relevancia de esta ficha radica en que es una de las pocas distribuciones publicas de pesos de gran tamano empaquetados para el stack de software de Tenstorrent (tt-metal, ttnn, tt-forge), lo que permite desplegar un modelo de 27B en hardware NPU de bajo consumo en lugar de GPUs de datacenter. El repositorio incluye dos carpetas de formato con tamanos empaquetados de 17,6 GB (BFP4) y 31,0 GB (BFP8), junto con scripts de empaquetado y verificacion.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial. El modelo conserva las capacidades multimodales del Qwen3.8 original, incluyendo procesamiento de imagen y texto, y esta pensado para cargas de inferencia en produccion sobre hardware Tenstorrent, no para entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas DeltaNet, segun el modelo base Qwen3.8-27B |
| Parametros totales | 27.000 millones (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion, DeltaNet y MLP; LM head en bfloat8_b; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL usa textos en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con metadatos de cuantizacion en quant4.json e indice model.safetensors.index.json |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal que procesa entradas de imagen y texto, con capas de atencion estandar combinadas con capas DeltaNet (una variante de atencion lineal recurrente) y bloques MLP. Esta distribucion de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento de tipo block floating point (BFP) mediante su herramienta tensix-bfp-gptq, que empaqueta los pesos en formatos nativos de Tenstorrent (bfloat4_b y bfloat8_b) para su consumo directo por ttnn.

Los datos de entrenamiento del modelo base no se detallan en la informacion proporcionada; la model card remite al informe tecnico Qwen3 (arXiv:2505.09388) para el contexto de la familia. La innovacion tecnica de esta adaptacion es el empaquetado BFP con verificacion de round-trip: los scripts pack_tensix.py y verify_grid.py permiten comprobar que los valores empaquetados coinciden con los originales en coma flotante, y se publican metricas de divergencia KL frente a BF16 (0,02894 para BFP4 y 0,00074 para BFP8) medidas sobre posiciones de Wikipedia en ingles y coreano.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredadas del modelo base Qwen3.8-27B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de plantilla de chat.
- Capacidades multilingues del modelo base (la evaluacion incluye ingles y coreano, aunque no se publica la lista completa de idiomas).
- Inferencia sobre hardware Tenstorrent Tensix mediante tt-metal, ttnn y tt-forge.
- Dos niveles de precision (BFP4 y BFP8) para equilibrar tamano y fidelidad.
- Soporte de ejecucion en Transformers estandar ademas del stack Tenstorrent.
- Tool calling, function calling y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en servidores con NPU Tenstorrent Wormhole o Blackhole: el modelo se empaqueta en formatos nativos bfloat4_b y bfloat8_b, por lo que puede ejecutarse en aceleradores de bajo consumo sin GPU de datacenter, usando el demo text_demo.py de tt-metal.
- Inferencia multimodal en el borde: al conservar la pipeline image-text-to-text y ocupar 17,6 GB en BFP4, es adecuado para tareas de descripcion de imagenes o respuesta a preguntas visuales en entornos con hardware Tenstorrent.
- Evaluacion de cuantizacion en produccion: los scripts pack_tensix.py y verify_grid.py permiten validar la fidelidad de los pesos empaquetados antes de desplegar, util para equipos que auditan perdidas de precision.
- Sustitucion de GPU en pipelines existentes: al ser compatible con Transformers (AutoModelForCausalLM) ademas del stack Tenstorrent, puede integrarse en flujos de inferencia ya existentes y migrarse progresivamente a NPU.
- Prototipado de asistentes conversacionales multilingues: la evaluacion KL sobre textos en ingles y coreano sugiere un comportamiento estable en ambos idiomas, util para bots de atencion al cliente en esos mercados.
- Investigacion en cuantizacion BFP: el repositorio publica metricas de divergencia KL frente a BF16 y frente a Q4_K_M, lo que lo convierte en una referencia para estudiar el impacto de bfloat4_b y bfloat8_b en modelos de 27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo publica metricas de fidelidad de cuantizacion:

| Formato | Tamano empaquetado (GB) | KL media frente a BF16 | Posiciones evaluadas |
|---|---|---|---|
| BFP4 | 17,596 | 0,02894 | 16.240 |
| BFP8 | 30,963 | 0,00074 | 4.094 |

Para BFP4, la KL se mide sobre cuatro textos (Wikipedia en ingles, Wikipedia en coreano y respuestas del propio modelo a "Write an encyclopedia article." en cada idioma), con un limite de 1,5 veces la referencia Q4_K_M. Para BFP8, sobre WikiText-2 y Wikipedia en coreano en texto plano.

## Requisitos de hardware

- VRAM/DRAM estimada: 17,6 GB para BFP4 y 31,0 GB para BFP8, segun los tamanos empaquetados publicados.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole) con tt-metal v0.81.1 o superior.
- GPU consumer: no se documenta soporte oficial en GPU consumer; el modelo esta pensado para Tensix, aunque la carga en Transformers con dtype bfloat16 requiere memoria suficiente para el modelo completo (no cuantizado en ese flujo).
- Despliegue: tt-metal/ttnn (demo text_demo.py), tt-forge, y Transformers estandar para carga en CPU/GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-27B-Tenstorrent-Tensix (este) | 27B | no disponible | BFP4 / BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Qwen3.8-27B (base) | 27B | no disponible | bf16 | Apache 2.0 | GPU/CPU |
| Alternativas cuantizadas para GPU (p. ej. variantes GGUF/AWQ de modelos de 27B) | ~27B | no disponible | Q4_K_M, AWQ, etc. | segun autor | GPU consumer/datacenter |

No se dispone de datos de rendimiento de tareas para establecer una comparativa cuantitativa con modelos de la misma categoria; la unica comparacion publicada es la KL frente a Q4_K_M como referencia de cuantizacion.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,02894 frente a BF16, aproximadamente 1,39 veces la referencia Q4_K_M; puede degradar tareas sensibles a la precision.
- El modelo esta optimizado para hardware Tenstorrent; su uso en GPU o CPU no aprovecha el empaquetado BFP y requiere cargar los pesos en bf16.
- No se publica la lista de idiomas soportados ni la longitud de contexto; no asumir cobertura multilingue completa.
- No se detallan sesgos conocidos del modelo base en la informacion proporcionada.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de factualidad en esta distribucion.
- La licencia Apache 2.0 permite uso comercial, pero el NOTICE debe conservarse segun los terminos del autor.
- El repositorio tiene 230 descargas y 0 likes, lo que indica una validacion comunitaria limitada.
- La fecha de creacion (2026-11-11) y actualizacion (2026-12-07) son posteriores a la informacion de referencia disponible; verificar la vigencia de los scripts y del stack tt-metal.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Qwen3: https://arxiv.org/abs/2505.09388
- README upstream del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Benchmarks del repositorio: BENCHMARKS.md (dentro del repositorio de Hugging Face)
