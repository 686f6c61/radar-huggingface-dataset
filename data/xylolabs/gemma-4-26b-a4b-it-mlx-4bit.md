# Xylolabs/gemma-4-26B-A4B-it-MLX-4bit

## Resumen

Gemma-4-26B-A4B-it-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo google/gemma-4-26B-A4B-it, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base es la variante instruct de la familia Gemma 4 de Google, con una arquitectura de mezcla de expertos (el sufijo A4B indica aproximadamente 4 mil millones de parámetros activos por token sobre un total de 26 mil millones), lo que permite un equilibrio entre capacidad y coste de cómputo en inferencia.

El artefacto resuelve un problema práctico: ejecutar un modelo de 26B con contexto extendido en equipos Mac con memoria unificada, sin necesidad de GPUs dedicadas. Xylolabs elimina la torre de visión del modelo original y convierte únicamente los pesos de texto a MLX cuantizado a 4 bits, reduciendo el tamaño del repositorio a 14,5 GB.

Su relevancia actual radica en que ofrece una alternativa ligera y de licencia Apache 2.0 para despliegue local en Apple Silicon, con métricas de degradación publicadas (divergencia KL y acuerdo top-1 frente a BF16 GGUF de llama.cpp) que permiten evaluar el coste de precisión de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, según el modelo base gemma-4-26B-A4B-it; pesos de texto en MLX |
| Parametros totales | 26B (según nomenclatura del modelo base; recuento no verificado por el autor de la ficha) |
| Parametros activos | Aproximadamente 4B (sufijo A4B del modelo base) |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (MLX); existe variante 8 bits publicada por el mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`mlx-lm`), sin torre de visión |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it emplea una arquitectura de mezcla de expertos con aproximadamente 26 mil millones de parámetros totales y alrededor de 4 mil millones activos por token, lo que reduce el coste computacional por paso de decodificación frente a un modelo denso del mismo tamaño. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO; esa información corresponde al modelo original de Google y no se reproduce aquí.

La innovación de esta publicación es puramente de compresión y portabilidad: Xylolabs convierte los pesos de texto a MLX y los cuantiza a 4 bits, excluyendo explícitamente la torre de visión. El autor publica métricas de fidelidad frente a una referencia BF16 en formato GGUF de llama.cpp sobre texto con plantilla de chat: divergencia KL de 0,076783 y acuerdo top-1 del 90,14 % para la variante de 4 bits (14,47 GB), frente a KL de 0,005099 y top-1 del 97,603 % para la variante de 8 bits (26,81 GB). No se documentan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional y en formato instruct, según el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y respuesta multi-turno gracias a la ventana de contexto de 32K indicada en la model card.
- Procesamiento exclusivamente de texto: la torre de visión del modelo base ha sido eliminada en esta conversión, por lo que no admite imágenes.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no enumera idiomas.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: desplegar el modelo con `mlx-lm` en un equipo Apple Silicon con 128 GB o más de memoria unificada para mantener conversaciones multi-turno con contexto de hasta 32K tokens, sin depender de servicios en la nube.
- Procesamiento de documentos largos en local: analizar contratos, informes o transcripciones que quepan en la ventana de 32K, aprovechando la cuantización de 4 bits para que el modelo quepa en memoria unificada.
- Prototipado de aplicaciones de texto en desarrollo: usar el modelo como backend de pruebas en un portátil Mac antes de migrar a una GPU dedicada o a la versión de 8 bits si se requiere mayor fidelidad.
- Generación y resumen de contenido editorial: redactar borradores, resumir artículos o reescribir textos con un modelo de 26B en local, manteniendo los datos fuera de terceros.
- Evaluación comparativa de cuantizaciones: emplear esta variante de 4 bits junto a la de 8 bits del mismo autor para medir el impacto de la compresión en tareas concretas, usando las métricas KL y top-1 publicadas como referencia.
- Investigación sobre eficiencia de MoE en hardware de consumo: estudiar el comportamiento de un modelo con 4B de parámetros activos cuantizado a 4 bits en Apple Silicon, midiendo latencia y calidad en cargas reales.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente a una referencia BF16 GGUF de llama.cpp sobre texto con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | MLX 4-bit | MLX 8-bit |
|---|---:|---:|
| Tamano | 14,47 GB | 26,81 GB |
| Divergencia KL | 0,076783 | 0,005099 |
| Acuerdo top-1 | 90,14 % | 97,603 % |

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 14,5 GB, por lo que se necesita al menos esa cantidad de memoria unificada más el espacio para el contexto y el runtime de MLX.
- Hardware objetivo: Apple Silicon con memoria unificada. La model card indica explícitamente 128 GB, 256 GB y 512 GB como configuraciones compatibles con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX está pensado para Apple Silicon y no se documenta soporte en CUDA.
- Despliegue: `mlx-lm` versión 0.32.2, con el comando `mlx_lm.generate`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI con estos pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-MLX-4bit | 26B totales / ~4B activos | 32K | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-26B-A4B-it-MLX-8bit | 26B totales / ~4B activos | 32K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | No disponible | Pesos originales | Apache 2.0 (según esta ficha) | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de otros autores.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce degradación medible: acuerdo top-1 del 90,14 % y KL de 0,076783 frente a BF16, lo que puede afectar a tareas sensibles a la precisión.
- La torre de visión ha sido eliminada: el modelo no procesa imágenes aunque el modelo base pudiera hacerlo.
- Solo funciona con `mlx-lm` en Apple Silicon; no es portable a CUDA ni a otros runtimes sin conversión adicional.
- La model card no especifica idiomas soportados, sesgos conocidos ni tasas de alucinación; estos riesgos deben evaluarse sobre el modelo base de Google.
- El recuento de parámetros no está verificado por el autor de esta ficha; el tamaño de 26B procede de la nomenclatura del modelo base.
- Aunque la licencia declarada es Apache 2.0, conviene revisar los términos del modelo original de Google antes de un uso comercial en producción.
- El modelo tiene pocas descargas (282) y ningún like en el momento de la consulta, lo que limita la evidencia comunitaria sobre su comportamiento en producción.

## Enlaces

- [Xylolabs/gemma-4-26B-A4B-it-MLX-4bit en Hugging Face](https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit)
- [Modelo base google/gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it)
- [Variante de 8 bits del mismo autor](https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit)
- [BENCHMARKS.md del repositorio](./BENCHMARKS.md)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
