# Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen/Qwen3.8-27B realizada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base es un transformer multimodal de tipo image-text-to-text desarrollado por el equipo Qwen, con 27.781.427.952 parametros (unos 27,8 mil millones) y licencia Apache 2.0. La cuantizacion emplea formatos de coma flotante por bloques (block floating point, BFP) propios del hardware Tensix: bfloat4_b y bfloat8_b, distribuidos en carpetas independientes segun el formato.

El interes de esta publicacion radica en que permite desplegar un modelo de casi 28B parametros en NPUs de Tenstorrent, un hardware alternativo a las GPU de NVIDIA, con un peso empaquetado de 17,6 GB en BFP4 y 30,9 GB en BFP8. La model card reporta la divergencia KL frente al modelo en BF16 y frente a una cuantizacion Q4_K_M de llama.cpp, lo que permite evaluar la perdida de calidad de forma cuantitativa. El repositorio unifica anteriormente dos repositorios separados (BFP4 y BFP8) en uno solo desde el 27 de noviembre de 2026.

La relevancia actual es doble: por un lado, ofrece una via de inferencia de un modelo multimodal de gran tamano sobre hardware no NVIDIA; por otro, documenta con rigor la metodologia de evaluacion de la cuantizacion (KL sobre posiciones concretas de texto en ingles y coreano), algo poco habitual en publicaciones de este tipo. El modelo se distribuye en safetensors y se integra con transformers y con el stack tt-metal/ttnn de Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atencion, capas DeltaNet y MLP; detalles completos de la arquitectura del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | 27.781.427.952 (27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b); en bfp4: atencion, DeltaNet y MLP en bfloat4_b, LM head en bfloat8_b, resto en bf16; en bfp8: atencion, DeltaNet y MLP en bfloat8_b, resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion de KL usa texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con ficheros de configuracion quant4.json, model.safetensors.index.json y scripts pack_tensix.py / verify_grid.py) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal de tipo image-text-to-text, segun la etiqueta de pipeline del repositorio. La model card de esta cuantizacion menciona explicitamente capas de atencion, capas DeltaNet (un tipo de capa de estado recurrente lineal) y capas MLP como los bloques que se cuantizan en BFP4 o BFP8, mientras que el resto de tensores se mantiene en bf16. El LM head se mantiene en bfloat8_b en la variante BFP4 para preservar la calidad de la distribucion de salida. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

La innovacion tecnica principal de esta publicacion no esta en el entrenamiento sino en la cuantizacion: se emplea block floating point, un formato en el que un bloque de valores comparte un exponente comun y cada valor conserva una mantisa reducida (4 u 8 bits), lo que encaja con la unidad de computo Tensix. La evaluacion de la perdida de calidad se hace mediante divergencia KL frente al modelo en BF16, con un limite de 1,5 veces la KL de una referencia Q4_K_M de llama.cpp. Para bfp4, la KL se mide sobre 16.240 posiciones de cuatro textos (cuatro secuencias de hasta 1.024 tokens cada una) usando el inicio de articulos de Wikipedia en ingles y en coreano, y la propia respuesta del modelo a una peticion de articulo enciclopedico en cada idioma, puntuando solo los tokens de respuesta. Para bfp8, la KL se mide sobre 4.094 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano) en texto plano.

## Capacidades

