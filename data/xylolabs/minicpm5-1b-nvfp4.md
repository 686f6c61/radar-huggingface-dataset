# Xylolabs/MiniCPM5-1B-NVFP4

## Resumen

MiniCPM5-1B-NVFP4 es una cuantización en formato NVFP4 (w4a16) del modelo openbmb/MiniCPM5-1B, un modelo de lenguaje de tipo transformer con 1.000 millones de parámetros entrenado por OpenBMB y fijado para esta cuantización en el commit ac83f813ba7d. La conversión la publica Xylolabs mediante la herramienta ModelOpt y cuantización GPTQ/OBS en grupos de 16 pesos, con escalas globales FP4 compartidas entre proyecciones fusionadas por vLLM.

El modelo resuelve un problema concreto de despliegue: permite servir un LLM de 1B en GPUs con apenas 8 GB de memoria usando pesos de 4 bits con activaciones en 16 bits (W4A16). Los pesos ocupan 1,18 GB, y la caché de una ventana de 32K tokens ocupa 0,8 GB. La cuantización se presenta como compatible con vLLM en modo de solo pesos (weights only): en las pruebas publicadas la perplejidad en WikiText-2 pasa de 39,0 en BF16 a 39,6 en NVFP4, con un 87,97 % de concordancia top-1 y una KL media de 0,05182 frente a BF16.

Es relevante ahora porque el formato NVFP4 está ganando tracción en el ecosistema de vLLM y de hardware Blackwell, y este repositorio muestra una receta reproducible (ModelOpt, grupos de 16, escalas globales para proyecciones fusionadas) con métricas de degradación publicadas, lo que facilita evaluar el compromiso exacto entre memoria y precisión antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama; el repositorio declara el tag `llama` y el upstream MiniCPM5-1B) |
| Parametros totales | 1B (modelo base openbmb/MiniCPM5-1B; el recuento no está verificado) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 32.768 tokens (según la línea de lanzamiento recomendada con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 / ModelOpt FP4, esquema W4A16, GPTQ/OBS por grupos de 16 pesos; pesos redondeados a 4 bits y activaciones en 16 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de la revisión fijada del modelo base) |
| Formato de pesos | safetensors (repo de 1,2 GB; 1,18 GB de pesos) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer autoregresivo de 1B parámetros perteneciente a la familia MiniCPM5 de OpenBMB; el repositorio cuantizado conserva la topología del modelo original y solo sustituye los pesos lineales por versiones FP4 con escalas globales. La cuantización se realizó con ModelOpt aplicando GPTQ/OBS en grupos de 16 pesos, y las proyecciones que vLLM fusiona comparten sus escalas globales FP4, lo que evita artefactos de re-escalado al ejecutar rutas fusionadas (por ejemplo, qkv o gate/up fusionadas).

No se publican en la información disponible los detalles del preentrenamiento del modelo base: número de tokens, composición del dataset, uso de RLHF/DPO o técnicas de alineación. El autor tampoco describe innovaciones de decodificación especulativa ni atención lineal. La contribución del repositorio es exclusivamente la receta de cuantización y su validación: se midió la divergencia KL y la concordancia top-1 frente a BF16 sobre 80 bloques de WikiText-2, 40 de chat y 40 bloques fuera de muestra, de 512 tokens cada uno, evaluando las posiciones 256 a 510.

## Capacidades

- Generación de texto conversacional (el repositorio declara el tag `conversational` y el pipeline `text-generation`).
- Razonamiento y generación de código: no disponible de forma verificada en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (aunque el autor propone un flujo de despliegue mediante agente de codificación, no describe capacidades de agente del modelo).
- Multilingüe: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Despliegue servido en vLLM con cuantización `modelopt_fp4`, compatible con text-generation-inference y endpoints-compatible según los tags del repositorio.

## Casos de uso

- Servicio de chat ligero en hardware de gama media: con 1,18 GB de pesos y 0,8 GB de caché para 32K tokens, cabe en una GPU de 8 GB y permite servir conversaciones multi-turno con contexto largo sin offloading agresivo.
- Despliegue en NVIDIA DGX Spark: la receta de lanzamiento está validada en una DGX Spark con vLLM 0.35.0rc1.dev499, lo que la convierte en una opción para entornos de borde con memoria compartida entre CPU y GPU.
- Evaluación comparativa de cuantización NVFP4: las métricas de KL y concordancia top-1 publicadas permiten usar este repositorio como referencia de calidad de cuantización para validar recetas propias antes de aplicar NVFP4 a modelos mayores.
- Prototipado de pipelines de generación de texto en entornos de desarrollo: al ser un modelo de 1B con licencia Apache 2.0, es adecuado para pruebas de integración en CI y entornos de desarrollo sin costes de GPU de centro de datos.
- Base para ajuste fino o destilación de bajo coste: el formato safetensors y la licencia permisiva facilitan experimentos de fine-tuning o como teacher/student en escenarios de destilación, siempre que se tenga en cuenta la precisión reducida de los pesos.
- Despliegue en vLLM con endpoints compatibles con la API de OpenAI: el tag `endpoints_compatible` permite sustituir modelos mayores en pruebas de latencia y memoria sin cambiar el cliente.

