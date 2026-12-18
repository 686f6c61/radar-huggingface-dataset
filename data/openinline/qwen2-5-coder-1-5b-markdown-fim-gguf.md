# OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF es un modelo de 1.543.714.304 parametros (aproximadamente 1,5B) especializado en fill-in-the-middle (FIM) sobre Markdown, publicado por OpenInline en formato GGUF. Deriva del modelo base OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16, a su vez un ajuste LoRA de Qwen/Qwen2.5-Coder-1.5B, y su proposito es sugerir inserciones cortas de texto en ingles dentro de documentacion, notas o informes, usando el texto anterior y posterior al cursor.

El modelo esta pensado como complemento opcional para el editor OpenInline y para cualquier editor que soporte prompts FIM de la familia Qwen. Se distribuye en dos cuantizaciones GGUF independientes para llama.cpp: Q4_K_M (0,99 GB) y Q8_0 (1,65 GB), ambas con tokenizador incluido y convertidas desde los pesos BF16 fusionados. La version documentada es v0.2.0.

Su relevancia practica radica en que permite autocompletado local de Markdown en equipos sin GPU dedicada, con un modelo de 1,5B y licencia Apache 2.0. No obstante, la propia model card advierte de que esta version puede suprimir completaciones utiles y de que los resultados se evaluaron solo en inserciones cortas en ingles con un limite de 24 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-1.5B, 28 capas) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (0,99 GB) y Q8_0 (1,65 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (con licencia Qwen original y terminos upstream en creditos) |
| Formato de pesos | GGUF (repo de 5,3 GB en total) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B, un transformer decoder-only de 28 capas. Sobre ese base se entreno un LoRA de rango 16 con alpha 32 aplicado a todas las proyecciones de atencion y MLP de las 28 capas. Tras una etapa inicial de lookup focalizada, se reinicio el optimizador y el entrenamiento continuo sobre escritura natural, decisiones estructuradas y 16 ejemplos de repaso por actualizacion. En el paso 78 de la segunda etapa, el modelo habia visto 25.854 presentaciones de ejemplo, incluidas 25.230 filas de entrenamiento distintas. El checkpoint seleccionado es T78 del estudio R8.

Los datos de entrenamiento provienen de los datasets OpenInline/OpenInline-FIM, OpenInline/Markdown-Decisions y el companero OpenInline/Markdown-Practice. La reconstruccion exacta de ambas etapas (orden de entradas) esta documentada en la guia REPRODUCE.md del dataset Markdown-Practice. El entrenamiento tambien depende de la inicializacion, el optimizador y el entorno de ejecucion, segun indica la model card. No se especifica el numero total de tokens de entrenamiento ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada a inserciones cortas en Markdown mediante prompts FIM (etiquetas fim_prefix, fim_suffix y fim_middle).
- Autocompletado de huecos en documentacion, notas y informes, con un limite practico de 24 tokens por sugerencia segun la evaluacion del autor.
- Generacion de bloques de codigo, tablas Markdown, separadores, sangria y estructuras de formato.
- Soporte de decodificacion greedy (temperatura 0) recomendada por el autor para el formato FIM.
- Compatibilidad con llama.cpp mediante llama-completion y con clientes que soporten prompts FIM de Qwen.
- Capacidad conversacional declarada en los tags del Hub, aunque la evaluacion del autor se centro en inserciones cortas y no en chat.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Autocompletado en editores de Markdown: el modelo recibe el texto antes y despues del cursor con etiquetas FIM y sugiere una insercion corta; encaja en editores como OpenInline o cualquier cliente que use prompts FIM de Qwen.
- Relleno de valores en documentacion tecnica: completar rutas, nombres de directorios o comandos en guias y README, siempre con revision humana de numeros, enlaces y fechas.
- Generacion de fragmentos de tablas Markdown: completar celdas o separadores en tablas existentes, aunque el autor advierte de que esta version deja mas huecos de formato vacios que la anterior.
- Asistencia en notas y actas: sugerir frases o campos faltantes en informes breves en ingles con evidencia a ambos lados del cursor.
- Prototipado local sin GPU: al caber en 0,99 GB (Q4_K_M) o 1,65 GB (Q8_0), puede ejecutarse en CPU con llama.cpp en portatiles o equipos de desarrollo modestos.
- Integracion en pipelines de documentacion: usar el modelo como paso de sugerencia en herramientas de edicion o generacion de docs, con un tope de 24 tokens y validacion posterior.
- Evaluacion comparativa de cuantizaciones: comparar Q4_K_M frente a Q8_0 en tareas de formato y precision de campos usando los checksums y builds publicados.

## Benchmarks y rendimiento

La model card incluye una evaluacion de desarrollo local con 600 prompts (72 huecos de escritura natural valorados por un revisor de IA, 144 tareas de formato autorales y 384 peticiones de 24 escenarios ficticios con evidencia a ambos lados del cursor). Los resultados son de desarrollo, no tasas de aceptacion de usuarios, y las diferencias pequenas pueden ser ruido.

| Build | Useful writing /72 | Format exact /132 | Intact stops /12 | Field exact /192 | Unsupported offers /192 (menor mejor) | Corrections after cursor /24 | Partial stops /48 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Previous Q8_0 | 35 | 92 | 10 | 133 | 192 | 17 | 0 |
| This Q8_0 | 34 | 84 | 12 | 186 | 120 | 22 | 11 |
| Previous Q4_K_M | 33 | 87 | 10 | 131 | 191 | 17 | 0 |
| This Q4_K_M | 31 | 84 | 12 | 180 | 107 | 21 | 13 |

"Previous" se refiere a v0.1.0-rc1. La puntuacion de escritura cuenta inserciones utiles tal como se escribieron; las de formato y campo exigen texto exacto tras el procesamiento del editor; las columnas de stop exigen EOS inmediato. CUDA BF16, MLX y llama.cpp pueden producir respuestas distintas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,99 GB con Q4_K_M y 1,65 GB con Q8_0, mas overhead de contexto y runtime.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 2-4 GB de VRAM es suficiente (por ejemplo, GTX 1650, RTX 3050 o superiores).
- Cabe en GPU consumer y tambien en CPU: el autor indica que los ficheros GGUF estan pensados para llama.cpp, lo que permite ejecucion sin GPU.
- Opciones de despliegue: llama.cpp (llama-completion con --no-conversation, --temp 0, -n 24), clientes compatibles con GGUF y prompts FIM de Qwen; el autor menciona tambien builds MLX-8bit y MLX-4bit para Apple Silicon.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor recomienda decodificacion greedy y un tope de 24 tokens por sugerencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF | ~1,5B | No disponible | FIM en Markdown | Apache 2.0 | GGUF (Q4_K_M, Q8_0) |
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16 | ~1,5B | No disponible | FIM en Markdown | Apache 2.0 | BF16 |
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA | ~1,5B | No disponible | FIM en Markdown | Apache 2.0 | Adaptador LoRA |
| Qwen/Qwen2.5-Coder-1.5B | ~1,5B | No disponible | Codigo general | Licencia Qwen | Pesos originales |

Los modelos comparables directos son las otras distribuciones del mismo ajuste (BF16, LoRA y MLX) y el base Qwen2.5-Coder-1.5B. No se dispone de datos de benchmarks comparativos frente a esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Esta version puede suprimir completaciones utiles, especialmente cuando un valor parece incierto; en la comparativa de desarrollo hizo menos ofertas respaldadas que la version anterior.
- Deja mas huecos de formato vacios que v0.1.0-rc1; conviene revisar separadores de tabla, vallas de codigo y sangria.
- Los clientes en streaming pueden eliminar un espacio inicial aunque el modelo lo haya generado.
- Riesgo de alucinacion en valores: el modelo puede completar valores inciertos, ignorar una correccion, repetir texto cercano o detenerse demasiado pronto. Nunca debe usarse una sugerencia para establecer un hecho; hay que revisar numeros, enlaces, comandos, nombres y fechas.
- La evaluacion cubre solo inserciones cortas en ingles con tope de 24 tokens; la generacion larga, otros idiomas y el chat quedaron fuera.
- El modelo esta etiquetado solo para ingles; el rendimiento en castellano no esta evaluado.
- Licencia Apache 2.0 con terminos upstream de Qwen retenidos en los creditos; para atribucion o retirada, el autor indica contactar en models@openinline.dev.
- Los resultados de desarrollo no son tasas de aceptacion de usuarios y las diferencias pequenas pueden ser ruido; distintos backends (CUDA BF16, MLX, llama.cpp) producen respuestas diferentes.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16/tree/v0.2.0
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA/tree/v0.2.0
- MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit/tree/v0.2.0
- MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit/tree/v0.2.0
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset Markdown-Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions
- Dataset Markdown-Practice: https://huggingface.co/datasets/OpenInline/Markdown-Practice/tree/849b9c6a11ad66fa0118664ff63d9aac7551fe97
- Guia de reproduccion R8: https://huggingface.co/datasets/OpenInline/Markdown-Practice/blob/849b9c6a11ad66fa0118664ff63d9aac7551fe97/REPRODUCE.md
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Recursos de entrenamiento: https://github.com/OpenInline/training
- Checksums: SHA256SUMS (en el repositorio del modelo)
- Creditos y avisos: TRAINING-CREDITS.txt y NOTICE (en el repositorio del modelo)
