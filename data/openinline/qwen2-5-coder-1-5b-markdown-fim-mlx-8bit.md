# OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit es un modelo de generacion de texto derivado de Qwen/Qwen2.5-Coder-1.5B, especializado en rellenar huecos (fill-in-the-middle, FIM) en documentacion Markdown en ingles. Lo desarrolla OpenInline y se distribuye en formato MLX cuantizado a 8 bits, pensado para edicion local en Apple silicon. Resuelve un problema muy concreto: sugerir una insercion corta a partir del texto que hay antes y despues del cursor, util para editores que soportan prompts FIM de Qwen.

La arquitectura subyacente es un transformer de 28 capas con aproximadamente 1.5B de parametros (heredada de Qwen2.5-Coder-1.5B). Sobre esa base se entreno un LoRA de rango 16 y alpha 32 en todas las proyecciones de atencion y MLP, y el resultado se fusiono y cuantizo con cuantizacion afin por grupos de 64. El modelo es relevante ahora porque ofrece una alternativa ligera y local (1.65 GB en disco) para autocompletado de Markdown, con una evaluacion de desarrollo publicada y comparativa frente a su version anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder-1.5B, 28 capas) con LoRA de rango 16 y alpha 32 fusionado |
| Parametros totales | 1.5B (modelo base Qwen2.5-Coder-1.5B); recuento de parametros no verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (cuantizacion afin por grupos de 64); existe tambien variante MLX-4bit y GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx; repo de 3.3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B, un transformer de 28 capas. OpenInline entreno un LoRA de rango 16 y alpha 32 sobre todas las proyecciones de atencion y MLP, en dos etapas: una etapa inicial de "lookup" focalizada y, tras reiniciar el optimizador, una segunda etapa sobre escritura natural, decisiones estructuradas y 16 ejemplos de repaso por actualizacion. En el paso 78 de la segunda etapa el modelo habia visto 25.854 presentaciones de ejemplo, incluidas 25.230 filas de entrenamiento distintas. El checkpoint seleccionado es T78 del estudio R8.

