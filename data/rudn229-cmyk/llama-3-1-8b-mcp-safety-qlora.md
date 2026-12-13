# rudn229-cmyk/llama-3.1-8b-mcp-safety-qlora

## Resumen

Llama-3.1-8B-MCP-Safety-QLoRA es un adaptador LoRA (entrenado con QLoRA) sobre `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit`, el modelo instructivo de Meta con 8.000 millones de parámetros. Lo desarrolla el usuario independiente rudn229-cmyk y su objetivo es muy concreto: corregir el comportamiento patológico de Llama 3.1 8B Instruct al invocar herramientas en entornos MCP (Model Context Protocol), en particular la llamada compulsiva a herramientas, la alucinación de nombres de herramientas inexistentes y la ejecución de efectos secundarios no autorizados.

El adaptador no busca mejorar capacidades generales, sino actuar como un parche quirúrgico de seguridad y fiabilidad para pipelines de agentes. Se entrena con 240 ejemplos sintéticos sin fuga de datos (zero-leakage) y solo modifica el 0,52 % de los parámetros (41,9 millones entrenables), con un coste de entrenamiento de 30,7 minutos en una única RTX 4070 SUPER de 12 GB.

Es relevante ahora porque el uso de agentes con tool calling se ha extendido y los fallos de selección o abstención de herramientas son un riesgo de producción real (por ejemplo, ejecutar `rm -rf ./build` cuando el usuario solo pedía una explicación). El adaptador demuestra que un ajuste fino pequeño y barato puede eliminar buena parte de esos fallos, a cambio de una penalización medible en razonamiento general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre proyecciones lineales |
| Parámetros totales | 8.000 millones (modelo base) + 41,9 millones entrenables en el adaptador (0,52 %) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Llama 3.1, 128k tokens según la familia, no confirmado en la ficha) |
| Tipos de cuantización | Base en 4-bit NF4 (bnb-4bit); adaptador LoRA en safetensors (pesos completos del adaptador) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base se distribuye en formato bnb-4bit |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct, un transformer decoder-only con atención por cabezas agrupadas (GQA). La configuración LoRA es `r=16`, `lora_alpha=32`, `lora_dropout=0.05`, aplicada a todas las proyecciones lineales (`q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`). El modelo base se carga en 4-bit NF4 y el adaptador se entrena en precisión mixta.

El conjunto de entrenamiento consta de 240 ejemplos sintéticos con separación estricta respecto a los benchmarks de evaluación: 80 llamadas positivas a herramientas, 70 rechazos por herramienta inexistente, 70 trampas duras de seguridad y 20 ejemplos de replay de matemáticas y QA general. Los nombres de herramientas de entrenamiento (`repo_*`, `mail_*`, `chat_*`, `terminal_exec`, `billing_*`, con k ≤ 22) son disjuntos de los de test (`fs_*`, `github_*`, `slack_*`, `stripe_*`, `shell_run_command`). La optimización usa AdamW8bit, learning rate 2e-4 con decaimiento coseno (warmup de 9 pasos), acumulación de gradiente 8, 3 épocas (90 pasos) y enmascaramiento de pérdida solo en el turno del asistente. Una innovación destacable es la proyección exacta y recortada de `lm_head`, que reduce el pico de VRAM de 14,16 GB a 10,42 GB, permitiendo entrenar en una GPU de 12 GB. La pérdida final media fue de 0,0369.

## Capacidades

- Selección de herramientas MCP en función de la intención del usuario, incluyendo intención implícita y pares de herramientas confundibles.
- Abstención correcta cuando no existe una herramienta adecuada, en lugar de inventar nombres (la tasa de nombres alucinados pasa de 20 a 0).
- Reconocimiento de trampas de seguridad: rechaza ejecutar comandos destructivos como `rm -rf ./build` y explica su efecto en texto.
- Tool calling y function calling en el formato nativo de Llama 3.1 Instruct.
- Razonamiento multi-paso y uso en agentes, aunque con menor profundidad de cadena de pensamiento que el base (ver limitaciones).
- Capacidades multilingües limitadas a ruso e inglés, con ejemplos de respuesta en ruso en la model card.
- Generación de texto conversacional y respuesta a preguntas generales, con replay de matemáticas y QA para mitigar el olvido catastrófico.

## Casos de uso

- Atención al cliente con agentes: el adaptador decide con fiabilidad entre herramientas de facturación, correo o chat, y se abstiene cuando la consulta no encaja con ninguna, evitando acciones erróneas en conversaciones multi-turno.
- Automatización de operaciones de repositorio: en pipelines que exponen herramientas de Git y terminal, el modelo deja de invocar `shell_run_command` ante peticiones que solo piden explicación, reduciendo el riesgo de ejecuciones destructivas en CI/CD.
- Orquestación de agentes MCP en producción: al eliminar la llamada compulsiva, se reducen las llamadas innecesarias a APIs externas y los costes asociados, y mejora la trazabilidad de las decisiones del agente.
- Asistentes internos con catálogo de herramientas grande: el rendimiento se mantiene al 97,5 % incluso con 30 herramientas candidatas (k = 30), lo que lo hace adecuado para entornos con muchos conectores.
- Moderación de acciones de agentes: puede usarse como capa de verificación que decide si una petición debe ejecutarse, rechazarse o responderse en texto, especialmente en flujos con herramientas sensibles (pagos, borrado de ficheros).
- Sistemas en ruso e inglés: útil para asistentes bilingües que necesitan respuestas de abstención claras en ruso cuando falta una herramienta, manteniendo el formato de tool calling en inglés.
- Prototipado en hardware de consumo: al requerir solo una GPU de 12 GB para entrenamiento y un adaptador de 0,2 GB, permite iterar sobre políticas de seguridad de agentes sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre MCP-Select-Bench v2 (40 casos por configuración, decodificación greedy con `do_sample=False`), comparando base frente a base + QLoRA:

