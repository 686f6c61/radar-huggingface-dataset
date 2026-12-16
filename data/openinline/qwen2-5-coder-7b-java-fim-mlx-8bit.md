# OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-8bit

## Resumen
OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-8bit es un checkpoint de 8 bits en formato MLX derivado de Qwen2.5-Coder-7B, especializado en tareas de fill-in-the-middle (FIM) sobre codigo Java. Lo publica OpenInline y esta pensado para ejecutarse en Apple silicon mediante la libreria `mlx_lm`. El modelo parte de un ajuste LoRA en Java aplicado sobre el snapshot Base de Qwen2.5-Coder-7B y despues se fusiona y cuantiza a 8 bits afines con tamano de grupo 64.

El objetivo es asistir en la edicion de codigo Java dentro del editor: completar identificadores, cadenas, condiciones y expresiones a partir del contexto que rodea al cursor. La model card reporta mejoras en coincidencias exactas naturales sobre dos paneles Java (de 577 a 646 de 1.482 y de 182 a 191 de 391) frente al modelo del mismo tamano sin adaptar, aunque tambien advierte de un descenso en preguntas que requieren evidencia del archivo circundante (de 84 a 76 sobre 144).

Su relevancia es acotada pero concreta: es una alternativa ligera y ejecutable en local para flujos de FIM en Java, con licencia Apache 2.0, aunque con un numero muy bajo de descargas y sin resultados publicados en benchmarks estandar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base Qwen2.5-Coder-7B) |
| Parametros totales | 7B (segun nombre del modelo y model card; sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit afin MLX, group size 64 |
| Idiomas soportados | No disponible (orientado a codigo Java) |
| Licencia | Apache 2.0 (con terminos originales de Qwen) |
| Formato de pesos | safetensors (MLX), dos shards: 5,32 GB + 2,78 GB |

## Arquitectura y entrenamiento
El modelo es un Qwen2.5-Coder-7B Base congelado sobre el que OpenInline aplico un LoRA en Java (configuracion J4-B: rank 16, alpha 32, sobre las proyecciones query, key, value y output de los ultimos 12 bloques de atencion). El entrenamiento duro 320 pasos sobre 20.000 ejemplos y 277.254 posiciones de token supervisadas, con semilla 702.

El conjunto de entrenamiento proviene de extractos Java del dataset OpenInline-FIM, con spans seleccionados para identificadores, comparaciones, cadenas de metodos y expresiones de cadena, incluyendo casos con literales `null`. Parte de la seleccion se apoyo en un modelo mayor. Los objetivos se tomaron de los archivos fuente originales. El modelo fusionado en BF16 se convirtio despues a MLX 8-bit afin con group size 64. La model card indica que el corpus publico por si solo no especifica la seleccion exacta ni el orden de actualizacion.

## Capacidades
- Generacion de codigo Java en modo fill-in-the-middle usando las etiquetas especiales `fim_prefix`, `fim_suffix` y `fim_middle`.
- Completado de identificadores, expresiones, condiciones booleanas, cadenas y cadenas de metodos en contexto.
- Preservacion de espacios iniciales en la finalizacion cuando se decodifican los token IDs generados.
- Inferencia en Apple silicon mediante `mlx_lm` con decodificacion greedy o con sampler configurable.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento.

## Casos de uso
- Autocompletado en editor para Java: el modelo recibe el codigo antes y despues del cursor y devuelve la insercion faltante, gracias al formato FIM nativo.
- Relleno de operandos y comparaciones en refactorizaciones: util para generar expresiones intermedias en condiciones booleanas y comprobaciones con `null`.
- Asistencia a desarrolladores en entornos locales Mac: al ejecutarse con MLX en Apple silicon, permite completado sin enviar codigo a servicios externos.
- Generacion de fragmentos cortos en pipelines de documentacion tecnica de Java: el modelo completa ejemplos y snippets a partir de contexto parcial.
- Prototipado de herramientas de edicion asistida: integrable en extensiones que llamen a `mlx_lm` y gestionen prompts FIM en bruto.
- Evaluacion comparativa de adaptaciones Java: sirve como referencia 8-bit de un modelo base para reproducir los paneles de evaluacion descritos en la model card.

## Benchmarks y rendimiento
La model card publica una comparativa diagnostica con decodificacion greedy de hasta 128 tokens, ejecutada con OpenInline 0.10.1. Los valores son recuentos de inserciones exactas visibles; las tres ultimas columnas son indicadores de problemas (menor es mejor).

| Despliegue | Natural /210 | Short /225 | Source /779 | Evidence /144 | Total /959 | Intact offers /68 | Repeats /1.099 | Self-comparisons /1.099 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base MLX 8-bit | 80 | 196 | 504 | 84 | 621 | 10 | 2 | 0 |
| MLX-8bit | 94 | 208 | 537 | 76 | 644 | 4 | 0 | 3 |

Ademas, la model card reporta sobre dos paneles Java previos: coincidencias exactas naturales de 577 a 646 sobre 1.482 y de 182 a 191 sobre 391. El segundo panel incluye 288 huecos de comparacion (251 a 254 exactos) y 224 literales booleanos (187 a 186 exactos). En 144 preguntas construidas que requieren evidencia del archivo circundante, las coincidencias bajan de 84 a 76. En los 72 casos con informacion ausente, el modelo ofrecio texto en todos. Las banderas de repeticion visible grave pasaron de 9 a 2 sobre 2.127 peticiones en el primer panel y de 0 a 0 sobre 999 en el segundo. No hay resultados publicados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM/almacenamiento: el repo ocupa 8,1 GB; los dos shards safetensors suman 8,10 GB (5,32 GB + 2,78 GB), coherente con un modelo de 7B en 8 bits.
- GPU recomendadas: Apple silicon con soporte MLX (chips de la serie M). No se documenta soporte para A100, H100 ni RTX 4090 en este formato.
- GPU de consumo: ejecutable en Mac con Apple silicon; no se especifica el minimo de memoria unificada, aunque 8 GB de pesos mas overhead de inferencia sugieren al menos 16 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm` con `load` y `stream_generate`. No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI para este checkpoint MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-8bit | 7B | No disponible | MLX safetensors 8-bit | Apache 2.0 | Especializado en FIM Java, orientado a Apple silicon |
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16 | 7B | No disponible | BF16 | Apache 2.0 | Modelo base del que se cuantiza este checkpoint |
| Qwen/Qwen2.5-Coder-7B Base | 7B | No disponible en esta ficha | safetensors | Apache 2.0 | Modelo generalista de codigo sin ajuste Java FIM |

## Limitaciones y advertencias
- Riesgo de alucinacion en contexto incompleto: la model card indica que el modelo ofrecio completado en los 72 casos donde faltaba informacion requerida.
- Descenso en tareas que exigen evidencia del archivo circundante: de 84 a 76 coincidencias sobre 144 preguntas construidas.
- Advertencia explicita del autor: revisar identificadores, literales booleanos y operandos de comparacion aunque el resultado compile.
- Aumento de autocomparaciones incorrectas: de 0 a 3 sobre 1.099 en la comparativa diagnostica.
- Comportamiento de oferta en codigo intacto: 4 ofertas no deseadas sobre 68 frente a 10 del modelo base.
- Contexto maximo no documentado; no se garantiza el manejo de archivos Java largos.
- Idiomas soportados no documentados; el uso previsto es codigo Java.
- Licencia Apache 2.0 con terminos originales de Qwen; el texto fuente de entrenamiento conserva sus propias licencias (Apache-2.0, BSD-2-Clause, BSD-3-Clause, MIT) y no se relicencia.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.
- Las metricas publicadas son diagnosticas y no establecen tasas de error en produccion ni aceptacion de usuarios.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-8bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16
- Snapshot base de Qwen2.5-Coder-7B: https://huggingface.co/Qwen/Qwen2.5-Coder-7B/tree/0396a76181e127dfc13e5c5ec48a8cee09938b02
- Dataset OpenInline FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Contacto para retirada de codigo fuente: mailto:models@openinline.dev
