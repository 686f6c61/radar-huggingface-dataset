# Xylolabs/Qwen3.8-27B-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tensix-BFP4 es una cuantizacion del modelo multimodal Qwen3.8-27B de Alibaba Qwen, adaptada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). La desarrolla Xylolabs mediante su herramienta tensix-bfp-gptq, que aplica cuantizacion de bloque en punto flotante (block floating point, BFP) para producir pesos en formato bfloat4_b y bfloat8_b compatibles con tt-metal y ttnn. El objetivo es hacer viable la inferencia de un modelo de 27.781 millones de parametros en hardware de aceleracion alternativo a las GPU, con un coste de memoria muy reducido.

El modelo base Qwen3.8-27B es un transformer multimodal (image-text-to-text) de la familia Qwen3, con arquitectura que combina atencion estandar, capas DeltaNet y MLP, y que acepta tanto texto como imagenes como entrada. Esta version cuantizada conserva la licencia Apache 2.0 del original y se distribuye en dos carpetas: bfp4 (17,596 GB empaquetados) y bfp8 (30,963 GB empaquetados), cada una con su propia configuracion de precision por capa.

La relevancia actual reside en que permite desplegar un modelo de casi 28.000 millones de parametros en aceleradores Tensix con una degradacion de calidad controlada y medida: la variante BFP4 presenta un KL medio de 0,02894 frente a BF16 (1,39 veces la referencia Q4_K_M), mientras que BFP8 baja a 0,00074. Es, por tanto, una pieza pensada para entornos de inferencia sobre hardware Tenstorrent, no para GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion, capas DeltaNet y MLP (base Qwen3.8-27B) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b), con LM head en bfloat8_b y resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con index json y quant4.json por carpeta) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Qwen que procesa entradas de imagen y texto (pipeline image-text-to-text). La arquitectura interna, segun la model card, distribuye los pesos entre modulos de atencion, capas DeltaNet y MLP, sobre los que Xylolabs aplica la cuantizacion. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original Qwen3.8-27B y no se reproducen aqui.

La innovacion tecnica de esta version es el esquema de cuantizacion BFP por bloques: en la carpeta bfp4, atencion, DeltaNet y MLP usan bfloat4_b, el LM head usa bfloat8_b y el resto queda en bf16; en bfp8, atencion, DeltaNet y MLP usan bfloat8_b y el resto en bf16. La asignacion de formato por capa se documenta en quant4.json y el empaquetado se realiza con pack_tensix.py, con verificacion mediante verify_grid.py y round-trip opcional con --device. La evaluacion de calidad se mide como divergencia KL frente a BF16: 0,02894 para BFP4 sobre 16.240 posiciones (cuatro textos en ingles y coreano, incluyendo respuestas del propio modelo) y 0,00074 para BFP8 sobre 4.094 posiciones (WikiText-2 y Wikipedia en coreano).

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Razonamiento y respuesta a preguntas, incluyendo consultas factuales simples como capitales de paises.
- Generacion de articulos enciclopedicos y texto longo, segun los textos de evaluacion usados por el autor.
- Soporte multilingue al menos en ingles y coreano, segun los conjuntos de evaluacion empleados.
- Inferencia sobre NPU Tensix mediante ttnn, con conversion de pesos a TILE_LAYOUT y memoria DRAM.
- Compatibilidad con Transformers para carga y ejecucion en bf16 con device_map auto.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni modo thinking explicito.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta bfp4 o bfp8 en una NPU Wormhole o Blackhole y ejecutar el demo text_demo.py de tt-metal para servir generacion de texto sin GPU, aprovechando el bajo consumo de memoria (17,6 GB en BFP4).
- Prototipado de asistentes conversacionales: usar la plantilla de chat del modelo para construir un chatbot multi-turno en ingles o coreano, con la variante BFP8 si se prioriza fidelidad frente a BF16.
- Generacion de contenido enciclopedico y divulgativo: el modelo produce articulos y respuestas extensas, adecuado para borradores de documentacion o resumenes de articulos de Wikipedia.
- Investigacion en cuantizacion: comparar la degradacion KL de BFP4 y BFP8 frente a BF16 con los scripts pack_tensix.py y verify_grid.py, como banco de pruebas de esquemas block floating point.
- Evaluacion de modelos multimodales en hardware alternativo: emplear la entrada image-text-to-text para tareas de descripcion de imagenes o respuesta a preguntas visuales en entornos con NPU Tenstorrent.
- Validacion de pipelines de inferencia: ejecutar el demo de tt-metal con precision baseline y longitudes controladas (--length 128 --generate 128) para medir latencia y correccion antes de pasar a produccion.
- Docencia y experimentacion: desplegar el modelo en un unico acelerador Tensix para practicas de inferencia de modelos de ~28B sin requerir un clúster de GPU.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 17,596 | 30,963 |
| KL medio frente a BF16 | 0,02894 | 0,00074 |
| Posiciones evaluadas | 16.240 | 4.094 |
| Ratio frente a Q4_K_M | 1,39x | no disponible |
| Conjuntos de evaluacion | Wikipedia EN/KO y respuestas del modelo | WikiText-2 y Wikipedia KO |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 17,6 GB para BFP4 y 31,0 GB para BFP8 (pesos empaquetados); el repo completo ocupa 106,8 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, con tt-metal v0.81.1.
- GPU convencionales: la carga en Transformers se hace en bf16 con device_map auto, lo que requiere del orden de 55 GB o mas de memoria, por lo que no cabe en GPU de consumo de 24 GB sin tecnicas adicionales.
- Despliegue: tt-metal y ttnn para Tensix; Transformers para carga en bf16; el modelo base es compatible con vLLM, SGLang y TokenSpeed segun la model card upstream, aunque esta cuantizacion esta pensada para Tensix.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Tensix-BFP4 | 27,78B | no disponible | BFP4 / BFP8 | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| Qwen/Qwen3.8-27B (base) | 27,78B | no disponible | bf16 | Apache 2.0 | GPU / Transformers |
| Otras cuantizaciones del base (p. ej. Q4_K_M) | 27,78B | no disponible | Q4_K_M | Apache 2.0 | GPU / CPU |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye modelos alternativos de la misma categoria con datos verificables de rendimiento.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,02894 frente a BF16 (1,39 veces la referencia Q4_K_M), lo que puede degradar respuestas en tareas sensibles a la precision.
- El modelo esta disenado para NPU Tensix; su uso en GPU requiere cargar los pesos en bf16 y no aprovecha el formato BFP.
- No se documentan idiomas soportados oficialmente; la evaluacion solo cubre ingles y coreano.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de LICENSE y NOTICE del repositorio.
- El repo incluye scripts propios (pack_tensix.py, verify_grid.py) bajo la misma licencia; su correcto funcionamiento depende de la version de tt-metal indicada (v0.81.1).
- La fecha de creacion (2026-11-11) y las actualizaciones indican un proyecto reciente con 230 descargas y 0 likes, por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tensix-BFP4/blob/main/BENCHMARKS.md
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper Qwen3: https://arxiv.org/abs/2505.09388
- README upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
