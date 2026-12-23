# rw88/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-NVFP4-GPTQ-DFlash2-Basalt

## Resumen

Muse Glimmer 1.5 30B · Fable 5.1 Coder Distill · Basalt es una conversión comunitaria cuantizada del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario rw88 en Hugging Face. El modelo parte de los pesos BF16 originales, a los que se fusionó un adaptador LoRA de rango 16 orientado a generación de código (Fable 5.1 Coder Distill) y sobre los que se aplicó una calibración GPTQ con cuantización NVFP4 usando un millón de tokens del dataset FABLE-5.2-MAX-DATABASE.

El resultado es un único archivo `.basalt` de 19,31 GB que empaqueta pesos NVFP4, la torre de visión y un drafter DFlash 2 integrado para decodificación especulativa, además del tokenizador. Está pensado para ejecutarse en una sola GPU consumer de gama alta (RTX 5090 con 32 GB de VRAM) mediante el runtime Basalt, que expone un endpoint compatible con la API de OpenAI.

Su relevancia radica en combinar tres elementos poco habituales en un solo artefacto de 30B: cuantización de 4 bits nativa para Blackwell (NVFP4), capacidades multimodales imagen-texto y decodificación especulativa integrada que, según el autor, multiplica por 3,63 el throughput mediano de generación en la RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con drafter DFlash 2 integrado; arquitectura interna detallada no disponible |
| Parametros totales | 30B (según nombre del modelo base; desglose exacto no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens en la configuración de prueba documentada; máximo soportado no disponible |
| Tipos de cuantizacion | NVFP4 (pesos y KV cache), GPTQ con escalas por bloque de 16 pesos; visión en mezcla MXFP8/NVFP4/BF16 |
| Idiomas soportados | No disponibles (la calibración usó muestras etiquetadas como inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (archivo único de 19,31 GB con tokenizador incluido); incompatible con loaders GGUF |

## Arquitectura y entrenamiento

El modelo es una derivación cuantizada del Muse Glimmer 1.5 30B de Meta. El proceso de construcción documentado tiene tres pasos: primero se fusionó el adaptador LoRA de rango 16 Fable 5.1 Coder Distill (autor verycoololiver) en los pesos BF16 originales, acumulando 416 actualizaciones en FP32 antes de almacenar en BF16. Después se calibró cada una de las ocho proyecciones densas de texto por capa con GPTQ, usando segundos momentos de entrada en bloques independientes de 128 columnas, amortiguación del 1 % y retroalimentación de error de GPTQ; NVFP4 emplea una escala de bloque por cada 16 pesos. La torre de visión mantiene una mezcla de MXFP8, NVFP4 y BF16.

La calibración empleó 1.000 secuencias de 1.000 tokens (semilla 42) procedentes de FABLE-5.2-MAX-DATABASE, con la siguiente composición: 500.000 tokens de generación de código, 200.000 de tool calling, 150.000 de SQL y salida estructurada y 150.000 de matemáticas y lógica. Las muestras en inglés se filtraron por licencia de fila (MIT, Apache-2.0 o CC0-1.0) y provienen de fuentes como Magicoder, Glaive, Hermes, Gretel, Orca Math, MetaMathQA y GSM8K. Como innovación destacable, el archivo incorpora el asistente DFlash 2 de Meta (125 tensores del drafter) para decodificación especulativa con ventana de verificación configurable.

## Capacidades

- Generación de texto y razonamiento en inglés (evaluado con GSM8K y HumanEval).
- Generación de código: HumanEval pass@1 del 98,17 % y HumanEval+ del 91,46 % en las pruebas locales del autor.
- Matemáticas y lógica: GSM8K con un 97,04 % de acierto en el split de test principal.
- Tool calling / function calling: BFCL v3 Simple con un 94,24 % en verificación local de argumentos; 6 de 6 llamadas simuladas superadas en las pruebas smoke.
- Capacidades multimodales imagen-texto: pipeline `image-text-to-text`, con torre de visión cuantizada; 1 de 12 tareas smoke incluyó una imagen.
- Modo de razonamiento configurable mediante el parámetro `--reasoning-effort` (bajo/medio); la model card menciona etiquetas think internas.
- Decodificación especulativa con DFlash 2 (ventana de verificación 16), con 3,63× de mejora en throughput mediano.
- Soporte multilingüe: no disponible; no se documentan idiomas más allá del inglés.

## Casos de uso

- Asistente de programación local: el modelo está afinado para generación de código (500.000 tokens de calibración en esta categoría) y alcanza un 98,17 % en HumanEval pass@1, por lo que es adecuado como copiloto de código en estaciones de trabajo con una RTX 5090.
- Agentes con tool calling: el 94,24 % en BFCL v3 Simple y las 6 de 6 llamadas simuladas superadas permiten integrarlo en flujos de agentes que invocan funciones externas mediante el endpoint compatible con OpenAI en `http://127.0.0.1:18192/v1`.
- Generación de SQL y salida estructurada: la calibración incluyó 150.000 tokens de SQL y salida estructurada, lo que lo hace apto para pipelines que convierten lenguaje natural en consultas o JSON validables.
- Resolución de problemas matemáticos: con un 97,04 % en GSM8K, puede usarse en tutores o validadores de razonamiento aritmético en entornos educativos o de análisis.
- Procesamiento de documentos con imagen: al ser un modelo image-text-to-text, puede extraer información de capturas de pantalla, diagramas o formularios escaneados y responder preguntas sobre ellos.
- Inferencia de baja latencia en un solo equipo: la decodificación especulativa DFlash 2 eleva el throughput mediano de 100,3 a 364,1 tokens/s en la RTX 5090, lo que permite servir aplicaciones interactivas con un solo usuario concurrente.
- Despliegue en entornos con restricciones de memoria: el archivo único de 19,31 GB con KV cache NVFP4 (16,5-18,4 GB de VRAM pico medidos) encaja en GPUs de 24-32 GB, útil para prototipado local sin infraestructura de centro de datos.

## Benchmarks y rendimiento

| Evaluación en inglés | Correctas | Puntuación |
|---|---:|---:|
| HumanEval pass@1 | 161 / 164 | 98,17 % |
| HumanEval+ pass@1 | 150 / 164 | 91,46 % |
| BFCL v3 Simple (comprobación local de argumentos) | 376 / 399 | 94,24 % |
| GSM8K test principal | 1.280 / 1.319 | 97,04 % |

| Decodificación especulativa | Tokens/s medianos | VRAM pico del motor |
|---|---:|---:|
| Desactivada | 100,3 | 16.534 MiB |
| DFlash 2, ventana 16 | 364,1 | 18.412 MiB |

Condiciones: una sola petición concurrente, un calentamiento y cinco prompts cortos de código por configuración, 512 tokens generados, decodificación greedy, contexto de 4.096, KV cache NVFP4. Las tasas cuentan tokens de finalización divididos por el tiempo total de la petición HTTP. Son resultados locales del autor, no envíos oficiales a leaderboards. No hay datos comparativos con modelos similares publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16,5-18,4 GB de pico medido en la RTX 5090 para el motor Basalt, más memoria adicional para contexto y asignaciones del runtime.
- GPU recomendadas: RTX 5090 de 32 GB (hardware de prueba documentado); requiere soporte Blackwell para NVFP4. Otras GPU no están documentadas.
- Cabe en GPU consumer: sí, en RTX 5090; en GPU de 24 GB no está verificado porque el pico medido supera los 18 GB sin contar el contexto completo.
- Opciones de despliegue: exclusivamente Basalt (`basalt serve`, con flag `--vision dynamic`, `--kv nvfp4`, `--spec 16`); los loaders GGUF son incompatibles. vLLM, llama.cpp, Ollama y TGI no están soportados según la model card.
- Latencia y throughput: 100,3 tokens/s medianos sin especulación y 364,1 tokens/s con DFlash 2 ventana 16 en la RTX 5090, con una sola petición concurrente y 512 tokens generados.

## Comparativa con modelos similares

No hay datos de modelos comparables en la información proporcionada. Como referencia estructural, la model card cita el modelo base `meta-models/Muse-Glimmer-1.5-30B` (BF16) y el adaptador `verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA`, pero no se publican métricas de esos artefactos para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B Fable 5.1 Coder NVFP4 Basalt (este) | 30B | 4.096 (config. probada) | Apache-2.0 | `.basalt` | HumanEval 98,17 %, GSM8K 97,04 % |
| meta-models/Muse-Glimmer-1.5-30B | 30B | No disponible | No disponible | BF16 | No disponible |
| verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA | LoRA rango 16 | No disponible | No disponible | Adaptador LoRA | No disponible |

## Limitaciones y advertencias

- Requiere el runtime Basalt; no es cargable en llama.cpp, Ollama, vLLM ni ningún loader GGUF, lo que limita su portabilidad.
- Está atado a hardware Blackwell para NVFP4; no se documenta funcionamiento en GPU anteriores.
- La evaluación es local y del propio autor, con prompts de chat, decodificación greedy y presupuestos de tokens fijos; no son resultados de leaderboards oficiales y pueden no ser reproducibles con otras configuraciones.
- La puntuación de BFCL v3 Simple es una métrica personalizada sobre una sola categoría, sin ejecución real de herramientas.
- El contexto máximo documentado en las pruebas es de 4.096 tokens; no se especifica la ventana máxima real del modelo.
- La calibración se hizo solo con muestras en inglés; el rendimiento en otros idiomas no está evaluado.
- Riesgo de alucinación no cuantificado; no se publican datos de sesgos.
- Es una derivación comunitaria sin afiliación con Meta ni Anthropic; el nombre "Fable" proviene del LoRA upstream.
- Los datos de calibración no se distribuyen con el modelo y conservan sus propios términos de licencia.
- El repositorio tiene solo 2 descargas y 2 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/rw88/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-NVFP4-GPTQ-DFlash2-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Adaptador LoRA: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA
- Dataset de calibración: https://huggingface.co/datasets/KeremTT/FABLE-5.2-MAX-DATABASE
- Asistente DFlash 2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Pack Basalt de referencia: https://huggingface.co/pfrdn/Muse-Glimmer-1.5-30B-NVFP4-Uncensored-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
- EvalPlus (HumanEval+): https://github.com/evalplus/evalplus
- BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
