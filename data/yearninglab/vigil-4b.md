# yearningLab/Vigil-4B

## Resumen

Vigil-4B es un modelo de lenguaje de 4.205.751.296 parámetros desarrollado por yearningLab y afinado (fine-tuning) a partir de Qwen/Qwen3.5-4B. Su propósito es la auditoría de cambios SQL (SQL change-audit) en entornos de gobierno de bases de datos, integrado de forma nativa con Yearning v4, una herramienta open source de gestión y aprobación de cambios de base de datos. Resuelve el problema de revisar sentencias SQL antes de aplicarlas en producción, detectando riesgos, políticas incumplidas y cambios peligrosos sin depender de APIs en la nube.

Es relevante ahora porque permite ejecutar la auditoría completamente on-premise, dentro del cortafuegos de la empresa, sin exponer el SQL ni los literales a servicios externos. El modelo está especializado en salida estructurada, razonamiento y seguimiento estricto de protocolos de reglas, con soporte declarado para chino (zh) e inglés (en). Se publica bajo licencia Apache 2.0 en formatos BF16 safetensors, GGUF Q8_0 (4.48 GB) y MLX 8-bit, y su contexto de entrenamiento es de 16K tokens con 32K en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Qwen3.5-4B, Qwen3.5 Text) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16K en entrenamiento / 32K en inferencia |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q8_0 (4.48 GB), MLX 8-bit |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

Vigil-4B emplea la arquitectura Qwen3.5 Text de 4B parámetros, un transformer denso afinado sobre Qwen/Qwen3.5-4B. No se trata de un modelo Mixture of Experts. El modelo ha sido especializado para la tarea de auditoría de cambios SQL: evaluación de sentencias con múltiples reglas, producción de salida estructurada (structured-output) y razonamiento multi-step para emitir decisiones del tipo BLOCK / PASS / HOLD con claves de hallazgo (finding keys) registradas en un protocolo estricto.

La información disponible no detalla el número exacto de tokens de entrenamiento ni la composición del dataset. La model card documenta que el ajuste se orientó a la integración nativa con Yearning v4 y su motor Go de producción, que combina guardarraíles deterministas de AST (árbol sintáctico) con particionado semántico dual-track de reglas (denominado Arm 2b). Se declara además el cumplimiento estricto de protocolo (cero fugas de claves de hallazgo no registradas) y alta consistencia en pares contrafactuales. La model card menciona razonamiento (etiquetas think) y salida estructurada como capacidades entrenadas.

## Capacidades

- Generación de texto orientada a decisiones de auditoría de cambios SQL.
- Auditoría de sentencias SQL frente a listas extensas de reglas de gobernanza y políticas de base de datos.
- Razonamiento multi-step con modo de pensamiento (etiquetas think) para evaluar casos complejos.
- Salida estructurada con claves de hallazgo (finding keys) y protocolo estricto de formato.
- Capacidad de decisión binaria/triple (BLOCK / PASS / HOLD) y clasificación de severidad.
- Manejo de pares contrafactuales, manteniendo coherencia en la decisión ante variantes mínimas de un mismo caso.
- Soporte multilingüe en chino e inglés.
- Integración nativa con el motor Go de Yearning v4 (guardarraíles AST y particionado semántico).
- Ejecución privada on-premise, apta para desplegar dentro del cortafuegos corporativo.

## Casos de uso

- Auditoría de cambios SQL antes de producción: el modelo analiza cada sentencia de una solicitud de cambio en Yearning v4 y emite BLOCK / PASS / HOLD con claves de hallazgo, evitando aplicar cambios peligrosos sobre las bases de datos.
- Gobernanza de bases de datos sin salida a la nube: al ejecutarse on-premise bajo protocolo en claro (plaintext), permite que el SQL sensible y los literales no abandonen el perímetro, reduciendo además el falso positivo en SQL limpio (de 13,77% a 7,97% frente a la alternativa en la nube en el motor de producción).
- Revisión automatizada de migraciones: integrado en pipelines de despliegue, evalúa migraciones DDL (ALTER, DROP, índices) frente a políticas de la organización antes de su ejecución.
- Detección de sentencias de alto riesgo: identifica operaciones críticas (borrados masivos, cambios de esquema destructivos, consultas sin filtro) y las clasifica por severidad, permitiendo revisión humana dirigida.
- Control de cumplimiento (compliance) en entornos regulados: aplica reglas de gobernanza de forma consistente y reproducible, dejando por escrito la decisión y los hallazgos para auditorías posteriores.
- Filtrado previo con AST y revisión semántica: dentro del motor Yearning v4, el modelo trabaja junto a guardarraíles deterministas de AST que descartan tempranamente casos inválidos, concentrando el razonamiento del modelo en los casos que requieren juicio semántico.
- Revisión asistida para equipos de DBA: como punto de partida en la revisión humana, reduce el tiempo de triaje y mejora la consistencia en casos recurrentes.

## Benchmarks y rendimiento

Los resultados publicados se dividen en dos ámbitos: modelo en bruto y motor de producción Yearning v4.

**Ámbito 1: modelo en bruto sobre VigilBench-Blind-500 (n = 500, protocolo en claro)**

