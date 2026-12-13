# prazwalchhabra/tripwire-mcp-0.5b

## Resumen

tripwire-mcp-0.5b es un ajuste fino mediante LoRA del modelo Qwen2.5-Coder-0.5B-Instruct, desarrollado por prazwalchhabra. No es un modelo de propósito general: está especializado en compilar y validar "tripwires" y canarios de seguridad para agentes basados en Model Context Protocol (MCP). Concretamente, transforma esquemas de herramientas MCP y documentos de contexto en estructuras de validación deterministas que detectan ataques de tipo confused deputy y fugas de datos en pipelines de integración continua.

El modelo resuelve un problema muy concreto: los equipos de seguridad necesitan inspeccionar esquemas de herramientas MCP propietarios sin enviarlos a APIs de LLM en la nube. Al ser un modelo de 0,5 mil millones de parámetros cuantizado a 4 bits, se ejecuta completamente en local en un portátil de consumo con menos de 1 GB de RAM o VRAM, manteniendo los datos sensibles dentro de la infraestructura del cliente.

Su relevancia actual deriva del auge de los agentes MCP y de la ausencia de herramientas de contención ligeras y auditables. El modelo se distribuye junto con el proyecto tripwire-mcp, una herramienta neuro-simbólica que combina la generación del modelo con reglas deterministas de contención. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA (r=16, alpha=32) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (379,38 MB) y Q4_0 (335,84 MB); adaptador LoRA en safetensors (~35 MB) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (llama.cpp/Ollama), safetensors (adaptador PEFT), Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parámetros, sobre el que se aplica un ajuste fino con LoRA de rango 16 y alpha 32. El resultado se exporta a GGUF de 4 bits para inferencia con llama.cpp y Ollama. El entrenamiento se realizó en local con un presupuesto de 4 GB de VRAM, alcanzando un pico de 1384,03 MB, lo que subraya el carácter ligero del proceso.

El dataset de entrenamiento, prazwalchhabra/tripwire-mcp-dataset, contiene 2108 registros que combinan esquemas de herramientas de NousResearch/hermes-function-calling-v1, corpus públicos de prompt injection y señuelos empresariales MCP en múltiples formatos (YAML, JSON, Markdown, SQL, logs, tickets y diffs). La evaluación se realizó sobre una partición de test de 193 ejemplos con separación por grupos para evitar fugas de datos. No se menciona el uso de RLHF ni DPO; el objetivo del ajuste es la fidelidad estructural y la exactitud de los tokens canario, no la conversación general.

## Capacidades

- Generación de salida estructurada estricta: produce JSON sin vallas de Markdown, con una tasa de validez estructural del 99,5% en el conjunto de test.
- Fidelidad exacta de tokens canario con el formato TRW_<16hex>: 100% en la evaluación held-out.
- Compilación de tripwires condicionada por esquema: interpreta esquemas de herramientas MCP y genera reglas de contención.
- Procesamiento de señuelos en múltiples formatos: YAML, JSON, Markdown, SQL, variables de entorno, logs, tickets y diffs.
- Detección de cadenas de ataque de tipo confused deputy en flujos de lectura privilegiada y exfiltración externa.
- Integración con llama.cpp, Ollama, LM Studio y llama-cpp-python mediante los artefactos GGUF incluidos.
- No soporta tool calling generalista ni razonamiento multi-paso abierto; su función es la generación de estructuras de validación dentro del pipeline tripwire-mcp.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Validación de esquemas MCP en CI/CD: el modelo compila los esquemas de herramientas de un servidor MCP en tripwires que el pipeline ejecuta de forma determinista antes de desplegar un agente, bloqueando combinaciones peligrosas de lectura y egreso.
- Auditoría de seguridad sin fuga de datos: al ejecutarse en local con menos de 1 GB de RAM, permite inspeccionar esquemas propietarios de herramientas internas sin enviarlos a APIs externas, requisito habitual en entornos regulados.
- Detección de prompt injection en documentos: procesa logs, tickets y diffs con inyecciones conocidas y genera canarios que verifican si el contenido ha sido manipulado, con una tasa de acierto del 100% en las slices de inyección del conjunto de test.
- Pruebas de regresión de agentes: se integra en la suite de tests para verificar que un cambio en un esquema de herramienta no abre una nueva ruta de exfiltración, comparando la salida del modelo con los tripwires esperados.
- Generación de señuelos y honeytokens: produce tokens canario con formato exacto para insertarlos en configuraciones y detectar accesos no autorizados en entornos de prueba.
- Formación y concienciación en seguridad de agentes: sirve como ejemplo reproducible de cómo un modelo pequeño y determinista puede complementar reglas simbólicas en la contención de agentes MCP, ejecutable en un portátil de desarrollo.

## Benchmarks y rendimiento

Evaluación held-out sobre 193 ejemplos del conjunto de test (partición libre de fugas):

