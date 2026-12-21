# OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit

## Resumen

OpenInline Markdown FIM 1.5B MLX-8bit es una version cuantizada a 8 bits del modelo OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16, desarrollado por OpenInline y orientado a la generacion de inserciones cortas en Markdown mediante la tecnica de fill-in-the-middle (FIM). El modelo parte de la base Qwen2.5-Coder-1.5B y ha sido ajustado con datasets propios (OpenInline-FIM, Markdown-Decisions y Markdown-Practice) para sugerir texto que encaja entre el contenido previo y posterior al cursor en documentacion, notas e informes en ingles.

La relevancia actual del modelo reside en su enfoque: no es un asistente conversacional general, sino un modelo especializado en autocompletado inline para editores como VS Code, disenado para ejecutarse localmente en Apple Silicon sin depender de servicios en la nube. La cuantizacion affine en grupos de 64 reduce el peso a 1,64 GB, lo que permite ejecutarlo en equipos con memoria unificada moderada. La version v0.2.0 mejora la precision en campos exactos y reduce las sugerencias no soportadas respecto a la version anterior, aunque sacrifica algo de exactitud en formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.5B (etiqueta del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine, grupos de 64 (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 1 archivo de 1,64 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2 de 1.5B parametros, un transformer decoder-only con atencion causal estandar. Sobre esta base se aplico un ajuste fino supervisado con datos propios de OpenInline orientados a tareas de fill-in-the-middle en Markdown: el modelo recibe un prefijo y un sufijo delimitados por las etiquetas especiales FIM (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`) y genera el fragmento intermedio. Los datasets empleados son OpenInline/OpenInline-FIM, OpenInline/Markdown-Decisions y OpenInline/Markdown-Practice.

La cuantizacion a 8 bits utiliza cuantizacion affine en grupos de 64, implementada con la libreria MLX de Apple. El adaptador LoRA del modelo original ya esta fusionado en esta version, por lo que el checkpoint es autocontenido. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto especializada en inserciones cortas en Markdown mediante FIM.
- Autocompletado inline en editores: sugiere texto que encaja entre el contenido anterior y posterior al cursor.
- Rellenado de campos en documentacion, notas e informes en ingles (valores, nombres, fechas, comandos, enlaces).
- Completado de estructuras Markdown: tablas, bloques de codigo, listas, separadores e indentacion.
- Generacion con decodificacion greedy y parada temprana (EOS) para controlar la longitud de la sugerencia.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento conversacional; la model card indica explicitamente que el chat quedo fuera de la evaluacion.
- Capacidades multilingues limitadas al ingles.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado en VS Code para documentacion tecnica: el modelo se integra mediante la extension OpenInline y un servidor local (oMLX) en Apple Silicon, sugiriendo inserciones en Markdown que el usuario acepta con Tab. Es adecuado porque esta entrenado especificamente para FIM en Markdown y mantiene los datos en local.
- Rellenado de campos en informes y notas: en escenarios con evidencia a ambos lados del cursor (por ejemplo, una ruta de directorio o un numero de version), el modelo completa el valor exacto; la evaluacion de desarrollo reporta 184/192 campos exactos en v0.2.0.
- Completado de tablas Markdown: el modelo genera separadores, alineaciones y celdas en tablas existentes, aunque la model card advierte de que v0.2.0 dejo mas huecos de formato sin rellenar que la version anterior.
- Generacion de bloques de codigo en documentacion: dado un prefijo y sufijo en Markdown, el modelo inserta fragmentos de codigo o comandos dentro de bloques cercados, util para guias tecnicas.
- Edicion local sin conexion: al ejecutarse con MLX en Apple Silicon y pesar 1,64 GB, permite autocompletado en entornos sin acceso a la nube, con latencia controlada (la metrica OQS-250 exige completar la decision en 250 ms).
- Prototipado de pipelines FIM: investigadores pueden usar el modelo como referencia para evaluar tecnicas de fill-in-the-middle en Markdown con prompts delimitados por etiquetas FIM y decodificacion greedy.
- Generacion de sugerencias con parada temprana: el modelo puede emitir EOS inmediato cuando no hay una insercion fiable, lo que permite filtrar sugerencias de baja confianza en herramientas de edicion.

## Benchmarks y rendimiento

La model card incluye comprobaciones de desarrollo sobre 600 prompts (72 huecos de escritura natural, 144 tareas de formato y 384 peticiones de 24 escenarios ficticios), no benchmarks estandar como MMLU o HumanEval.

| Comprobacion | v0.1.0-rc1 | v0.2.0 | Cambio |
|---|---:|---:|---:|
| Escritura util | 35 / 72 | 35 / 72 | 0 |
| Formato exacto | 75 / 132 | 69 / 132 | −6 |
| Paradas intactas | 10 / 12 | 12 / 12 | +2 |
| Campos exactos | 133 / 192 | 184 / 192 | +51 |
| Ofertas no soportadas (menor es mejor) | 192 / 192 | 120 / 192 | −72 |
| Correcciones tras el cursor | 17 / 24 | 22 / 24 | +5 |
| Paradas parciales | 0 / 48 | 11 / 48 | +11 |

Ademas, la model card menciona una comparativa de desarrollo con 588 casos Markdown puntuados mediante OpenInline Quality Score (OQS) y OQS-250, pero la tabla comparativa aparece truncada en la informacion disponible y no se incluyen los valores numericos completos.

## Requisitos de hardware

- VRAM/memoria estimada: 1,64 GB de pesos en 8 bits; con overhead de ejecucion, se recomienda al menos 3-4 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX. No esta disenado para CUDA; la model card indica que CUDA BF16, MLX y llama.cpp pueden producir respuestas distintas.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada; existe una variante GGUF para llama.cpp y una variante MLX-4bit para equipos con menos memoria.
- Opciones de despliegue: MLX (`mlx-lm`) y servidor oMLX para integracion con VS Code; variante GGUF para llama.cpp; no se menciona soporte para vLLM ni TGI.
- Latencia y throughput: la metrica OQS-250 evalua decisiones completadas en menos de 250 ms en el entorno de desarrollo; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Markdown FIM 1.5B MLX-8bit | 1.5B | No disponible | FIM en Markdown (8-bit) | Apache 2.0 | Hugging Face, MLX |
| OpenInline Markdown FIM 1.5B BF16 | 1.5B | No disponible | FIM en Markdown (BF16) | Apache 2.0 | Hugging Face |
| OpenInline Markdown FIM 1.5B MLX-4bit | 1.5B | No disponible | FIM en Markdown (4-bit) | Apache 2.0 | Hugging Face, MLX |
| OpenInline Markdown FIM 1.5B GGUF | 1.5B | No disponible | FIM en Markdown (GGUF) | Apache 2.0 | Hugging Face, llama.cpp |
| Qwen2.5-Coder-1.5B (base) | 1.5B | No disponible | Generacion de codigo general | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo y a su base Qwen2.5-Coder-1.5B, ya que no se dispone de datos de benchmarks frente a otros modelos de autocompletado FIM.

## Limitaciones y advertencias

- Riesgo de alucinacion en valores: el modelo puede completar un valor incierto, ignorar una correccion, repetir texto cercano o detenerse demasiado pronto; nunca debe usarse una sugerencia para establecer un hecho.
- Evaluacion limitada: los resultados corresponden a inserciones cortas en ingles con un limite de 24 tokens; la generacion larga, otros idiomas y el chat quedaron fuera de la evaluacion.
- Supresion de completados utiles: v0.2.0 puede suprimir una insercion valida cuando el valor parece incierto, ofreciendo menos sugerencias soportadas que la version anterior.
- Huecos de formato: v0.2.0 dejo mas huecos de formato sin rellenar que v0.1.0-rc1; conviene revisar separadores de tabla, bloques de codigo e indentacion.
- Clientes en streaming pueden perder un espacio inicial aunque el modelo lo haya generado.
- Solo ingles: el modelo no esta entrenado ni evaluado para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda mantener revision humana activada en produccion.
- Las comprobaciones son de desarrollo, no tasas de aceptacion de usuarios; las diferencias pequenas pueden ser ruido.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- GitHub: https://github.com/OpenInline/OpenInline
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Documentacion de oMLX: https://docs.openinline.dev/providers/omlx/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/#markdown
- OpenInline Quality Score: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
