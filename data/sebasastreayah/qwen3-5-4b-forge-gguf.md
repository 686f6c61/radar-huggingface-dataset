# SebasAstreaYah/qwen3.5-4b-forge-GGUF

## Resumen

Forge30XX Qwen3.5-4B es una cuantización GGUF de un modelo Qwen3.5-4B al que se le ha fusionado un adaptador LoRA de tool-calling entrenado por el proyecto Forge30XX. Lo publica SebasAstreaYah como parte de un pipeline de ajuste orientado a hardware de consumo, concretamente una RTX 3060 de 12 GB (perfil A del proyecto). El objetivo es obtener un modelo pequeño que emita llamadas a herramientas en formato JSON de forma fiable sin necesidad de gramáticas de decodificación.

El modelo parte de Qwen3.5-4B (Qwen Team, Alibaba Group, Apache-2.0), un transformer denso de 4.326.350.848 parámetros. Sobre esa base se aplicó un LoRA entrenado con Glaive Function Calling v2 y se fusionó en los pesos antes de cuantizar una sola vez a Q4_K_M, evitando la doble cuantización. El resultado se distribuye en GGUF para llama.cpp y Ollama.

Su relevancia práctica está en el rendimiento medido: en el test RF-08 con 30 prompts fuera del dataset, el modelo fusionado alcanza un 100% de acierto en tool-calling sin gramática, frente al 57% de la base sin adaptador. Además, mantiene 56,3 tok/s y 3738 MiB de VRAM con el contexto lleno a 32K, lo que lo hace viable en GPUs consumer de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-4B) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32768 tokens (configurado en el perfil de referencia) |
| Tipos de cuantizacion | Q4_K_M (2.6 GiB), F16 (8.1 GiB) |
| Idiomas soportados | Ingles (entrenamiento del adaptador) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

La base es un transformer denso de Qwen3.5-4B con 4.326 millones de parámetros. Sobre ella se entrenó un adaptador LoRA de tool-calling con el dataset Glaive Function Calling v2 (Apache-2.0), que enseña al modelo a responder exclusivamente con un objeto JSON con las claves `name` y `arguments`. El adaptador se fusionó en los pesos de la base de 16 bits y el conjunto se convirtió a GGUF F16 mediante `llama-export-lora`, para después cuantizar una única vez a Q4_K_M con `llama-quantize`.

La innovación destacable es el control de la degradación por cuantización: la perplejidad del fusionado Q4_K_M es 1.1796, frente a 1.1825 del adaptador separado y 1.1912 de la base sin adaptador, lo que deja el fusionado un 0,25% por debajo del adaptador y dentro del criterio de tolerancia del ±2% del proyecto. El adaptador separado se publica en `SebasAstreaYah/qwen3.5-4b-forge-lora`. El modelo base incorpora modo *thinking*, que debe desactivarse en inferencia para que la salida JSON sea parseable de forma fiable.

## Capacidades

- Generación de tool-calls en JSON con el esquema `{"name": "<tool>", "arguments": {...}}`.
- Selección de herramientas a partir de un system prompt que lista las tools disponibles en JSON; no elige tools que no estén declaradas.
- Function calling en pipelines de agentes de un solo paso, con salida estructurada y parseable.
- Razonamiento y generación de texto heredados de la base Qwen3.5-4B (uso no principal en esta variante).
- Soporte de contexto largo de hasta 32K tokens con KV cache cuantizada.
- Capacidad multilingüe limitada: el adaptador se entrenó solo con datos en inglés.

## Casos de uso

- Enrutamiento de herramientas en agentes: el modelo recibe la lista de tools en el system prompt y devuelve el tool-call JSON correspondiente, lo que permite construir un planificador ligero que decide qué función invocar en cada turno.
- Automatización de atención al cliente con backend de funciones: se integra como capa de selección de acciones (consultar pedido, abrir ticket, escalar) mientras el texto final lo genera otro componente, aprovechando el 100% de acierto medido sin gramática.
- Pipelines de CI/CD con function calling: al soportar salida JSON fiable, puede conectarse a herramientas de build, test o despliegue expuestas como funciones y encadenar pasos multi-turno.
- Asistente local en GPU de consumo: con 2.6 GiB en Q4_K_M y 3738 MiB de VRAM a 32K, cabe en una RTX 3060 de 12 GB y permite desplegar un agente de herramientas en estación de trabajo sin servidor dedicado.
- Extracción estructurada de parámetros: dado un prompt y un conjunto de funciones, el modelo rellena los argumentos JSON de la llamada, útil para normalizar entradas de formularios o APIs.
- Prototipado de agentes con llama.cpp u Ollama: el repo incluye comandos listos para `llama-server` y `ollama run`, lo que acelera la evaluación de flujos de tool-calling antes de invertir en modelos mayores.
- Evaluación comparativa de adaptadores: al publicarse también el LoRA separado y las métricas de perplejidad, sirve como referencia para medir el impacto de la fusión y la cuantización en tareas de function calling.

