# OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit

## Resumen

OpenInline Markdown FIM 7B MLX-4bit es un modelo de generacion de texto especializado en completado de documentacion Markdown en ingles mediante la tecnica fill-in-the-middle (FIM). Lo desarrolla OpenInline, un proyecto centrado en autocompletado inline local para editores como VS Code, y deriva del checkpoint base OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16, a su vez basado en la familia Qwen2.5-Coder de 7B parametros.

El modelo resuelve un problema muy concreto: sugerir inserciones breves (hasta 24 tokens en la evaluacion publicada) en huecos de texto Markdown, usando el contexto anterior y posterior al cursor. Se distribuye cuantizado en 4 bits (afino en grupos de 64) con pesos de 4,28 GB en formato safetensors para la libreria MLX de Apple, lo que permite ejecutarlo en silicio de Apple con memoria limitada.

Su relevancia actual es acotada pero clara: cubre el nicho de autocompletado local y privado para documentacion tecnica, sin depender de servicios en la nube. No es un modelo de proposito general ni un asistente conversacional; su evaluacion publicada se limita a inserciones cortas en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5-Coder), con adaptacion FIM y cuantizacion MLX |
| Parametros totales | 7B (segun el nombre del checkpoint; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine en grupos de 64 (MLX); el proyecto publica tambien BF16, MLX-8bit y GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); un unico archivo `model.safetensors` de 4,28 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion de 4 bits del modelo OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16, que a su vez parte de Qwen2.5-Coder-7B. La arquitectura subyacente es un transformer decoder-only de 7B parametros, adaptado a tareas de fill-in-the-middle mediante tokens especiales de prefijo, sufijo y medio (`fim_prefix`, `fim_suffix`, `fim_middle`). La cuantizacion es affine de 4 bits con grupos de 64, implementada en MLX, y el adaptador LoRA del proyecto aparece ya fusionado en este checkpoint.

Los datos de entrenamiento declarados incluyen los datasets OpenInline/OpenInline-FIM, OpenInline/Markdown-Decisions y OpenInline/Markdown-Practice. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El proyecto publica ademas una evaluacion propia (OpenInline Quality Score v0.1) sobre 600 prompts de desarrollo, con 72 huecos de escritura natural, 144 tareas de formato y 384 peticiones procedentes de 24 escenarios ficticios.

## Capacidades

- Completado fill-in-the-middle de texto Markdown en ingles, usando contexto a ambos lados del cursor.
- Sugerencia de inserciones breves: valores, nombres, comandos, enlaces y fragmentos de formato.
- Completado de estructuras Markdown: tablas, bloques de codigo, listas e indentacion.
- Capacidad de abstenerse (detenerse inmediatamente con EOS) cuando no hay evidencia suficiente, aunque con fiabilidad limitada en esta version.
- Generacion de texto autoregresiva estandar con plantilla de chat Qwen, aunque la evaluacion publicada cubre solo inserciones cortas.
- No dispone de tool calling, vision, audio ni modo de razonamiento extendido documentados.

## Casos de uso

- Autocompletado inline en VS Code: el modelo se conecta a un servidor local oMLX y sugiere texto en huecos de documentacion Markdown mientras se escribe, manteniendo los datos en la maquina del desarrollador.
- Mantenimiento de documentacion tecnica: completar valores de configuracion, rutas, nombres de variables y comandos en guias y READMEs en ingles.
- Generacion de tablas y bloques de codigo Markdown: rellenar celdas, separadores y cierres de fences en documentos estructurados.
- Edicion asistida de notas y reportes: sugerir frases cortas en huecos de texto natural, con revision humana obligatoria segun el propio autor.
- Flujos de documentacion en CI o repositorios: generar borradores de changelogs y notas de version en ingles que luego se revisan manualmente.
- Prototipado de asistentes de escritura locales en Apple silicon: servir el modelo con mlx-lm y una API compatible con `/v1` para integrarlo en herramientas propias.
- Evaluacion de tecnicas FIM y cuantizacion: usar el checkpoint como referencia para comparar 4-bit frente a 8-bit y BF16 en tareas de insercion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica una evaluacion propia de desarrollo sobre 600 prompts, comparando esta version con la candidata anterior:

