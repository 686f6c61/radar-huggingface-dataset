# soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2-GGUF

## Resumen

`soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2-GGUF` es una publicacion de pesos cuantizados en formato GGUF subida a Hugging Face por el usuario `soyaakinohara` el 14 de diciembre de 2026. Por el nombre del repositorio cabe inferir que se trata de una variante derivada de un supuesto modelo Qwen4 con 35 000 millones de parametros totales y 3 000 millones activos (esquema MoE, notacion "35BA3B"), afinada para eliminar restricciones de contenido ("Uncensored"), destilada a partir de DeepSeek y orientada al idioma japones ("ja-v2").

La model card publicada es practicamente vacia: unicamente declara la licencia Apache 2.0 y carece de descripcion tecnica, datos de entrenamiento, instrucciones de uso o ejemplos. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no consta informacion sobre el pipeline, los idiomas soportados ni los archivos concretos de pesos incluidos.

Su relevancia actual es limitada y debe tratarse con cautela: no hay evidencia verificable de que exista un modelo base "Qwen4" oficial, ni de la procedencia de los pesos, ni de la validez de las afirmaciones implicitas en el nombre. Se recomienda considerarlo una publicacion no auditada antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere transformer MoE) |
| Parametros totales | 35B segun el nombre del repositorio (no verificado) |
| Parametros activos | 3B segun el nombre del repositorio (no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | No disponibles (el sufijo "ja" sugiere japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. El identificador del repositorio sugiere un modelo de mezcla de expertos (MoE) con 35 000 millones de parametros totales y 3 000 millones activos, pero no hay documentacion que lo confirme ni que detalle el numero de expertos, la dimension oculta, el mecanismo de atencion o la ventana de contexto.

Tampoco hay datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de ajuste (SFT, RLHF, DPO) ni sobre el supuesto proceso de destilacion desde DeepSeek o el afinado "uncensored". El sufijo "enpitsu" y "ja-v2" apunta a una segunda iteracion orientada al japones, sin mas detalle.

## Capacidades

- Generacion de texto: capacidad esperada en cualquier modelo de lenguaje, no documentada.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el nombre sugiere enfasis en japones.
- Modo "thinking" o etiquetas think: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Evaluacion experimental de pesos GGUF: el repositorio puede cargarse en llama.cpp u Ollama para comprobar si los pesos son funcionales y coherentes, dado que no hay documentacion ni benchmarks publicados.
- Pruebas de inferencia local en japones: si el sufijo "ja" es correcto, podria emplearse para experimentar con generacion de texto en japones en entornos de escritorio, aunque sin garantias de calidad.
- Investigacion sobre modelos "uncensored": util como objeto de estudio para analizar el efecto de afinados sin restricciones, siempre que se apliquen filtros de seguridad externos.
- Prototipado interno no critico: generacion de borradores o textos de relleno en entornos aislados donde no se requiera trazabilidad ni precision.
- Comparativas de cuantizacion GGUF: si el repositorio incluye varios niveles (Q4_K_M, Q5_K_M, Q8_0, etc.), podria usarse para medir el impacto de la cuantizacion en un supuesto MoE de 35B.
- Base para experimentos de fine-tuning: al estar bajo Apache 2.0, tecnicamente permite derivados, aunque la falta de documentacion desaconseja usarlo como base en proyectos serios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Como referencia orientativa para un supuesto MoE de 35B totales y 3B activos en GGUF, cabria esperar aproximadamente 20-24 GB en cuantizacion Q4, 26-30 GB en Q5 y 36-40 GB en Q8, siempre que los pesos existan y funcionen.
- GPU recomendadas: no disponibles. En teoria, un MoE de 3B activos podria ejecutarse en GPU consumer de gama alta (RTX 4090, RTX 3090) si la cuantizacion cabe en VRAM; en A100 40/80 GB o H100 para cuantizaciones mayores.
- Cabe en consumer GPU: probablemente si en RTX 4090 (24 GB) con cuantizacion Q4, pero no verificado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa sin conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2-GGUF | 35B totales / 3B activos (segun nombre, no verificado) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-32B (referencia de la familia Qwen) | 32B densos | 128K | Apache 2.0 | Ampliamente disponible |
| Qwen3-30B-A3B (referencia MoE de Qwen) | 30B totales / 3B activos | 128K | Apache 2.0 | Ampliamente disponible |
| DeepSeek-V3 (referencia de destilacion) | 671B totales / 37B activos | 128K | MIT / licencia propia | Ampliamente disponible |

La comparativa es aproximada: el modelo del repositorio carece de documentacion que permita confirmar parametros, contexto o rendimiento, y no existe confirmacion oficial de un modelo "Qwen4".

## Limitaciones y advertencias

- Repositorio sin model card tecnica: no hay informacion sobre arquitectura, datos, contexto ni uso previsto.
- Procedencia no verificada: no consta que exista un modelo base "Qwen4" oficial; el nombre puede referirse a un modelo no publicado o a una denominacion no oficial.
- Afinado "uncensored": por diseno, este tipo de variantes elimina filtros de seguridad, lo que incrementa el riesgo de generar contenido danino, sesgado o ilegal. Requiere moderacion externa en cualquier despliegue.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, no hay evidencia de fiabilidad factual.
- Idiomas: el sufijo "ja" sugiere japones, pero no se declara el conjunto real de idiomas soportados; el rendimiento en castellano es desconocido.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte, y la ausencia de documentacion dificulta el cumplimiento de buenas practicas en produccion.
- Cero descargas y cero likes: no hay senales de uso comunitario ni de validacion independiente.
- Fecha de creacion en 2026: la publicacion es reciente y no ha sido contrastada por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2-GGUF
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
