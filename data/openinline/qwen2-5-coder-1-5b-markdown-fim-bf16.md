# OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16 es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-1.5B de Alibaba, desarrollado por OpenInline. Su proposito es especializarse en la tarea de fill-in-the-middle (FIM) sobre texto Markdown en ingles: completar huecos entre un prefijo y un sufijo delimitados por las etiquetas FIM de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`). Esta disenado para integrarse en editores de texto y herramientas de documentacion que ofrecen sugerencias inline mientras se escribe.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) con 1.543.714.304 parametros y se ha entrenado mediante un LoRA de rango 16 y alpha 32 aplicado a todas las proyecciones de atencion y MLP de las 28 capas, fusionado en FP32 y redondeado a BF16. La version presentada es el checkpoint padre a partir del cual se derivan las builds cuantizadas (MLX-8bit, MLX-4bit, GGUF). Su relevancia radica en que ofrece una alternativa ligera y de licencia Apache 2.0 para autocompletado de documentacion Markdown, un nicho poco cubierto por los modelos generalistas.

La model card reporta evaluaciones internas de desarrollo (600 prompts) que muestran un comportamiento conservador en la generacion de sugerencias, con una tasa de ofertas no soportadas reducida (118/192) pero tambien una tasa de sugerencias utiles inferior a la version LoRA previa (35/72 frente a 37/72).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, 28 capas) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este checkpoint); MLX-8bit, MLX-4bit y GGUF en builds derivadas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-Coder-1.5B: un transformer decoder-only de 28 capas con atencion completa y proyecciones MLP. Sobre esa base, OpenInline aplico un LoRA de rango 16 y alpha 32 en todas las proyecciones de atencion y MLP. Tras una fase inicial centrada en tareas de lookup, se reinicio el optimizador y se continuo el entrenamiento con escritura natural, decisiones estructuradas y 16 ejemplos de repeticion (rehearsal) por actualizacion. En el paso 78 de la segunda fase el modelo habia visto 25.854 presentaciones de ejemplo, incluyendo 25.230 filas de entrenamiento distintas. El checkpoint seleccionado es el T78 del estudio R8.

Los datos de entrenamiento provienen de los datasets OpenInline/OpenInline-FIM, OpenInline/Markdown-Decisions y OpenInline/Markdown-Practice. La fusion del adaptador se realizo en FP32 y posteriormente se redondeo a BF16, generando el checkpoint padre del que derivan las builds cuantizadas. No se menciona en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto orientada a completar huecos (fill-in-the-middle) en documentos Markdown en ingles.
- Uso del formato FIM nativo de Qwen con las etiquetas `fim_prefix`, `fim_suffix` y `fim_middle`.
- Sugerencia de inserciones cortas (la evaluacion se realizo con un limite de 24 tokens).
- Capacidad de suprimir la sugerencia mediante EOS inmediato cuando el valor es incierto.
- Tareas de formato Markdown: separadores de tablas, bloques de codigo y sangria.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Soporte multilingue limitado al ingles segun la model card.

## Casos de uso

- Autocompletado en editores de Markdown: el modelo completa huecos entre texto anterior y posterior al cursor usando el formato FIM, adecuado para editores que ya soportan prompts FIM de Qwen.
- Generacion asistida de documentacion tecnica en ingles: sugerir rutas, comandos o nombres de fichero dentro de notas y reportes, con revision humana obligatoria.
- Relleno de campos en plantillas estructuradas: la evaluacion interna incluye tareas de "field exact" sobre escenarios ficticios con evidencia a ambos lados del cursor.
- Asistencia en tablas Markdown: completar separadores y celdas cuando el modelo dispone de contexto suficiente a izquierda y derecha.
- Integracion en pipelines de documentacion: como componente ligero (1,5B) dentro de flujos que generan o revisan Markdown, siempre con validacion posterior.
- Prototipado local en portatiles: gracias a las builds GGUF y MLX-4bit/8bit, puede ejecutarse en equipos sin GPU dedicada para pruebas de concepto.
- Sugerencias inline en herramientas de edicion colaborativa: el modelo puede emitir EOS inmediato para abstenerse cuando no hay una insercion fiable, reduciendo ruido en la interfaz.