## Benchmarks y rendimiento

Test RF-08 con 30 prompts fuera del dataset, contexto de 32K y KV turbo2:

| Modelo | Sin gramática | Con gramática |
|---|---:|---:|
| Base Q4_K_M | 57% | 100% |
| Fusionado Q4_K_M | 100% | 100% |

Perplejidad medida sobre `eval.jsonl` (450 filas, 20 trozos de 4096):

| Modelo | PPL |
|---|---:|
| Fusionado Q4_K_M | 1.1796 |
| Adaptador separado | 1.1825 |
| Base sin adaptador | 1.1912 |
| Fusionado F16 | 1.1794 |

Rendimiento con contexto lleno (HU-03): 32 196 tokens de prompt, 56,3 tok/s y 3738 MiB de VRAM a 32K, frente a umbrales de ≥12 tok/s y ≤5837 MiB.

## Requisitos de hardware

- VRAM estimada: 3738 MiB con contexto de 32K y KV turbo2 en Q4_K_M; el KV a 32K pasa de 161,5 MiB a aproximadamente 0,5 GiB con llama.cpp mainline usando `-ctk q8_0 -ctv q8_0`.
- GPU de referencia: RTX 3060 de 12 GB (perfil A del proyecto Forge30XX).
- Cabe en GPUs consumer de gama media con al menos 6-8 GB de VRAM para el Q4_K_M; el F16 de 8,1 GiB requiere más margen.
- Despliegue con llama.cpp (o el fork TurboQuant para `-ctk/-ctv turbo2`), `llama-server` y Ollama (`ollama run hf.co/SebasAstreaYah/qwen3.5-4b-forge-GGUF`).
- Throughput medido: 56,3 tok/s a contexto lleno de 32K en la configuración de referencia.
- Recomendado `-ngl 99 -fa on -np 1 --reasoning off` para reproducir las condiciones del test.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool-calling sin gramatica | Licencia | Formato |
|---|---|---:|---:|---|---|
| Forge30XX Qwen3.5-4B (este) | 4.326 M | 32K | 100% (RF-08) | Apache-2.0 | GGUF |
| Qwen3.5-4B base Q4_K_M | 4.326 M | 32K | 57% (RF-08) | Apache-2.0 | GGUF |
| Qwen3.5-4B + LoRA separado | 4.326 M | 32K | No disponible | Apache-2.0 | LoRA + GGUF |

No se dispone en la información proporcionada de datos de benchmarks frente a otras familias de modelos pequeños con tool-calling (por ejemplo Llama o Mistral en ese rango de tamaño), por lo que la comparativa se limita a las variantes del propio proyecto.

## Limitaciones y advertencias

- Solo genera tool-calls; no produce turnos finales en prosa, por lo que necesita un componente adicional para la respuesta al usuario.
- Entrenado únicamente con datos en inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Sin alineamiento de seguridad específico: no se aplicaron etapas de RLHF/DPO orientadas a rechazo de peticiones dañinas.
- El modo *thinking* del modelo base debe desactivarse (`--reasoning off`) para que el JSON sea parseable de forma fiable.
- El system prompt debe listar las tools disponibles en JSON; el modelo no inventa ni selecciona herramientas no declaradas.
- Riesgo de alucinación en los argumentos del tool-call si el prompt no acota bien los parámetros esperados.
- Las métricas de tool-calling provienen de 30 prompts fuera del dataset; es una muestra pequeña y conviene validar en el dominio propio antes de producción.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar `LICENSE` y `NOTICE` y atribuir la base a Qwen Team (Alibaba Group) y el dataset a Glaive.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SebasAstreaYah/qwen3.5-4b-forge-GGUF
- Adaptador LoRA separado: https://huggingface.co/SebasAstreaYah/qwen3.5-4b-forge-lora
- Repositorio del proyecto Forge30XX: https://github.com/SebasAstrea/Forge30XX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
