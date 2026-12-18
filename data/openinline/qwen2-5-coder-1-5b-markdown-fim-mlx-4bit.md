# OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit es un modelo especializado en autocompletado de huecos (fill-in-the-middle, FIM) sobre texto Markdown en ingles, distribuido en formato MLX cuantizado a 4 bits. Lo desarrolla OpenInline como variante afinada mediante LoRA de Qwen/Qwen2.5-Coder-1.5B, orientada a editores y herramientas que sugieren inserciones cortas de documentacion, notas o informes usando el texto anterior y posterior al cursor.

El modelo se publica como version 0.2.0 con un peso de 880,1 MB y cuantizacion afin de 4 bits en grupos de 64, lo que reduce el uso de memoria a costa de cierta perdida de exactitud de formato. Su proposito es integrarse en flujos de edicion asistida (por ejemplo, el editor OpenInline) mediante prompts FIM de Qwen, con decodificacion greedy y un limite practico de unas 24 fichas por sugerencia.

Es relevante porque ejemplifica el afinado de un modelo de codigo pequeno (1,5B) para una tarea muy concreta de edicion de Markdown, con evaluacion publicada de comportamiento (sugerencias utiles, formato exacto, paradas correctas y ofertas no respaldadas) y artefactos de reproducibilidad. No obstante, el propio autor advierte de que la variante de 4 bits rinde peor que la de 8 bits en la misma tarea y de que el modelo puede omitir sugerencias validas o completar valores inciertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-Coder-1.5B), afinado con LoRA |
| Parametros totales | 1,5B (segun el modelo base Qwen2.5-Coder-1.5B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit con cuantizacion afin en grupos de 64 (tambien existen builds BF16, MLX-8bit y GGUF del mismo proyecto) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con licencia original de Qwen y terminos upstream en los creditos) |
| Formato de pesos | safetensors (libreria mlx); tamano del repo 1,7 GB, peso del modelo 880,1 MB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B, un transformer decoder-only de 28 capas, y se afina con un LoRA de rango 16 y alpha 32 aplicado a todas las proyecciones de atencion y MLP de esas 28 capas. El entrenamiento se organiza en dos etapas: una primera etapa de busqueda o lookup focalizada y, tras reiniciar el optimizador, una segunda etapa sobre escritura natural, decisiones estructuradas y 16 ejemplos de repeticion (rehearsal) por actualizacion. El checkpoint seleccionado corresponde al paso 78 de la segunda etapa (T78 del estudio R8), con 25.854 presentaciones de ejemplo vistas, de las cuales 25.230 son filas de entrenamiento distintas.

Los datos provienen de los conjuntos OpenInline FIM, Markdown Decisions y Markdown Practice. El modelo se distribuye en varias precisiones (BF16, MLX-8bit, MLX-4bit y GGUF); esta ficha corresponde a la variante MLX-4bit, obtenida por cuantizacion afin de 4 bits en grupos de 64 a partir del build BF16. La inferencia esperada usa el formato FIM nativo de Qwen con las etiquetas fim_prefix, fim_suffix y fim_middle, decodificacion greedy (temperatura 0) y un tope de 24 fichas; una parada en la primera ficha indica que no hay sugerencia.

## Capacidades

- Autocompletado fill-in-the-middle sobre Markdown en ingles: sugiere una insercion corta a partir del texto anterior y posterior al cursor.
- Generacion de texto y modo conversacional declarados en la pipeline (text-generation, conversational), aunque la evaluacion publicada se limita a inserciones cortas en ingles.
- Soporte del formato FIM nativo de Qwen (prefijo, sufijo y hueco central).
- Capacidad de suprimir la sugerencia (parada inmediata con EOS) cuando no hay una insercion fiable, aunque el autor senala que esta version puede suprimir sugerencias utiles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Autocompletado en editores de Markdown: integrar el modelo en un editor que envie el texto previo y posterior al cursor con el formato FIM de Qwen y muestre la insercion sugerida; es adecuado porque el afinado se hizo especificamente sobre huecos de escritura natural en Markdown.
- Documentacion tecnica en ingles: completar frases, rutas, comandos o nombres de fichero en README y notas, con revision humana obligatoria para numeros, enlaces y fechas.
- Relleno de valores en plantillas y decisiones estructuradas: el modelo se entreno tambien con Markdown Decisions, por lo que puede proponer valores en campos acotados, aunque el autor advierte de que puede completar valores inciertos.
- Asistencia local en portatiles Apple Silicon: al estar en formato MLX-4bit con 880,1 MB de pesos, cabe en memoria unificada de equipos consumer y permite inferencia local sin GPU dedicada.
- Generacion de sugerencias con parada controlada: usar la parada en la primera ficha como senal de "sin sugerencia" para evitar inserciones no deseadas en interfaces de edicion.
- Evaluacion comparativa de builds: servir como referencia para medir el impacto de la cuantizacion 4-bit frente a 8-bit o BF16 en tareas de formato exacto (separadores de tabla, vallas de codigo, indentacion).
- Prototipado de pipelines FIM: validar prompts y parametros de decodificacion antes de escalar a modelos mayores de la familia Qwen2.5-Coder.

