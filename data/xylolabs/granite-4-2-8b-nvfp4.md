# Xylolabs/granite-4.2-8b-NVFP4

## Resumen

Granite-4.2-8b-NVFP4 es una cuantizacion de pesos en formato NVFP4 (4 bits) del modelo ibm-granite/granite-4.2-8b, publicada por Xylolabs. El modelo base es un transformer decoder-only denso de 8.000 millones de parametros desarrollado por el Granite Team de IBM, con soporte nativo de razonamiento mediante etiquetas think y una ventana de contexto de 128K tokens ampliable a 512K. El problema que resuelve esta variante es el despliegue eficiente en memoria: mantiene los 280 bloques de atencion y MLP en pesos de 4 bits con activaciones en BF16, reduciendo el peso del repositorio a 6,13 GB frente al BF16 original.

La relevancia de esta publicacion reside en que ofrece una alternativa de cuantizacion con menor divergencia KL respecto al modelo original que la version NVFP4 oficial de IBM: 0,06656 de KL medio y 90,32 % de acuerdo top-1 frente a 0,123-0,236 de la variante de IBM. Se sirve en vLLM con `--quantization modelopt_fp4`, lo que permite ejecutarlo en una sola GPU NVIDIA DGX Spark. El modelo base esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones.

La capacitor de procesamiento de lenguaje natural resonante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GraniteForCausalLM) |
| Parametros totales | 8B (base); no disponible el recuento verificado de la variante cuantizada |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K nativo, extension a 512K |
| Tipos de cuantizacion | NVFP4 (W4A16: pesos de 4 bits, activaciones de 16 bits) en 280 capas de atencion y MLP; embeddings y capa de salida en BF16 |
| Idiomas soportados | Ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino (otros pueden funcionar sin validar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 8B parametros derivado de Granite-4.1-8B-Base, con modo de razonamiento integrado (etiquetas think) y tres modos de operacion: pensamiento completo (por defecto), sin pensamiento y esfuerzo bajo. La cuantizacion de Xylolabs aplica pesos de 4 bits a las 280 capas de atencion y MLP mediante ModelOpt, dejando los embeddings y la capa de salida en BF16 (configuracion W4A16). No se informa del numero de tokens de entrenamiento, composicion del dataset ni del proceso de alineacion (RLHF/DPO) del modelo base en la informacion disponible.

La innovacion tecnica destacable de esta variante es la decision de no cuantizar las activaciones. Xylolabs probo tambien una version con activaciones de 4 bits, cuyo resultado fue peor (perplexity de 25,88 en WikiText-2 y 9,04 en texto held-out, frente a 25,03 y 8,82 en la version W4A16), por lo que publica unicamente el fichero de pesos. El modelo se sirve en vLLM 0.34.0 y superiores con el backend `modelopt_fp4`. El aviso de la model card indica que las activaciones de 4 bits pueden ser mas rapidas en GPU Blackwell, pero no se han comparado tiempos de ejecucion en la informacion disponible.

## Capacidades

- Generacion de texto en modo conversacional y base.
- Razonamiento en cadena de pensamiento con etiquetas think, con tres modos: pensamiento completo, sin pensamiento y esfuerzo bajo.
- Generacion de codigo y resolucion de problemas matematicos y logicos de varios pasos.
- Soporte de tool calling y function calling, orientado a flujos agenticos.
- Capacidades multilingues en 12 idiomas validados.
- Ventana de contexto larga de 128K tokens, ampliable a 512K.
- Adecuado para dialogos multi-turno y tareas de seguimiento de instrucciones en entorno empresarial.
- Servible directamente con transformers y con vLLM mediante el backend `modelopt_fp4`.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 128K tokens de contexto, lo que permite mantener historicos largos de cliente y documentacion de producto en la misma ventana sin truncar.
- Generacion de codigo en produccion: su soporte de tool calling y razonamiento por pasos permite integrarlo en pipelines de CI/CD para revision automatica de cambios, generacion de pruebas y analisis de errores de compilacion.
- Agentes autonomos multi-paso: el modo de razonamiento integrado (etiquetas think) y el tool calling son adecuados para orquestar tareas que requieren planificacion, llamadas a herramientas y verificacion de resultados.
- Asistentes de analisis documental en contexto largo: con 128K tokens puede procesar contratos, informes tecnicos o expedientes completos y responder preguntas sobre ellos con trazabilidad dentro de una sola invocacion.
- Despliegue en infraestructura con VRAM limitada: al ocupar 6,13 GB en pesos, permite servir un modelo de 8B en una sola GPU de gama profesional o de consumo con suficiente memoria, reduciendo coste frente a una version BF16.
- Clasificacion y extraccion de informacion multilingue: los 12 idiomas validados permiten usarlo en pipelines de enriquecimiento de datos para clientes con contenido en espanol, frances, aleman, portugues o japones, entre otros.
- Razonamiento matematico y analisis financiero: el modo de pensamiento por defecto mejora la resolucion de problemas de varios pasos; con el modo sin pensamiento se puede reducir latencia en consultas simples.

## Benchmarks y rendimiento

Los datos publicados corresponden a la divergencia KL y el acuerdo top-1 frente al modelo BF16 en 80 ventanas de WikiText-2, 39 de chat y 40 ventanas held-out de 512 tokens.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 6,13 GB | 0,07828 | 0,05617 | 0,06523 | 0,06656 | 90,32 % | 7/7 |
| IBM granite-4.2-8b-nvfp4 | no disponible | no disponible | no disponible | no disponible | 0,236 (o 0,123 solo pesos) | no disponible | no disponible |

| Modelo servido en vLLM | Redondeo | Perplexity WikiText-2 | Perplexity held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 25,03 | 8,82 |
| BF16, NVIDIA DGX Spark | - | 24,68 | 8,78 |

Las mediciones de perplexity se hicieron en vLLM 0.35.0rc1.dev1031 sobre 16 ventanas de 512 tokens por texto. La version de Xylolabs con activaciones de 4 bits obtuvo 25,88 y 9,04 en esa misma prueba y no se publica. La variante NVFP4 de IBM tiene menor perplexity en WikiText-2 (24,72) y mayor en texto held-out (9,52) servida en vLLM. El recuento de "respuestas" se refiere a siete preguntas cortas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el repositorio ocupa 6,13 GB de pesos; con overhead de cache KV y activaciones en BF16 se debe prever una GPU con al menos 8 GB de VRAM y margen para contexto largo, que crece con la longitud de la ventana (128K tokens exigen bastante cache KV).
- GPU validadas: una NVIDIA DGX Spark inicia el servidor con `--gpu-memory-utilization 0.8` en vLLM 0.34.0.
- GPU consumer: es plausible en tarjetas de 8-16 GB con margen, pero el modelo no aporta pruebas en consumer GPU en la informacion disponible; las activaciones de 4 bits podrian ser mas rapidas en GPUs Blackwell segun la model card, aunque no se han comparado tiempos.
- Opciones de despliegue: vLLM 0.34.0 o superior con `vllm serve Xylolabs/granite-4.2-8b-NVFP4 --quantization modelopt_fp4 --gpu-memory-utilization 0.8`; tambien transformers con safetensors. No consta soporte de llama.cpp ni GGUF para este formato NVFP4.
- Latencia y throughput: no disponibles; la model card indica explicitamente que no se compararon velocidades frente a la variante de activaciones de 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KL medio / rendimiento | Licencia | Cuantizacion |
|---|---|---:|---|---|---|
| Xylolabs/granite-4.2-8b-NVFP4 | 8B | 128K (512K) | KL medio 0,06656; top-1 90,32 % | Apache 2.0 | NVFP4 W4A16 |
| ibm-granite/granite-4.2-8b-nvfp4 | 8B | 128K (512K) | KL medio 0,236 (0,123 solo pesos); perplexity WikiText-2 24,72, held-out 9,52 | Apache 2.0 | NVFP4 con activaciones de 4 bits |
| ibm-granite/granite-4.2-8b (BF16) | 8B | 128K (512K) | Referencia BF16: perplexity 24,68 y 8,78 | Apache 2.0 | BF16 |

No se han publicado comparativas con modelos de otros proveedores en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al BF16: 0,06656 de KL medio y 90,32 % de acuerdo top-1; no es una copia exacta del modelo original.
- Riesgo de alucinacion inherente a los modelos de generacion de texto; el modo de razonamiento no elimina los errores factuales y puede aumentarlos si la traza de pensamiento contiene premisas incorrectas.
- Los idiomas no listados pueden funcionar, pero no han sido validados; el rendimiento fuera de los 12 idiomas soportados es incierto.
- La ventana de 512K requiere extension de contexto y, por tanto, configuracion adicional y mucha memoria de cache KV; el valor nativo es 128K.
- El soporte de despliegue verificado es vLLM con backend `modelopt_fp4` y transformers; no consta compatibilidad con llama.cpp ni vLLM en versiones anteriores a 0.34.0.
- Las activaciones de 4 bits pueden mejorar el rendimiento en GPUs Blackwell, pero no se han comparado velocidades; la decision de Xylolabs de publicar solo pesos no garantiza el mejor rendimiento en todos los aceleradores.
- El repositorio tiene cero descargas y cero likes y fue creado el 27 de diciembre de 2026; el soporte y mantenimiento por parte del autor no estan contrastados.
- Aunque la licencia Apache 2.0 permite uso comercial, la model card no incluye una evaluacion de seguridad o sesgos; habria que realizarla antes de ponerlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-NVFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Variante NVFP4 oficial de IBM: https://huggingface.co/ibm-granite/granite-4.2-8b-nvfp4
- Base del modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Coleccion Granite 4.2: https://huggingface.co/collections/ibm-granite/granite-42-language-models
- Blog tecnico de Granite 4.2: https://huggingface.co/blog/ibm-granite/granite-4-2
- Repositorio GitHub de Granite 4.2: https://github.com/ibm-granite/granite-4.2-language-models
- Repositorio del toolkit de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks de la cuantizacion: https://huggingface.co/Xylolabs/granite-4.2-8b-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/granite-4.2-8b-NVFP4/blob/main/accuracy-by-size.csv
