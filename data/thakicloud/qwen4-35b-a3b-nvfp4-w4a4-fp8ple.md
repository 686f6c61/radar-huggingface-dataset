# ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4-FP8PLE

## Resumen

Qwen4-35B-A3B-NVFP4-W4A4-FP8PLE es una version cuantizada en precision mixta del modelo Qwen/Qwen4-35B-A3B, publicada por ThakiCloud el 23 de diciembre de 2026. El checkpoint esta pensado para servir con vLLM sobre NVIDIA Blackwell y combina tres niveles de precision: los expertos enrutados (40 capas x 256 expertos) en NVFP4 con pesos y activaciones de 4 bits y escalas FP8 E4M3 por grupo de 16; las tablas de embeddings N-gram (PLE) en FP8 E4M3; y el resto de componentes (atencion, experto compartido, router, embeddings, `lm_head`, MTP y vision) en BF16.

Su interes practico esta en la relacion entre memoria y rendimiento: ocupa 23,21 GiB de memoria de pesos en GPU frente a los 66,29 GiB del BF16, un 65,0 % menos, y reporta aproximadamente un 37,2 % mas de throughput a 64 peticiones concurrentes (8.648 tok/s frente a 6.303 tok/s). El repositorio ocupa 46,9 GB en disco, equivalentes a 6,60 bits por peso considerando los 56.823.261.808 parametros del modelo original.

El autor advierte con transparencia de que no obtuvo diferencias estadisticamente significativas respecto a BF16 en la media de cinco dominios (−0,05 pp sobre 2.050 items), aunque si observo una caida de 1,75 pp en coreano que no permite descartar perdida real en ese idioma. Tampoco reclama ventaja alguna sobre el checkpoint oficial NVFP4 de NVIDIA, cuyos resultados y tamaño son equivalentes dentro del ruido de medida. La publicacion forma parte de una familia de tres variantes de cuantizacion del mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (config: `Qwen4MoeForConditionalGeneration`), con expertos enrutados, experto compartido, tablas de embeddings N-gram, MTP y torre de vision |
| Parametros totales | 56.823.261.808 (modelo base, incluyendo vision y MTP) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue del autor |
| Tipos de cuantizacion | NVFP4 W4A4 (grupo 16, escalas FP8 E4M3) en expertos enrutados; FP8 E4M3 en tablas PLE; BF16 en el resto; 6,60 bits/peso global; KV cache en NVFP4 e indexer en FP8 |
| Idiomas soportados | en, ko, ja, zh, ar |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vllm |
| Tamano del repositorio | 46,9 GB (46.878.621.714 bytes de safetensors) |
| Memoria de pesos en GPU | 23,21 GiB |
| Revision base | `849378c8db0d4537b7c6731738147378729d8920` (2026-12-04); tablas FP8 de `4d35041fcd017a5608bd83bb65388757919d029c` |

Desglose de los ficheros:

| Parte | Formato | Tamano |
|---|---|---|
| Expertos enrutados (40 capas x 256 expertos) | NVFP4 pesos y activaciones, grupo 16, escalas FP8 E4M3 | 16,11 GB + 2,01 GB de escalas |
| Tablas de embeddings N-gram (PLE) | FP8 E4M3 | 20,48 GB |
| Atencion, experto compartido, router, embeddings, `lm_head`, MTP, vision | BF16 | 8,26 GB |

## Arquitectura y entrenamiento

Se trata de un transformer con mezcla de expertos (MoE) derivado de Qwen4-35B-A3B. El autor documenta que la arquitectura presenta expertos enrutados en 40 capas con 256 expertos por capa y componentes gate/up/down, un experto compartido, router, capas de atencion, embeddings, `lm_head`, cabezas MTP para decodificacion especulativa y torre de vision. El modelo tambien incorpora tablas de embeddings N-gram (PLE), que residen en memoria de host y no en GPU, lo que explica el reparto de precision: bajarlas a FP8 reduce memoria de host, no de GPU.

