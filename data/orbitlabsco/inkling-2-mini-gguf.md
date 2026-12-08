# OrbitLabsCo/Inkling-2-Mini-GGUF

## Resumen

Inkling 2 Mini es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Thinking Machines. Se trata de un modelo de mezcla de expertos (MoE) con 26.070.385.152 parámetros totales, diseñado para tareas conversacionales y de razonamiento con entrada de imágenes. Su arquitectura incorpora una innovación notable: un núcleo recurrente ("loop core") que ejecuta las mismas capas varias veces por token, lo que permite aumentar la profundidad efectiva del cómputo sin incrementar el número de parámetros.

La versión aquí descrita es una cuantización GGUF publicada por OrbitLabsCo, que ofrece varios niveles de compresión (BF16, Q8_0, NVFP4, IQ4_NL) junto con el codificador visual en formato mmproj. Está pensada para su despliegue con llama.cpp y herramientas compatibles como llama.app, lo que facilita su ejecución en hardware de consumo.

El modelo resulta relevante porque combina un diseño MoE con recurrencia de capas y entrada visual en un tamaño manejable (17,6 GB en cuantizaciones de 4 bits), además de exponer un control explícito de la profundidad de razonamiento mediante el parámetro `reasoning_effort`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con nucleo recurrente ("loop core"); 24 capas, de las cuales las capas 6-17 se ejecutan 3 veces por token |
| Parametros totales | 26.070.385.152 |
| Parametros activos | 8 expertos activos de 128 por token (numero de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, NVFP4, IQ4_NL (expertos en 4 bits en capas 0-19, resto en Q8_0); mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer de mezcla de expertos con 128 expertos enrutados y 8 activos por token. Su rasgo distintivo es el núcleo recurrente: de las 24 capas totales, las capas 6 a 17 forman un bloque que se ejecuta 3 veces por token, de modo que cada token atraviesa 48 evaluaciones de capa utilizando los pesos de solo 24 capas. Cada pasada mantiene su propia caché KV y de convolución, lo que implica un coste de memoria de contexto superior al de un transformer convencional del mismo número de capas.

El checkpoint original almacena los expertos enrutados de las capas 0-19 en NVFP4 y los de las capas 20-23 en MXFP8. La cuantización NVFP4 de esta publicación preserva esos expertos NVFP4 con sus escalas por experto y deja el resto de matrices en Q8_0; la variante IQ4_NL cuantiza esos mismos expertos a IQ4_NL calibrada con una imatrix calculada sobre los datos de calibración v6 de bartowski, con las conversaciones renderizadas mediante la plantilla de chat del modelo. Los pesos del controlador del bucle se mantienen en F32. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imágenes (pipeline image-text-to-text) mediante codificador visual mmproj.
- Razonamiento con profundidad configurable mediante `reasoning_effort`: `none`, `minimal`, `low`, `medium`, `high` (por defecto), `xhigh`, `max`, o un valor numérico entre 0.0 y 0.99.
- Modo de razonamiento extenso (etiquetas think) controlable por parámetro.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional con imágenes: el modelo acepta entradas de imagen y texto, por lo que puede emplearse en interfaces de chat donde el usuario adjunta capturas, diagramas o fotografías y espera respuestas razonadas sobre ellas.
- Análisis de documentación técnica visual: con el codificador mmproj puede procesar esquemas de arquitectura o diagramas de flujo y generar explicaciones textuales, útil en herramientas de soporte a desarrolladores.
- Razonamiento con coste ajustable: el parámetro `reasoning_effort` permite desplegar el mismo modelo en modos de baja latencia (`none`, `minimal`) para tareas simples y en modos profundos (`high`, `max`) para problemas complejos, sin cambiar de checkpoint.
- Despliegue en hardware de consumo: la cuantización IQ4_NL de 17,6 GB permite ejecutar el modelo en estaciones de trabajo con GPU de 24 GB o en configuraciones con offload parcial a CPU mediante llama.cpp.
- Prototipado e investigación sobre MoE recurrente: el diseño de loop core con cachés KV por pasada lo convierte en un objeto de estudio para experimentos sobre eficiencia de profundidad frente a número de parámetros.
- Integración en aplicaciones de escritorio o locales: al estar en formato GGUF y ser compatible con llama.app y llama.cpp, puede embeberse en herramientas de escritorio sin depender de servicios en la nube.
- Evaluación comparativa de cuantizaciones: las variantes publicadas (Q8_0, NVFP4, IQ4_NL) con sus métricas de divergencia KL permiten elegir el equilibrio entre tamaño y fidelidad para un pipeline concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente proporciona métricas de fidelidad de cuantización frente al BF16 sobre wikitext-2 (40 x 512 tokens):

| Cuantizacion | Divergencia KL | Mismo token top-1 |
|---|---|---|
| Q8_0 | 0.0030 | 97.6% |
| NVFP4 | 0.0029 | 97.6% |
| IQ4_NL | 0.0095 | 95.5% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,6 GB para NVFP4 e IQ4_NL, 27,8 GB para Q8_0 y 52,2 GB para BF16, a lo que hay que sumar el codificador visual mmproj (642 MB en BF16 o 346 MB en Q8_0) y la memoria de las cachés KV y de convolución, que se multiplica por las pasadas del núcleo recurrente.
- GPU recomendadas: A100 o H100 para BF16 y Q8_0; RTX 4090 (24 GB) o GPUs profesionales de 24 GB o más para NVFP4 e IQ4_NL.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con las cuantizaciones de 4 bits; en tarjetas de 16 GB requeriría offload parcial a CPU.
- Opciones de despliegue: llama.cpp, llama.app (`llama serve -hf ggml-org/Inkling-2-Mini-GGUF:NVFP4`), y cualquier runtime compatible con GGUF. vLLM, TGI y Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. El coste computacional por token equivale a 48 evaluaciones de capa, lo que reduce el throughput respecto a un transformer de 24 capas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial ni las restricciones de redistribución.
- Idiomas soportados no disponibles: se desconoce la cobertura multilingüe real.
- Longitud de contexto no disponible: no es posible planificar aplicaciones con contexto largo sin este dato.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fiabilidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El diseño recurrente multiplica las cachés KV y de convolución por las pasadas del núcleo (3), lo que incrementa el consumo de memoria con contextos largos más de lo habitual.
- La cuantización IQ4_NL presenta una divergencia KL mayor (0.0095) que Q8_0 y NVFP4 (≈0.003), con un 95,5% de coincidencia en el token top-1; para tareas sensibles a la fidelidad conviene usar Q8_0 o NVFP4.
- Los pesos del controlador del bucle se mantienen en F32, lo que limita el ahorro de memoria en las cuantizaciones más agresivas.
- Soporte de tool calling y de agentes no confirmado en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OrbitLabsCo/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GGUF de referencia citado en la model card: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Datos de calibración (bartowski v6): https://gist.github.com/bartowski1182/e26453c0404e24eb317543ec5360f87a
- Herramienta de ejecución: https://llama.app
