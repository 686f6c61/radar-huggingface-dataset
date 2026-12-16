# OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-4bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-4bit es un checkpoint cuantizado en 4 bits con MLX de un ajuste fino en Java del modelo Qwen2.5-Coder-1.5B Base. Lo desarrolla OpenInline y esta disenado especificamente para tareas de fill-in-the-middle (FIM) sobre codigo Java, es decir, completar el fragmento que falta entre un prefijo y un sufijo delimitados por los tokens especiales `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`.

El modelo parte del snapshot base de Qwen2.5-Coder-1.5B (arquitectura transformer tipo Qwen2, 1.5B parametros) al que se aplico un LoRA en Java (rango 16, alpha 32, sobre las proyecciones query, key, value y output de los ultimos 12 bloques de atencion) y posteriormente se convirtio a 4 bits afines con group size 64 para ejecutarse en Apple silicon con memoria limitada.

Su relevancia es acotada pero concreta: ofrece una alternativa ligera y local para autocompletado de Java en entornos Apple silicon, con licencia Apache 2.0 y pesos en un unico `model.safetensors` de 868,6 MB. La propia model card advierte de que el 8-bit MLX es preferible cuando la memoria lo permite, y documenta degradaciones medibles en condiciones con `null` y en preguntas que requieren contexto del fichero circundante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (base Qwen2.5-Coder-1.5B) |
| Parametros totales | 1.5B (modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afin MLX con group size 64 (checkpoint publicado); existe variante BF16 del mismo ajuste |
| Idiomas soportados | no disponibles (entrenado para codigo Java) |
| Licencia | Apache 2.0 (con terminos originales de Qwen) |
| Formato de pesos | safetensors (MLX), un unico `model.safetensors` de 868,6 MB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, heredado de Qwen2.5-Coder-1.5B Base. Sobre ese base congelado se entreno un LoRA en Java con rango 16, alpha 32 y adaptadores en las proyecciones query, key, value y output de los ultimos 12 bloques de atencion. El entrenamiento uso el paso 160 de un calendario de 320 actualizaciones, con 10.000 ejemplos y 137.654 posiciones de token supervisadas (incluyendo el token de fin) y semilla 702.

Los datos provienen del dataset OpenInline FIM, con extractos de Java seleccionados para cubrir identificadores, comparaciones, cadenas de metodos y expresiones de cadena, incluyendo condiciones que terminan en literal `null` y otras que deben continuar. Los objetivos se tomaron de los ficheros fuente. Un modelo de mayor tamano ayudo a seleccionar algunos ejemplos. Tras el entrenamiento, el modelo fusionado en BF16 se convirtio a 4 bits afines MLX con group size 64.

## Capacidades

- Generacion de codigo Java en modo fill-in-the-middle mediante los tokens especiales `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`.
- Completado de expresiones, identificadores, comparaciones, cadenas de metodos y expresiones de cadena en Java.
- Razonamiento limitado sobre el codigo circundante: la evaluacion muestra degradacion en preguntas que requieren evidencia del fichero alrededor del cursor.
- Generacion de texto conversacional (etiqueta `conversational` en el repo), aunque el foco del ajuste es FIM.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.
- No se documenta soporte multilingue ni de vision o audio.

## Casos de uso

- Autocompletado local de Java en Apple silicon: el modelo se carga con `mlx_lm` y se invoca con el prompt FIM crudo, lo que permite integrarlo en editores o complementos que necesiten completar codigo sin salir del portatil.
- Asistentes de edicion en IDE con memoria limitada: al ocupar 868,6 MB en 4 bits, cabe en equipos con poca RAM unificada y sirve para sugerencias de una linea o fragmentos cortos.
- Generacion de expresiones y condiciones Java: es adecuado para completar comparaciones, operandos y cadenas de metodos dentro de metodos existentes, siempre que se revise el resultado.
- Pipelines de revision asistida: puede generar candidatos de relleno en huecos de codigo para que un revisor humano o un test automatico los valide, dado que la model card recomienda revisar cada edicion y ejecutar pruebas.
- Prototipado de herramientas FIM: sirve como checkpoint de referencia para desarrollar y comparar utilidades de fill-in-the-middle en Java sobre MLX.
- Evaluacion comparativa de cuantizaciones: permite medir el impacto de 4 bits frente a 8 bits o BF16 en tareas de completado Java, ya que el autor publica metricas de ambas variantes.

## Benchmarks y rendimiento

La model card incluye una comparativa de formato entre el base MLX 4-bit y el checkpoint ajustado MLX-4bit, con decodificacion greedy de hasta 128 tokens. Las cinco primeras columnas cuentan inserciones exactas visibles; las tres ultimas cuentan ofertas no deseadas sobre codigo intacto, repeticiones severas y autocomparaciones incorrectas (menor es mejor en esas tres).

| Despliegue | Natural /210 | Short /225 | Source /779 | Evidence /144 | Total /959 | Intact offers /68 | Repeats /1.099 | Self-comparisons /1.099 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base MLX 4-bit | 53 | 161 | 404 | 16 | 451 | 23 | 15 | 15 |
| MLX-4bit | 64 | 176 | 431 | 16 | 476 | 15 | 5 | 9 |

Ademas, la model card reporta estas mediciones con el adaptador sobre base MLX 8-bit y OpenInline 0.10.1:

- Coincidencias exactas naturales: de 474 a 546 de 1.482 en un panel, y de 139 a 155 de 391 en otro.
- Segundo panel: 288 huecos de comparacion (de 232 a 243 exactos) y 224 literales booleanos (de 177 a 173 exactos).
- Preguntas construidas que requieren evidencia del fichero circundante: las coincidencias bajan de 39 a 23 sobre 144.
- Casos de informacion faltante: ambas rutas ofrecieron texto en los 72 casos.
- Banderas de repeticion visible severa: de 22 a 2 sobre 2.127 peticiones en el primer panel, y de 1 a 2 sobre 999 en el segundo.
- Frente al base MLX 4-bit: las coincidencias exactas en 50 condiciones que terminan en `null` bajan de 45 a 35, mientras que las condiciones compuestas suben de 22 a 30 sobre 50; solo 16 de 144 preguntas sobre codigo circundante fueron acertadas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el checkpoint pesa 868,6 MB en 4 bits; con overhead de ejecucion en MLX cabe comodamente en equipos con 8 GB de memoria unificada.
- GPU recomendadas: Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no esta pensado para GPU NVIDIA.
- Cabe en GPU consumer: si, en cualquier Mac con Apple silicon; no aplica a RTX 4090 ni similares porque el formato es MLX.
- Opciones de despliegue: `mlx_lm` (`load`, `stream_generate`, `make_sampler`), con `huggingface_hub.snapshot_download` para descargar el checkpoint (revision `v0.1.0` en el ejemplo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-4bit | 1.5B | no disponible | MLX 4-bit | Apache 2.0 | Ajuste Java FIM, 868,6 MB |
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16 | 1.5B | no disponible | BF16 | Apache 2.0 | Mismo ajuste sin cuantizar; referencia del autor |
| Qwen2.5-Coder-1.5B Base | 1.5B | no disponible | safetensors | Apache 2.0 | Base sin ajuste Java; en la comparativa de formato obtiene 451/959 frente a 476/959 del ajustado |

No se dispone de datos de contexto ni de benchmarks estandar para establecer comparaciones adicionales con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Degradacion en condiciones que terminan en `null`: las coincidencias exactas bajan de 45 a 35 sobre 50 frente al base 4-bit.
- Bajo rendimiento en preguntas que requieren evidencia del fichero circundante: 16 de 144 en la comparativa de formato y caida de 39 a 23 en la evaluacion con adaptador 8-bit.
- Ofrece completado en todos los casos de informacion faltante (72 de 72), por lo que puede inventar codigo cuando falta contexto.
- La cuantizacion a 4 bits reduce calidad frente a 8 bits; el propio autor recomienda 8-bit MLX cuando la memoria lo permite.
- Requiere preservar el espacio en blanco inicial de la completacion y decodificar los token IDs en conjunto para no perderlo.
- Riesgo de repeticiones severas (5 sobre 1.099 en la comparativa de formato) y de autocomparaciones incorrectas (9 sobre 1.099).
- Entrenado especificamente para Java; el soporte de otros lenguajes no esta documentado.
- Restricciones de licencia: Apache 2.0, pero los extractos de entrenamiento conservan sus terminos originales (4.301 filas Apache-2.0, 149 BSD-2-Clause, 123 BSD-3-Clause y 5.427 MIT); la licencia del modelo no relicencia el texto fuente upstream.
- Las metricas publicadas son diagnosticas y no establecen tasas de error en produccion ni aceptacion por usuarios; se recomienda revisar cada edicion y ejecutar pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-4bit
- Modelo base BF16 del ajuste: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16
- Snapshot base de Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset OpenInline FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Contacto para retirada de codigo fuente: models@openinline.dev
