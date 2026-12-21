# OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA es un adaptador LoRA (v0.2.0) desarrollado por OpenInline que se aplica sobre el modelo base Qwen/Qwen2.5-Coder-1.5B para asistencia de escritura en Markdown mediante *fill-in-the-middle* (FIM). El adaptador sugiere inserciones cortas en documentación, notas o informes en inglés a partir del texto que rodea al cursor, y está pensado para integrarse en la extensión OpenInline de VS Code con servidores locales (oMLX en Apple silicon).

El peso del adaptador es de 73,9 MB en formato `adapter_model.safetensors` (repo de 0,1 GB) y requiere cargar los pesos base de Qwen2.5-Coder-1.5B por separado. Su principal atractivo es que permite activar y desactivar la asistencia Markdown sin modificar el modelo base, manteniendo inferencia local sin servicios en la nube ni suscripciones.

La versión v0.2.0 se centra en mejorar la precisión de campos concretos y reducir sugerencias no soportadas respecto a v0.1.0-rc1, aunque según la propia model card empeora en el relleno de huecos de formato (separadores de tabla, bloques de código, indentación). Es un modelo muy especializado: generación corta (límite de 24 tokens en la evaluación) y solo en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-Coder-1.5B) |
| Parametros totales | No disponible (adaptador de 73,9 MB; los parámetros del base son 1.500 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | LoRA (BF16), BF16, MLX-8bit, MLX-4bit, GGUF (variantes publicadas por el autor) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); variantes GGUF y MLX disponibles |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (librería `peft`) que se monta sobre Qwen/Qwen2.5-Coder-1.5B sin modificar los pesos base. El formato de prompt empleado es FIM con los tokens especiales `fim_prefix`, `fim_suffix` y `fim_middle`, y en el ejemplo de la model card se recomienda decodificación greedy (`do_sample=False`) con un límite de 24 tokens nuevos.

El entrenamiento se realizó sobre tres datasets publicados por el autor: OpenInline/OpenInline-FIM, OpenInline/Markdown-Decisions y OpenInline/Markdown-Practice. La model card no detalla el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. La evaluación local se hizo con 600 prompts: 72 huecos de escritura natural valorados por un revisor de IA, 144 tareas de formato autoradas y 384 peticiones derivadas de 24 escenarios ficticios con evidencia a ambos lados del cursor.

## Capacidades

- Generación de texto en inglés orientada a inserciones cortas en Markdown (documentación, notas, informes).
- Relleno de huecos (*fill-in-the-middle*) usando contexto a izquierda y derecha del cursor.
- Sugerencias de valores concretos (rutas, nombres, campos) cuando hay evidencia en el contexto.
- Capacidad de detenerse de forma limpia (paradas intactas) cuando no hay sugerencia útil.
- Integración con la extensión OpenInline de VS Code y con servidores locales compatibles (oMLX en Apple silicon).
- No dispone de modo de razonamiento explícito, tool calling, visión ni audio según la información disponible.
- Capacidades multilingües: no; el modelo está entrenado y evaluado solo en inglés.

## Casos de uso

- Autocompletado de documentación técnica en Markdown: el modelo inserta texto breve a partir de lo escrito antes y después del cursor, útil en README, guías y notas de versión; encaja por su entrenamiento específico en FIM sobre Markdown.
- Edición local en VS Code sin nube: mediante la extensión OpenInline y un servidor local, las peticiones de completado permanecen en la máquina, lo que resulta adecuado para entornos con requisitos de privacidad.
- Relleno de campos en plantillas y checklists: la v0.2.0 acierta 185 de 192 campos exactos en la evaluación del autor, por lo que es adecuada para completar valores estructurados con evidencia en el contexto.
- Asistencia en informes con datos citados en el propio documento: el modelo puede proponer valores (rutas, nombres, fechas) cuando aparecen a ambos lados del cursor, siempre con revisión humana.
- Prototipado de asistentes de escritura en inglés: al ser un adaptador LoRA pequeño (73,9 MB), se puede activar o desactivar sobre el base para comparar comportamientos sin duplicar pesos.
- Despliegue en Apple silicon con cuantización MLX: las variantes MLX-8bit y MLX-4bit permiten ejecutar la asistencia en equipos con memoria unificada limitada.
- Evaluación comparativa de versiones del adaptador: el autor publica métricas por versión (v0.1.0-rc1 frente a v0.2.0), lo que facilita decidir qué release usar en cada flujo de escritura.