## Benchmarks y rendimiento

La model card incluye una evaluacion interna de desarrollo con 600 prompts (72 huecos de escritura natural valorados por un revisor de IA, 144 tareas de formato y 384 peticiones de 24 escenarios ficticios). No son tasas de aceptacion de usuarios y las diferencias pequenas pueden ser ruido.

| Build | Useful writing /72 | Format exact /132 | Intact stops /12 | Field exact /192 | Unsupported offers /192 (menor mejor) | Corrections after cursor /24 | Partial stops /48 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 base | 27 | 77 | 1 | 66 | 190 | 7 | 0 |
| Previous LoRA | 37 | 73 | 10 | 133 | 192 | 17 | 0 |
| This BF16 build | 35 | 69 | 12 | 185 | 118 | 22 | 12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB de pesos (la model card indica 3,10 GB para el checkpoint v0.2.0), mas overhead de activaciones y cache KV; el repo completo ocupa 6,2 GB.
- GPU recomendadas: cualquier GPU con al menos ~4-6 GB de VRAM para BF16; el ejemplo de la model card usa CUDA si esta disponible y MPS en Apple Silicon.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060/4060 (8 GB) o superiores en BF16; en configuraciones mas ajustadas se recomienda usar las builds GGUF o MLX-4bit.
- Opciones de despliegue: transformers (safetensors), text-generation-inference (tag `text-generation-inference`), llama.cpp via la build GGUF, y MLX en Apple Silicon via las builds MLX-8bit y MLX-4bit.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card advierte que CUDA BF16, MLX y llama.cpp pueden producir respuestas distintas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16 | ~1,5B | no disponible | FIM en Markdown (en) | Apache 2.0 | Hugging Face (BF16, MLX, GGUF, LoRA) |
| Qwen/Qwen2.5-Coder-1.5B (base) | ~1,5B | no disponible | Generacion de codigo general | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA (v0.1.0-rc1) | ~1,5B | no disponible | Version previa del ajuste FIM | Apache 2.0 | Hugging Face |

El modelo base Qwen2.5-Coder-1.5B es la referencia natural: cubre generacion de codigo general y no esta especializado en FIM de Markdown. La version LoRA previa de OpenInline obtiene mejores resultados en "useful writing" (37/72 frente a 35/72) pero peores en "unsupported offers" (192 frente a 118) y en "field exact" (133 frente a 185). No se dispone de comparativas con otros modelos FIM especializados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: la model card advierte explicitamente que el modelo puede completar valores inciertos, ignorar correcciones, repetir texto cercano o detenerse antes de tiempo; nunca debe usarse una sugerencia para establecer un hecho.
- Limitaciones de contexto: la evaluacion se limito a inserciones cortas en ingles con un tope de 24 tokens; generacion mas larga, otros idiomas y chat quedan fuera de la evaluacion.
- Restricciones de licencia: Apache 2.0 para las contribuciones del modelo, con terminos upstream de Qwen retenidos en los creditos; revisar QWEN-LICENSE y NOTICE antes de uso comercial.
- Caveats para produccion: la model card indica que esta version puede suprimir completaciones utiles cuando el valor parece incierto, deja mas huecos de formato vacios que v0.1.0-rc1 (revisar separadores de tablas, bloques de codigo y sangria) y que los clientes en streaming pueden perder un espacio inicial aunque el modelo lo haya generado.
- Las metricas reportadas son controles de desarrollo, no tasas de aceptacion de usuarios, y las diferencias pequenas pueden ser ruido.
- Requiere revision humana activada en cualquier flujo de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA
- Build MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit
- Build MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit
- Build GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Recursos de entrenamiento: https://github.com/OpenInline/training
- Dataset OpenInline FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset Markdown Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions
- Dataset Markdown Practice: https://huggingface.co/datasets/OpenInline/Markdown-Practice
- Guia de reproduccion R8: https://huggingface.co/datasets/OpenInline/Markdown-Practice/blob/849b9c6a11ad66fa0118664ff63d9aac7551fe97/REPRODUCE.md
- Contacto para atribucion o retirada: models@openinline.dev
