# OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit

## Resumen

OpenInline Markdown FIM 7B MLX-8bit es un checkpoint cuantizado en 8 bits del modelo OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16, publicado por OpenInline. Deriva de Qwen2.5-Coder-7B, un transformer decoder-only de 7.000 millones de parametros, y esta especializado en una tarea muy concreta: la generacion de inserciones cortas en documentacion Markdown en ingles mediante el formato fill-in-the-middle (FIM), es decir, completar el hueco entre el texto previo y posterior al cursor.

El modelo se distribuye en formato MLX safetensors con cuantizacion afina en grupos de 64 (8,09 GB de pesos) y esta pensado para ejecucion local en Apple silicon, integrado con la extension de VS Code de OpenInline y con servidores locales compatibles con la API `/v1`. No es un modelo conversacional generalista: su evaluacion se limita a inserciones cortas en ingles con un limite de 24 tokens, y el propio autor advierte de que la generacion larga, otros idiomas y el chat quedan fuera de la evaluacion.

Su relevancia actual es practica: permite autocompletado inline de documentacion tecnica sin depender de servicios en la nube, con un checkpoint ajustado mediante LoRA sobre el modelo base y cuantizado para reducir la huella de memoria en equipos Apple. La licencia Apache 2.0 facilita su uso comercial y su integracion en herramientas de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B), ajustado con LoRA y cuantizado |
| Parametros totales | 7B (modelo base Qwen2.5-Coder-7B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit con cuantizacion afina en grupos de 64 (MLX); existen variantes BF16, MLX-4bit y GGUF |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (2 ficheros: 5,32 GB y 2,78 GB; 8,09 GB de pesos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B, un transformer decoder-only denso de 7.000 millones de parametros con tokenizacion y plantilla `qwen`. Sobre esa base se aplico un ajuste LoRA orientado a la tarea de fill-in-the-middle en Markdown, que posteriormente se fusiono y se cuantizo a 8 bits con cuantizacion afina en grupos de 64 para su ejecucion con `mlx-lm` en Apple silicon.

El entrenamiento utiliza los datasets publicados por el autor: OpenInline/OpenInline-FIM, OpenInline/Markdown-Decisions y OpenInline/Markdown-Practice. El prompt emplea las etiquetas especiales FIM (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`) y la inferencia de referencia usa decodificacion codiciosa (`temp=0.0`) con un maximo de 24 tokens. El autor indica que el checkpoint v0.2.0 prioriza la escritura cotidiana y el formateo Markdown frente a una mayor abstencion: una dosis mayor de "rehearsal" en desarrollo reducia las suposiciones no respaldadas, pero dejaba con frecuencia los bloques de codigo sin cerrar. No se dispone de datos sobre numero de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de inserciones cortas de texto en Markdown en ingles mediante FIM, usando el contexto a ambos lados del cursor.
- Completado de documentacion, notas y reportes tecnicos, incluidos campos estructurados (fechas, nombres, comandos, enlaces) cuando hay evidencia en el contexto.
- Tareas de formateo Markdown: tablas, separadores, bloques de codigo e indentacion (con caveats, ver limitaciones).
- Capacidad de abstencion parcial: puede devolver EOS inmediato cuando no hay sugerencia fiable, aunque el autor senala que v0.2.0 favorece sugerir frente a abstenerse.
- Integracion con la extension de VS Code de OpenInline y con servidores locales compatibles con `/v1` usando la plantilla `qwen`.
- No dispone de modo chat ni de capacidades de vision, audio, tool calling o razonamiento multi-paso documentadas; la evaluacion del autor excluye explicitamente el chat y la generacion larga.

## Casos de uso

- Autocompletado inline en VS Code: el modelo sugiere inserciones de hasta 24 tokens en documentacion Markdown mientras se escribe, con la extension OpenInline conectada a un servidor local en Apple silicon; las peticiones no salen del equipo.
- Edicion local de documentacion tecnica: completar campos de checklists de release, tablas de parametros o listas de pasos donde el contexto anterior y posterior ya contienen la informacion necesaria.
- Generacion de campos estructurados en notas: rellenar valores como rutas, versiones o fechas cuando aparecen referenciados en el texto circundante, aprovechando la mejora de v0.2.0 en "exact fields" (185/192 frente a 145/192 en la version anterior).
- Relleno de plantillas Markdown en pipelines internos: completar huecos en documentos generados automaticamente (por ejemplo, informes de build o changelogs) antes de una revision humana, siempre con revision obligatoria de numeros, enlaces y comandos.
- Asistente de escritura para notas de desarrollo: sugerir frases cortas en ingles dentro de documentos existentes, aceptando con Tab solo las que encajen con el contexto.
- Prototipado de herramientas FIM locales: servir como referencia de implementacion para desarrolladores que quieran construir sus propios clientes de autocompletado sobre `mlx-lm` con el formato FIM y decodificacion codiciosa.
- Evaluacion comparativa de cuantizaciones: usar este checkpoint MLX-8bit junto a las variantes BF16, MLX-4bit y GGUF para medir el impacto de la cuantizacion en la calidad de las inserciones en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente comprobaciones de desarrollo propias sobre 600 prompts y una comparativa interna entre versiones:

| Check (revision local, 600 prompts) | v0.1.0-rc1 | v0.2.0 | Cambio |
|---|---:|---:|---:|
| Useful writing | 46 / 72 | 50 / 72 | +4 |
| Exact formatting | 91 / 132 | 81 / 132 | −10 |
| Intact stops | 10 / 12 | 11 / 12 | +1 |
| Exact fields | 145 / 192 | 185 / 192 | +40 |
| Unsupported offers (menor es mejor) | 188 / 192 | 57 / 192 | −131 |
| Corrections after cursor | 19 / 24 | 22 / 24 | +3 |
| Partial stops | 2 / 48 | 23 / 48 | +21 |

La revision local incluyo 72 huecos de escritura natural valorados por un revisor de IA, 144 tareas de formateo creadas por el autor y 384 peticiones de 24 escenarios ficticios con evidencia a ambos lados del cursor. El autor advierte de que son comprobaciones de desarrollo, no tasas de aceptacion de usuarios, y que las diferencias pequenas pueden ser ruido. Tambien menciona una comparativa MLX 8-bit sobre 588 casos Markdown puntuados con OpenInline Quality Score (OQS) y OQS-250, cuyo resultado numerico no se detalla en la informacion disponible.

## Requisitos de hardware

- Pesos del checkpoint: 8,09 GB en safetensors MLX (dos ficheros de 5,32 GB y 2,78 GB); el repo ocupa 16,2 GB en total.
- VRAM/memoria unificada estimada: al menos ~10-12 GB para cargar los pesos en 8 bits mas overhead de contexto y runtime; no hay cifras oficiales publicadas.
- Hardware objetivo: Apple silicon (el autor indica explicitamente "local editing on Apple silicon" y el uso de `mlx-lm`); no se documenta soporte CUDA para este checkpoint concreto.
- GPU consumer: no se proporcionan datos de compatibilidad con GPUs NVIDIA; el autor senala que CUDA BF16, MLX y llama.cpp pueden producir respuestas distintas.
- Opciones de despliegue: `mlx-lm` (libreria declarada), servidor local oMLX compatible con `/v1` y plantilla `qwen`; existen variantes GGUF para llama.cpp y BF16 para otros entornos.
- Latencia y throughput: no disponibles. La inferencia de referencia usa decodificacion codiciosa con `max_tokens=24`, lo que da una idea del regimen de generacion esperado (inserciones muy cortas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| OpenInline Markdown FIM 7B MLX-8bit (este) | 7B | No disponible | FIM en Markdown (ingles) | Apache 2.0 | MLX safetensors 8-bit |
| OpenInline Markdown FIM 7B BF16 | 7B | No disponible | FIM en Markdown (ingles) | Apache 2.0 | Safetensors BF16 |
| OpenInline Markdown FIM 7B MLX-4bit | 7B | No disponible | FIM en Markdown (ingles) | Apache 2.0 | MLX safetensors 4-bit |
| OpenInline Markdown FIM 7B GGUF | 7B | No disponible | FIM en Markdown (ingles) | Apache 2.0 | GGUF |
| Qwen2.5-Coder-7B (base) | 7B | No disponible en la informacion | Codigo y texto general | Apache 2.0 (segun el modelo base) | Safetensors |

Las alternativas mas directas son las otras cuantizaciones y formatos del mismo linaje OpenInline, que comparten arquitectura y entrenamiento pero difieren en precision y runtime (BF16 para maxima fidelidad, 4-bit para menor huella, GGUF para llama.cpp). Frente al Qwen2.5-Coder-7B base, este checkpoint sacrifica generalidad conversacional a cambio de especializacion en FIM Markdown. No se dispone de datos de benchmarks que permitan comparar rendimiento numerico con modelos de terceros.

## Limitaciones y advertencias

- Riesgo de alucinacion en valores: el autor advierte de que el modelo puede completar un valor incierto, ignorar una correccion, repetir texto cercano o detenerse demasiado pronto; nunca debe usarse una sugerencia para establecer un hecho.
- Revision humana obligatoria de numeros, enlaces, comandos, nombres y fechas; el propio autor recomienda mantener la revision activada.
- Ambito evaluado muy limitado: solo inserciones cortas en ingles con limite de 24 tokens; generacion larga, otros idiomas y chat quedan fuera de la evaluacion.
- Regresion en formateo: v0.2.0 empeoro en "Exact formatting" (81/132 frente a 91/132); revisar separadores de tablas, bloques de codigo e indentacion, ya que deja mas huecos de formateo vacios que v0.1.0-rc1.
- Mayor tendencia a detenciones parciales (23/48 frente a 2/48), lo que puede producir inserciones truncadas.
- Prioriza sugerir frente a abstenerse: en desarrollo, una dosis mayor de rehearsal reducia las suposiciones no respaldadas pero dejaba bloques de codigo abiertos.
- Los clientes en streaming pueden eliminar un espacio inicial aunque el modelo lo haya generado.
- Solo ingles: no hay soporte multilingue documentado.
- Diferencia de resultados entre backends: CUDA BF16, MLX y llama.cpp pueden producir respuestas distintas.
- Las cifras de calidad son comprobaciones de desarrollo internas, no tasas de aceptacion de usuarios; diferencias pequenas pueden ser ruido estadistico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit/blob/main/SHA256SUMS
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF
- Documentacion: https://docs.openinline.dev/
- Proveedor oMLX: https://docs.openinline.dev/providers/omlx/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/#markdown
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Documentacion de evaluacion OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
