# OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit

## Resumen

OpenInline Markdown FIM 7B · MLX-8bit es un ajuste fino del modelo Qwen2.5-Coder-7B de Alibaba, especializado en la tarea de *fill-in-the-middle* (FIM) sobre documentos Markdown en ingles. Lo desarrolla OpenInline, un proyecto centrado en herramientas de edicion asistida para editores de texto, y se distribuye como un checkpoint cuantizado a 8 bits en formato MLX, pensado para inferencia local en Apple silicon.

El modelo resuelve un problema concreto: sugerir una insercion breve y coherente en el hueco del cursor a partir del texto que lo precede y lo sigue, respetando la sintaxis Markdown (vallas de codigo, tablas, listas, enlaces). Se entrena mediante un LoRA de rango 16 sobre las 28 capas del transformer original y se integra en el editor OpenInline y en cualquier cliente compatible con los prompts FIM de Qwen.

Es relevante porque los modelos genericos de codigo no estan optimizados para inserciones cortas y formateadas con precision, y porque la cuantizacion MLX-8bit reduce el peso a unos 8,10 GB, lo que permite ejecutarlo en portatiles Apple con memoria unificada moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B) con LoRA rango 16, alpha 32, sobre proyecciones de atencion y MLP de las 28 capas |
| Parametros totales | 7B (modelo base Qwen2.5-Coder-7B); recuento exacto no verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit con cuantizacion afin por grupos de 64; tambien disponibles BF16, MLX-4bit y GGUF en repositorios hermanos |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx`; tamano del repo 16,2 GB, checkpoint 8,10 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B, un transformer denso de 7B parametros y 28 capas. Sobre el se entrena un LoRA de rango 16 y alpha 32 aplicado a todas las proyecciones de atencion y MLP. El entrenamiento se divide en dos fases: una etapa inicial centrada en *lookup* (recuperacion de valores del contexto) y una segunda etapa, tras reiniciar el optimizador, sobre escritura natural, decisiones estructuradas y 8 ejemplos de *rehearsal* por actualizacion. El checkpoint seleccionado corresponde al paso 104 de la segunda etapa (B104 del estudio R8), tras 27.496 presentaciones de ejemplo y 27.080 filas de entrenamiento distintas.

Los datos provienen de los datasets OpenInline FIM, Markdown Decisions y Markdown Practice, con una guia de reconstruccion publicada. La cuantizacion posterior a 8 bits se aplica con grupos afines de 64 elementos, orientada a ejecucion en Apple silicon mediante MLX. El modelo usa el formato FIM nativo de Qwen con las etiquetas de prefijo, sufijo y medio, y se recomienda decodificacion codiciosa (temperatura 0) con un limite de 24 tokens para inserciones cortas.

## Capacidades

- Generacion de texto y completado de huecos (fill-in-the-middle) en documentos Markdown en ingles.
- Sugerencia de inserciones breves condicionadas por el texto anterior y posterior al cursor.
- Formateo Markdown: vallas de codigo, tablas, listas, separadores e indentacion.
- Completado de valores en campos estructurados (rutas, nombres, fechas) a partir de evidencia presente en el contexto.
- Capacidad de abstenerse (EOS inmediato) cuando no hay informacion suficiente, aunque el checkpoint prioriza la escritura cotidiana sobre la abstencion.
- Integracion con clientes que soportan prompts FIM de Qwen y con el editor OpenInline.
- No soporta tool calling, agentes, vision ni audio segun la informacion disponible.
- Multilingue: no; solo ingles.

## Casos de uso

- Autocompletado en editores de Markdown: el modelo sugiere la insercion exacta en el cursor usando el texto previo y posterior, adecuado para notas tecnicas y documentacion en ingles por su entrenamiento especifico en FIM.
- Edicion local en Apple silicon: al estar cuantizado a 8 bits en MLX (8,10 GB), permite inferencia en portatiles con memoria unificada sin depender de la nube, ideal para flujos de privacidad.
- Completado de rutas y valores en documentacion: en escenarios con evidencia a ambos lados del cursor (por ejemplo, rutas de directorios o nombres de ficheros), el modelo rellena el campo con el valor correcto; el autor reporta 185/192 aciertos exactos de campo en su revision de desarrollo.
- Generacion de fragmentos de codigo dentro de bloques Markdown: puede cerrar vallas de codigo y completar lineas cortas en documentacion tecnica, aunque conviene revisar manualmente los cierres de bloque.
- Asistencia en informes y notas estructuradas: util para completar tablas y listas en documentos en ingles, con revision humana obligatoria por el riesgo de inserciones incorrectas.
- Integracion en pipelines de documentacion: el modelo puede servir como backend de sugerencias en herramientas de edicion que consuman prompts FIM de Qwen, con un tope de 24 tokens por sugerencia.

## Benchmarks y rendimiento

El autor publica una evaluacion interna de desarrollo (600 prompts, revision local) comparando este checkpoint con la version anterior MLX-8bit (v0.1.0-rc1). No son tasas de aceptacion de usuario.

| Metrica | MLX-8bit anterior | MLX-8bit actual |
|---|---:|---:|
| Escritura util /72 | 46 | 50 |
| Formato exacto /132 | 91 | 81 |
| Paradas intactas /12 | 10 | 11 |
| Campo exacto /192 | 145 | 185 |
| Ofertas no soportadas /192 (menor es mejor) | 188 | 57 |
| Correcciones tras cursor /24 | 19 | 22 |
| Paradas parciales /48 | 2 | 23 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 8,10 GB para el checkpoint MLX-8bit; existen variantes MLX-4bit, GGUF y BF16 en repositorios hermanos.
- GPU recomendadas: Apple silicon (M1/M2/M3/M4) con memoria unificada suficiente para cargar 8,10 GB mas el overhead del runtime MLX; el autor no especifica modelos concretos.
- Compatibilidad con GPU consumer NVIDIA: no confirmada en la informacion disponible; el repo esta orientado a MLX, aunque existe una variante GGUF para llama.cpp y una BF16 para CUDA.
- Opciones de despliegue: `mlx_lm` (load/generate), llama.cpp mediante la variante GGUF, y otros clientes compatibles con prompts FIM de Qwen.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica que CUDA BF16, MLX y llama.cpp pueden producir respuestas distintas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Markdown FIM 7B MLX-8bit | 7B | No disponible | FIM en Markdown, ingles | Apache 2.0 | Hugging Face (MLX-8bit, MLX-4bit, GGUF, BF16) |
| Qwen2.5-Coder-7B (base) | 7B | No disponible en esta ficha | Codigo general, multilingue | Apache 2.0 (Qwen) | Hugging Face |
| OpenInline Markdown FIM 7B MLX-4bit | 7B | No disponible | Igual, cuantizacion 4 bits | Apache 2.0 | Hugging Face |
| OpenInline Markdown FIM 7B GGUF | 7B | No disponible | Igual, para llama.cpp | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado solo en ingles, el rendimiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion: el autor advierte que el modelo puede completar valores inciertos, ignorar correcciones, repetir texto cercano o detenerse antes de tiempo; nunca debe usarse una sugerencia para establecer un hecho.
- Limitaciones de formato: esta version deja mas huecos de formato vacios que v0.1.0-rc1; conviene revisar separadores de tabla, vallas de codigo e indentacion.
- Limitacion de contexto: la evaluacion se realizo solo con inserciones cortas en ingles con tope de 24 tokens; generacion larga, otros idiomas y chat quedan fuera del alcance evaluado.
- Restricciones de licencia: Apache 2.0, con terminos heredados del modelo base Qwen; se recomienda revisar QWEN-LICENSE y los creditos de entrenamiento antes de uso comercial.
- Caveat de produccion: los clientes en streaming pueden perder un espacio inicial aunque el modelo lo genere; mantener siempre revision humana activada.
- Diferencia entre backends: CUDA BF16, MLX y llama.cpp pueden producir respuestas distintas para el mismo prompt.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA/tree/v0.2.0
- BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16/tree/v0.2.0
- MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit/tree/v0.2.0
- GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF/tree/v0.2.0
- Editor OpenInline: https://github.com/OpenInline/OpenInline
- Recursos de entrenamiento: https://github.com/OpenInline/training
- Dataset OpenInline FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset Markdown Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions
- Dataset Markdown Practice: https://huggingface.co/datasets/OpenInline/Markdown-Practice/tree/849b9c6a11ad66fa0118664ff63d9aac7551fe97
- Guia de reproduccion: https://huggingface.co/datasets/OpenInline/Markdown-Practice/blob/849b9c6a11ad66fa0118664ff63d9aac7551fe97/REPRODUCE.md
