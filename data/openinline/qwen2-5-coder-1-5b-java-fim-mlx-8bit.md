# OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-8bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-8bit es un checkpoint de 8 bits en formato MLX para Apple Silicon, derivado de un ajuste fino con LoRA sobre Qwen2.5-Coder-1.5B Base. El modelo está especializado en fill-in-the-middle (FIM) para código Java: recibe el código fuente a ambos lados del cursor y genera el fragmento faltante. El autor es OpenInline, que publica el adaptador Java, el dataset OpenInline-FIM y el repositorio de entrenamiento asociado.

El modelo parte de la arquitectura Qwen2 (transformer denso de 1,5B parámetros) con el vocabulario y el tokenizador originales, y añade tokens especiales de FIM (`fim_prefix`, `fim_suffix`, `fim_middle`). Su relevancia práctica es acotada pero concreta: permite completar código Java en local en equipos Apple con poca memoria, sin depender de APIs externas, y con una licencia Apache 2.0 permisiva.

La model card es explícita sobre las limitaciones: en 144 preguntas construidas que requerían leer hechos del código circundante, la configuración acertó 24 respuestas (frente a 39 del modelo base sin adaptar), y ofreció una completación en los 72 casos donde faltaba información requerida. Es, por tanto, una herramienta de asistencia a la edición con revisión humana obligatoria, no un sustituto de un asistente de código generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (base Qwen2.5-Coder-1.5B) con tokens especiales FIM |
| Parametros totales | 1,5B (modelo base Qwen2.5-Coder-1.5B; el recuento del repo no está verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | 8-bit afín MLX con group size 64 (checkpoint publicado); BF16 disponible en el modelo base OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16 |
| Idiomas soportados | no disponible (especializado en código Java; el modelo base Qwen2.5-Coder es multilingüe en código) |
| Licencia | Apache 2.0 (con términos originales de Qwen en QWEN-LICENSE) |
| Formato de pesos | safetensors (model.safetensors, 1,64 GB); librería mlx |

## Arquitectura y entrenamiento

El modelo es un transformer denso Qwen2 de 1,5B parámetros. Sobre el snapshot congelado de Qwen2.5-Coder-1.5B Base se ajustó un LoRA Java (J4-B) con rango 16, alpha 32, aplicado a las proyecciones query, key, value y output de los últimos 12 bloques de atención. El entrenamiento se detuvo en el paso 160 de un calendario de 320 actualizaciones, consumiendo 10.000 ejemplos y 137.654 posiciones de token supervisadas (incluyendo el token de fin), con semilla 702.

El conjunto de entrenamiento proviene de extractos Java del dataset OpenInline-FIM, con spans seleccionados para identificadores, comparaciones, cadenas de métodos y expresiones de cadena, incluyendo casos donde un literal null termina la condición y otros donde debe continuar. Los objetivos se tomaron de los ficheros fuente. Tras el entrenamiento, el modelo fusionado en BF16 se convirtió a MLX 8-bit afín con group size 64. Los créditos de entrenamiento citan 4.301 filas Apache-2.0, 149 BSD-2-Clause, 123 BSD-3-Clause y 5.427 MIT; la licencia del modelo no relicencia el texto fuente upstream.

## Capacidades

- Generación de texto y completación de código Java en modo fill-in-the-middle, con prompt crudo basado en etiquetas FIM (`fim_prefix`, `fim_suffix`, `fim_middle`).
- Edición de código Java: inserción de identificadores, operandos de comparación, literales booleanos, cadenas y expresiones dentro de un fichero existente.
- Ejecución local en Apple Silicon mediante MLX (mlx_lm), sin dependencia de servicios externos.
- Decodificación greedy reproducible (temp=0.0 en el ejemplo de la model card).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada; el ajuste está orientado exclusivamente a Java.

## Casos de uso

- Autocompletado de código Java en el editor: el modelo recibe el prefijo y el sufijo alrededor del cursor y rellena el fragmento faltante; es adecuado porque el formato FIM y los tokens especiales están integrados en el checkpoint y el ejemplo de la model card muestra el flujo completo con mlx_lm.
- Relleno de operandos y condiciones en revisiones de código: para huecos en comparaciones o condiciones booleanas dentro de métodos existentes, el modelo genera el literal o identificador candidato; conviene revisar manualmente identificadores, booleanos y operandos de comparación, como advierte el autor.
- Asistencia offline en portátiles Apple: al ser un checkpoint MLX de 8 bits de 1,64 GB, puede ejecutarse en Mac con memoria unificada moderada sin conexión, útil en entornos con restricciones de privacidad.
- Generación de fragmentos en pipelines de edición masiva: el modelo puede integrarse en scripts que dividan ficheros Java en cursor y apliquen completaciones greedy reproducibles, siempre con tests posteriores.
- Prototipado de herramientas de edición asistida: el repositorio de entrenamiento y el dataset público permiten reproducir y extender el ajuste LoRA a otros lenguajes o dominios.
- Evaluación comparativa de adaptadores FIM: los paneles de evaluación del autor (natural, short, source, evidence) sirven como referencia para medir adaptadores propios frente a este checkpoint.

## Benchmarks y rendimiento

La model card incluye una comparativa de formato con decodificación greedy de hasta 128 tokens, reejecutada con OpenInline 0.10.1. Las cinco primeras columnas cuentan inserciones visibles exactas; las tres últimas cuentan ofertas no deseadas sobre código intacto, repeticiones severas y autocomparaciones incorrectas (menor es mejor en esas tres).

| Deployment | Natural /210 | Short /225 | Source /779 | Evidence /144 | Total /959 | Intact offers /68 | Repeats /1,099 | Self-comparisons /1,099 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base MLX 8-bit | 66 | 172 | 434 | 39 | 504 | 18 | 7 | 7 |
| MLX-8bit | 78 | 193 | 480 | 24 | 535 | 7 | 0 | 3 |

Además, en dos paneles Java previamente usados, los aciertos exactos naturales pasaron de 474 a 546 de 1.482 y de 139 a 155 de 391 frente al modelo sin adaptar del mismo tamaño. El segundo panel incluyó 288 huecos de comparación (232 a 243 exactos) y 224 literales booleanos (177 a 173 exactos). En 144 preguntas construidas que requerían evidencia del fichero circundante, los aciertos cayeron de 39 a 23. Las banderas de repetición visible severa pasaron de 22 a 2 sobre 2.127 peticiones en el primer panel y de 1 a 2 sobre 999 en el segundo. El autor advierte que estos diagnósticos no establecen tasas de error en producción ni aceptación de usuarios.

## Requisitos de hardware

- VRAM/memoria: el checkpoint pesa 1,64 GB en safetensors (8-bit MLX, group size 64); la memoria de trabajo en inferencia es del orden de unos pocos GB, aunque no se publica una cifra exacta.
- GPU recomendadas: Apple Silicon con soporte MLX (series M). No se documenta soporte para GPU NVIDIA ni CUDA en esta información.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada; no aplica a RTX 4090, A100 o H100 en el formato publicado.
- Opciones de despliegue: mlx_lm (load y stream_generate), con descarga vía huggingface_hub.snapshot_download en la revisión v0.1.0. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-8bit | 1,5B | no disponible | FIM Java, MLX 8-bit | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16 | 1,5B | no disponible | FIM Java, BF16 | Apache 2.0 | Hugging Face (modelo base del checkpoint) |
| Qwen/Qwen2.5-Coder-1.5B | 1,5B | no disponible en esta ficha | Código generalista | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la información disponible; no se han documentado benchmarks frente a alternativas externas.

## Limitaciones y advertencias

- Riesgo de alucinación en hechos del contexto: en 144 preguntas construidas que exigían leer información del fichero circundante, solo 24 respuestas coincidieron, frente a 39 del modelo base; el modelo ofreció completación en los 72 casos donde faltaba información requerida.
- Degradación en literales booleanos y comparaciones: en el segundo panel, los booleanos exactos bajaron de 177 a 173 y los huecos de comparación subieron de 232 a 243; el autor recomienda revisar identificadores, booleanos y operandos de comparación aunque el resultado compile.
- Ofrece completaciones sobre código intacto: 7 ofertas no deseadas sobre 68 casos en el formato MLX-8bit (18 en el base); conviene filtrar ediciones antes de aplicarlas.
- Autocomparaciones incorrectas: 3 banderas sobre 1.099 en el formato MLX-8bit, todas procedentes de preguntas construidas.
- Especialización estrecha: el ajuste está orientado a Java y al formato FIM; no se documentan capacidades generales de chat, tool calling ni multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los extractos de entrenamiento conservan sus términos originales (Apache-2.0, BSD-2-Clause, BSD-3-Clause, MIT) y la licencia del modelo no relicencia el texto fuente upstream.
- Dependencia de plataforma: el checkpoint está en formato MLX, por lo que su uso directo queda restringido a Apple Silicon; para otros entornos habría que usar el modelo BF16 base o convertir pesos.
- Los datos de evaluación provienen del propio autor con prompts diagnósticos solapados con los paneles y no establecen tasas de error en producción.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-8bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16
- Snapshot base Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Contacto del autor: models@openinline.dev
