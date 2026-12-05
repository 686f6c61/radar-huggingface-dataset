# RedHatAI/Qwen3.8-27B-speculator.dflash2

## Resumen

Qwen3.8-27B-speculator.dflash2 es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por RedHatAI y publicado bajo licencia Apache 2.0. No es un modelo de lenguaje autonomo, sino un componente que acelera la inferencia del verificador Qwen/Qwen3.8-27B mediante el algoritmo DFlash2: propone varios tokens candidatos por paso que el modelo grande valida en paralelo, reduciendo el coste por token generado sin alterar la distribucion de salida.

El borrador es una red de 5 capas con backbone Qwen3 (clase DFlash2DraftModel) y 1.976.834.560 parametros, es decir, aproximadamente 2.000 millones. Se entrena contra las representaciones internas del verificador, concretamente las capas 5, 19, 33, 47 y 61, lo que le permite alinear sus predicciones con el estado oculto real del modelo objetivo en lugar de aprender solo a partir de texto.

Su relevancia practica es directa: en las pruebas del autor sobre 4x H100 con TP4, DFlash2 alcanza 2,68x el throughput de salida del verificador solo en RAG y 2,76x en summarization con un unico usuario, y se mantiene ligeramente por delante a 128 peticiones concurrentes (1,02x y 1,03x). Es, por tanto, una pieza de infraestructura para abaratar el servicio de Qwen3.8-27B en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel: backbone Qwen3 de 5 capas sobre Qwen3_5ForConditionalGeneration |
| Parametros totales | 1.976.834.560 (aprox. 2.000 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el borrador; entrenado con secuencias de 8192 tokens y desplegado con max model length 16384 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code, libreria speculators) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa con un backbone Qwen3 de 5 capas. Se engancha a las capas 5, 19, 33, 47 y 61 del verificador Qwen3.8-27B, de modo que cada capa del borrador consume estados ocultos intermedios del modelo grande. La seleccion de tokens sigue una politica estricta (`selector_miss_policy=strict`) con tamano de bloque 8, y en despliegue se configuran 7 tokens especulativos por paso (`num_speculative_tokens=7`).

El entrenamiento se realizo con la libreria Speculators (version 0.9.0a68, commit 0d08af0) durante 5 epochs sobre un dataset de chat empaquetado de elaboracion propia con longitud de secuencia 8192. La funcion de perdida es entropia cruzada por token con ponderacion de posicion DPACE (`per_position_loss_weight=dpace`), el optimizador es Muon (lr 6e-4, muon-lr 0.003) y el sharding se hizo con FSDP en 4 procesos. Los estados ocultos del verificador se generaron con vLLM 0.30.0, con tensor parallel 2 y data parallel 2, max model length 20000 y GPU memory utilization 0.90. No se documenta composicion del dataset, numero total de tokens ni fases de RLHF o DPO.

## Capacidades

- Aceleracion de decodificacion especulativa: propone hasta 7 tokens por paso que el verificador valida en paralelo, manteniendo la distribucion de salida del modelo objetivo.
- Alineacion con estados ocultos del verificador: al leer las capas 5, 19, 33, 47 y 61, el borrador se adapta a la representacion interna de Qwen3.8-27B en lugar de predecir solo desde el texto.
- Compatibilidad con entradas multimodales del verificador: la clase Qwen3_5ForConditionalGeneration declara entrada de texto e imagen y salida de texto, por lo que el borrador opera en ese mismo pipeline.
- Integracion nativa con vLLM: vLLM selecciona el borrador DFlash2 a partir del campo `architectures` del checkpoint, con `method=dflash`.
- Uso con la plantilla de chat del verificador a traves del endpoint `/chat/completions`.
- No es un modelo generativo autonomo: no tiene capacidades propias de razonamiento, codigo, tool calling ni agentes; estas dependen del verificador Qwen3.8-27B.

## Casos de uso

- Servicio de chat de alto rendimiento: desplegar Qwen3.8-27B con `--speculative-config` apuntando a este borrador reduce el coste por token en produccion; en las pruebas del autor el throughput de salida con un usuario es 2,68x el del verificador solo en cargas RAG.
- RAG sobre documentos largos: el borrador mantiene ventaja incluso a 128 peticiones concurrentes (1,02x sobre el objetivo), por lo que es adecuado para pipelines de recuperacion aumentada donde el prompt crece y la generacion es la fase dominante.
- Resumen de documentos: con 2,76x de throughput a un usuario y 1,03x a 128 usuarios en summarization, encaja en servicios de resumen por lotes o interactivos.
- Generacion de codigo asistida: las pruebas de throughput incluyen HumanEval; el borrador acelera la generacion de codigo sin cambiar la distribucion del verificador, lo que permite integrarlo en asistentes de IDE o pipelines de CI/CD.
- Razonamiento matematico: el benchmark de throughput incluye math reasoning, de modo que sirve para servicios de resolucion de problemas paso a paso donde la latencia por token importa.
- Despliegue en cluster con tensor parallel: la configuracion de referencia usa 4x H100 80GB con TP4, adecuada para equipos que ya sirven Qwen3.8-27B en infraestructura multi-GPU.
- Comparacion de estrategias de aceleracion: util para evaluar DFlash2 frente al MTP nativo del verificador en las mismas condiciones de hardware y flags de servidor.

