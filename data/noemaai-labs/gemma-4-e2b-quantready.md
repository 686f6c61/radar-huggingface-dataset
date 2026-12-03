# NoemaAI-labs/gemma-4-E2B-QuantReady

## Resumen

Gemma 4 E2B QuantReady es una versión preparada para cuantización del modelo multimodal `google/gemma-4-E2B`, publicada por NoemaAI-labs. No es un fine-tune en el sentido habitual: en precisión completa computa exactamente la misma función que el modelo original, pero sus pesos están reorganizados para que los cuantizadores (llama.cpp, bitsandbytes, HQQ, MLX) redondeen con menos error. El resultado es que, tras cuantizar, la divergencia KL respecto al modelo original en precisión completa cae de media un factor de 1,47× en 30 exportadores distintos.

El modelo base es un transformer multimodal de tipo image-text-to-text con 5.104.297.504 parámetros reales en safetensors (etiquetado comercialmente como "E2B" por Google). Incluye codificadores de visión y audio que, según la model card, permanecen inalterados en esta preparación. El repositorio pesa 10,2 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es práctica: resuelve el problema de la pérdida de calidad al cuantizar para despliegue en producción. En lugar de elegir entre un checkpoint en bf16 (caro en VRAM) o una cuantización agresiva (con deriva respecto al original), este checkpoint permite obtener cuantizaciones Q4_K_M, NF4 o 4-bit MLX más fieles sin cambiar arquitectura, tokenizer ni plantilla de chat. La metodología subyacente (ZD-FRD, "zero-drift format-randomized distillation") está documentada en un informe técnico con DOI propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base google/gemma-4-E2B |
| Parametros totales | 5.104.297.504 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | llama.cpp (Q8_0, Q5_K_M, Q4_K_M, Q3_K_M y formatos con imatrix), bitsandbytes NF4 y FP4, HQQ 4-bit y 3-bit, MLX 4-bit y 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en repo separado |

## Arquitectura y entrenamiento

La arquitectura es la del modelo original `google/gemma-4-E2B`: un transformer multimodal con codificador de visión y codificador de audio, tokenizer y plantilla de chat propios. QuantReady no altera ninguno de estos componentes; se carga con el mismo código que el original cambiando únicamente el identificador del modelo. El pipeline declarado es image-text-to-text.

La innovación está en la preparación de pesos. QuantReady aprende reescalados por canal que se cancelan exactamente dentro de cada bloque transformer (entre las dos mitades de cada MLP con gating y entre cada capa de normalización y las proyecciones que la leen) y los pliega en los pesos. En aritmética exacta la función no cambia; tras el plegado en bf16 la deriva medida respecto al original es de 0,00008 nats por token. Lo que cambia es la uniformidad con la que los pesos llenan cada bloque de cuantización, de modo que el redondeo introduce menos error. La evaluación se hizo con 30 exportadores (12 formatos llama.cpp simples, 10 con importance matrix, bitsandbytes NF4 y FP4 con y sin doble cuantización, HQQ y MLX a 4 y 3 bits), midiendo divergencia KL frente al modelo original en precisión completa sobre 100 ventanas de 512 tokens de WikiText-2 (llama.cpp) y FineWeb-Edu reservado (resto de librerías), con llama.cpp en el commit `19ff817f`. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Gemma 4 E2B.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y tareas que requieren cruzar contenido visual con instrucciones textuales.
- Procesamiento de audio, ya que la model card menciona un codificador de audio entre los componentes inalterados.
- Cuantización fiel: mantiene la función del original en bf16 y reduce la deriva respecto al original en todos los formatos evaluados.
- Compatibilidad directa con el ecosistema transformers, llama.cpp, bitsandbytes, HQQ y MLX sin cambios de código más allá del identificador del modelo.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en producción con cuantización agresiva: al cuantizar a Q4_K_M con llama.cpp, la divergencia KL respecto al original es de 0,0657 nats/token frente a 0,1053 del original cuantizado igual, lo que permite servir el modelo en menos VRAM manteniendo más fidelidad en las respuestas.
- Inferencia en GPU de consumo con bitsandbytes NF4: la reducción de KL de 0,1229 a 0,0855 hace viable cargar el modelo en 4 bits en una RTX 4090 o similar para prototipos de visión-lenguaje sin degradar tanto la calidad.
- Servicio de atención al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto con texto y responder en el mismo hilo, usando la plantilla de chat original sin adaptaciones.
- Pipelines de análisis documental con imágenes: extracción de información de facturas, tickets o formularios escaneados combinando el codificador de visión con generación de texto estructurado.
- Evaluación comparativa de cuantizadores: el repositorio incluye un tool que reconstruye la release desde el original y verifica los pesos, útil para equipos que quieran reproducir las métricas de KL antes de adoptar un formato.
- Distribución de modelos en entornos con VRAM limitada: los GGUF ya preparados en el repo `gemma-4-E2B-QuantReady-GGUF` permiten desplegar con Ollama o llama.cpp sin pasar por el proceso de cuantización.
- Investigación sobre fidelidad de cuantización: el informe técnico y el código de evaluación permiten extender el método a otros checkpoints o comparar el impacto de imatrix frente a formatos simples.

