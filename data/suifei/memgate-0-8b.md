# suifei/MemGate-0.8B

## Resumen

MemGate-0.8B es un modelo de lenguaje especializado de 0,8 mil millones de parámetros, desarrollado por el usuario suifei y afinado a partir de Qwen/Qwen3.5-0.8B. Su función no es conversacional general, sino actuar como controlador de memoria a largo plazo para agentes: recibe las memorias recuperadas y los turnos recientes de diálogo y devuelve operaciones JSON compactas y estrictas (ADD, UPDATE, DELETE o NOOP) que indican qué escribir, actualizar o eliminar en el almacén de memoria persistente.

El problema que aborda es la contaminación de memoria en agentes: los sistemas basados en RAG con solo adición acumulan información obsoleta o irrelevante. MemGate filtra la información efímera (traducciones, charlas triviales, consultas puntuales) y gestiona actualizaciones y borrados con identificadores explícitos, reduciendo el tamaño del contexto que consume el lector final. Está diseñado para ejecutarse en CPU mediante llama.cpp como servidor MCP, sin ocupar VRAM de GPU junto al modelo principal.

Técnicamente es un fine-tune de un transformer denso de 0,8B, entrenado sobre 3.000 ejemplos destilados de un profesor mayor (Qwen4-35B-A3B-FP8) y evaluado sobre 200 muestras de validación reservadas. Su relevancia actual radica en que propone un componente de memoria desacoplado, barato y local para arquitecturas de agentes con tool calling y protocolo MCP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-0.8B, familia qwen3_5_text) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 y Q4_K_M (GGUF), FP8, NVFP4, MLX; pesos originales safetensors |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, FP8, NVFP4, MLX |

## Arquitectura y entrenamiento

MemGate-0.8B parte de Qwen3.5-0.8B, un transformer denso de aproximadamente 752 millones de parámetros. El ajuste fino transforma el modelo base en un generador de operaciones de memoria con esquema JSON estricto, mediante un contrato de inferencia definido en el mensaje de sistema (en chino) que especifica los tipos de operación, los campos obligatorios y las reglas de filtrado. Se recomienda desactivar el modo de razonamiento (enable_thinking=False) y decodificar con temperatura 0.

El entrenamiento se realizó sobre 3.000 ejemplos destilados de un modelo profesor mayor (Qwen4-35B-A3B-FP8) y la evaluación se hizo sobre 200 muestras reservadas de la misma distribución. No se detalla en la información disponible la composición exacta del dataset, el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. La innovación principal no es arquitectónica, sino de contrato de salida: forzar la emisión de JSON válido y compacto con identificadores de destino (target_id) para operaciones de actualización y borrado.

## Capacidades

- Generación de operaciones de memoria en JSON estricto: ADD, UPDATE, DELETE y NOOP.
- Extracción de hechos atómicos, preferencias, proyectos y restricciones a partir de diálogo.
- Filtrado de ruido conversacional: descarta charlas triviales, traducciones y consultas puntuales mediante NOOP.
- Gestión de actualizaciones y borrados con identificador de destino (target_id), evitando duplicados.
- Intercepción anti-contaminación: detecta que una nueva información no aporta nada y devuelve lista vacía.
- Integración como servidor MCP (stdio/HTTP) junto a modelos principales.
- Soporte multilingüe limitado a chino e inglés.
- Compatible con vLLM, transformers y llama.cpp en CPU puro.

## Casos de uso

- Memoria a largo plazo de agentes conversacionales: el modelo se intercala entre turnos para decidir qué persistir en base de datos, manteniendo el almacén limpio y evitando que el agente recuerde datos efímeros.
- Reducción del contexto del lector: al consolidar memorias en hechos atómicos, el contexto de entrada del modelo principal se reduce drásticamente (de 2.854 a 227 tokens de media en la prueba LongMemEval Oracle), lo que abarata la inferencia.
- Servidor MCP local sin GPU: desplegado con llama.cpp en Q8_0, opera en CPU con unos 1,1 GiB de RSS, liberando la VRAM para el modelo principal.
- Asistentes personales con actualización de preferencias: cuando el usuario cambia un dato (por ejemplo, su ciudad o su horario), el modelo emite UPDATE sobre la memoria existente en lugar de añadir una nueva entrada contradictoria.
- Sistemas de atención al cliente multi-sesión: consolida el historial de cada cliente en hechos estables y descarta consultas puntuales, mejorando la coherencia entre sesiones.
- Pipelines de agentes con protocolo MCP: se integra como herramienta de memoria en arquitecturas de agentes que ya usan tool calling, aportando gestión de estado persistente sin coste de API externa.

## Benchmarks y rendimiento

| Métrica (200 muestras de validación) | Qwen3.5-0.8B (base) | MemGate-0.8B |
|---|---:|---:|
| Tasa de JSON válido | 45,5 % | 100,0 % |
| Cumplimiento estricto de esquema | 45,5 % | 100,0 % |
| Tasa de target_id alucinado | 0,5 % | 0,0 % |
| Intercepción NOOP (anti-contaminación) | 35,4 % | 100,0 % |
| Tasa de falsos negativos | 3,3 % | 0,8 % |
| F1 de target_id en UPDATE/DELETE | 31,0 % | 73,4 % |