## Benchmarks y rendimiento

La model card publica una evaluación local de 600 prompts (no son benchmarks estándar como MMLU o HumanEval):

| Check | BF16 base | v0.1.0-rc1 LoRA | v0.2.0 LoRA | v0.2.0 MLX Q8 LoRA |
|---|---:|---:|---:|---:|
| Useful writing | 27 / 72 | 37 / 72 | 36 / 72 | 36 / 72 |
| Exact formatting | 77 / 132 | 73 / 132 | 69 / 132 | 68 / 132 |
| Intact stops | 1 / 12 | 10 / 12 | 12 / 12 | 12 / 12 |
| Exact fields | 66 / 192 | 133 / 192 | 185 / 192 | 185 / 192 |
| Unsupported offers ↓ | 190 / 192 | 192 / 192 | 118 / 192 | 119 / 192 |
| Corrections after cursor | 7 / 24 | 17 / 24 | 22 / 24 | 22 / 24 |
| Partial stops | 0 / 48 | — | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador pesa 73,9 MB y se suma a los pesos del base Qwen2.5-Coder-1.5B (1.500 millones de parámetros), que en BF16 requieren aproximadamente 3 GB de memoria.
- GPU recomendadas: no especificadas por el autor; el ejemplo de código funciona en CUDA, MPS (Apple silicon) o CPU.
- Cabe en GPU de consumo: sí, al tratarse de un base de 1,5B; en cuantizaciones MLX-8bit o MLX-4bit el consumo es menor, aunque no se publican cifras exactas.
- Opciones de despliegue: PEFT + transformers (ejemplo oficial), oMLX en Apple silicon, y variantes GGUF para llama.cpp/Ollama; también hay builds BF16, MLX-8bit y MLX-4bit.
- Latencia y throughput: no disponibles; la evaluación usa generación greedy con tope de 24 tokens, lo que sugiere latencias bajas, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA | Adaptador sobre 1,5B | No disponible | FIM en Markdown (inglés) | Apache 2.0 | Hugging Face (63 descargas) |
| Qwen/Qwen2.5-Coder-1.5B (base) | 1,5B | No disponible en esta ficha | Generación de código y texto | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16 | 1,5B (pesos completos) | No disponible | FIM en Markdown (inglés) | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF | 1,5B (cuantizado) | No disponible | FIM en Markdown (inglés) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinación en valores: el modelo puede completar cifras, enlaces, comandos, nombres o fechas inciertas; la model card advierte de no usar sus sugerencias para establecer hechos.
- Puede ignorar correcciones, repetir texto cercano o detenerse antes de tiempo.
- La evaluación se limita a inserciones cortas en inglés con tope de 24 tokens; la generación más larga, otros idiomas y el modo chat quedan fuera de la evaluación.
- En v0.2.0 se suprimen más sugerencias útiles cuando el valor parece incierto (36/72 frente a 37/72 en v0.1.0-rc1).
- Peor rendimiento en formato: 69/132 en v0.2.0 frente a 73/132 en v0.1.0-rc1; revisar separadores de tabla, bloques de código e indentación.
- Los clientes en streaming pueden eliminar un espacio inicial aunque el modelo lo haya generado.
- Solo inglés: no hay soporte multilingüe declarado.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador depende del base Qwen2.5-Coder-1.5B, cuya licencia también debe respetarse.
- Requiere revisión humana activada en producción; el propio autor lo indica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA/blob/main/SHA256SUMS
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Documentación: https://docs.openinline.dev/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Extensión VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Guía oMLX: https://docs.openinline.dev/providers/omlx/#use-the-lora-with-an-existing-base
- Inicio rápido VS Code: https://docs.openinline.dev/getting-started/
- Configuración de lenguajes: https://docs.openinline.dev/configuration/languages/#markdown