Los datos provienen de los datasets OpenInline/OpenInline-FIM, OpenInline/Markdown-Decisions y Markdown Practice. El modelo final se cuantizo a 8 bits con cuantizacion afin en grupos de 64 para su ejecucion con MLX en Apple silicon. La innovacion principal es la especializacion en FIM con formato nativo de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`) y decodificacion greedy para inserciones cortas.

## Capacidades

- Relleno de huecos (fill-in-the-middle) en Markdown en ingles: sugiere una insercion corta a partir del texto anterior y posterior al cursor.
- Generacion de texto en formato FIM con los tokens especiales de Qwen; la primera ficha de parada (EOS inmediato) indica que no hay sugerencia.
- Edicion de documentacion, notas y reportes con inserciones de hasta 24 tokens en la evaluacion publicada.
- Soporte de prompts conversacionales segun los tags de la model card (text-generation, conversational), aunque el uso principal es FIM.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues limitadas al ingles segun el campo language.

## Casos de uso

- Autocompletado en editores de Markdown: integrar el modelo en un editor que emita prompts FIM con el texto previo y posterior al cursor para sugerir valores, rutas o fragmentos breves; encaja por su tamano reducido y su formato compatible con Qwen.
- Documentacion tecnica en local: completar rutas de directorios, nombres de ficheros o comandos en notas de ingenieria sobre Apple silicon, con revision humana obligatoria segun la model card.
- Relleno de tablas y separadores: la evaluacion incluye tareas de formato (separadores de tabla, vallas de codigo, indentacion), por lo que puede asistir en la correccion de estructura Markdown.
- Asistencia en decisiones estructuradas: el entrenamiento incluye "structured decisions" y escenarios ficticios con evidencia a ambos lados del cursor, adecuado para campos concretos en plantillas.
- Prototipado de pipelines de edicion asistida: servir el modelo con mlx_lm para experimentar con sugerencias de bajo coste en un portatil Mac antes de escalar a modelos mayores.
- Evaluacion comparativa de cuantizaciones: usar las variantes MLX-8bit, MLX-4bit, BF16 y GGUF para medir el impacto de la cuantizacion en la calidad de las inserciones en un flujo propio.

## Benchmarks y rendimiento

La model card publica una evaluacion de desarrollo con 600 prompts (72 huecos de escritura natural, 144 tareas de formato y 384 peticiones de 24 escenarios ficticios), con limite de 24 tokens y decodificacion greedy:

| Build | Useful writing /72 | Format exact /132 | Intact stops /12 | Field exact /192 | Unsupported offers /192 (menor mejor) | Corrections after cursor /24 | Partial stops /48 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Previous MLX-8bit (v0.1.0-rc1) | 35 | 75 | 10 | 133 | 192 | 17 | 0 |
| This MLX-8bit (v0.2.0) | 35 | 69 | 12 | 184 | 120 | 22 | 11 |

La model card advierte que son comprobaciones de desarrollo, no tasas de aceptacion de usuarios, y que diferencias pequenas pueden ser ruido. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 3.3 GB y el build pesa 1.65 GB en disco; la model card no detalla requisitos de memoria en ejecucion. El recuento de parametros no esta verificado, por lo que no se infiere VRAM a partir del tamano de pesos.
- GPU recomendadas: disenado para Apple silicon (MLX); no se documentan GPU NVIDIA en la informacion disponible.
- Cabe en equipos consumer Apple silicon por su tamano reducido (1.65 GB en 8 bits); no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: mlx_lm (libreria declarada), con variantes GGUF para llama.cpp y BF16 para CUDA BF16 segun la model card. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La model card indica que CUDA BF16, MLX y llama.cpp pueden producir respuestas distintas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit | 1.5B (base Qwen2.5-Coder-1.5B) | No disponible | FIM en Markdown, 8 bits MLX | Apache 2.0 | Hugging Face (MLX-8bit, MLX-4bit, BF16, GGUF, LoRA) |
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16 | 1.5B | No disponible | Mismo modelo en BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-1.5B | 1.5B | No disponible en la informacion | Modelo base de codigo general | Licencia Qwen original (ver QWEN-LICENSE) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- Puede suprimir completaciones utiles, especialmente cuando un valor parece incierto; en la evaluacion de desarrollo ofrecio menos sugerencias respaldadas que la version anterior.
- Deja mas huecos de formato vacios que v0.1.0-rc1; conviene revisar separadores de tabla, vallas de codigo e indentacion.
- Los clientes en streaming pueden perder un espacio inicial aunque el modelo lo haya generado.
- Riesgo de alucinacion en numeros, enlaces, comandos, nombres y fechas; puede completar un valor incierto, ignorar una correccion, repetir texto cercano o detenerse demasiado pronto. Nunca debe usarse una sugerencia para establecer un hecho.
- La evaluacion se limita a inserciones cortas en ingles con limite de 24 tokens; generacion larga, otros idiomas y chat quedaron fuera.
- Idioma soportado: solo ingles.
- Licencia Apache 2.0 para las contribuciones del modelo, con terminos upstream de Qwen retenidos en los creditos; revisar QWEN-LICENSE para uso comercial.
- Las diferencias entre backends (CUDA BF16, MLX, llama.cpp) pueden alterar las respuestas; validar en el entorno de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16/tree/v0.2.0
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit/tree/v0.2.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF/tree/v0.2.0
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA/tree/v0.2.0
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset OpenInline FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset Markdown Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions
- Dataset Markdown Practice: https://huggingface.co/datasets/OpenInline/Markdown-Practice/tree/849b9c6a11ad66fa0118664ff63d9aac7551fe97
- Guia de reproduccion R8: https://huggingface.co/datasets/OpenInline/Markdown-Practice/blob/849b9c6a11ad66fa0118664ff63d9aac7551fe97/REPRODUCE.md
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Recursos de entrenamiento: https://github.com/OpenInline/training