| Comprobacion | v0.1.0-rc1 | v0.2.0 | Cambio |
|---|---:|---:|---:|
| Escritura util | 43 / 72 | 46 / 72 | +3 |
| Formato exacto | 94 / 132 | 85 / 132 | −9 |
| Paradas intactas | 10 / 12 | 11 / 12 | +1 |
| Campos exactos | 147 / 192 | 181 / 192 | +34 |
| Ofertas no soportadas (menor es mejor) | 188 / 192 | 76 / 192 | −112 |
| Correcciones tras el cursor | 19 / 24 | 22 / 24 | +3 |
| Paradas parciales | 2 / 48 | 19 / 48 | +17 |

En 192 preguntas sin resolver, la version 8-bit ofrecio 57 conjeturas frente a 76 de esta version 4-bit. El autor advierte que son comprobaciones de desarrollo, no tasas de aceptacion de usuarios, y que CUDA BF16, MLX y llama.cpp pueden producir respuestas distintas.

## Requisitos de hardware

- Pesos de 4,28 GB en 4-bit; el repo ocupa 8,6 GB en total.
- VRAM/unified memory estimada para inferencia: aproximadamente 5-6 GB sumando pesos y overhead de contexto, aunque el dato no esta publicado.
- Disenado para Apple silicon mediante MLX; no se documenta soporte CUDA para este checkpoint concreto (existe variante GGUF para llama.cpp).
- Cabe en Mac con 8 GB de memoria unificada o superior; en GPUs consumer NVIDIA requeriria la variante GGUF.
- Despliegue: mlx-lm (libreria declarada), servidor oMLX con endpoint `/v1`, y llama.cpp/Ollama mediante el checkpoint GGUF del proyecto.
- Latencia y throughput no disponibles; la evaluacion usa decodificacion greedy con maximo de 24 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Markdown FIM 7B MLX-4bit | 7B | No disponible | FIM en Markdown, ingles | Apache 2.0 | MLX 4-bit, 8-bit, BF16, GGUF |
| OpenInline Markdown FIM 7B MLX-8bit | 7B | No disponible | Igual, mayor precision | Apache 2.0 | MLX 8-bit |
| OpenInline Markdown FIM 7B BF16 | 7B | No disponible | Igual, sin cuantizar | Apache 2.0 | BF16 |
| Qwen2.5-Coder-7B (base) | 7B | Hasta 128K segun documentacion publica de Qwen | Codigo y texto general | Apache 2.0 | Multiples formatos |

La comparativa con modelos FIM de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluado solo para inserciones cortas en ingles con tope de 24 tokens; la generacion larga, otros idiomas y el chat quedan fuera de la evaluacion.
- Riesgo de alucinacion: el modelo puede completar valores inciertos, ignorar correcciones, repetir texto cercano o detenerse antes de tiempo. Nunca debe usarse para establecer hechos.
- Esta version prioriza la escritura cotidiana y el formato Markdown sobre la abstencion; en desarrollo, una mayor dosis de ensayo redujo las conjeturas no soportadas pero dejo fences de codigo sin cerrar.
- Deja mas huecos de formato vacios que v0.1.0-rc1: revisar separadores de tabla, fences e indentacion.
- Los clientes en streaming pueden eliminar un espacio inicial aunque el modelo lo haya generado.
- Se recomienda la version 8-bit cuando la memoria lo permita: menos conjeturas en preguntas sin resolver.
- Solo ingles; no hay soporte multilingue documentado.
- Licencia Apache 2.0 permite uso comercial, pero el autor exige revision humana activada por el riesgo de errores facticos.
- Requiere Apple silicon para la variante MLX; en otras plataformas usar la variante GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Documentacion de oMLX: https://docs.openinline.dev/providers/omlx/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/#markdown
- Evaluacion OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
