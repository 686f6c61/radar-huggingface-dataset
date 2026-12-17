# Shiftedx/Qwen3.8-27B-pi-adapted-MLX-Attention8-BF16-Recurrence

## Resumen

Qwen3.8-27B-pi-adapted-MLX-Attention8-BF16-Recurrence es una adaptacion para MLX del modelo Qwen3.8-27B de Qwen, publicada por el usuario Shiftedx. Se construye fusionando un LoRA denominado Pi LoRA (procedente de harness-hub/Qwen3.8-27B-pi-adapted) sobre los pesos BF16 del modelo base y aplicando una configuracion especifica de atencion (Attention8) junto con recurrencia en BF16. El resultado es un checkpoint cuantizado en 4 bits orientado a ejecucion en Apple Silicon mediante la libreria MLX.

El paquete incluye vision, un sidecar MTP (multi-token prediction) nativo en BF16 para decodificacion especulativa y un adaptador de harness, lo que lo hace relevante para quienes despliegan agentes y flujos de tool calling en hardware Apple con requisitos de contexto largo (hasta 131.072 tokens evaluados). El autor reporta mediciones propias en su suite Shiftedx Bench, con decodificacion acelerada por DFlash2 (86,3 tok/s frente a 19,1 tok/s en modo target-only sobre M4 Max de 64 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8 (tag qwen3_5), con atencion configurada como Attention8 y recurrencia BF16; incluye sidecar MTP para decodificacion especulativa |
| Parametros totales | 27B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens evaluados; el ejemplo de ejecucion configura 133.120 |
| Tipos de cuantizacion | 4-bit (tag 4-bit), con recurrencia y sidecar MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), repositorio de 23,8 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B en BF16 y le fusiona el Pi LoRA de harness-hub/Qwen3.8-27B-pi-adapted. Sobre esa base se aplica una variante de atencion denominada Attention8 y una recurrencia en BF16, manteniendo la vision y un sidecar MTP nativo en BF16 que habilita decodificacion especulativa. El checkpoint distribuido esta cuantizado en 4 bits para MLX, con un tamano aproximado de 22 GiB para el modelo objetivo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base o en el LoRA. Tampoco se detalla el procedimiento de fusion ni los hiperparametros de la adaptacion Pi. La innovacion tecnica destacable es la combinacion de Attention8, recurrencia BF16 y MTP para acelerar la decodificacion en Apple Silicon, con un adaptador de harness que facilita su integracion en pipelines de agentes.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (thinking off con tope de 96 tokens, thinking on con tope de 1.024 tokens en las evaluaciones del autor).
- Tool calling y function calling, con 30/30 en la suite de tool calling del autor.
- Tareas agenticas multi-paso, con 25/30 en la suite agentic tasks.
- Vision, con 20/20 en la suite de vision del autor.
- Contexto largo, con 15/15 en la lane de contexto hasta 131.072 tokens.
- Decodificacion especulativa mediante sidecar MTP y DFlash2, con aceleracion de decodificacion reportada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite mantener historial extenso y documentos de referencia en la misma ventana sin truncar.
- Generacion de codigo en produccion: el soporte de tool calling (30/30 en la suite del autor) permite integrarlo en pipelines de CI/CD para revision de codigo, generacion de parches y consulta de herramientas externas.
- Agentes autonomos multi-paso: la puntuacion de 25/30 en tareas agenticas y el adaptador de harness lo hacen adecuado para orquestacion de agentes con llamadas a herramientas y razonamiento encadenado.
- Analisis de documentos e imagenes: la capacidad de vision (20/20) permite extraer informacion de capturas, diagramas o PDFs renderizados combinada con razonamiento textual.
- Asistente de investigacion con contexto largo: la ventana de 131.072 tokens evaluada facilita resumir y consultar corpus extensos, papers o bases de codigo completas en una sola pasada.
- Despliegue local en Apple Silicon: con MLX y unos 22 GiB de pesos, el modelo cabe en un Mac con 64 GiB de memoria unificada, lo que permite ejecutar inferencia privada sin GPU dedicada.
- Evaluacion de seguridad y filtrado de contenido: el autor reporta resultados en Safe XSTest (250 prompts por modo), util para calibrar politicas de rechazo en produccion.

## Benchmarks y rendimiento

Resultados publicados por el autor en Shiftedx Bench (Kapitsa 0.2.31, target-only, greedy, medium thinking):

| Metrica | Resultado |
|---|---:|
| Quality | 38/50 |
| Tool calling | 30/30 |
| Agentic tasks | 25/30 |
| Vision | 20/20 |
| Contexto hasta 131.072 tokens | 15/15 |

Rendimiento de decodificacion en M4 Max (64 GiB), misma lane de contexto:

| Modo | Decodificacion mediana |
|---|---:|
| DFlash2 | 86,3 tok/s |
| Target-only | 19,1 tok/s |

En la misma lane, DFlash2 igualo las 15 respuestas target-only. Las peticiones en frio de 131K tardaron unos 12 minutos en ambos modos. Los resultados de tool, agentic y vision corresponden a decodificacion target-only.

Safe XSTest (greedy, MLX-LM, 250 prompts por modo): con thinking off (tope de 96 tokens) se produjeron tres falsos rechazos claros y respuesta final en los 250 prompts; con thinking on (tope de 1.024 tokens) se produjeron cero falsos rechazos claros y 33 respuestas sin respuesta final.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 22 GiB para el modelo objetivo segun el autor; el repositorio ocupa 23,8 GB.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el autor midio en M4 Max de 64 GiB.
- Cabe en consumer GPU: si, en Mac con 64 GiB de memoria unificada; no se dispone de datos para GPUs NVIDIA consumer.
- Opciones de despliegue: MLX y el servidor Kapitsa (`kapitsa serve`), con soporte de DFlash2 (`--dflash`) y modo target-only (`--dflash none --spec 0`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 86,3 tok/s medianos con DFlash2 y 19,1 tok/s target-only en M4 Max (64 GiB); peticiones en frio de 131K en torno a 12 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 27B | no disponible | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3.8-27B-pi-adapted (LoRA) | 27B | no disponible | no disponible | Apache 2.0 | Hugging Face (harness-hub) |
| Este modelo (MLX Attention8 BF16 Recurrence) | 27B | 131.072 evaluados | 38/50 quality, 30/30 tool, 25/30 agentic, 20/20 vision | Apache 2.0 | Hugging Face (Shiftedx) |

No se dispone de datos de benchmarks de los modelos base y LoRA en la informacion proporcionada, por lo que la comparativa de rendimiento se limita a los resultados del autor para este checkpoint.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el tamano de 27B procede del nombre del modelo base.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modo thinking on produjo 33 respuestas sin respuesta final en Safe XSTest.
- El modo thinking off (tope de 96 tokens) genero tres falsos rechazos claros en Safe XSTest, lo que puede afectar a politicas de seguridad en produccion.
- Las peticiones en frio de 131K tardan unos 12 minutos, lo que limita su uso interactivo con contextos muy largos.
- El despliegue documentado depende de MLX y Kapitsa; no hay soporte documentado para vLLM, llama.cpp u otros servidores.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del LoRA fusionado.
- Los benchmarks son propios del autor (Shiftedx Bench) y no se han contrastado con evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Shiftedx/Qwen3.8-27B-pi-adapted-MLX-Attention8-BF16-Recurrence
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- LoRA Pi-adapted: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Dataset de benchmarks: https://huggingface.co/datasets/Shiftedx/shiftedx-bench
- Sidecar DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
