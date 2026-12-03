# NoemaAI-labs/gemma-4-E2B-it-QuantReady

## Resumen

Gemma 4 E2B-it QuantReady es una version del checkpoint instructivo multimodal `google/gemma-4-E2B-it` preparada por NoemaAI-labs con su metodo QuantReady. El objetivo no es cambiar el comportamiento del modelo en precision completa, sino hacer que sus pesos sean mas robustos frente a la cuantizacion posterior: al convertir el modelo a formatos de 8, 5, 4 o 3 bits, el resultado se mantiene mas cerca del modelo original que si se cuantizara directamente el checkpoint de Google. Segun la model card, la divergencia KL media geometrica baja un factor de 1,26× en 29 de 30 exportadores evaluados.

El modelo conserva la arquitectura, tamano, tokenizador, plantilla de chat y tipo de dato del original. Con 5.104.297.504 parametros reales en safetensors y un repo de 10,2 GB, se trata de un modelo multimodal de entrada imagen-texto y salida texto, pensado para despliegues con transformers y para ser cuantizado con llama.cpp, MLX, bitsandbytes o HQQ sin degradar tanto la fidelidad respecto al modelo de referencia.

Es relevante ahora porque la mayoria de despliegues reales de modelos abiertos pasan por cuantizacion, y la eleccion del checkpoint base condiciona la calidad final. QuantReady ofrece una alternativa al release de cuantizacion consciente de Google (`gemma-4-E2B-it-qat-q4_0-unquantized`), ganando en 21 de 30 exportadores y perdiendo en su formato objetivo Q4_0 y en algunos formatos de 2 y 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto a texto), arquitectura original de Gemma 4 E2B-it |
| Parametros totales | 5.104.297.504 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q8_0, Q5_K_M, Q4_K_M, Q3_K_M y formatos con importance matrix), MLX 4 y 3 bits, bitsandbytes NF4 y FP4 con y sin doble cuantizacion, HQQ 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `google/gemma-4-E2B-it`, sin modificaciones estructurales: mismo tamano, mismo tipo de dato, mismo tokenizador y misma plantilla de chat. QuantReady no reentrena el modelo ni altera su funcion en aritmetica exacta. Lo que hace es aprender reescalados por canal que se cancelan exactamente dentro de cada bloque transformer (entre las dos mitades de cada MLP con compuerta y entre cada capa de normalizacion y las proyecciones que la leen) y plegarlos en los pesos. El desplazamiento medido tras el plegado en bf16 es de 0,00044 nats por token respecto al original.

El efecto practico es que los pesos llenan de forma mas uniforme cada bloque de cuantizacion, de modo que los cuantizadores redondean con menos error. Los codificadores de vision y audio no se modifican. La evaluacion se realizo con 30 exportadores: 12 formatos planos de llama.cpp y 10 con importance matrix, bitsandbytes NF4 y FP4 con y sin doble cuantizacion, HQQ y MLX a 4 y 3 bits, comparando cada modelo cuantizado con el original cuantizado del mismo modo mediante divergencia KL (100 ventanas de 512 tokens de WikiText-2 para llama.cpp y FineWeb-Edu reservado para las librerias), con llama.cpp en el commit `19ff817f`. El metodo se describe en el informe tecnico como destilacion aleatorizada por formato con deriva cero (ZD-FRD).

## Capacidades

- Generacion de texto conversacional en modo instructivo, heredada del checkpoint `gemma-4-E2B-it`.
- Procesamiento de entrada imagen-texto a texto (pipeline `image-text-to-text`), con codificador de vision intacto.
- Capacidades de audio heredadas del modelo base, con codificador de audio sin modificar.
- Compatibilidad con endpoints y con el mismo codigo de carga que el modelo original, cambiando solo el identificador.
- Preparado para cuantizacion con llama.cpp, MLX, bitsandbytes y HQQ sin perdida adicional de fidelidad respecto al original.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en produccion con cuantizacion de 4 bits: usar los GGUF Q4_K_M del repo `gemma-4-E2B-it-QuantReady-GGUF` para servir el modelo en llama.cpp con una divergencia KL de 0,2655 nats por token frente al original, un 37 % menor que cuantizando el checkpoint de Google del mismo modo.
- Inferencia en hardware de consumo: la version MLX 4 bits reduce la divergencia a 0,3776 nats (1,55× mejor que el original cuantizado), lo que la hace adecuada para ejecucion local en equipos Apple Silicon con memoria unificada.
- Servido con vLLM o TGI en GPUs de datacenter: cargar los safetensors en bf16 y aplicar cuantizacion bitsandbytes NF4 en el momento del despliegue, con 0,3454 nats de divergencia (1,13× mejor), para entornos que requieren pesos completos en reposo.
- Integracion en pipelines de transformers existentes: al conservar arquitectura, tokenizador y plantilla de chat, basta con sustituir el identificador del modelo en el codigo que ya usa `google/gemma-4-E2B-it`, sin cambios en el preprocesado.
- Evaluacion comparativa de cuantizadores: el repo de GitHub de NoemaAI incluye el codigo de evaluacion y una herramienta que reconstruye el release desde el original y lo verifica contra estos pesos, util para validar pipelines de cuantizacion propios.
- Aplicaciones multimodales de imagen a texto en entornos con VRAM limitada: el codificador de vision se mantiene intacto, por lo que tareas de descripcion de imagenes o respuesta visual a preguntas conservan la calidad del original mientras el decodificador se sirve cuantizado.
- Fine-tuning posterior sobre pesos ya preparados: al mantener la funcion del original en precision completa, sirve como punto de partida para ajustes que luego se cuantizaran, reduciendo la deriva acumulada.

