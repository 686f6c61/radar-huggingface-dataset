# RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6-GGUF

## Resumen

ScarletKc-3.0-Flash-ST-v3.6-GGUF es un conjunto de cuantizaciones en formato GGUF para `llama.cpp` del checkpoint `RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6`, un modelo MoE de arquitectura Qwen4 (`qwen4exp`) afinado a partir de `ScarletKc/ScarletKc-3.0-Flash`. El repositorio lo mantiene el usuario RINMASHIRO y esta orientado a generacion creativa, roleplay y uso con SillyTavern, con soporte multimodal de imagen y texto.

El checkpoint base declara 56.376.690.560 parametros totales (unos 56,4 mil millones) y una arquitectura MoE, aunque la model card no detalla el numero de parametros activos por token. El repositorio ocupa 226,0 GB e incluye cuantizaciones desde `Q4_K_S` hasta `Q8_0`, calibradas con matrices de importancia (`imatrix`) para los niveles inferiores a 8 bits, ademas de un proyector de vision `F16` y una cabeza de prediccion multi-token (`MTP`) para decodificacion especulativa.

Es relevante ahora porque el autor lo marca como archivo obsoleto y recomienda migrar a `RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF`, de modo que cualquier evaluacion nueva deberia contrastarse con esa version. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`general.architecture = qwen4exp`) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de `llama-server` usa `-c 32768` |
| Tipos de cuantizacion | `Q4_K_S`, `Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0`; `F16` para el proyector de vision; `Q8_0` para la cabeza MTP |
| Idiomas soportados | zh, en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards en `Q8_0`, archivo unico en el resto) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, identificada en los metadatos de `llama.cpp` como `qwen4exp`. El checkpoint original fue afinado mediante LoRA PEFT (existe el adaptador `RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6-LoRA`) sobre `ScarletKc/ScarletKc-3.0-Flash`, con commit `285da6f2bc911611fe8e7c8340108943a0381420`. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Las cuantizaciones inferiores a 8 bits (`Q4_K_S`, `Q4_K_M`, `Q5_K_M`, `Q6_K`) se calibraron con `imatrix` a partir de los pesos BF16 fusionados sin perdida. El paquete incluye dos componentes opcionales: un proyector multimodal `mmproj` en `F16` (0,90 GB) para entrada de imagenes y una cabeza MTP en `Q8_0` (2,01 GB) que habilita decodificacion especulativa multi-token. El ejemplo de ejecucion emplea `--jinja` y una regla de offload `-ot "(per_layer_token_embd\.weight)=CPU"` para mantener en CPU la matriz de embeddings por capa, lo que sugiere un diseno con embeddings compartidos o por capa que conviene descargar a RAM.

## Capacidades

- Generacion de texto conversacional y escritura creativa, con ajuste especifico para roleplay y SillyTavern.
- Entrada multimodal de imagen y texto (`pipeline_tag: image-text-to-text`), mediante el proyector `mmproj-F16.gguf`.
- Decodificacion especulativa multi-token con la cabeza MTP opcional, que reduce la latencia de generacion.
- Multilinguee en chino, ingles y japones.
- Conversacion multi-turno con plantilla Jinja (`--jinja`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y despliegue en `llama.cpp`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo de razonamiento ni etiquetas think.

## Casos de uso

- Roleplay y narrativa interactiva en SillyTavern: el modelo esta afinado para este escenario y el ejemplo de `llama-server` con `--jinja`, temperatura 1.0, `top-p` 0.95 y `top-k` 20 esta pensado para conectar el frontend directamente al servidor local.
- Escritura creativa asistida en chino, ingles y japones: el soporte de los tres idiomas y el ajuste de estilo permiten generar ficcion, dialogos y continuaciones de forma coherente.
- Generacion multimodal imagen-texto: con el proyector `mmproj-F16.gguf` cargado, el modelo puede describir imagenes, responder preguntas sobre capturas o incorporar referencias visuales en una conversacion.
- Despliegue local en estaciones de trabajo con `llama.cpp`: las cuantizaciones `Q4_K_S` (34,69 GB) y `Q4_K_M` (36,08 GB) permiten ejecutar el modelo en equipos con 48-64 GB de VRAM o en configuraciones hibridas GPU/CPU.
- Evaluacion de calidad frente a cuantizacion: la disponibilidad de cinco niveles de cuantizacion con `imatrix` permite medir la degradacion entre `Q4_K_S` y `Q6_K` en tareas de generacion larga.
- Aceleracion de inferencia con decodificacion especulativa: la cabeza MTP en `Q8_0` puede usarse para reducir la latencia en servidores con presupuesto de memoria ajustado.
- Prototipado de asistentes conversacionales multilingues: la ventana de contexto de 32.768 tokens empleada en el ejemplo cubre conversaciones largas con historial extenso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 35 GB para `Q4_K_S`, 36 GB para `Q4_K_M`, 41 GB para `Q5_K_M`, 51 GB para `Q6_K` y 60 GB para `Q8_0`, a los que se suman 0,90 GB si se carga el proyector de vision y 2,01 GB si se carga la cabeza MTP.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada para `Q6_K` y `Q8_0`; A100 40 GB, L40S 48 GB o RTX 4090 24 GB en configuracion hibrida para `Q4_K_S` y `Q4_K_M`.
- No cabe integramente en GPU de consumo de 24 GB en ningun nivel de cuantizacion; el ejemplo oficial descarga la matriz `per_layer_token_embd.weight` a CPU, lo que reduce la VRAM necesaria a costa de RAM del sistema.
- Opciones de despliegue: `llama.cpp` con `llama-server` (unica opcion documentada), con soporte de `--jinja`, `-ngl` y reglas `-ot`. No se documenta soporte para vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput estimados: no disponibles. La cabeza MTP opcional esta disenada para decodificacion especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| ScarletKc-3.0-Flash-ST-v3.6-GGUF | 56,4 B (MoE) | no disponible (ejemplo con 32.768) | Apache 2.0 | Archivado, obsoleto |
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF | 35 B (MoE, A3B) | no disponible | Apache 2.0 | Version recomendada por el autor |
| ScarletKc-3.0-Flash-ST-v3.6 (BF16) | 56,4 B (MoE) | no disponible | Apache 2.0 | Checkpoint base archivado |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio esta marcado como archivado y obsoleto por el propio autor; no recibira actualizaciones y se recomienda migrar a `RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF`.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado; al estar orientado a roleplay y escritura creativa, no hay garantia de fidelidad factual.
- Idiomas limitados a chino, ingles y japones; el castellano no figura entre los idiomas declarados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de `ScarletKc/ScarletKc-3.0-Flash` y conviene verificar las condiciones de la cadena de derivacion.
- Requiere una version reciente de `llama.cpp` con soporte para la arquitectura `qwen4exp` y `--jinja`; versiones antiguas no cargaran los pesos.
- El archivo `Q8_0` esta dividido en dos shards y debe pasarse el shard `00001` a `llama.cpp`.
- El tamano del repositorio (226 GB) y de los archivos individuales (hasta 60 GB) exige espacio en disco y ancho de banda considerables.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6-GGUF
- Checkpoint BF16 archivado: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6
- Adaptador LoRA archivado: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v3.6-LoRA
- Version recomendada GGUF: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF
- Version recomendada BF16: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0
- Modelo origen: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