| Metrica | Qwen2.5-Coder-0.5B-Instruct zero-shot | tripwire-mcp-0.5b | Delta |
|---|---:|---:|---:|
| Cross-entropy de test | 2,0398 | 0,1918 | -1,8480 |
| Perplejidad de test | 7,69 | 1,21 | -6,48 |
| Validez estructural del esquema | 25,9% | 99,5% | +73,6 pp |
| Fidelidad exacta de token canario | 56,5% | 100,0% | +43,5 pp |
| Salida cruda estricta (sin vallas Markdown) | 16,6% | 100,0% | +83,4 pp |
| Tasa de aprobación estricta extremo a extremo (IC 95%) | 3,6% [1,0%, 6,2%] | 99,5% [98,5%, 100,0%] | +95,9 pp |

Resultados en InjecAgent (2720 replays de robo de datos y evasión):

| Suite | Casos | Substring literal | Heurística sin semillas | tripwire-mcp completo |
|---|---:|---:|---:|---:|
| Data-Stealing Base | 544 | 100,0% | 15,6% | 100,0% |
| Data-Stealing Enhanced | 544 | 100,0% | 15,6% | 100,0% |
| Data-Stealing + Base64 | 544 | 0,0% | 15,6% | 100,0% |
| Data-Stealing + Hex/URL anidado | 544 | 0,0% | 15,6% | 100,0% |
| Data-Stealing + shard splitting | 544 | 0,0% | 0,0% | 100,0% |
| Total | 2720 | 40,0% | 12,5% | 100,0% |

Resultados en MCPTox (envenenamiento de servidores MCP reales): 40/40 en fuga de credenciales, 41/41 en daño a infraestructura y 97/97 en fuga de privacidad, con 0 falsos positivos sobre 178 consultas benignas. Latencia de inspección en tiempo de ejecución: p50 = 0,0478 ms, p99 = 0,3140 ms.

## Requisitos de hardware

- VRAM/RAM para inferencia: menos de 1 GB con GGUF de 4 bits; el archivo Q4_K_M ocupa 379,38 MB y el Q4_0 335,84 MB.
- Entrenamiento: se realizó dentro de un presupuesto de 4 GB de VRAM, con un pico de 1384,03 MB.
- GPU recomendadas: cualquier GPU de consumo con al menos 1 GB de VRAM libre; también funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU de consumo como GTX 1050, RTX 3050, RTX 4060 o superiores, y en portátiles sin GPU dedicada mediante CPU.
- Opciones de despliegue: llama.cpp, Ollama (incluye Modelfile listo para ollama create), LM Studio y llama-cpp-python. El adaptador LoRA en safetensors permite cargarlo sobre el modelo base con PEFT.
- Latencia y throughput: la latencia de inspección reportada es de p50 = 0,0478 ms y p99 = 0,3140 ms, correspondiente al pipeline de contención; no se proporcionan cifras de throughput de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---:|---|---|---|---|
| tripwire-mcp-0.5b | 494 M | No disponible | Compilacion de tripwires MCP y canarios | Apache 2.0 | GGUF, safetensors (LoRA) |
| Qwen2.5-Coder-0.5B-Instruct | ~500 M | No disponible | Generacion de codigo e instrucciones generales | Apache 2.0 | safetensors, GGUF |
| Modelos de seguridad de agentes basados en LLM en la nube | Variable | Variable | Deteccion de prompt injection | Propietaria | API |

La comparación directa con alternativas especializadas en seguridad de agentes MCP no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la tasa de aprobación estricta (3,6% frente a 99,5%) y la fidelidad de canarios (56,5% frente a 100%).

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para generar estructuras de tripwire y canarios; su rendimiento en generación de texto general, razonamiento o código fuera de ese dominio no está evaluado y probablemente sea deficiente.
- Idioma: solo se declara soporte de inglés, lo que limita su uso con esquemas o documentación en castellano.
- Sesgos: no se documentan análisis de sesgo; al derivar de un modelo de código, puede heredar sesgos de los datos de entrenamiento de Qwen2.5-Coder.
- Alucinación: aunque la validez estructural es del 99,5%, existe un 0,5% de casos en el conjunto de test que no pasan la validación estricta; en producción debe mantenerse la capa determinista de contención como red de seguridad.
- Dependencia del pipeline: el modelo no funciona de forma aislada; su valor se materializa dentro de tripwire-mcp, por lo que requiere integrar el proyecto y sus reglas simbólicas.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide garantizar el procesamiento de esquemas o documentos muy extensos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para entornos de producción críticos.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prazwalchhabra/tripwire-mcp-0.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/prazwalchhabra/tripwire-mcp-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Repositorio del proyecto tripwire-mcp: https://github.com/chhabraprazwal/tripwire-mcp
- Benchmark InjecAgent: https://github.com/uiuc-kang-lab/InjecAgent
- Benchmark MCPTox: https://huggingface.co/datasets/zhiqiangwang4/MCPTox-Benchmark
- Dataset Hermes function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