## Benchmarks y rendimiento

Divergencia KL de cada modelo cuantizado respecto al modelo original en precision completa (nats por token, menor es mejor):

| Cuantizacion | Original | QuantReady | Mejora |
|---|---:|---:|---|
| llama.cpp Q8_0 | 0,0080 | 0,0067 | 1,19× menor |
| llama.cpp Q5_K_M | 0,1113 | 0,0882 | 1,26× menor |
| llama.cpp Q4_K_M | 0,3646 | 0,2655 | 1,37× menor |
| llama.cpp Q3_K_M | 1,0455 | 0,7277 | 1,44× menor |
| MLX 4 bits | 0,5857 | 0,3776 | 1,55× menor |
| bitsandbytes NF4 | 0,3892 | 0,3454 | 1,13× menor |
| HQQ 4 bits | 0,4964 | 0,3726 | 1,33× menor |
| Media geometrica de 30 exportadores | no disponible | no disponible | 1,26× menor |

Frente al release de cuantizacion consciente de Google (`gemma-4-E2B-it-qat-q4_0-unquantized`), los archivos de QuantReady estan mas cerca del original en 21 de 30 exportadores (1,37× en media geometrica), incluidos Q8_0, Q5_K_M, Q4_K_M y todos los formatos con importance matrix. El release de Google gana en su formato objetivo Q4_0, en algunos formatos de 2 y 3 bits, en bitsandbytes FP4 y en HQQ. Las ganancias son menores en los formatos con importance matrix de llama.cpp (1,16× en media geometrica), cuya calibracion ya captura parte del efecto. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 10,2 GB solo para pesos, mas overhead de activaciones y KV cache; el repo ocupa 10,2 GB.
- VRAM estimada en Q8_0: en torno a 5,4 GB de pesos.
- VRAM estimada en Q4_K_M: en torno a 3 GB de pesos, con margen adicional para contexto y cache.
- GPU de datacenter recomendadas: A100, H100 o L40S para servir en bf16 con vLLM o TGI.
- GPU de consumo: cabe en tarjetas con 8 GB o mas en cuantizaciones de 4 bits; en 8 bits requiere al menos 8-10 GB.
- Despliegue: transformers con safetensors, llama.cpp con los GGUF del repo hermano, MLX para Apple Silicon, bitsandbytes y HQQ para cuantizacion en carga. Compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque de cuantizacion | Disponibilidad |
|---|---|---|---|---|---|
| NoemaAI-labs/gemma-4-E2B-it-QuantReady | 5.104.297.504 | no disponible | Apache 2.0 | Preparacion para cuantizacion (ZD-FRD), 1,26× menor KL en media geometrica | Hugging Face, GGUF en repo separado |
| google/gemma-4-E2B-it | no disponible | no disponible | Apache 2.0 | Sin preparacion especifica | Hugging Face |
| google/gemma-4-E2B-it-qat-q4_0-unquantized | no disponible | no disponible | Apache 2.0 | Cuantizacion consciente del entrenamiento, objetivo Q4_0 | Hugging Face |

## Limitaciones y advertencias

- El modelo no cambia su comportamiento en precision completa; los sesgos, alucinaciones y limitaciones de conocimiento son los del checkpoint `google/gemma-4-E2B-it`, no evaluados en la informacion disponible.
- Las ganancias de QuantReady dependen del exportador: son menores en formatos con importance matrix de llama.cpp y el modelo pierde frente al release QAT de Google en Q4_0, algunos formatos de 2 y 3 bits, bitsandbytes FP4 y HQQ.
- La evaluacion se limita a divergencia KL sobre WikiText-2 y FineWeb-Edu; no se aportan metricas de tareas downstream, por lo que la mejora en calidad percibida no esta cuantificada.
- Los codificadores de vision y audio no se modifican, de modo que la preparacion solo afecta al decodificador de texto.
- Idiomas soportados no documentados en la ficha; conviene verificar el comportamiento multilingue contra el modelo base antes de produccion.
- Longitud de contexto no documentada; para conversaciones de contexto largo debe consultarse la model card de `google/gemma-4-E2B-it`.
- Licencia Apache 2.0, igual que el original, sin restricciones adicionales conocidas para uso comercial.
- El modelo tiene 43 descargas y 0 likes en el momento de la consulta; es un release reciente (creado el 28 de noviembre de 2026) con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoemaAI-labs/gemma-4-E2B-it-QuantReady
- GGUF preparados: https://huggingface.co/NoemaAI-labs/gemma-4-E2B-it-QuantReady-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Release QAT de Google: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Informe tecnico: https://doi.org/10.5281/zenodo.24665150
- Codigo y evaluacion: https://github.com/noemaai-labs/quantready