## Benchmarks y rendimiento

Los datos publicados corresponden a métricas de fidelidad frente a BF16, no a benchmarks de tareas como MMLU o HumanEval.

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 (referencia) |
|---|---:|---:|
| Tamano | 1,18 GB | no disponible |
| KL WikiText-2 | 0,04909 | — |
| KL chat | 0,05673 | — |
| KL fuera de muestra | 0,04963 | — |
| KL media | 0,05182 | — |
| Concordancia top-1 | 87,97 % | — |
| Perplejidad WikiText-2 (H200, solo pesos) | 39,6 | 39,0 |
| Perplejidad fuera de muestra (H200, solo pesos) | 31,8 | 30,7 |
| Perplejidad WikiText-2 (DGX Spark, solo pesos) | 39,6 | 39,0 |
| Perplejidad fuera de muestra (DGX Spark, solo pesos) | 31,8 | 30,7 |
| Perplejidad con activaciones 4-bit (DGX Spark) | 44,2 / 36,1 | no aplica |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 1,2 GB de pesos (1,18 GB) más 0,8 GB de caché de contexto para 32K tokens; el autor recomienda planificar 8 GB de GPU sumando los búferes de vLLM.
- GPU recomendadas: NVIDIA H200 y NVIDIA DGX Spark están validadas en los benchmarks publicados; también cabe en cualquier GPU con soporte de NVFP4/FP4 o con kernel compatible de vLLM.
- GPU de consumo: el tamaño total permite ejecución en una GPU de 8 GB de VRAM como mínimo según la recomendación del autor; modelos concretos fuera de los citados no están verificados en la información proporcionada.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`; el repositorio es también compatible con text-generation-inference y endpoints-compatible según los tags. No se documenta soporte de llama.cpp ni de GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Xylolabs/MiniCPM5-1B-NVFP4 | 1B | 32K | NVFP4 W4A16 (ModelOpt/GPTQ, grupos de 16) | KL media 0,05182, top-1 87,97 % frente a BF16; perplejidad WikiText-2 39,6 | Apache 2.0 | Hugging Face, safetensors, vLLM |
| openbmb/MiniCPM5-1B (BF16) | 1B | no disponible | BF16 | Perplejidad WikiText-2 39,0 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de 1B en 4 bits (p. ej. GPTQ o AWQ) | 1B | no disponible | GPTQ/AWQ W4A16 | no disponible en esta fuente | no disponible | no disponible |

## Limitaciones y advertencias

- Degradación de precisión: la concordancia top-1 con BF16 es del 87,97 %, con una KL media de 0,05182; la perplejidad aumenta de 39,0 a 39,6 en WikiText-2 y de 30,7 a 31,8 fuera de muestra.
- Activaciones en 4 bits: si se habilita, la degradación crece significativamente (perplejidad 44,2 y 36,1 en la DGX Spark frente a 39,6 y 31,8 con activaciones 16-bit); este repositorio está orientado a modo weights only.
- Compatibilidad: la cuantización está validada con vLLM 0.35.0rc1.dev499 y el backend `modelopt_fp4`; el soporte en otras versiones o motores inferior de inferencia no está garantizado y no se documenta GGUF.
- Idiomas y capacidades no documentados: la información disponible no lista idiomas, ni confirma tool calling, razonamiento o modo thinking; conviene no asumir estas capacidades en producción.
- Riesgo de alucinación: intrínseco a un modelo de 1B; no hay datos de evaluación de alucinación en esta ficha.
- Restricciones de licencia: Apache 2.0 según la revisión fijada del modelo base; verificar la licencia exacta de la revisión upstream ac83f813ba7d antes de uso comercial.
- Escalas compartidas: las proyecciones fusionadas por vLLM comparten escalas globales FP4, lo que implica que las rutas fusionadas deben ejecutarse en vLLM; reordenar o separar proyecciones fuera de esa ruta puede alterar la precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Model card upstream: https://huggingface.co/openbmb/MiniCPM5-1B/blob/ac83f813ba7da263c51a9f3ec37c2072597e54af/README.md
- Guía de ejecución en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/minicpm5-1b-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Datos brutos de benchmarks (en el repositorio): BENCHMARKS.md y accuracy-by-size.csv
