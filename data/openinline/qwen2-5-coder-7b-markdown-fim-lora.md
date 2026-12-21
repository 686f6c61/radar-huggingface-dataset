# OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA

## Resumen

OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA es un adaptador LoRA de 161,5 MB entrenado sobre el modelo base Qwen/Qwen2.5-Coder-7B para la tarea de fill-in-the-middle (FIM) en documentos Markdown en ingles. Lo desarrolla OpenInline, un proyecto que mantiene una extension de VS Code para autocompletado inline local, y su proposito es sugerir inserciones cortas en documentacion, notas o informes usando el texto que rodea al cursor.

El adaptador se carga sobre los pesos sin modificar de Qwen2.5-Coder-7B (revision fijada en la model card) y permite activar o desactivar la asistencia Markdown de forma independiente al modelo base. La version v0.2.0 se centra en inserciones cortas en ingles con un limite de 24 tokens y decodificacion greedy, y prioriza la escritura cotidiana y el formateo Markdown sobre la abstencion agresiva.

Es relevante porque demuestra un patron de despliegue habitual en herramientas de edicion asistida: un modelo base de 7B parametros compartido para varias tareas y adaptadores LoRA pequenos y conmutables por caso de uso, con variantes publicadas en BF16, MLX-8bit, MLX-4bit y GGUF para ejecucion local en Apple Silicon y en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-Coder-7B tiene 7B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | BF16, MLX-8bit, MLX-4bit, GGUF (variantes publicadas del adaptador) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adapter_model.safetensors, 161,5 MB); variantes GGUF y MLX |
| Libreria | PEFT |
| Tarea | Text generation / fill-in-the-middle |
| Tamano del repo | 0,3 GB |
| Modelo base | Qwen/Qwen2.5-Coder-7B |
| Revision base fijada | 0396a76181e127dfc13e5c5ec48a8cee09938b02 |
| Version del adaptador | v0.2.0 |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre Qwen2.5-Coder-7B, un transformer decoder-only de 7.000 millones de parametros. El adaptador en si ocupa 161,5 MB en safetensors, lo que corresponde a matrices de bajo rango insertadas en las capas del modelo base sin modificar los pesos originales. La carga se realiza con `PeftModel.from_pretrained` sobre el modelo base en BF16.