## Benchmarks y rendimiento

El autor publica una evaluacion de desarrollo local con 600 prompts: 72 huecos de escritura natural valorados por un revisor de IA, 144 tareas de formato autoradas y 384 peticiones de 24 escenarios ficticios con evidencia a ambos lados del cursor. Las metricas de formato y campos exigen texto exacto tras el procesamiento del editor; las columnas de parada exigen EOS inmediato.

| Build | Sugerencias utiles /72 | Formato exacto /132 | Paradas intactas /12 | Campo exacto /192 | Ofertas no respaldadas /192 (menor es mejor) | Correcciones tras cursor /24 | Paradas parciales /48 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit anterior | 26 | 70 | 11 | 120 | 190 | 15 | 1 |
| MLX-4bit actual | 27 | 63 | 11 | 173 | 115 | 20 | 14 |

En la misma comparativa de 72 prompts de escritura, el build MLX-8bit obtuvo 35 sugerencias utiles frente a 27 del build 4-bit. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 880,1 MB de pesos en 4-bit; el repo ocupa 1,7 GB. Con overhead de runtime MLX, el consumo real es mayor, pero no se publica una cifra medida.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (memoria unificada); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente; no hay datos para GPUs consumer NVIDIA en esta variante.
- Opciones de despliegue: mlx_lm (load y generate); para otros entornos existen builds GGUF, BF16 y MLX-8bit del mismo proyecto.
- Latencia y throughput: no disponibles. La evaluacion usa un tope de 24 fichas y decodificacion greedy, sin cifras de velocidad publicadas.
- Nota: el autor indica que CUDA BF16, MLX y llama.cpp pueden producir respuestas distintas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit | 1,5B | no disponible | FIM en Markdown, 4-bit MLX | apache-2.0 | Hugging Face (81 descargas) |
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit | 1,5B | no disponible | FIM en Markdown, 8-bit MLX | apache-2.0 | Hugging Face (mismo proyecto) |
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16 | 1,5B | no disponible | FIM en Markdown, BF16 | apache-2.0 | Hugging Face (mismo proyecto) |
| Qwen/Qwen2.5-Coder-1.5B | 1,5B | no disponible | Modelo base de codigo general | licencia Qwen (ver QWEN-LICENSE) | Hugging Face |

El build 8-bit del mismo proyecto rinde mejor en la evaluacion publicada (35 sugerencias utiles frente a 27 en 72 prompts), a costa de mayor memoria. El modelo base Qwen2.5-Coder-1.5B no esta afinado para FIM en Markdown, por lo que no es directamente comparable en esta tarea.

## Limitaciones y advertencias

- Puede suprimir sugerencias utiles, especialmente cuando un valor parece incierto; en la comparativa de desarrollo ofrecio menos sugerencias respaldadas que la version anterior.
- Deja mas huecos de formato vacios que v0.1.0-rc1: revisar separadores de tabla, vallas de codigo e indentacion.
- Los clientes en streaming pueden eliminar un espacio inicial aunque el modelo lo haya generado.
- Puede completar un valor incierto, ignorar una correccion, repetir texto cercano o detenerse demasiado pronto.
- Nunca debe usarse una sugerencia para establecer un hecho: revisar numeros, enlaces, comandos, nombres y fechas.
- La evaluacion cubre solo inserciones cortas en ingles con tope de 24 fichas; generacion mas larga, otros idiomas y chat quedan fuera.
- Solo soporta ingles; el resto de idiomas no esta evaluado.
- Las diferencias pequenas en la evaluacion pueden ser ruido; son comprobaciones de desarrollo, no tasas de aceptacion de usuarios.
- Licencia Apache 2.0 con terminos upstream de Qwen retenidos en los creditos; consultar QWEN-LICENSE para uso comercial.
- El recuento de parametros del repo no esta verificado; no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16/tree/v0.2.0
- Build MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit/tree/v0.2.0
- Build GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF/tree/v0.2.0
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA/tree/v0.2.0
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset OpenInline FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset Markdown Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions
- Dataset Markdown Practice: https://huggingface.co/datasets/OpenInline/Markdown-Practice/tree/849b9c6a11ad66fa0118664ff63d9aac7551fe97
- Guia de reproduccion R8: https://huggingface.co/datasets/OpenInline/Markdown-Practice/blob/849b9c6a11ad66fa0118664ff63d9aac7551fe97/REPRODUCE.md
- Repositorio del editor OpenInline: https://github.com/OpenInline/OpenInline
- Recursos de entrenamiento: https://github.com/OpenInline/training
- Contacto de atribucion: models@openinline.dev