Pruebas de extremo a extremo con lector y juez Qwen4-35B-A3B-FP8:

| Prueba | MemGate | RAG solo-adición |
|---|---:|---:|
| LongMemEval Oracle inglés (30 preguntas) | 13/30 | 23/30 |
| Actualizaciones de conocimiento (Oracle) | 1/10 | 7/10 |
| Abstención en preguntas sin respuesta | 10/10 | 10/10 |
| LongMemEval-S inglés (30 preguntas) | 15/30 | 28/30 |
| Rebanada de actualización inglés (50 preguntas) | 2/50 | 43/50 |
| Rebanada china exploratoria (6 preguntas) | 0/6 | 6/6 |

Latencia en CPU (Apple M6, 12 núcleos, 32 GiB, Q8_0, llama.cpp -ngl 0 -t 4 -c 8192):

| Medición | Muestra | Resultado |
|---|---:|---:|
| Consolidación media | 29 turnos | 1.396,5 ms |
| Throughput secuencial | 29 turnos | 0,72 turnos/s |
| Recuperación híbrida media | 6 consultas, top 6 | 3,6 ms |
| RSS máximo del gate | 29 muestras | 1.153,3 MiB |
| RSS del proceso Python (BGE, SQLite) | 1 muestra | 148,2 MiB |

## Requisitos de hardware

- Inferencia en CPU viable: Q8_0 con llama.cpp, unos 1,1 GiB de RSS y sin capas en GPU (-ngl 0).
- VRAM estimada en GPU: no disponible; con cuantización Q8_0 el modelo ronda 1 GB de pesos, por lo que cabría en cualquier GPU consumer con 2 GB o más.
- GPU recomendadas: no se especifican; por tamaño, cualquier RTX 3060 o superior es suficiente, aunque el diseño prioriza CPU.
- Cabe en GPU consumer: sí, con amplio margen en cualquier tarjeta moderna.
- Opciones de despliegue: llama.cpp (llama-server), vLLM, transformers, servidor MCP del repositorio (stdio/HTTP).
- Latencia y throughput: 1.396,5 ms de consolidación media y 0,72 turnos/s en CPU Apple M6; recuperación híbrida de 3,6 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemGate-0.8B | 752 M | No disponible | Controlador de memoria JSON | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | ~0,8 B | No disponible | Generación de texto general | No disponible | Hugging Face |
| RAG solo-adición (referencia) | No aplica | No aplica | Memoria por acumulación | No aplica | Patrón de diseño |

La comparación relevante es frente al modelo base, que sin ajuste solo produce JSON válido el 45,5 % de las veces, y frente al patrón RAG de solo adición, que obtiene mejores respuestas finales en las pruebas de extremo a extremo pero no gestiona actualizaciones ni borrados. No se dispone de datos de otros controladores de memoria comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior al RAG solo-adición en las pruebas de extremo a extremo: 13/30 frente a 23/30 en LongMemEval Oracle y 15/30 frente a 28/30 en LongMemEval-S.
- Las actualizaciones de conocimiento son su punto débil: 1/10 y 2/50 en las rebanadas de actualización, frente a 7/10 y 43/50 del RAG.
- Rendimiento muy bajo en chino en la prueba exploratoria: 0/6 frente a 6/6 del RAG.
- El JSON inválido provoca fallos de escritura silenciosos: ocurrió en 7 de 4.003 ventanas de historial en LongMemEval-S.
- Las métricas de validación se midieron sobre la misma distribución que el entrenamiento, por lo que pueden no generalizar a otros dominios.
- Idiomas limitados a chino e inglés; no hay evidencia de soporte para castellano.
- Riesgo de alucinación en identificadores de destino, aunque medido en 0,0 % en la validación.
- Requiere un contrato de inferencia estricto (mensaje de sistema en chino, temperatura 0, thinking desactivado); desviarse de él degrada la salida.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan garantías ni limitaciones adicionales del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suifei/MemGate-0.8B
- Repositorio GitHub y servidor MCP: https://github.com/suifei/memgate-mcp
- Derivados GGUF Q8_0/Q4_K_M: https://huggingface.co/suifei/MemGate-0.8B-GGUF
- Derivado FP8: https://huggingface.co/suifei/MemGate-0.8B-FP8
- Derivado NVFP4: https://huggingface.co/suifei/MemGate-0.8B-NVFP4
- Derivado MLX: https://huggingface.co/suifei/MemGate-0.8B-MLX
- Resultados LongMemEval Oracle: https://github.com/suifei/memgate-mcp/blob/main/benchmarks/results/longmemeval_oracle.md
- Informe v1 y análisis de errores: https://github.com/suifei/memgate-mcp/blob/main/benchmarks/results/v1_report.md
- Perfil de CPU y reproducción: https://github.com/suifei/memgate-mcp/blob/main/benchmarks/results/cpu_profile.md
- Informes de benchmark de extremo a extremo: https://github.com/suifei/memgate-mcp/tree/main/benchmarks/results
- Implementación del servidor de memoria: https://github.com/suifei/memgate-mcp/blob/main/memory_mcp.py