La cuantizacion aplicada es de origen, no implica reentrenamiento: los pesos se convierten a NVFP4 en los expertos enrutados con escalas FP8 por grupo de 16, y las tablas PLE se copian en FP8 desde Qwen/Qwen4-35B-A3B-FP8. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. Una advertencia relevante del autor: este checkpoint se construyo sobre una revision anterior a la actualizacion "Update MTP weights (1207)" de Qwen, por lo que conserva la cabeza MTP antigua y todas las mediciones se realizaron sin MTP.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat (`enable_thinking` configurable).
- Razonamiento y modo de pensamiento opcional: la plantilla de chat admite activar o desactivar el bloque de razonamiento, controlado mediante `chat_template_kwargs`.
- Codigo y matematicas, con evaluaciones declaradas en HumanEval, MBPP, GSM8K y MMLU.
- Capacidad de vision mediante torre de vision cuantizada en BF16 dentro del reparto de pesos.
- Soporte multilingue en ingles, coreano, japones, chino y arabe (espanol no listado).
- Capacidades de modelo base MoE con MTP, aunque el autor indica que no se ha probado la decodificacion especulativa en este checkpoint.
- Servido mediante API compatible con OpenAI a traves de vLLM.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico en la informacion disponible.

## Casos de uso

- Servicio de chat en produccion con vLLM: el modelo expone la API compatibles con OpenAI (`chat/completions`) y esta diseñado para `vllm serve` con contexto de 32.768 tokens, lo que permite integrarlo directamente en aplicaciones existentes que ya hablan el protocolo de OpenAI.
- Despliegue en Blackwell con restricciones de memoria: al requerir 23,21 GiB de pesos en GPU frente a 66,29 GiB en BF16, permite servir el modelo en configuraciones de memoria mas ajustadas o dedicar el ahorro a KV cache para 32k de contexto.
- Atencion al cliente multilingue en norte de Africa y Asia oriental: los idiomas soportados (arabe, chino, japones y coreano ademas de ingles) cubren esos mercados, teniendo en cuenta que el coreano mostro una caida de 1,75 pp.
- Asistentes de programacion: el modelo fue evaluado en HumanEval (164 items) y MBPP (136 items) y admite modo sin razonamiento, adecuado para completado rapido en editores e IDE.
- Razonamiento matematico y resolucion de problemas: evaluado sobre GSM8K (400 items); el modo thinking opcional permite elegir entre latencia baja y precision mayor.
- Analisis de documentos e imagenes: la arquitectura incluye torre de vision, asi que puede emplearse para descripcion y extraccion de informacion de imagenes junto con texto entorno.
- Evaluacion de cuantizacion y reproducibilidad: dado que el autor publica intervalos de confianza, resultados por dominio y sumas SHA256, sirve como referencia para comparar NVFP4 frente a BF16 y W4A16 en despliegues propios.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de 2.050 items (GSM8K 400, MMLU 400, HumanEval 164, MBPP 136 y un dominio adicional no desglosado):

| Metrica | BF16 | Este modelo | NVIDIA NVFP4 |
|---|---|---|---|
| Bits por peso (modelo completo) | 16,0 | 6,60 | 6,60 |
| Media de cinco dominios | 88,05 | 88,00 | 87,92 |
| Coreano | 79,25 | 77,50 | 77,75 |
| Throughput, 64 concurrentes (tok/s) | 6.303 | 8.648 | 8.777 |
| Memoria de pesos en GPU | 66,29 GiB | 23,21 GiB | 23,2 GiB |

Intervalos de confianza declarados: la media de cinco dominios difiere de BF16 en −0,05 pp (IC 95 % −1,37 a +1,23) y el coreano en −1,75 pp (IC 95 % −5,00 a +1,75). Frente al checkpoint de NVIDIA, la diferencia es de +0,08 pp (IC 95 % −1,22 a +1,35), e incluye el cero. No se publican puntuaciones individuales de MMLU, GSM8K, HumanEval o MBPP.

## Requisitos de hardware

