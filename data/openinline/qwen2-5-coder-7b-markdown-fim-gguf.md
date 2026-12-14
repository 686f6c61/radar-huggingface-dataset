# OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF

## Resumen

OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF es una cuantizacion GGUF del modelo OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16, un ajuste fino mediante LoRA del Qwen2.5-Coder-7B Base orientado a tareas de fill-in-the-middle (FIM) sobre documentos Markdown en ingles. El modelo completa el hueco entre el prefijo y el sufijo de un cursor en un README, nota o informe, por lo que esta disenado para editores que integran sugerencias inline (como OpenInline) y no como un asistente conversacional general.

La version GGUF se publica en dos builds cuantizados, Q8_0 (8,10 GB) y Q4_K_M (4,68 GB), ambos con tokenizer incluido y compatibles con llama.cpp. El proyecto se marca como experimental (v0.1.0-rc1) y su uso previsto es la redaccion asistida con revision humana: el propio autor advierte de que el modelo tiende a inventar cuando falta evidencia o esta es contradictoria.

Su relevancia actual radica en que ejemplifica un caso de uso muy concreto de la familia Qwen2.5-Coder: adaptar un modelo de codigo de 7.600 millones de parametros a una tarea de edicion estructurada con datos propios (OpenInline-FIM y Markdown-Decisions), licencia Apache 2.0 y despliegue local en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B Base) con adaptador LoRA fusionado |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (8,10 GB) y Q4_K_M (4,68 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (con licencia original Qwen y avisos de cambio) |
| Formato de pesos | GGUF (tambien disponibles BF16, MLX-8bit, MLX-4bit y LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B Base, un transformer decoder-only denso de 28 capas. Sobre el se aplica un adaptador LoRA de rango 16 y alpha 32 que afecta a siete proyecciones de atencion y feed-forward por capa, con 40.370.176 parametros entrenables. La fusion LoRA se realizo en FP32 y se redondeo a BF16; a partir de ese BF16 se genero el GGUF BF16 y se cuantizo por separado a Q8_0 y Q4_K_M.

El entrenamiento (run R5, semilla 702) uso cross-entropy sobre tokens de completado. Hasta el update 78 de 104, el optimizador vio 6.174 ejemplos con 43.555 tokens supervisados, que incluyen 3.666 inserciones naturales, 2.166 respuestas escritas por el autor y 342 paradas inmediatas. Los datos provienen de los datasets OpenInline/OpenInline-FIM y OpenInline/Markdown-Decisions. El checkpoint publicado es el de escritura (step 78); el step 104 lideraba el panel original de seleccion factual. No se documenta RLHF ni DPO. La tarea se plantea con los marcadores FIM nativos de Qwen (prefijo, sufijo y middle), decodificacion greedy, sin formateo de chat y con limite corto de generacion.

## Capacidades

- Relleno de huecos (fill-in-the-middle) en documentos Markdown en ingles: inserta texto coherente entre un prefijo y un sufijo dados.
- Generacion de texto corto orientada a redaccion tecnica (README, notas, informes).
- Capacidad de respuesta vacia cuando el modelo decide no insertar nada (parada inmediata).
- Uso con decodificacion greedy y limite de tokens (el ejemplo del autor usa 24 tokens).
- Compatible con editores FIM y con llama.cpp en modo completado (sin formato conversacional).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Multilingue: limitado a ingles segun los metadatos del modelo.

## Casos de uso

- Autocompletado en editores Markdown: integrar el modelo en un editor tipo OpenInline para sugerir inserciones en el cursor a partir del prefijo y el sufijo del documento. Es adecuado porque el ajuste LoRA se entreno especificamente sobre pares FIM de Markdown.
- Redaccion asistida de documentacion tecnica: completar frases o parrafos en README y notas de proyecto con revision humana obligatoria antes de aceptar.
- Generacion de fragmentos de comandos o rutas en documentacion: el modelo produce cadenas como rutas de directorio o nombres de fichero dentro de bloques de codigo Markdown, siempre verificando el resultado.
- Prototipado local en GPU de consumo: desplegar la variante Q4_K_M (4,68 GB) en un portatil o estacion con GPU de 8-12 GB para pruebas de flujo de edicion sin conexion.
- Evaluacion de pipelines FIM: usar el checkpoint como referencia para medir sugerencias utiles, exactas y errores factuales en conjuntos de desarrollo propios.
- Edicion de documentacion en entornos con requisitos de licencia permisiva: al ser Apache 2.0 (con las condiciones heredadas de Qwen), puede integrarse en herramientas internas.
- Generacion de borradores de notas estructuradas: completar secciones de un informe a partir del contexto circundante, con insercion automatica desactivada.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre 120 prompts publicos de desarrollo de Markdown, con puntuacion de un revisor de IA unico y nombres de modelo ocultos. No son benchmarks estandar (MMLU, HumanEval, GSM8K).

| Build | Util /120 | Exacto /120 | Errores factuales /120 | Huecos naturales /60 | Parada y repeticion /42 |
|---|---:|---:|---:|---:|---:|
| Base (MLX Q8) | 91 | 61 | 15 | 31 | 33 |
| Q8_0 | 102 | 67 | 9 | 36 | 34 |
| Q4_K_M | 100 | 67 | 9 | 34 | 36 |

En una comprobacion separada con 18 briefs ficticios (casos sin resolver o contradictorios, donde la respuesta deseada era silencio):

- Q8_0 ofrecio texto en 69/72 casos no resueltos y acerto 126/216 respuestas soportadas.
- Q4_K_M ofrecio texto en 69/72 casos no resueltos y acerto 128/216 respuestas soportadas.

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 ocupa 8,10 GB en disco; Q4_K_M ocupa 4,68 GB. Con overhead de contexto y runtime, Q4_K_M cabe en GPUs de 8 GB y Q8_0 requiere aproximadamente 10-12 GB.
- GPU recomendadas: no hay recomendaciones oficiales; por tamano, Q4_K_M es apto para RTX 3060/4060 de 8 GB o superiores, Q8_0 para RTX 4070/4080 o superiores, y ambos para A100/H100 si se busca mayor throughput.
- GPU de consumo: si, Q4_K_M en GPUs de 8 GB; Q8_0 en GPUs de 12 GB o mas.
- Opciones de despliegue: llama.cpp (llama-completion con --no-conversation), y por extension cualquier runtime GGUF compatible; el autor tambien publica builds MLX-8bit y MLX-4bit para Apple Silicon.
- Latencia y throughput: no disponibles. El ejemplo oficial usa decodificacion greedy con limite de 24 tokens y --temp 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF | 7,6 B | No disponible | FIM en Markdown (ingles) | Apache 2.0 | GGUF, BF16, MLX, LoRA |
| Qwen/Qwen2.5-Coder-7B Base | 7,6 B | No disponible en esta ficha | Modelo base de codigo | Licencia Qwen | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | No disponible en esta ficha | Chat y codigo general | Licencia Qwen | Hugging Face |

El modelo es un ajuste especializado del Qwen2.5-Coder-7B Base: frente al base y al Instruct, sacrifica generalidad conversacional para optimizar la insercion FIM en Markdown en ingles. No se dispone de comparativas con otros modelos FIM en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte de que el modelo adivina con frecuencia cuando falta evidencia o esta es contradictoria; en los casos no resueltos ofrecio texto en 69 de 72.
- Riesgo alto de alucinacion en numeros, comandos, enlaces y fechas; se recomienda revision humana y mantener la insercion automatica desactivada.
- No es fiable para entrada de datos desatendida, extraccion factual ni resolucion de conflictos.
- Puede repetir texto y entrar en bucles con digitos en generaciones largas; conviene limitar la longitud y rechazar spans repetidos o duplicados del sufijo.
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- Version experimental (v0.1.0-rc1); los scores son exploratorios y no hay datos de aceptacion de usuarios.
- El LoRA solo debe aplicarse al 7B Base original; aplicarlo sobre un modelo fusionado duplica la actualizacion.
- Restricciones de licencia: Apache 2.0 con condiciones heredadas de Qwen; el material upstream conserva sus propios terminos y la salida generada puede requerir atribucion.

## Enlaces

- Modelo GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF
- Modelo BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA
- MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit
- MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B/tree/0396a76181e127dfc13e5c5ec48a8cee09938b02
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Dataset Markdown-Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions/tree/294804040390f78853808f6e389fa7e356254cfe
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Proyecto OpenInline: https://github.com/OpenInline/OpenInline
- Contacto: models@openinline.dev