| Modelo | Decision Acc | Strict Acc | Mandatory F1 | Clean FPR | Pares contrafactuales (40) | Fugas de claves |
|---|---|---|---|---|---|---|
| Vigil-4B (BF16) | 92,40% (462/500) | 77,20% | 0,8623 | 4,00% | 34/40 (85,0%) | 0 |
| Vigil-4B (GGUF Q8_0) | 91,60% (458/500) | 75,80% | 0,8429 | 4,00% | 34/40 (85,0%) | 0 |
| DeepSeek-Flash (API en la nube) | 96,00% (480/500) | 93,60% | 0,9728 | 2,50% | 33/40 (82,5%) | 71 |

**Ámbito 2: motor de producción Yearning v4 (mismos 500 casos, subconjunto que supera el gateway, n = 313)**

| Candidato | Protocolo | Decision Acc | Block Recall | Clean FPR | Pares contrafactuales (33) | Fallo de protocolo |
|---|---|---|---|---|---|---|
| Motor AST Go (sin LLM) | — | 59,74% (187/313) | 26,09% | 3,62% (5/138) | 7/33 (21,2%) | 0 |
| Qwen3.5-4B base | Plaintext | 41,53% (130/313) | 39,75% | 5,80% (8/138) | 16/33 (48,5%) | 157 |
| Vigil-4B (BF16) | Plaintext | 88,82% (278/313) | 86,96% | 8,70% (12/138) | 27/33 (81,8%) | 0 |

Los datos resumidos en el texto de la model card indican, para el pipeline de producción completo, que Vigil-4B BF16 (Arm 2b) alcanza un 89,46% de Decision Acc frente al 87,86% de DeepSeek-Flash anonimizado, y reduce el Clean FPR de 13,77% a 7,97% (-5,84 pp, IC 95% [-11,28, -0,73]).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,4 GB para los 4.205.751.296 parámetros (sin contar overhead de contexto); nominalmente cabe holgadamente en GPU de 16-24 GB.
- GGUF Q8_0: 4,48 GB de pesos, apta para equipos de escritorio y servidores con 8-16 GB de VRAM.
- MLX 8-bit: pensado para Apple Silicon (chip unificado, entorno macOS).
- GPU recomendadas: puede ejecutarse en placas de consumo como RTX 4090 y RTX 3090; en entorno servidor, cualquier GPU con 8-16 GB o más es suficiente para inferencia. No requiere A100/H100, aunque pueden usarse.
- Si cabe en consumer GPU: sí, tanto en BF16 (en GPUs de 16-24 GB) como en Q8_0 (en GPUs de 8-12 GB).
- Opciones de despliegue: transformers (librería declarada), llama.cpp y Ollama mediante GGUF, MLX en Apple Silicon; no se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles (no se publican cifras de latencia ni de tokens/s en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modo de despliegue | Decision Acc (bruto) | Licencia |
|---|---|---|---|---|---|
| Vigil-4B (BF16) | 4,2B | 16K entreno / 32K inferencia | On-premise, local | 92,40% | Apache 2.0 |
| DeepSeek-Flash | No disponible | No disponible | API en la nube | 96,00% | No disponible |
| Qwen/Qwen3.5-4B (base) | ~4B | 16K en la config. de Vigil-4B | Local | 41,53% (en motor Yearning, subconjunto 313) | Apache 2.0 (según la base) |

La comparación muestra que el modelo base (Qwen3.5-4B) rinde sustancialmente peor en la tarea de auditoría SQL, y que el modelo en la nube (DeepSeek-Flash) obtiene mayor precisión en bruto, pero con 71 casos de fuga de claves no registradas frente a 0 en Vigil-4B. En el pipeline de producción Yearning v4, el modelo local en claro supera a la alternativa anonimizada en la nube. Otros modelos comparables de la misma especialidad: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado con datos en chino e inglés, el comportamiento fuera de estos idiomas no está avalado.
- Riesgo de alucinación: como modelo generativo, puede emitir claves de hallazgo o justificaciones incorrectas; la model card destaca un protocolo estricto y cero fugas de claves en la evaluación, pero no elimina el riesgo en casos atípicos.
- Limitaciones de contexto: la ventana es de 16K en entrenamiento y 32K en inferencia; listas de reglas o SQL muy extensos pueden superar el contexto.
- En el ámbito de modelo en bruto, Vigil-4B queda por debajo de DeepSeek-Flash en precisión (92,40% frente a 96,00%) y en Mandatory F1 (0,8623 frente a 0,9728); su ventaja aparece sobre todo en cumplimiento de protocolo y en despliegue privado de producción.
- Los datos de evaluación proceden del propio autor; conviene validar los resultados en el conjunto de datos de la organización antes de adoptarlo en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, con las obligaciones habituales de la licencia (incluida la preservación de avisos).
- En el subconjunto de producción, el Clean FPR de Vigil-4B BF16 es del 8,70% (frente a 3,62% del motor AST puro), por lo que conviene combinarlo con los guardarraíles deterministas.
- Caveat de integración: la ventaja reportada en producción se obtiene dentro del motor Go de Yearning v4 con particionado semántico y guardarraíles AST; fuera de ese pipeline, el rendimiento puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/yearningLab/Vigil-4B
- Repositorio Yearning (GitHub): https://github.com/cookieY/Yearning
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante MLX 8-bit: https://huggingface.co/yearningLab/Vigil-4B-MLX-8bit
- Demo Yearning v4 (frontend mock): https://demo.yearning.io/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