El entrenamiento se realizo sobre tres datasets del propio autor: OpenInline/OpenInline-FIM, OpenInline/Markdown-Decisions y OpenInline/Markdown-Practice. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se uso RLHF o DPO. La tarea objetivo es FIM con el formato nativo de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`), con decodificacion greedy y un limite de 24 tokens nuevos. La evaluacion local se hizo con 600 prompts: 72 huecos naturales de escritura valorados por un revisor IA, 144 tareas de formateo autoradas y 384 peticiones de 24 escenarios ficticios con evidencia a ambos lados del cursor.

Una innovacion destacable es la publicacion de variantes cuantizadas del adaptador (MLX-8bit, MLX-4bit y GGUF) que se aplican sobre el modelo base cuantizado, lo que permite ejecutar el conjunto en Apple Silicon y en GPUs de consumo. La model card indica que un mayor "rehearsal dose" durante el desarrollo redujo las suposiciones no soportadas pero dejo con mas frecuencia los bloques de codigo sin cerrar, lo que sugiere un ajuste explicito del equilibrio entre cobertura y precision.

## Capacidades

- Generacion de texto en ingles orientada a inserciones cortas en Markdown (documentacion, notas, informes).
- Fill-in-the-middle con el formato nativo de Qwen: recibe prefijo y sufijo y genera el fragmento intermedio.
- Sugerencias de escritura cotidiana: frases, valores, nombres de campos y correcciones tras el cursor.
- Formateo Markdown: tablas, bloques de codigo, separadores e indentacion.
- Capacidad de detencion temprana: la model card reporta "intact stops" y "partial stops" como metricas de evaluacion, es decir, el modelo puede terminar la generacion sin completar una sugerencia.
- Integracion con la extension OpenInline para VS Code mediante un servidor local compatible con `/v1`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado inline en VS Code: el adaptador se conecta a un servidor local (por ejemplo oMLX en Apple Silicon) y sugiere inserciones de hasta 24 tokens en documentos Markdown mientras se escribe, con la ventaja de que las peticiones no salen de la maquina.
- Documentacion tecnica en ingles: completar valores como rutas, nombres de directorios o comandos en guias y README usando el contexto anterior y posterior al cursor, como en el ejemplo de `var/snapshots/` de la model card.
- Redaccion de notas e informes: rellenar huecos naturales de escritura (frases, transiciones, listas) en documentos internos en ingles, donde la evaluacion reporta 51/72 huecos utiles frente a 39/72 del modelo base.
- Generacion de tablas y bloques de codigo Markdown: tareas de formateo exacto (separadores de tabla, fences, indentacion) con 79/132 aciertos en la evaluacion, utiles en plantillas y checklists de release.
- Asistencia en editores con conmutacion de tarea: al ser un adaptador LoRA sobre un base compartido, un mismo servidor puede activar o desactivar la asistencia Markdown sin recargar el modelo base, lo que simplifica el despliegue en equipos con recursos limitados.
- Entornos con requisitos de privacidad: al ejecutarse en local con variantes MLX o GGUF sobre el modelo base cuantizado, encaja en flujos donde no se permite enviar documentacion a servicios en la nube.
- Evaluacion de adaptadores FIM: el repositorio y sus checks sirven como referencia para medir precision de insercion, abstencion y formateo en tareas de autocompletado.

## Benchmarks y rendimiento

La model card publica una evaluacion local de 600 prompts (no son benchmarks estandar como MMLU o HumanEval). Los resultados comparan el modelo base BF16 con el adaptador v0.1.0-rc1, v0.2.0 y v0.2.0 MLX Q8:

| Check | BF16 base | v0.1.0-rc1 LoRA | v0.2.0 LoRA | v0.2.0 MLX Q8 LoRA |
|---|---:|---:|---:|---:|
| Useful writing | 39 / 72 | 46 / 72 | 51 / 72 | 50 / 72 |
| Exact formatting | 84 / 132 | 90 / 132 | 79 / 132 | 80 / 132 |
| Intact stops | 0 / 12 | 10 / 12 | 11 / 12 | 11 / 12 |
| Exact fields | 76 / 192 | 144 / 192 | 183 / 192 | 184 / 192 |
| Unsupported offers (menor es mejor) | 188 / 192 | 187 / 192 | 55 / 192 | 54 / 192 |
| Corrections after cursor | 10 / 24 | 19 / 24 | 22 / 24 | 22 / 24 |
| Partial stops | 0 / 48 | 2 / 48 | 22 / 48 | 23 / 48 |

La model card resume el resultado: la v0.2.0 rellena mas campos soportados y hace menos sugerencias no soportadas, pero acierta menos huecos de formateo que la v0.1.0-rc1 (79/132 frente a 90/132).

## Requisitos de hardware

- VRAM estimada: el adaptador suma 161,5 MB a los pesos del modelo base. En BF16, Qwen2.5-Coder-7B requiere aproximadamente 15-16 GB de VRAM; en cuantizacion de 8 bits, en torno a 8-9 GB; en 4 bits, en torno a 4-5 GB.
- GPU recomendadas: A100, H100 o L40S para BF16 sin cuantizar; RTX 4090 o RTX 3090 para BF16 con margen o para cuantizaciones de 8 y 4 bits.
- GPU de consumo: cabe en GPUs consumer de 16 GB o mas en 8 bits y en GPUs de 8 GB en 4 bits (variantes MLX-4bit y GGUF).
- Apple Silicon: las variantes MLX-8bit y MLX-4bit estan pensadas para ejecutarse en oMLX sobre chips de Apple.
- Opciones de despliegue: PEFT + Transformers (ejemplo oficial en la model card), oMLX en Apple Silicon, llama.cpp u Ollama con las variantes GGUF, y servidores compatibles con `/v1` para la extension OpenInline.
- Latencia y throughput: no disponibles en la informacion proporcionada. La evaluacion usa decodificacion greedy con un limite de 24 tokens nuevos.
- Nota de despliegue: la model card indica que los clientes con streaming pueden perder un espacio inicial aunque el modelo lo haya generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA | LoRA sobre 7B | No disponible | FIM Markdown en ingles | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen2.5-Coder-7B (base) | 7B | No disponible en la informacion | Generacion de codigo y texto | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16 | 7B fusionado | No disponible | FIM Markdown en ingles | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF | 7B cuantizado | No disponible | FIM Markdown en ingles | Apache 2.0 | Hugging Face |

La comparativa directa con otros adaptadores FIM de terceros no esta disponible en la informacion proporcionada. Frente al modelo base, la evaluacion local muestra mejoras en escritura util (51/72 frente a 39/72) y en campos exactos (183/192 frente a 76/192), con una reduccion de sugerencias no soportadas de 188/192 a 55/192.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: la model card advierte explicitamente de que el modelo puede completar un valor incierto, ignorar una correccion, repetir texto cercano o detenerse demasiado pronto. Recomienda revisar numeros, enlaces, comandos, nombres y fechas, y no usar una sugerencia para establecer un hecho.
- Limitaciones de idioma: solo ingles. La evaluacion cubre inserciones cortas en ingles con un limite de 24 tokens; la generacion mas larga, otros idiomas y el chat quedan fuera de la evaluacion.
- Limitaciones de formato: la v0.2.0 deja mas huecos de formateo vacios que la v0.1.0-rc1; hay que revisar separadores de tabla, fences de codigo e indentacion.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantia. El modelo base Qwen2.5-Coder-7B tambien es Apache 2.0.
- Caveats de produccion: la model card indica que los clientes con streaming pueden perder un espacio inicial; el adaptador debe cargarse sobre la revision exacta del modelo base indicada; el modelo prioriza la escritura cotidiana sobre la abstencion, por lo que conviene mantener revision humana activada.
- Ambito acotado: el adaptador no esta entrenado para chat, tool calling ni agentes; su uso previsto es autocompletado inline en Markdown.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- Guia de oMLX: https://docs.openinline.dev/providers/omlx/#use-the-lora-with-an-existing-base
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/#markdown
- GitHub: https://github.com/OpenInline/OpenInline
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Datasets: https://huggingface.co/datasets/OpenInline/OpenInline-FIM, https://huggingface.co/datasets/OpenInline/Markdown-Decisions, https://huggingface.co/datasets/OpenInline/Markdown-Practice