## Benchmarks y rendimiento

Divergencia KL de cada modelo cuantizado respecto al original en precisión completa (nats por token, menor es mejor):

| Cuantizacion | Original | QuantReady | Mejora |
|---|---:|---:|---|
| llama.cpp Q8_0 | 0,0018 | 0,0011 | 1,57× menor |
| llama.cpp Q5_K_M | 0,0282 | 0,0198 | 1,42× menor |
| llama.cpp Q4_K_M | 0,1053 | 0,0657 | 1,60× menor |
| llama.cpp Q3_K_M | 0,4107 | 0,2135 | 1,92× menor |
| MLX 4-bit | 0,2030 | 0,1525 | 1,33× menor |
| bitsandbytes NF4 | 0,1229 | 0,0855 | 1,44× menor |
| HQQ 4-bit | 0,1398 | 0,0988 | 1,41× menor |
| Media geométrica de los 30 exportadores | — | — | 1,47× menor |

En los formatos con importance matrix de llama.cpp la mejora baja a 1,21× en media geométrica, porque la calibración de imatrix ya captura parte del efecto. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo principal en safetensors pesa 10,2 GB, lo que corresponde a unos 10-11 GB en bf16 para los 5,1 mil millones de parámetros. En Q8_0 cabría en torno a 5-6 GB, en Q4_K_M alrededor de 3-4 GB y en 3-bit por debajo de 3 GB (estimaciones a partir del recuento de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para bf16 con lote grande; RTX 4090, RTX 3090 o RTX 4080 para cuantizaciones de 4 bits con margen.
- GPU de consumo: sí cabe en tarjetas de 8 GB o más con cuantización Q4_K_M o NF4, y en 6 GB con formatos de 3 bits.
- Opciones de despliegue: transformers (checkpoint safetensors), llama.cpp y Ollama (GGUF del repo hermano), bitsandbytes, HQQ y MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| NoemaAI-labs/gemma-4-E2B-QuantReady | 5,10 B | no disponible | Apache 2.0 | Preparado para cuantización, multimodal |
| google/gemma-4-E2B | no disponible en la información | no disponible | Apache 2.0 | Modelo base multimodal original |
| Otras preparaciones QuantReady de NoemaAI-labs | no disponible | no disponible | Apache 2.0 | Mismo método sobre otros checkpoints |

La comparación más directa es con el propio modelo base: misma arquitectura, mismo tamaño, mismo tokenizer y misma licencia, con la única diferencia de que QuantReady reduce la divergencia tras cuantizar entre 1,21× y 1,92× según el formato. Frente a alternativas de otros autores no se dispone de datos en la información proporcionada.

## Limitaciones y advertencias

- No es un fine-tune de comportamiento: no mejora las capacidades del modelo base, solo la fidelidad tras cuantización. Cualquier limitación del original en razonamiento, idiomas o alucinación se mantiene.
- Los codificadores de visión y audio no se modifican, por lo que los beneficios de QuantReady se concentran en las capas de texto.
- La mejora es menor con formatos imatrix de llama.cpp (1,21× de media geométrica), así que el método no sustituye a una buena calibración.
- El autor no documenta sesgos conocidos ni tasas de alucinación del modelo base en esta ficha.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que dificulta planificar despliegues multilingües o de contexto largo.
- El modelo tiene 42 descargas y 0 likes en el momento de la consulta: es una release reciente y poco validada por la comunidad.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base de Google antes de uso comercial, ya que la model card remite a la licencia del original.
- Las cifras de KL proceden del propio autor; no se han replicado de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoemaAI-labs/gemma-4-E2B-QuantReady
- GGUF preparados: https://huggingface.co/NoemaAI-labs/gemma-4-E2B-QuantReady-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Informe técnico: https://doi.org/10.5281/zenodo.24665150
- Código y evaluación: https://github.com/noemaai-labs/quantready
