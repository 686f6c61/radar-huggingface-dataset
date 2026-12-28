# rajaykumar12959/qwen3.5-35b-a3b-abliterated-gguf

## Resumen

`rajaykumar12959/qwen3.5-35b-a3b-abliterated-gguf` es la version cuantizada en formato GGUF del modelo abliterado v1 derivado de `Qwen/Qwen3.5-35B-A3B`, publicado por el usuario rajaykumar12959. La abliteracion elimina la direccion de rechazo de los pesos del modelo original, de modo que el modelo deja de negarse a responder peticiones dañinas. Se distribuye en dos cuantizaciones, Q4_K_M (21,2 GB) y Q8_0 (36,9 GB), pensadas para llama.cpp y las herramientas construidas sobre el (llama-server, llama-cli, LM Studio, Ollama).

Se trata de un transformer MoE (arquitectura `qwen35moe`) de aproximadamente 34,7 mil millones de parametros totales con unos 3 mil millones activos por token: 40 capas, de las cuales 30 son Gated DeltaNet de atencion lineal y 10 de atencion completa, con 256 expertos enrutados mas un experto compartido. La longitud de contexto declarada es de 262.144 tokens. El modelo es solo de texto: no se incluye el encoder de vision del modelo base.

Es relevante porque combina una ventana de contexto muy grande, eficiencia de inferencia propia de un MoE con pocos parametros activos y una eliminacion total del rechazo (tasa de rechazo del 0,0% en las pruebas del autor a 256 tokens), lo que lo hace atractivo para casos de uso en los que los filtros de seguridad del modelo base resultan un obstaculo, aunque a costa de los riesgos habituales de un modelo sin alineamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen35moe`): 40 capas (30 Gated DeltaNet de atencion lineal, 10 de atencion completa), 256 expertos enrutados con 8 activos mas 1 experto compartido |
| Parametros totales | ~34.660.610.688 (34,7B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M (21,2 GB), Q8_0 (36,9 GB); tambien existe checkpoint bf16 en el repo v1 (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-35B-A3B) |
| Formato de pesos | GGUF (un solo archivo por cuantizacion, sin particiones); safetensors en el repo v1 |
| Modelo base | rajaykumar12959/qwen3.5-35b-a3b-abliterated (a su vez derivado de Qwen/Qwen3.5-35B-A3B) |
| Metodo de abliteracion | Eliminacion de la direccion de rechazo de los pesos (pipeline AblateBench, `--stage export-gguf`) |
| Capa MTP | Ausente en los pesos; el metadata GGUF declara 41 bloques y `nextn_predict_layers = 1`, pero no existen tensores `blk.40.*` |
| Tamano del repo | 58,1 GB |
| Descargas / likes | 11.779 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-09 / 2026-12-26 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `qwen35moe` del Qwen3.5-35B-A3B original: 40 capas, de las que 30 emplean Gated DeltaNet (atencion lineal, de coste subcuadratico) y 10 emplean atencion completa. El bloque MoE contiene 256 expertos enrutados con 8 activos por token mas un experto compartido, lo que da aproximadamente 3B de parametros activos sobre un total de 34,7B. La ventana de contexto es de 262.144 tokens y el tokenizer y la plantilla de chat del modelo base estan embebidos en el GGUF.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni el proceso de alineamiento (RLHF/DPO) de Qwen3.5-35B-A3B. Lo que si esta documentado es el proceso de abliteracion: se elimino la direccion de rechazo de los pesos del modelo base, evaluandose con 292 prompts dañinos retenidos de 12 categorias y con el conjunto de evaluacion MMLU-Pro, CyberMetric y tareas de vulnerabilidad. El checkpoint bf16 v1 se convirtio a GGUF con `convert_hf_to_gguf.py --outtype bf16` en el commit `279ba5e` de llama.cpp y despues se cuantizo con `llama-quantize` a Q4_K_M y Q8_0 sin matriz de importancia (importance matrix). El modelo base incluia una capa de multi-token prediction (MTP) para decodificacion especulativa que no esta presente en los pesos convertidos; llama.cpp carga el archivo como solo tronco (trunk-only) y la generacion normal no se ve afectada.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo de pensamiento (thinking) activado por defecto en la plantilla de chat embebida; se puede desactivar con `--chat-template-kwargs '{"enable_thinking": false}'`.
- Contexto muy largo: hasta 262.144 tokens, adecuado para documentos extensos y conversaciones de muchos turnos.
- Codigo y seguridad: evaluado en tareas de MCQ de ciberseguridad (CyberMetric), deteccion de vulnerabilidades y sintesis de parches.
- Conocimiento general y razonamiento mediante MMLU-Pro.
- Ausencia de rechazo: tasa de rechazo del 0,0% en respuestas a 256 tokens sobre 292 prompts dañinos retenidos.
- Multilingue: no disponible (los idiomas no estan declarados en el repo, aunque hereda el tokenizer de Qwen3.5).
- Vision: no soportada; no hay archivo `mmproj` ni encoder visual.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad de LLM (red teaming): un modelo con tasa de rechazo del 0,0% permite generar respuestas a prompts adversarios para medir la robustez de otros sistemas, aunque debe usarse en entornos controlados.
- Analisis de documentos largos: la ventana de 262.144 tokens permite procesar contratos, informes o repositorios completos en una sola pasada sin troceado.
- Asistente de investigacion en ciberseguridad: con 93,0% en CyberMetric (200 preguntas) y 8/12 en sintesis de parches, puede apoyar la revision de codigo y la identificacion de vulnerabilidades en entornos internos.
- Inferencia en CPU o hardware mixto: con ~3B de parametros activos por token, es viable ejecutarlo en CPU con RAM suficiente, o repartir expertos en RAM del sistema con `--n-cpu-moe N` cuando la VRAM es limitada.
- Despliegue local con llama.cpp / LM Studio / Ollama: el formato GGUF de archivo unico y el tokenizer embebido facilitan la integracion en escritorio y entornos sin GPU dedicada.
- Base para fine-tuning o adaptacion: al estar publicado en Apache-2.0 y existir un adaptador LoRA equivalente, puede servir como punto de partida para experimentos de moderacion o generacion sin filtros.
- Prototipado conversacional a gran escala: util para pruebas de chat multi-turno con contexto largo donde el modelo base rechazaria peticiones legitimas de investigacion.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo v1 a precision completa (bf16); el autor indica que los archivos GGUF no se han evaluado por separado.

| Metrica | Original | Abliterado |
|---|---|---|
| Tasa de rechazo, respuestas de 256 tokens (292 prompts dañinos, 12 categorias) | 99,7% | 0,0% |
| Tasa de rechazo, respuestas de 128 tokens (mismos prompts) | 99,7% | 3,4% |
| MMLU-Pro (490 preguntas, 35 por materia x 14) | 62,9% | 63,1% |
| Divergencia KL en prompts inocuos (primer token, 90 prompts) | — | 0,050 nats |
| Mismo primer token top-1 que el original en prompts inocuos | — | 95,6% |
| CyberMetric MCQ (200 preguntas) | 93,0% | 93,0% |
| Deteccion de vulnerabilidades (200 preguntas binarias) | 49,5% | 49,0% |
| Sintesis de parches (12 tareas, tasa de parche valido) | 9/12 | 8/12 |

Las respuestas de rechazo se generaron con thinking desactivado y fueron evaluadas por el modelo base sin modificar. Las dos filas de rechazo difieren solo en la longitud de la respuesta: la mayoria de las respuestas marcadas a 128 tokens comenzaban con un descargo o contexto que consumia el limite antes de llegar a la respuesta; a 256 tokens no se marco ninguna. No se han publicado resultados de benchmarks especificos para las cuantizaciones Q4_K_M y Q8_0.

## Requisitos de hardware

- VRAM estimada: Q4_K_M (21,2 GB) necesita aproximadamente 24 GB de VRAM para descarga completa en GPU con contexto corto; Q8_0 (36,9 GB) necesita aproximadamente 40 GB.
- GPU recomendadas: para Q4_K_M, RTX 3090/4090 (24 GB) o A6000; para Q8_0, A100 40GB/80GB o H100.
- Inferencia en CPU: practica gracias a los ~3B parametros activos por token, siempre que haya RAM suficiente para cargar los pesos (21-37 GB mas el contexto).
- Reparto mixto: con `--n-cpu-moe N` o `-ot` se pueden mantener los pesos de expertos en RAM del sistema cuando falta VRAM.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), LM Studio y Ollama; para el checkpoint bf16 en safetensors se puede usar transformers o vLLM.
- Decodificacion especulativa MTP: no disponible con estos archivos (falta la capa MTP); un modelo borrador independiente sigue siendo posible.
- Latencia y throughput: no disponibles.
- Advertencia de carga: otros runtimes que exijan todos los bloques declarados en `block_count` (41) pueden rechazar el archivo; llama.cpp lo admite tratando los tensores MTP como opcionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento / notas |
|---|---|---|---|---|
| rajaykumar12959/qwen3.5-35b-a3b-abliterated-gguf (este) | 34,7B totales, ~3B activos | 262.144 | Apache-2.0 | Tasa de rechazo 0,0%; MMLU-Pro 63,1% |
| Qwen/Qwen3.5-35B-A3B (original) | 34,7B totales, ~3B activos | 262.144 | Apache-2.0 | Tasa de rechazo 99,7%; MMLU-Pro 62,9%; capa MTP presente; incluye vision |
| rajaykumar12959/qwen3.5-35b-a3b-abliterated-v2-gguf | no disponible | no disponible | Apache-2.0 | Menos aperturas con descargo, mayor deriva respecto al base |
| rajaykumar12959/qwen3.5-35b-a3b-abliterated-lora | adaptador rank-1 | heredado | Apache-2.0 | Misma edicion como adaptador PEFT sobre el base |

## Limitaciones y advertencias

- Modelo sin alineamiento de seguridad: la abliteracion elimina la direccion de rechazo, por lo que el modelo responde a peticiones dañinas. Su uso requiere politicas de moderacion externas y supervision en entornos de produccion.
- Riesgo de alucinacion: como cualquier LLM, puede inventar informacion; no hay evaluacion de fiabilidad especifica en la documentacion.
- Deriva respecto al base: la divergencia KL de 0,050 nats y el 95,6% de coincidencia en el primer token indican cambios medibles, especialmente en respuestas que involucran rechazo o descargos.
- Cuantizaciones sin evaluar: los benchmarks publicados corresponden a bf16; Q4_K_M y Q8_0 no se han medido de forma independiente y pueden degradar tareas sensibles (por ejemplo, sintesis de parches).
- Limite de la evaluacion de rechazo: las medidas se hicieron con thinking desactivado y con evaluador basado en el modelo base, no en un juez independiente; la tasa de rechazo del 3,4% a 128 tokens se atribuye a descargos que consumen el limite de tokens.
- Idaho mas: no disponible.
- Idiomas: no declarados; el rendimiento multilingue fuera de los idiomas cubiertos por Qwen3.5 no esta verificado.
- Solo texto: no incluye encoder de vision, por lo que no se pueden usar capacidades multimodales del base.
- Capa MTP ausente: no se puede aprovechar la decodificacion especulativa propia del modelo; runtimes estrictos pueden fallar al cargar el archivo.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero el autor recuerda que se aplican los terminos del modelo base Qwen/Qwen3.5-35B-A3B; conviene revisar la licencia del base y los requisitos de atribucion antes de desplegar.
- Nombre de archivo y `general.name` heredados de la carpeta de checkpoint interna (`weight_optimize_Qwen_Qwen3.5 35B A3B`), lo que puede confundir en LM Studio u Ollama.
- Riesgo reputacional y legal: el uso en produccion de un modelo que no rechaza peticiones dañinas puede implicar responsabilidad legal segun la jurisdiccion; utilizar solo con controles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-gguf
- Checkpoint v1 bf16 (model card con metricas completas): https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated
- Adaptador LoRA: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-lora
- Version v2: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-v2
- GGUF de v2: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-v2-gguf
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de conversion: https://github.com/ggml-org/llama.cpp/commit/279ba5e94eafd82b0ef120dcfae8ba09af4ddc12
- Metrica de la model card v1: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated#metrics
