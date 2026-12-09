# UraionLabs/LFM3-1.7B-MLX-oQ5e

## Resumen

LFM3-1.7B-MLX-oQ5e es una cuantización MLX del modelo LiquidAI/LFM3-1.7B de Liquid AI, publicada por Uraion Labs. El modelo base es un transformer tri-híbrido de 1,73 mil millones de parámetros diseñado específicamente para agentes locales, tool calling y salidas estructuradas, con una ventana de contexto nativa de 256K tokens y capacidades de razonamiento mediante etiquetas think. Esta versión concreta aplica el preset de cuantización mixta oQ5e de oMLX, que combina capas en 5, 6 y 8 bits para conservar calidad en las partes sensibles de la red.

La relevancia de esta ficha radica en que permite ejecutar un modelo de contexto muy largo y capacidades agénticas en Apple Silicon (M1 a M5) sin conexión a la nube. Con un peso de 1,23 GB y una velocidad medida de aproximadamente 174 tokens por segundo en un M5 Pro, se posiciona como una opción práctica para inferencia local en macOS con el runtime Metal de MLX. El modelo cubre 16 idiomas, incluidos el castellano, el árabe, el chino, el japonés, el coreano y el hindi.

El modelo base procede de Liquid AI y se distribuye bajo la licencia LFM Open v1.0, mientras que esta cuantización la publica Uraion Labs. Es importante señalar que el soporte de LFM3 en mlx-lm todavía está en desarrollo, por lo que la model card recomienda usar oMLX o mlx-vlm 0.7.11 o superior para cargarlo correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm3ForCausalLM` (`lfm3`), transformer tri-híbrido (convoluciones cortas con compuerta, atención de ventana deslizante y atención global) |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (entrada + salida) |
| Tipos de cuantizacion | oQ5e: mixta 5/6/8 bits (29 capas a 6 bits, 8 capas a 8 bits, resto a 5 bits), grupo 64, modo affine, ~5,70 bits efectivos por peso |
| Idiomas soportados | 16: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso, polaco |
| Licencia | LFM Open v1.0 (lfm1.0) |
| Formato de pesos | MLX safetensors (un único `model.safetensors` de 1.232.089.463 bytes) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura tri-híbrida de 24 capas que combina tres tipos de bloques: 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante con ventana de 256 tokens y 6 capas de atención global. La atención usa GQA con 16 cabezas de consulta y 4 cabezas KV, con dimensión de cabeza 128. El vocabulario es de 128.000 tokens. Esta mezcla busca reducir el coste computacional de la atención en contextos largos manteniendo la capacidad de modelar dependencias globales.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card de esta cuantización tampoco incluye esos datos. La innovación destacable de esta publicación es el proceso de cuantización: oMLX oQ realiza un análisis de sensibilidad por capa y asigna precisión de forma diferenciada, elevando a 6 bits las proyecciones de atención (q/k/v/o), la compuerta, una proyección down de la FFN y los embeddings, y a 8 bits las compuertas de atención y una proyección k. El resultado son ~5,70 bits efectivos por peso con un tamaño de 1,23 GB.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento nativo mediante etiquetas think.
- Tool calling y function calling en formato XML, con soporte de búsqueda diferida de herramientas.
- Salidas estructuradas (structured output) para integración en pipelines que requieren JSON u otros formatos validables.
- Capacidades agénticas y razonamiento multi-paso, orientadas a flujos de agente local.
- Soporte multilingüe en 16 idiomas, incluidos el castellano, el árabe, el chino, el japonés, el coreano y el hindi.
- Manejo de contexto largo de hasta 256K tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Compatibilidad con servidores de inferencia que exponen una API estilo OpenAI (según la model card, a través del servidor oMLX).

## Casos de uso

- Asistente de atención al cliente en local: el modelo puede mantener conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite arrastrar historiales largos e información de productos sin truncar, todo ejecutado en el propio Mac sin enviar datos a terceros.
- Agente de escritorio con tool calling: gracias al soporte de function calling en XML y a la búsqueda diferida de herramientas, se puede integrar en un agente que consulte APIs locales, lea ficheros o ejecute comandos controlados desde una aplicación macOS.
- Generación de código y salidas estructuradas en pipelines: el modelo produce respuestas en formatos validables, lo que facilita su uso en scripts que necesitan JSON para alimentar herramientas de CI/CD o automatizaciones.
- Procesamiento de documentos largos en local: con 256K de contexto se pueden resumir o extraer información de contratos, informes o transcripciones extensas sin dividir el texto en fragmentos.
- Razonamiento asistido con modo think: en tareas de análisis o resolución de problemas matemáticos, el modo de pensamiento permite al modelo exponer su cadena de razonamiento antes de la respuesta final, útil en entornos educativos o de depuración.
- Aplicaciones multilingües en el ámbito hispanohablante: al cubrir castellano, portugués, francés, árabe y otros idiomas, sirve para traducción asistida o atención a usuarios de varias lenguas desde una única instancia local.
- Prototipado rápido en Apple Silicon: con 1,23 GB de pesos y ~174 tokens/s en un M5 Pro, es adecuado para iterar sobre prompts y flujos de agente en un portátil sin depender de GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una prueba de humo (smoke test): las cuatro variantes de cuantización respondieron correctamente a una comprobación matemática corta y generaron una llamada de herramienta `get_weather` válida en estilo OpenAI a través del servidor oMLX. No se ofrecen cifras de MMLU, HumanEval, GSM8K ni similares.

Los únicos datos de rendimiento disponibles son las velocidades de decodificación medidas por Uraion Labs en un Apple M5 Pro (64 GB), macOS 27, oMLX 0.7.3, 800 tokens generados y media de 2 ejecuciones:

| Cuantizacion | Bits base | Tamano | Velocidad de decodificacion |
|---|---|---|---|
| oQ8e | 8 bits | 1,84 GB | ~130 tok/s |
| oQ6e | 6 bits | 1,45 GB | ~152 tok/s |
| oQ5e (esta) | 5 bits | 1,23 GB | ~174 tok/s |
| oQ4e | 4 bits | 1,04 GB | ~203 tok/s |

## Requisitos de hardware

- VRAM o memoria unificada estimada: al menos 1,5-2 GB libres para cargar los pesos de 1,23 GB y el contexto; con contextos muy largos (decenas de miles de tokens) el consumo de KV cache crece de forma significativa.
- GPU recomendadas: Apple Silicon M1 a M5 con memoria unificada; la model card cita mediciones en un M5 Pro de 64 GB. No está pensado para GPUs NVIDIA ni AMD, ya que usa MLX y Metal.
- Cabe en cualquier Mac con Apple Silicon; no requiere GPU dedicada. En modelos con 8 GB de memoria unificada debería funcionar con contextos moderados.
- Opciones de despliegue: oMLX 0.7.3 (runtime recomendado) y mlx-vlm 0.7.11 o superior. El soporte en mlx-lm está todavía en desarrollo upstream. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ~174 tokens/s de decodificación en un M5 Pro con 800 tokens generados; no se dispone de datos de prefill ni de latencia en otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-MLX-oQ5e (esta ficha) | 1,73B | 262.144 | LFM Open v1.0 | MLX safetensors, Apple Silicon | Cuantización mixta 5/6/8 bits, ~174 tok/s en M5 Pro |
| LFM3-1.7B (base) | 1,73B | 262.144 | LFM Open v1.0 | Pesos originales en Hugging Face | Sin cuantizar; requiere más memoria |
| LFM3-1.7B-MLX-oQ8e | 1,73B | 262.144 | LFM Open v1.0 | MLX safetensors | Máxima calidad de la familia, 1,84 GB, ~130 tok/s |
| LFM3-1.7B-MLX-oQ4e | 1,73B | 262.144 | LFM Open v1.0 | MLX safetensors | La más pequeña y rápida, 1,04 GB, ~203 tok/s |

No se dispone en la información proporcionada de comparaciones con modelos de otros fabricantes (por ejemplo, alternativas de tamaño similar en el ecosistema MLX). Los datos de rendimiento cualitativo de las variantes oQ se limitan a la prueba de humo mencionada.

## Limitaciones y advertencias

- No se han publicado benchmarks formales; la evaluación se reduce a una prueba de humo de matemáticas y tool calling, por lo que el rendimiento real en tareas complejas es incierto.
- El modelo base puede presentar sesgos derivados de sus datos de entrenamiento, que no se detallan en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje de 1,7B; conviene validar salidas en producción, especialmente en tool calling y salidas estructuradas.
- El soporte en mlx-lm está en desarrollo upstream; usar otro runtime puede provocar fallos de carga. La model card recomienda oMLX o mlx-vlm 0.7.11+.
- La licencia LFM Open v1.0 puede imponer restricciones al uso comercial; es necesario revisar el fichero LICENSE antes de desplegar en producción.
- El modelo está optimizado para Apple Silicon y MLX; no es directamente portable a CUDA sin reconvertir los pesos.
- Aunque declara 16 idiomas, no se aportan métricas de calidad por idioma; el rendimiento en lenguas menos representadas puede ser inferior.
- El contexto de 256K es nominal; el consumo de memoria de la KV cache en contextos muy largos puede superar la memoria disponible en equipos con poca RAM unificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ5e
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Variante oQ8e: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ8e
- Variante oQ6e: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ6e
- Variante oQ4e: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ4e
- Uraion Labs: https://www.uraionlabs.com/
- Runtime oMLX: https://github.com/jundot/omlx
- Runtime mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Licencia: https://huggingface.co/UraionLabs/LFM3-1.7B-MLX-oQ5e/blob/main/LICENSE
