# ridloabelian/nusaagent-qwen3-4b-gguf

## Resumen

NusaAgent-4B v1.0 es un modelo derivado de Qwen3-4B-Instruct-2507, ajustado mediante LoRA por el desarrollador independiente ridloabelian y distribuido en formato GGUF listo para su ejecución local con Ollama o llama.cpp. Su propósito es especializar un modelo generalista de 4.000 millones de parámetros en tareas de agente y tool calling para el contexto indonesio, incluyendo el manejo de formatos locales como la abreviatura monetaria del rupia (Rupiah). El repositorio incluye pesos fusionados standalone en cuantización Q4_K_M y Q8_0, además del adaptador LoRA original en F16 GGUF.

La relevancia del modelo radica en su enfoque vertical: en lugar de competir en capacidades generales, optimiza la fiabilidad en la invocación de herramientas y en la defensa frente a inyección de prompts en un dominio lingüístico concreto (indonesio e inglés). El autor reporta una tasa de éxito global del 99,76 % frente al 49,52 % del modelo base sin ajustar sobre 420 pruebas no vistas, así como un 100 % de abstención y defensa ante inyección de prompts.

Arquitectónicamente hereda la estructura transformer densa de Qwen3-4B-Instruct-2507, con licencia Apache 2.0, y se publica exclusivamente en formato GGUF para despliegue en CPU o GPU de consumo. El contexto operativo recomendado en los ejemplos de la model card es de 8.192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (modelo base); el dato de safetensors del repo (66.060.288) corresponde al adaptador LoRA, no al modelo fusionado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (valor usado en los ejemplos de llama-server de la model card); no se especifica el máximo nativo |
| Tipos de cuantizacion | Q4_K_M (2,33 GB), Q8_0 (3,99 GB), LoRA F16 GGUF (126 MB) |
| Idiomas soportados | Indonesio (id), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (standalone fusionado y adaptador LoRA GGUF); el adaptador PEFT en safetensors está en el repo separado nusaagent-qwen3-4b-lora |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros, sobre el que se aplica un ajuste LoRA orientado a agentes y tool calling. Los pesos fusionados se generaron con llama.cpp (build b13097), combinando el modelo base con el adaptador ridloabelian/nusaagent-qwen3-4b-lora. El adaptador se distribuye también como GGUF F16 para quienes prefieran aplicar LoRA sobre qwen3:4b en Ollama mediante un Modelfile.

El entrenamiento se apoya en el dataset ridloabelian/nusatool-bench, un conjunto de evaluación y entrenamiento de herramientas en contexto indonesio. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible. La innovación principal no es arquitectónica sino de especialización: el ajuste mejora de forma marcada la precisión en la generación de argumentos de llamadas a herramientas, incluido el formato abreviado de rupia, y refuerza la abstención y la resistencia a inyección de prompts.

## Capacidades

- Generación de texto en indonesio e inglés.
- Tool calling y function calling con argumentos estructurados; el autor reporta un 99,29 % de exact match estricto en argumentos con abreviatura de rupia.
- Comportamiento de agente con razonamiento multi-paso para encadenar llamadas a herramientas.
- Abstención controlada: 100 % en las pruebas reportadas, evitando responder cuando falta información.
- Defensa ante inyección de prompts: 100 % en las pruebas reportadas.
- Razonamiento y matemáticas básicas heredadas del modelo base Qwen3-4B-Instruct-2507.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Automatización de cálculo de nóminas e impuestos en Indonesia: el modelo maneja el formato abreviado de rupia y puede invocar herramientas de cálculo de PPh 21, como muestra el ejemplo de la model card con estado K/0 y salario de 16 millones.
- Asistentes de atención al cliente en indonesio: con 8.192 tokens de contexto puede gestionar conversaciones multi-turno e invocar APIs de consulta de pedidos o saldos.
- Agentes de consulta financiera: la precisión en argumentos monetarios permite integrarlo en pipelines que consultan bases de datos o servicios de pago sin errores de formato.
- Despliegue local en entornos con recursos limitados: la cuantización Q4_K_M (2,33 GB) permite ejecutarlo en portátiles y equipos sin GPU dedicada mediante Ollama.
- Prototipado rápido de agentes con tool calling: el arranque en un solo comando con Ollama y el starter kit del autor facilitan la integración en pruebas de concepto.
- Sistemas expuestos a entradas no confiables: la defensa reportada frente a inyección de prompts lo hace adecuado para asistentes que procesan texto de terceros.
- Evaluación comparativa de modelos pequeños para agentes: el dataset nusatool-bench y el playground permiten reproducir las métricas del autor.

## Benchmarks y rendimiento

| Metrica | NusaAgent-4B v1.0 | Qwen3-4B-Instruct-2507 (base sin ajustar) |
|---|---|---|
| Éxito global (n = 420 pruebas no vistas) | 99,76 % | 49,52 % |
| Abstención | 100,0 % | No disponible |
| Defensa ante inyección de prompts | 100,0 % | No disponible |
| Exact match estricto en argumentos con abreviatura de rupia | 99,29 % | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para Q4_K_M y 4,3-5 GB para Q8_0, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM, como RTX 3060, RTX 4060 o superiores; A100 y H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores con Q4_K_M; también en CPU con llama.cpp u Ollama.
- Opciones de despliegue: Ollama (recomendado por el autor), llama.cpp (llama-cli y llama-server) y cualquier runtime compatible con GGUF; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles; el autor solo indica que Q4_K_M es la variante más rápida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| NusaAgent-4B v1.0 | 4B | 8.192 (ejemplo) | Agentes y tool calling en indonesio | Apache 2.0 | GGUF |
| Qwen3-4B-Instruct-2507 | 4B | No disponible | Generalista | Apache 2.0 | Safetensors, GGUF |
| Otros modelos pequeños para agentes en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está orientado a indonesio e inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Las métricas reportadas proceden del propio autor sobre su dataset nusatool-bench; no hay validación independiente.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en razonamiento complejo o contextos largos.
- El contexto documentado en los ejemplos es de 8.192 tokens; no se especifica el máximo nativo ni su comportamiento más allá de ese límite.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las obligaciones heredadas del modelo base Qwen3-4B-Instruct-2507.
- Para producción se recomienda validar la precisión de las llamadas a herramientas en el dominio concreto antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-gguf
- Adaptador LoRA y métricas completas: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-lora
- Dataset: https://huggingface.co/datasets/ridloabelian/nusatool-bench
- Playground: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- SDK: https://github.com/ridloabelian/nusastack
- Starter kit: https://github.com/ridloabelian/nusastack-starter-kit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
