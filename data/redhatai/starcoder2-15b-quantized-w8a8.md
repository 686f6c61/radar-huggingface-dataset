# RedHatAI/starcoder2-15b-quantized.w8a8

## Resumen

StarCoder2-15b-quantized.w8a8 es una versión cuantizada a INT8 (pesos y activaciones, esquema W8A8) del modelo base bigcode/starcoder2-15b, publicada por RedHatAI (originalmente desarrollada por Neural Magic). El modelo original StarCoder2-15b fue entrenado por BigCode, una colaboración entre Hugging Face y ServiceNow, sobre el dataset The Stack v2. Esta versión cuantizada mantiene la arquitectura transformer decoder-only del original, con 15.957.889.024 parámetros totales, y reduce el espacio en disco y la memoria de GPU aproximadamente un 50% respecto a los pesos en BF16.

El propósito de esta ficha es evaluar la variante cuantizada para despliegue en producción. La cuantización W8A8 permite duplicar el throughput de las multiplicaciones matriciales y reducir los requisitos de VRAM, manteniendo una recuperación de precisión del 99,6% en HumanEval pass@1 respecto al modelo sin cuantizar (44,6 frente a 44,8). Es relevante para equipos que necesitan servir un modelo de generación de código de 15B parámetros en infraestructura más modesta o con mayor densidad de peticiones.

Es importante señalar que este modelo no es un modelo de instrucciones: no responde bien a comandos directos como "escribe una función que calcule la raíz cuadrada", sino que está diseñado para completar código (code completion) a partir de un contexto. La licencia es bigcode-openrail-m, que permite uso comercial con condiciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | StarCoder2 (transformer decoder-only) |
| Parámetros totales | 15.957.889.024 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el proceso de calibración usó secuencias de 8.192 tokens) |
| Tipos de cuantización | INT8 W8A8 (pesos y activaciones), GPTQ, compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es StarCoder2, un transformer decoder-only de 15B parámetros entrenado por BigCode sobre The Stack v2, un corpus de código fuente. Esta versión concreta no reentrena el modelo: aplica cuantización post-entrenamiento con el algoritmo GPTQ sobre los operadores lineales de los bloques transformer, dejando fuera el lm_head. Los pesos se cuantizan con un esquema simétrico estático por canal y las activaciones con un esquema simétrico dinámico por token. La calibración empleó 256 secuencias de 8.192 tokens aleatorios, con un factor de damping de 0,01, usando la librería llm-compressor.

La innovación técnica de esta variante es exclusivamente la cuantización W8A8: reduce los bits de pesos y activaciones de 16 a 8, lo que disminuye la VRAM necesaria aproximadamente un 50% y aumenta el throughput de las multiplicaciones matriciales aproximadamente 2x, además de reducir el tamaño en disco cerca de un 50%. No se modifica el entrenamiento original ni se añade RLHF o DPO específico en esta versión.

## Capacidades

- Generación de código y autocompletado (code completion) a partir de contexto.
- Relleno de código (fill-in-the-middle) heredado del modelo base, orientado a completar fragmentos incompletos.
- Generación de texto técnico y documentación asociada a código.
- Razonamiento de código limitado: puede resolver problemas de programación cuando se le presenta el contexto adecuado, pero no como modelo de instrucciones.
- No soporta tool calling ni function calling de forma nativa.
- No está diseñado para agentes ni razonamiento multi-paso guiado por instrucciones.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Autocompletado en IDE: el modelo completa funciones y bloques de código a partir del contexto del fichero, aprovechando su entrenamiento específico en código y su ventana de contexto amplia (la calibración usó 8.192 tokens).
- Generación de tests unitarios: dado un fragmento de código, el modelo puede generar esqueletos de tests y casos de prueba, útil en pipelines de integración continua.
- Documentación automática de código: generar docstrings y comentarios a partir de firmas de funciones y cuerpos de código.
- Migración de código entre lenguajes: el modelo puede proponer traducciones de fragmentos entre lenguajes de programación presentes en The Stack v2.
- Servicio de code completion de baja latencia: gracias a la cuantización W8A8 y al soporte de vLLM, se puede desplegar con mayor throughput y menor VRAM que la versión BF16, adecuado para entornos con muchas peticiones concurrentes.
- Asistente de revisión de código en preproducción: generar sugerencias de parches y fragmentos alternativos que luego revisa un humano, sin esperar comportamiento de instrucciones.
- Relleno de plantillas y scaffolding: generar estructuras de proyectos y boilerplate a partir de un contexto parcial.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (model-index y model card):

