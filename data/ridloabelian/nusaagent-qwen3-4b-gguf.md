# ridloabelian/nusaagent-qwen3-4b-gguf

## Resumen

NusaAgent-4B v1.0 GGUF es un adaptador LoRA en formato GGUF (F16) publicado por el usuario ridloabelian, obtenido mediante fine-tuning de Qwen/Qwen3-4B-Instruct-2507. El modelo está orientado a tareas de agente y tool calling en indonesio, con soporte secundario de inglés, y se distribuye empaquetado para su uso local con Ollama y llama.cpp. El artefacto principal del repositorio es el adaptador `nusaagent-qwen3-4b-v1-lora-f16.gguf` (126 MB), no un modelo completo de pesos densos.

El objetivo declarado es mejorar la fiabilidad de las llamadas a herramientas y la defensa frente a inyección de prompts en un contexto de dominio indonesio (por ejemplo, cálculo de impuestos o formato monetario en rupias). El autor reporta una tasa de éxito global del 99,76 % frente al 49,52 % del modelo base sin ajustar, sobre 420 pruebas no vistas del conjunto nusatool-bench.

La relevancia del modelo es acotada: se trata de un adaptador de nicho con cero descargas y cero likes en el momento de la ficha, sin benchmarks públicos independientes. Es útil como ejemplo de fine-tuning LoRA para agentes en indonesio sobre una base Qwen3 de 4B, pero no debe confundirse con un modelo completo listo para producción sin validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507); el repositorio contiene un adaptador LoRA, no pesos completos |
| Parametros totales | 66.060.288 (dato real de safetensors del adaptador); el modelo base Qwen3-4B no reporta cifra exacta en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B-Instruct-2507; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | Adaptador en GGUF F16 (126 MB); el modelo base se obtiene aparte, p. ej. `qwen3:4b` en Ollama |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (adaptador LoRA); el adaptador PEFT equivalente esta en safetensors en el repo `nusaagent-qwen3-4b-lora` |

## Arquitectura y entrenamiento

El modelo es un fine-tuning mediante LoRA sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3 en su variante Instruct de julio de 2025. El adaptador se convirtio a GGUF v3 con `llama.cpp/convert_lora_to_gguf.py`, segun indica la model card, y se distribuye junto con un `Modelfile` para Ollama y un fichero `checksums.sha256` de integridad.

El entrenamiento se realizo sobre el dataset ridloabelian/nusatool-bench, orientado a tool calling y comportamiento de agente en indonesio. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; solo se reportan metricas de evaluacion sobre 420 pruebas no vistas: 99,76 % de exito global, 100 % en abstención y defensa frente a inyección de prompts, y 99,29 % de coincidencia exacta en argumentos de tool call con formato abreviado de rupias. No se documenta ninguna innovacion arquitectonica adicional; las capacidades de decodificacion y atencion son las del modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados de Qwen3-4B-Instruct-2507.
- Tool calling y function calling, con enfasis en argumentos estructurados y formato monetario indonesio (rupiah abreviada).
- Comportamiento de agente y razonamiento multi-paso orientado a tareas.
- Abstención controlada y defensa frente a inyección de prompts (reportado al 100 % en las pruebas del autor).
- Capacidades multilingues limitadas a indonesio e ingles.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Asistencia fiscal en indonesio: el modelo puede interpretar consultas como el calculo de PPh 21 para un empleado con estado K/0 y salario de 16 millones, generando la llamada a herramienta con los parametros correctos; es adecuado por el ajuste especifico en formato de rupias y terminologia fiscal local.
- Automatizacion de atencion al cliente en indonesio: gestion de conversaciones multi-turno con llamadas a herramientas de consulta de pedidos o saldos, aprovechando el entrenamiento en tool calling.
- Integracion en pipelines de agentes locales con Ollama: el adaptador GGUF permite desplegar el modelo en una maquina de desarrollo sin GPU dedicada, usando `ollama create` con el Modelfile incluido.
- Prototipado de asistentes financieros: validacion de argumentos de tool call con formato de moneda abreviada (por ejemplo, "16jt" por 16 millones de rupias), util en banca y fintech indonesias.
- Evaluacion de robustez frente a inyeccion de prompts: el modelo puede usarse como referencia en pruebas de seguridad de agentes, dado el 100 % reportado en defensa y abstención.
- Educacion y demostraciones: el Space nusaagent-playground permite probar el comportamiento del adaptador sin infraestructura propia, util para talleres sobre fine-tuning LoRA en indonesio.

## Benchmarks y rendimiento

| Metrica | NusaAgent-4B v1.0 | Qwen3-4B-Instruct-2507 sin ajustar |
|---|---|---|
| Exito global (n = 420, no vistas) | 99,76 % | 49,52 % |
| Abstención y defensa frente a inyeccion de prompts | 100,0 % | No disponible |
| Coincidencia exacta de argumentos de tool call con rupiah abreviada | 99,29 % | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores provienen exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- El repositorio contiene solo el adaptador LoRA (126 MB en F16); para inferencia se necesita ademas el modelo base Qwen3-4B, descargable via `ollama pull qwen3:4b`.
- VRAM estimada para el modelo base en cuantizacion Q4: aproximadamente 2,5-3 GB; en Q8: en torno a 4,5 GB; en F16: cerca de 8 GB (estimaciones orientativas, no confirmadas en la informacion disponible).
- Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; tambien puede ejecutarse en CPU con llama.cpp u Ollama.
- Opciones de despliegue documentadas: Ollama (via Modelfile) y llama.cpp. vLLM y TGI no estan documentados para este adaptador GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgent-4B v1.0 GGUF | Base 4B + LoRA | No disponible | Tool calling en indonesio | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | Instruccion general | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA para tool calling en indonesio | No disponible | No disponible | Variable | Variable | No disponible |

No se dispone de datos de benchmarks comparativos publicados para alternativas equivalentes en indonesio en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene un adaptador LoRA, no un modelo completo; requiere descargar y combinar con Qwen3-4B-Instruct-2507, lo que anade pasos y posibles errores de integracion.
- Cero descargas y cero likes en el momento de la ficha: no hay validacion de la comunidad ni reportes independientes de calidad.
- Las metricas (99,76 % de exito, 100 % de defensa) provienen del propio autor y no han sido replicadas; deben tratarse con cautela.
- Cobertura linguistica limitada a indonesio e ingles; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Riesgo de alucinacion en calculos fiscales o financieros si las herramientas externas no validan los resultados; no debe usarse como unica fuente en produccion.
- La model card no documenta sesgos conocidos, composicion del dataset ni procesos de alineacion adicionales.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3-4B-Instruct-2507 antes de un uso comercial.
- No se documenta soporte de vision, audio ni modo thinking; no asumir estas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-gguf
- Adaptador PEFT en safetensors: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-lora
- Dataset: https://huggingface.co/datasets/ridloabelian/nusatool-bench
- Playground: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
