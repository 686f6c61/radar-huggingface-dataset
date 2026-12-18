# ridloabelian/Nemotron-SEA-LION-v5-E4B-MLX-4bit

## Resumen

Nemotron-SEA-LION-v5-E4B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo aisingapore/Nemotron-SEA-LION-v5-E4B, desarrollado por AI Singapore. La conversión la mantiene el usuario ridloabelian y está pensada para inferencia local en Apple Silicon (M1-M4). El modelo base emplea arquitectura Gemma4 con 8.000 millones de parámetros totales y 4.000 millones efectivos, lo que lo sitúa en la categoría de modelos eficientes con ventana de contexto de 64.000 tokens.

El interés de esta ficha radica en que permite ejecutar un modelo multilingüe especializado en el sudeste asiático en hardware de consumo de Apple, con un peso en disco de aproximadamente 3,91 GB en safetensors. La cuantizacion es afín de 4 bits con group_size=64, generada con mlx-lm. El modelo cubre nueve idiomas, entre ellos indonesio, malayo, filipino, birmano, tamil, tailandés, vietnamita, inglés y chino, lo que lo hace relevante para aplicaciones regionales de SEA.

Al tratarse de una cuantizacion comunitaria y no oficial, conviene evaluar su fidelidad frente al modelo original antes de usarla en producción. La licencia MIT del modelo base se mantiene en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4 (transformer) |
| Parametros totales | 8B (según model card del autor) |
| Parametros activos | 4B efectivos (según model card del autor) |
| Longitud de contexto | 64K tokens (según model card del autor) |
| Tipos de cuantizacion | 4-bit affine MLX, group_size=64 |
| Idiomas soportados | en, zh, my, id, fil, ms, ta, th, vi |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma4, según indica la model card del repositorio de cuantizacion. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta cuantizacion no las incluye. Tampoco se documentan innovaciones técnicas específicas del entrenamiento.

La cuantizacion se realizó con mlx-lm aplicando cuantizacion afín de 4 bits con group_size=64, lo que reduce el peso en disco a aproximadamente 3,91 GB. El repositorio incluye un fichero checksums.sha256 y un registro de prueba de humo (mlx_smoke_test.txt) que documenta una generación de 96 tokens a 11,56 tokens por segundo con un pico de memoria de 4,238 GB en el host de conversión.

## Capacidades

- Generación de texto conversacional en nueve idiomas, con especial foco en lenguas del sudeste asiático (indonesio, malayo, filipino, birmano, tamil, tailandés, vietnamita).
- Razonamiento multi-paso, evidenciado por la salida de la prueba de humo que muestra etiquetas think antes de la respuesta final.
- Generación de código y matemáticas: no confirmado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: confirmadas para los nueve idiomas listados en los metadatos.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente en indonesio y malayo: el modelo puede gestionar conversaciones multi-turno con hasta 64K tokens de contexto, adecuado para historiales largos de soporte en mercados del sudeste asiático.
- Asistentes locales en Mac para desarrolladores: al ejecutarse con mlx-lm en Apple Silicon, permite prototipar chatbots privados sin enviar datos a la nube.
- Generación de contenido regional: redacción de textos en filipino, tamil o tailandés para aplicaciones de marketing o documentación local.
- Traducción y resumen multilingüe: combinando los nueve idiomas soportados, puede resumir documentos en inglés o chino y responder en la lengua regional del usuario.
- Análisis de conversaciones con modo de razonamiento: las etiquetas think permiten separar el razonamiento interno de la respuesta final, útil en pipelines que requieren trazabilidad.
- Prototipado de agentes conversacionales en local: con 4B parámetros efectivos y 4 GB de pico de memoria, cabe en MacBooks con 16 GB de RAM unificada para pruebas de concepto.
- Educación y tutores lingüísticos: generación de explicaciones en lenguas del sudeste asiático con contexto largo para materiales de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica de rendimiento documentada es la de la prueba de humo: 96 tokens generados a 11,56 tokens por segundo con un pico de memoria de 4,238 GB en el host de conversión (Linux). No se proporcionan resultados de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM/RAM unificada estimada: aproximadamente 4,2 GB de pico de memoria durante la inferencia según la prueba de humo; el peso en disco es de unos 3,91 GB.
- GPU recomendadas: Apple Silicon M1, M2, M3 o M4 con al menos 8 GB de memoria unificada; el formato MLX no está pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 8 GB o más de RAM unificada.
- Opciones de despliegue: mlx-lm (librería principal); no se documentan opciones para vLLM, llama.cpp, Ollama o TGI, ya que el formato es MLX.
- Latencia y throughput: 11,56 tokens por segundo en la prueba de humo del host de conversión; no se especifica el hardware exacto de esa prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-SEA-LION-v5-E4B-MLX-4bit (esta ficha) | 8B totales / 4B efectivos | 64K | MIT | Hugging Face, formato MLX |
| aisingapore/Nemotron-SEA-LION-v5-E4B (modelo base) | 8B totales / 4B efectivos | 64K | MIT | Hugging Face, pesos completos |
| Otros modelos SEA-LION de AI Singapore | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria no oficial: la fidelidad respecto al modelo base no está verificada más allá de la prueba de humo incluida.
- La cuantizacion de 4 bits puede degradar la calidad en tareas de razonamiento complejo o generación de código; no hay benchmarks que lo cuantifiquen.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: no se documenta el nivel de competencia por idioma ni el equilibrio del entrenamiento entre los nueve idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero al ser una conversión comunitaria conviene revisar los términos del modelo base.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a CPUs x86 sin reconversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/ridloabelian/Nemotron-SEA-LION-v5-E4B-MLX-4bit
- Modelo base: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