| Benchmark | starcoder2-15b (BF16) | starcoder2-15b-quantized.w8a8 | Recuperación |
|---|---|---|---|
| HumanEval pass@1 | 44,8 | 44,6 | 99,6% |
| HumanEval+ pass@1 | no disponible | 38,1 | no disponible |

La evaluación se realizó con la configuración de generación del Big Code Models Leaderboard, usando evalplus (fork de Neural Magic) y el motor vLLM, con temperatura 0,2 y 50 muestras.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado a INT8, los pesos ocupan aproximadamente 16 GB; con overhead de activaciones y caché KV se recomienda al menos 20-24 GB de VRAM para contexto moderado.
- GPU recomendadas: A100 40GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede alojar el modelo con contexto limitado.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 24 GB, con margen ajustado; no cabe en GPUs de 16 GB sin offloading.
- Opciones de despliegue: vLLM (soporte oficial documentado, incluyendo serving compatible con OpenAI), transformers con compressed-tensors; llama.cpp y Ollama no están documentados para este formato W8A8 en la información disponible.
- Latencia y throughput: no disponibles de forma numérica; el autor indica aproximadamente 2x de throughput en multiplicaciones matriciales y 50% menos de memoria respecto a BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| starcoder2-15b-quantized.w8a8 (este) | 15,96B | no disponible | 44,6 | bigcode-openrail-m | Hugging Face, vLLM |
| bigcode/starcoder2-15b (BF16) | 15,96B | no disponible | 44,8 | bigcode-openrail-m | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de otros modelos comparables (por ejemplo, variantes cuantizadas de CodeLlama o DeepSeek-Coder) para una comparación numérica fiable.

## Limitaciones y advertencias

- No es un modelo de instrucciones: los comandos en lenguaje natural no funcionan bien; está pensado para completar código.
- Riesgo de alucinación: puede generar APIs, funciones o importaciones inexistentes, especialmente en contextos poco representados.
- Sesgos heredados del corpus The Stack v2: posible reproducción de código con licencias incompatibles, sesgos de estilo y patrones de baja calidad.
- Restricciones de licencia: bigcode-openrail-m permite uso comercial con condiciones (aceptación de términos, atribución y restricciones de uso); revisar antes de producción.
- Limitaciones de contexto e idioma: la longitud de contexto no está confirmada en la información disponible; los idiomas soportados no están documentados.
- La cuantización W8A8 puede degradar ligeramente la precisión en tareas fuera de HumanEval; la recuperación del 99,6% se refiere solo a ese benchmark.
- El proceso de calibración usó tokens aleatorios, no datos reales de código, lo que puede afectar la calibración en dominios específicos.
- Verificar compatibilidad del formato compressed-tensors con el stack de despliegue elegido; no todos los backends soportan W8A8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/starcoder2-15b-quantized.w8a8
- Modelo base: https://huggingface.co/bigcode/starcoder2-15b
- Paper GPTQ: https://arxiv.org/abs/2210.17323
- Paper HumanEval: https://arxiv.org/abs/2107.03374
- Paper HumanEval+: https://arxiv.org/abs/2305.01210
- Librería llm-compressor: https://github.com/vllm-project/llm-compressor
- Documentación de vLLM: https://docs.vllm.ai/en/latest/
- Big Code Models Leaderboard: https://huggingface.co/spaces/bigcode/bigcode-models-leaderboard
- Fork de evalplus de Neural Magic: https://github.com/neuralmagic/evalplus
