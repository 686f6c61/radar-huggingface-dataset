# SirScalpel/Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K

## Resumen
Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K es una cuantizacion GGUF en formato Q6_K del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) de 35B parametros totales y 3B activos por token. Lo publica SirScalpel a partir de una cadena de derivados: el base Qwen/Qwen4-35B-A3B, la variante ukisai/Swift-Qwen4-35B-A3B y la variante OBLITERATUS/Qwen4-35B-A3B-OBLITERATED. El autor aplica un proceso propio de "grafting" de pesos orientado especificamente a Q6_K, sin publicar la receta.

El modelo esta pensado para inferencia local con llama.cpp y llama-server, con soporte de contexto muy largo (262144 tokens recomendados y escalado a 524288+ con cache KV en q8_0) y un enfoque declarado en razonamiento y codigo. Su relevancia practica es que ofrece un MoE de gran tamano en un unico archivo de 48,01 GiB con cuantizacion de 7,31 bits por peso, ejecutable en GPUs de consumo de gama alta o en configuraciones multi-GPU.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no hay informacion independiente sobre el entrenamiento ni sobre evaluaciones de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), arquitectura `qwen4exp` en llama.cpp |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (denominacion comercial: 35B) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | 262144 tokens recomendados; escalable a 524288+ con cache KV q8_0 |
| Tipos de cuantizacion | Q6_K (7,31 BPW) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico de 48,01 GiB; repo de 51,6 GB) |

## Arquitectura y entrenamiento
El modelo base es un transformer con capas de mezcla de expertos (MoE) de 35B parametros totales y 3B activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La cuantizacion Q6_K se ha construido especificamente para ese formato, segun el autor, mediante un proceso de injerto de pesos ("grafting") sobre las variantes Swift y OBLITERATED del modelo base.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni sobre innovaciones tecnicas del modelo original. La model card no documenta el metodo de cuantizacion ni el origen de las modificaciones aplicadas en las variantes intermedias.

## Capacidades
- Generacion de texto conversacional en un unico turno y en multi-turno.
- Razonamiento avanzado con modo de razonamiento extendido (`xhigh`), segun los ajustes de muestreo documentados.
- Generacion de codigo y resolucion de problemas de programacion.
- Razonamiento matematico y cientifico (evaluado en AIME 2026 y GPQA-Diamond).
- Cadenas agenticas de varios pasos y ejecucion prolongada sin deriva de repeticion con los parametros recomendados.
- Contexto largo de hasta 262144 tokens por defecto y 524288+ con cache KV cuantizada.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Idiomas: no disponible.

## Casos de uso
- Asistente de programacion en local: el modelo puede integrarse en un flujo de edicion de codigo con contexto de 262144 tokens, suficiente para cargar repositorios medianos completos y mantener coherencia entre archivos. Los ajustes recomendados (temperatura 1.0, top_p 0.95, top_k 20) estan orientados a cadenas largas de codigo.
- Razonamiento cientifico y matematico de alta dificultad: los resultados declarados en GPQA-Diamond (91,9%) y AIME 2026 (96,7%) lo hacen adecuado para asistencia en resolucion de problemas tecnicos, con la cautela de que son mediciones del propio autor.
- Agentes multi-paso: la ventana de contexto larga y la recomendacion de no limitar min_p ni bajar la temperatura en ejecuciones largas indican un uso previsto en cadenas agenticas con muchas iteraciones.
- Analisis de documentos extensos: con 262144 tokens se pueden procesar contratos, informes o libros completos en una sola pasada usando llama-server con cache KV en q8_0.
- Despliegue local con API compatible con OpenAI: la etiqueta `endpoints_compatible` permite sustituir directamente un endpoint remoto por llama-server en herramientas que hablan el protocolo de OpenAI.
- Extraccion estructurada y clasificacion: la model card indica que con temperatura 0.6 y top_p 0.90 el modelo es adecuado para extraccion determinista, clasificacion o formateo estricto de esquemas, en usos acotados.
- Evaluacion comparativa de cuantizaciones: al incluir deltas medidos frente al BF16 base, sirve como referencia para decidir si una cuantizacion Q6_K es suficiente en un pipeline concreto.

## Benchmarks y rendimiento
Los datos proceden exclusivamente de la model card del autor, medidos sobre esta cuantizacion Q6_K con temperatura 1.0, top_p 0.95, top_k 20 y razonamiento `xhigh`. Las lineas base son del modelo Qwen4-35B-A3B en BF16.

| Benchmark | Qwen4-35B-A3B (BF16) | Scalpel Q6_K (medido) | Delta |
|---|---:|---:|---:|
| GPQA-Diamond | 86,9% | 91,9% (182/198) | +5,0 pp |
| MMLU-Pro | 84,9% | 85,5% | +0,6 pp |
| AIME 2026 | 94,0% | 96,7% | +2,7 pp |

No se han publicado resultados de benchmarks independientes ni de terceros en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo GGUF pesa 48,01 GiB, por lo que se necesita al menos esa cantidad de VRAM para cargar todos los pesos en GPU. La cache KV en q8_0 para 262144 tokens anade memoria adicional no cuantificada en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, requiere configuraciones multi-GPU de gama profesional o servidor; no cabe en una GPU de consumo individual.
- GPU de consumo: no cabe en ninguna GPU de consumo actual por el tamano del archivo (48,01 GiB). En configuraciones multi-GPU de consumo con suficiente VRAM combinada podria ejecutarse, pero no hay datos confirmados.
- Opciones de despliegue: llama.cpp y llama-server (el autor proporciona el comando exacto con `-ngl 99`, `--flash-attn on`, `--ctx-size 262144` y cache KV `q8_0`). Tambien LM Studio con ajustes equivalentes y endpoints compatibles con OpenAI.
- Requisito de software: compilacion reciente de llama.cpp con soporte para la arquitectura `qwen4exp`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion documentada es frente al propio modelo base en BF16, recogida en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K | 56,4B totales / 3B activos | 262144 (hasta 524288+) | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (BF16 base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La model card no documenta el proceso de cuantizacion ni las modificaciones aplicadas sobre el modelo base; el autor indica explicitamente que no publica la receta, lo que limita la auditabilidad.
- Los benchmarks publicados son mediciones del propio autor, sin verificacion independiente, y muestran mejoras sobre el BF16 base que conviene tratar con cautela.
- El modelo es una cuantizacion Q6_K: se espera cierta perdida de calidad frente al BF16 en tareas fuera de las evaluadas, aunque no hay datos al respecto.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento fuera del ingles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero hereda las condiciones del modelo base Qwen/Qwen4-35B-A3B, cuyas condiciones particulares no se detallan en la informacion disponible.
- El uso de temperatura baja y min_p limitado puede inducir deriva de repeticion en trayectorias largas, segun las notas del autor.
- Requiere una compilacion reciente de llama.cpp con soporte para la arquitectura `qwen4exp`; versiones antiguas no cargaran el modelo.
- El tamano del archivo (48,01 GiB) excluye el despliegue en GPUs de consumo individuales.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/SirScalpel/Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K
- Archivo GGUF: https://huggingface.co/SirScalpel/Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K/blob/main/Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K.gguf
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante OBLITERATED: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