- Memoria de GPU estimada: 23,21 GiB para los pesos en GPU segun medicion del autor. Las tablas PLE en FP8 (20,48 GB) residen en memoria de host y no se suman a la VRAM, pero si requieren RAM del sistema.
- GPU probadas: una unica NVIDIA B200 con driver 580.65.06. El entorno NVFP4 esta asociado a NVIDIA Blackwell.
- GPU no probadas segun el autor: H200, RTX y cualquier otro modelo distinto de la B200.
- Cabe en GPU consumer: no se ha verificado; el checkpoint no fue probado en hardware consumer ni con CUDA fuera de 13.2.
- Opciones de despliegue validadas: contenedor `vllm/vllm-openai` con digest `63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286` y vLLM `0.1.dev26393+gf247de72b`. El autor indica que las releases de PyPI 0.34.0 y 0.35.0 no listan `Qwen4MoeForConditionalGeneration` y podrian no cargarlo.
- Despliegue no validado: Transformers `from_pretrained`, SGLang, TensorRT-LLM, llama.cpp y servido multi-GPU.
- Nota sobre carga en Transformers: el autor detecta en pruebas que Transformers 5.27.1 no aplica `ngram_embedding.weight_scale` (0,005127 en este repo) al cargar las tablas FP8 N-gram, produciendo valores unas 195 veces mayores sin error visible. No se recomienda cargar el checkpoint con Transformers.
- Rendimiento medido: 8.648 tok/s a 64 peticiones concurrentes (37,2 % sobre BF16). Latencia individual no disponible.
- Dependencia adicional: el tokenizer remoto importa `xgrammar`; es necesario `pip install xgrammar`. El servido requiere `--trust-remote-code`.

## Comparativa con modelos similares

| Modelo | Bits/peso | Media 5 dominios | Coreano | Throughput 64 conc. (tok/s) | Peso GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 16,0 | 88,05 | 79,25 | 6.303 | 66,29 GiB | apache-2.0 | Hugging Face (Qwen) |
| Este modelo (W4A4 + FP8 PLE) | 6,60 | 88,00 | 77,50 | 8.648 | 23,21 GiB | apache-2.0 | 46,9 GB, ThakiCloud |
| NVIDIA NVFP4 | 6,60 | 87,92 | 77,75 | 8.777 | 23,2 GiB | apache-2.0 | Hugging Face (nvidia) |
| ThakiCloud NVFP4-W4A4 (PLE BF16) | 6,60 (mismos expertos) | no disponible | no disponible | no disponible | misma que este | apache-2.0 | 67,4 GB |
| ThakiCloud NVFP4-W4A16 | no disponible | no disponible | no disponible | no disponible | no disponible | apache-2.0 | Actividades en repositorio |

La unica diferencia sustantiva entre este checkpoint y la variante NVFP4-W4A4 de ThakiCloud es el formato de las tablas PLE: FP8 en este caso (46,9 GB de descarga) frente a BF16 en el otro (67,4 GB), con los mismos pesos de expertos y la misma memoria de GPU. Frente al checkpoint de NVIDIA, el autor no reclama ventaja.

## Limitaciones y advertencias

- Riesgo de incompatibilidad con Transformers: no cargar con `from_pretrained`; la omision del factor de escala en las tablas PLE FP8 produce valores unas 195 veces mayores sin lanzar error. Solo se ha verificado un checkpoint aleatorio de pesos pequeños con la misma disposicion de tensores, no el de 46,9 GB.
- Riesgo con vLLM de PyPI: las versiones 0.34.0 y 0.35.0 no listan la arquitectura `Qwen4MoeForConditionalGeneration`; usar el contenedor validado.
- Perdida medida en coreano: 1,75 pp por debajo de BF16 (IC 95 % −5,00 a +1,75); no se puede descartar una perdida real en ese idioma.
- Alucinacion: no hay datos especificos en la informacion disponible; al ser un modelo de texto generativo sin filtros documentados, persiste el riesgo habitual.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Idiomas: el modelo declara en, ko, ja, zh y ar; el espanol no figura entre los idiomas soportados.
- Hardware: solo probado en una B200; el rendimiento en H200, RTX o configuraciones multi-GPU es desconocido.
- MTP desactualizado: el checkpoint conserva la cabeza MTP anterior a la actualizacion "Update MTP weights (1207)" y tuplas mediciones se hicieron sin MTP; la decodificacion especulativa no esta probada.
- Memoria de host: las tablas PLE en FP8 pesan 20,48 GB en RAM, no en VRAM; el despliegue requiere host con suficiente memoria plana.
- Repositorio con 74 descargas y 0 likes en la fecha de consulta; no es un checkpoint oficial del fabricante del modelo base.
- Licencia Apache 2.0, apta para uso comercial; las condiciones deben cumplirse en redistribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base en FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Checkpoint oficial NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Variante W4A4 con PLE en BF16: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4
- Variante W4A16: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A16
- Model card en coreano: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4-FP8PLE/blob/main/MODEL_CARD.ko.md