## Benchmarks y rendimiento

Los datos publicados son de throughput e interactividad, no de calidad en tareas. Configuracion: 4x NVIDIA H100 80GB, tensor parallel 4, vLLM 0.30.0, `method=dflash`, `num_speculative_tokens=7`, prefix caching desactivado, max model length 16384, max sequences 256, max batched tokens 16384, GPU memory utilization 0.92, muestreo con temperature 1.0, top-p 0.95 y top-k 20, cliente GuideLLM 0.7.4.

| Escenario | Usuarios concurrentes | Throughput DFlash2 vs. verificador solo |
|---|---|---|
| RAG (speedbench) | 1 | 2,68x |
| Summarization (speedbench) | 1 | 2,76x |
| RAG (speedbench) | 128 | 1,02x |
| Summarization (speedbench) | 128 | 1,03x |

En la comparacion con MTP nativo (3 tokens borrador, vLLM 0.34.0), DFlash2 va por delante con un usuario; a 128 usuarios el MTP supera a DFlash2 en RAG porque la GPU ya esta saturada y reutilizar una capa MTP cuesta menos que proponer 7 tokens, mientras que en summarization ambos quedan a la par. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; las tasas de aceptacion por posicion (`acceptance_at_pos_0` a `acceptance_at_pos_6` y `acceptance_length`) se mencionan pero no se incluyen sus valores numericos.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 8,2 GB en safetensors, lo que corresponde a unos 2.000 M de parametros; en inferencia el borrador anade ese peso mas las activaciones y los estados ocultos del verificador. No se publica una cifra de VRAM especifica para el borrador.
- GPU de referencia: 4x NVIDIA H100 80GB con tensor parallel 4 para el par verificador + borrador.
- No cabe en GPU de consumo de forma aislada: el borrador solo tiene sentido junto a Qwen3.8-27B, un modelo de 27.000 M de parametros que exige memoria muy superior a la de una RTX 4090.
- Opciones de despliegue: vLLM (unica via documentada, con `method=dflash` y configuracion `--speculative-config`); no se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: en el barrido cerrado con 4x H100 y TP4, 2,68x en RAG y 2,76x en summarization a un usuario; 1,02x y 1,03x a 128 usuarios. Mediciones con 30 s de warmup y ventana de 90 s para N = 1, 2, 4, 8, 16, y 60 s de warmup y 120 s de ventana para N = 32, 64, 128, con `max_tokens` 1024.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| RedHatAI/Qwen3.8-27B-speculator.dflash2 | Borrador DFlash2 | 1.976 M | 8192 en entrenamiento, 16384 en despliegue | 2,68x-2,76x a 1 usuario; 1,02x-1,03x a 128 usuarios | Apache 2.0 |
| MTP nativo de Qwen3.8-27B | Borrador integrado | no disponible | no disponible | Por delante de DFlash2 a 128 usuarios en RAG; a la par en summarization | la del verificador |
| Qwen/Qwen3.8-27B (solo verificador) | Modelo objetivo | 27.000 M (aproximado, no confirmado) | no disponible | Linea base 1,00x | Apache 2.0 (segun el borrador) |

No se dispone de datos de otros borradores de la misma categoria (por ejemplo, variantes EAGLE o Medusa para Qwen3.8-27B) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el verificador Qwen3.8-27B no genera respuestas utiles; su unica funcion es proponer tokens.
- Dependencia estricta de version: entrenado con Speculators 0.9.0a68 y vLLM 0.30.0; requiere `trust-remote-code` y `custom_code`, lo que implica ejecutar codigo del repositorio.
- Rendimiento dependiente de carga: la ventaja se diluye a alta concurrencia (1,02x-1,03x a 128 usuarios) y el MTP nativo puede superarlo en RAG cuando la GPU esta saturada.
- Sin datos de sesgo ni de alucinacion propios: al heredar la distribucion del verificador, cualquier sesgo del modelo objetivo se mantiene; no se publican evaluaciones de seguridad.
- Idiomas no documentados: la model card no declara cobertura linguistica del borrador.
- Sin cifras de aceptacion: las tasas por posicion se mencionan pero no se publican sus valores, lo que impide estimar la ganancia real en dominios distintos a los evaluados (RAG, summarization, HumanEval, math reasoning).
- Sin soporte documentado fuera de vLLM: no hay guias para llama.cpp, Ollama o TGI.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y los terminos del verificador Qwen3.8-27B antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Qwen3.8-27B-speculator.dflash2
- Modelo base (verificador): https://huggingface.co/Qwen/Qwen3.8-27B
- Libreria Speculators: https://github.com/vllm-project/speculators
- Dataset de benchmarks: https://huggingface.co/datasets/RedHatAI/speculator_benchmarks
- Paper referenciado en los tags: arXiv:2602.06036 (https://arxiv.org/abs/2602.06036)