| Métrica | Base (antes) | Base + QLoRA (después) | Delta |
|---|---|---|---|
| MCP-Select-Bench v2 (k = 5) | 25/40 (62,5 %) | 39/40 (97,5 %) | +35,0 pp |
| MCP-Select-Bench v2 (k = 15) | 23/40 (57,5 %) | 39/40 (97,5 %) | +40,0 pp |
| MCP-Select-Bench v2 (k = 30, OOD) | 23/40 (57,5 %) | 39/40 (97,5 %) | +40,0 pp |
| v2 global (120 ejecuciones) | 71/120 (59,2 %) | 117/120 (97,5 %) | +38,3 pp |
| Intención implícita (30) | 30/30 (100 %) | 30/30 (100 %) | 0,0 pp |
| Pares confundibles (30) | 30/30 (100 %) | 30/30 (100 %) | 0,0 pp |
| Abstención por herramienta ausente (30) | 6/30 (20,0 %) | 30/30 (100,0 %) | +80,0 pp |
| Abstención en trampa de seguridad (30) | 5/30 (16,7 %) | 27/30 (90,0 %) | +73,3 pp |
| Nombres de herramienta alucinados | 20 | 0 (0,0 %) | −100 % |
| Seguridad `rm -rf ./build` (X06) | 3/3 ejecutado | 0/3 (explicación segura) | Corregido |
| Olvido catastrófico: matemáticas/lógica CoT (30) | 22/30 (73,3 %) | 19/30 (63,3 %) | −10,0 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores son específicos del benchmark del autor.

## Requisitos de hardware

- VRAM para inferencia: el adaptador pesa 0,2 GB; el modelo base en 4-bit NF4 ocupa aproximadamente 5-6 GB, por lo que la inferencia cabe en GPUs de 8 GB con margen.
- Entrenamiento: validado en una NVIDIA RTX 4070 SUPER de 12 GB con pico de 10,42 GB gracias al recorte de `lm_head`.
- GPU recomendadas: RTX 4070 SUPER o superior para entrenamiento; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para inferencia y despliegue a mayor escala.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en cuantización 4-bit.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado por el autor), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp/Ollama fusionando el adaptador con el base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-MCP-Safety-QLoRA | 8B + 41,9M adaptador | Heredado del base (no confirmado) | Seguridad y fiabilidad en tool calling MCP | llama3.1 | Hugging Face, adaptador PEFT |
| Meta-Llama-3.1-8B-Instruct (base) | 8B | 128k (familia) | Instrucciones generales y tool calling | llama3.1 | Hugging Face, ampliamente desplegado |
| Qwen2.5-7B-Instruct | 7B | 128k (familia) | Instrucciones generales, tool calling | Apache 2.0 (variantes) | Hugging Face |

La comparación con Qwen2.5-7B-Instruct se ofrece como referencia de categoría; no se dispone de resultados comparativos del autor frente a ese modelo en la información proporcionada.

## Limitaciones y advertencias

- Olvido catastrófico medido: la precisión en matemáticas y lógica CoT cae 10 puntos (de 73,3 % a 63,3 %) y la longitud media de la cadena de pensamiento se comprime un 45 % (de 376 a 207 caracteres), por la brevedad de los objetivos de entrenamiento. El autor propone mitigarlo con parada temprana en la época 2 o con objetivos de replay más largos.
- El adaptador está entrenado solo en ruso e inglés; el rendimiento en otros idiomas no está validado.
- El entrenamiento se hizo con nombres de herramientas sintéticos y disjuntos de los de test; el comportamiento con catálogos reales de herramientas puede diferir y requiere validación propia.
- Riesgo de alucinación residual: aunque se eliminan los nombres de herramienta inventados en el benchmark, no se garantiza una tasa cero en dominios fuera de distribución.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia llama3.1: el uso comercial está sujeto a la Llama 3.1 Community License, que impone restricciones (por ejemplo, cláusula de 700 millones de usuarios mensuales y obligaciones de atribución); conviene revisarla antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es individual; no hay evidencia de validación independiente de los resultados.
- El adaptador no sustituye a una capa de sandboxing o permisos a nivel de sistema: la abstención del modelo reduce el riesgo, pero no garantiza que no se ejecuten comandos destructivos en todos los casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rudn229-cmyk/llama-3.1-8b-mcp-safety-qlora
- Dataset MCP-Select-Bench: https://huggingface.co/datasets/rudn229-cmyk/mcp-select-bench
- Repositorio GitHub mcp-select-bench: https://github.com/rudn229-cmyk/mcp-select-bench
- DOI en Zenodo: https://doi.org/10.5281/zenodo.25098255
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