- Generacion de texto y razonamiento en el marco del modelo base Qwen3.8-27B.
- Procesamiento multimodal image-text-to-text: acepta imagenes y texto como entrada, segun la etiqueta de pipeline.
- Soporte de plantilla de chat (apply_chat_template) con mensajes con roles, segun el ejemplo de la model card.
- Capacidad multilingue: la evaluacion de cuantizacion incluye texto en ingles y coreano, lo que sugiere cobertura al menos de esos idiomas; el listado completo de idiomas no esta disponible.
- Inferencia sobre hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante el stack tt-metal/ttnn, con precisiones bfloat4_b y bfloat8_b.
- Ejecucion tambien en transformers con dtype bfloat16 y device_map="auto", segun el ejemplo de codigo.
- Soporte de tool calling, function calling, agentes, modo thinking, vision detallada, audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en clusters con NPUs Tenstorrent: el modelo esta empaquetado para Wormhole y Blackhole, de modo que un equipo con estas tarjetas puede servir un modelo de 27,8B sin depender de GPU NVIDIA, usando tt-metal v0.81.1 y el demo text_demo.py incluido.
- Inferencia multimodal en produccion: al ser image-text-to-text, puede usarse para tareas de descripcion de imagenes, respuesta a preguntas sobre documentos escaneados o extraccion de informacion de capturas, siempre que el stack de inferencia soporte la parte visual del modelo base.
- Evaluacion de cuantizacion en pipelines de investigacion: los ficheros quant4.json y los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y verificar la correspondencia bit a bit entre los pesos empaquetados y los originales, util para estudiar el impacto de BFP4 frente a BFP8.
- Servicio de chat multilingue (ingles y coreano): el modelo se ha validado con KL sobre texto en ambos idiomas, por lo que es adecuado para asistentes conversacionales en esos mercados, con la salvedad de que el listado oficial de idiomas no esta publicado.
- Prototipado en transformers antes de portar a Tensix: el ejemplo con AutoModelForCausalLM y device_map="auto" permite validar prompts y plantillas de chat en bf16 sobre GPU convencional y luego mover el mismo modelo al hardware Tensix.
- Sustitucion de cuantizaciones GGUF en entornos con restricciones de memoria: la variante bfp4 ocupa 17,6 GB empaquetados, comparable a un Q4_K_M (16,8 GB), lo que la hace apta para nodos con memoria limitada cuando el hardware destino es Tensix.
- Benchmarking interno de precisiones: la comparacion de KL entre bfp4 (0,02894) y bfp8 (0,00074) frente a BF16 permite decidir que formato usar segun la tolerancia a la perdida de calidad en una aplicacion concreta.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de la cuantizacion:

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 | Referencia |
|---|---|---|---|---|
| bfp4 | Atencion, DeltaNet y MLP en bfloat4_b; LM head en bfloat8_b; resto bf16 | 17,596 | 0,02894 | 1,39 veces la KL de Q4_K_M |
| bfp8 | Atencion, DeltaNet y MLP en bfloat8_b; resto bf16 | 30,963 | 0,00074 | Limite de 1,5 veces la KL de Q4_K_M |
| BF16 (modelo base) | bf16 | 53,79 | 0 | Referencia |
| Q4_K_M (llama.cpp) | Q4_K_M | 16,811 | 0,02081 (frente a bfp4) / 0,02084 (frente a bfp8) | Referencia de cuantizacion |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: la variante bfp4 ocupa 17,596 GB empaquetados y la bfp8 30,963 GB; el modelo base en BF16 ocupa 53,79 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, con el stack tt-metal (version de referencia v0.81.1) y ttnn.
- GPU convencionales: el ejemplo de transformers usa dtype="bfloat16" y device_map="auto", lo que requiere aproximadamente 56 GB de memoria para el modelo completo en bf16 (varias GPU o una GPU de gran memoria); no se especifican GPU recomendadas (A100, H100, RTX 4090) en la informacion proporcionada.
- Consumer GPU: no se indica que quepa en GPU de consumo; en bf16 no cabe en una RTX 4090 de 24 GB sin tecnicas adicionales no documentadas.
- Opciones de despliegue: tt-metal/ttnn para Tensix (demo text_demo.py con QWEN_PRECISION_CONFIG=baseline), transformers con AutoModelForCausalLM, y scripts propios pack_tensix.py y verify_grid.py para empaquetado y verificacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-27B-Tenstorrent-Tensix-BFP4 (esta ficha) | 27,8B | no disponible | BFP4 / BFP8 | Apache 2.0 | Tenstorrent Tensix (Wormhole, Blackhole) |
| Qwen/Qwen3.8-27B (modelo base) | 27,8B | no disponible | BF16 | Apache 2.0 | GPU convencionales |
| Q4_K_M de llama.cpp (referencia de cuantizacion) | 27,8B (sobre el mismo base) | no disponible | Q4_K_M | Apache 2.0 (heredada) | CPU/GPU via llama.cpp |

No se dispone de datos de rendimiento en tareas que permitan comparar con modelos alternativos de la misma categoria; la comparacion disponible se limita a tamano, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una perdida de calidad medible: KL media de 0,02894 frente a BF16, 1,39 veces la de Q4_K_M; para aplicaciones sensibles a la fidelidad de la distribucion de salida conviene usar bfp8 (KL 0,00074).
- La evaluacion de KL se limita a 16.240 posiciones (bfp4) y 4.094 posiciones (bfp8) en ingles y coreano, por lo que no cubre todos los idiomas ni todos los dominios.
- El modelo esta pensado para hardware Tenstorrent; fuera de ese hardware se pierde la ventaja de los formatos BFP y hay que usar la ruta bf16 de transformers, con el coste de memoria asociado.
- No se publica informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base se documentan en el fichero NOTICE; conviene revisarlo antes de redistribuir.
- El repositorio unifica dos publicaciones anteriores (BFP4 y BFP8); verificar que se descarga la carpeta correcta (bfp4/ o bfp8/) para evitar confusiones de version.
- El ejemplo de ejecucion en Tensix requiere compilar tt-metal v0.81.1 y usar el demo models/demos/qwen38_27b_qb2/demo/text_demo.py, lo que implica una dependencia fuerte de la version del stack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia de la familia Qwen3: https://arxiv.org/abs/2505.09388
- Licencia del modelo: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix/blob/main/LICENSE
