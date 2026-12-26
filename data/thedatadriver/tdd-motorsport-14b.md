# Thedatadriver/tdd-motorsport-14b

## Resumen

TDD-Motorsport-14B es un modelo de lenguaje de 14.768.307.200 parámetros especializado en ingeniería de competición, desarrollado por The Data Driver sobre el modelo base Qwen/Qwen3-14B. Está afinado para cubrir múltiples categorías del automovilismo (Fórmula 1, FIA F2, FIA F3, FIA WEC e IMSA WeatherTech) y resuelve un problema concreto: la consulta de normativa FIA, la generación de SQL de solo lectura sobre históricos de resultados y la invocación estructurada de herramientas mediante el protocolo MCP (Model Context Protocol).

El modelo se publica en formato GGUF con cuantización Q4_K_M (9,00 GB), lo que permite ejecutarlo en una única GPU NVIDIA L4 con una latencia media declarada de 4,44 s. Su relevancia actual radica en que combina tool calling fiable (47 herramientas MCP) con un mecanismo de rechazo estricto ante datos no publicados, evitando que el modelo invente ganadores o márgenes de carrera.

La licencia es Apache 2.0 y los idiomas soportados se limitan al inglés. El contexto declarado en la configuración de Ollama es de 16.384 tokens, aunque el ejemplo de llama-server usa 32.768.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-14B, finetune) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuracion Ollama); 32.768 en el ejemplo de llama-server |
| Tipos de cuantizacion | Q4_K_M (4-bit, 9,00 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp y Ollama), Modelfile incluido |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso de aproximadamente 14,8 mil millones de parámetros, y se somete a dos fases de post-entrenamiento sobre una única GPU NVIDIA L4. La primera fase (14B-v1) cubre normativa FIA depurada, física de estrategia, SQL de solo lectura, trazas de rechazo y trazas de invocación MCP. La segunda fase (14B-v2) aplica un pulido "tool-first anti-memorization" que sustituye las respuestas memorizadas de resultados de carrera por llamadas estrictas a herramientas en vivo, hasta 16.384 tokens de contexto.

Los datos de entrenamiento abarcan 2,38 millones de filas históricas (Fórmula 1 1950-2026, FIA WEC 2011-2026, IMSA WeatherTech 2018-2026, FIA Formula 2 2021-2026), 80 reglamentos oficiales FIA (2014-2027) y física atmosférica NASA POWER (1981-2026). El autor declara un 0 % de solapamiento con el conjunto de evaluación. No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La decodificación se recomienda con `--reasoning-format deepseek` y temperatura entre 0,1 y 0,2.

## Capacidades

- Generación de texto especializada en ingeniería de competición y estrategia de carrera.
- Invocación de 47 herramientas MCP orientadas a Fórmula 1, F2, F3, WEC, IMSA y telemetría turno a turno.
- Consulta de normativa FIA (deportiva, técnica, operativa y financiera) sin fabricar números de artículo ni enlaces PDF.
- Física de estrategia: pendientes de degradación de neumáticos, ventanas de undercut/overcut, descuentos de parada por Safety Car, corrección por combustible y rotaciones de tripulación en resistencia.
- Generación de SQL estándar de solo lectura sobre historiales de resultados.
- Tool calling y function calling estructurado.
- Rechazo estricto ante resultados de Grandes Premios no publicados o timing no disponible.
- Modo de razonamiento compatible con etiquetas think (opción `--reasoning-format deepseek`).
- Sin capacidades de visión ni audio disponibles.

## Casos de uso

- Consulta de normativa FIA en tiempo real: el modelo responde preguntas sobre reglamentos sporting, technical, operational y financial sin inventar artículos ni enlaces. Es adecuado porque logra 20/20 en el eje FIA Regulations del benchmark declarado.
- Ingeniería de estrategia de carrera: calcula ventanas de undercut/overcut, degradación de neumáticos y efecto de Safety Car a partir de las herramientas MCP de estrategia Monte Carlo, con 20/20 en Strategy Physics.
- Analítica sobre históricos con SQL: genera consultas de solo lectura contra las 2,38 millones de filas de resultados, útil en pipelines de BI para escuderías o medios.
- Agente conversacional con MCP: enruta peticiones a 47 herramientas (timing, telemetría, normativa, SQL) con 15/15 en el benchmark y 10/10 en la auditoría Gate 2 sin alucinaciones.
- Asistente de datos de telemetría turno a turno: interpreta y responde consultas sobre vueltas y sectores con 90 % en Telemetry & Data.
- Integración en aplicaciones de resistencia (WEC/IMSA): gestiona rotaciones de tripulación, estrategia de combustible y normativa específica de endurance.
- Atención a aficionados y media: responde sobre clasificaciones y resultados históricos sin inventar datos, rechazando explícitamente lo no publicado (86,7 % en Strict Refusal).
- Despliegue en portátil o entornos de bajo presupuesto: la cuantización Q4_K_M de 9 GB cabe en GPUs de consumo, permitiendo prototipado local de agentes de automovilismo.

## Benchmarks y rendimiento

Resultados declarados por el autor en TDD-Motorsport-Bench v1.0 (100 casos bloqueados, 0 % solapamiento) y auditoría Gate 2 con 47 herramientas a 16.384 tokens. Todos los valores son los reportados en la model card y no han sido verificados externamente.

| Metrica | Resultado |
|---|---:|
| Overall Pass Rate | 95,0 % (no verificado) |
| FIA Regulations | 100,0 % (no verificado) |
| Strategy Physics | 100,0 % (no verificado) |
| MCP Tool Calling | 100,0 % (no verificado) |
| BigQuery SQL | 90,0 % (no verificado) |
| Telemetry & Data | 90,0 % (no verificado) |
| Strict Refusal | 86,7 % (no verificado) |
| Gate 2 (47 herramientas, audit anti-memorización) | 10/10, 0 alucinaciones |

Comparativa interna del autor en el mismo benchmark:

| Modelo | Parametros | Quant | Overall | Latencia media (L4) |
|---|---:|---|---:|---:|
| tdd-motorsport-8b (v8) | 8B | Q4_K_M | 91,0 % | 2,80 s |
| tdd-motorsport-14b (v1) | 14B | Q4_K_M | 95,0 % | 4,53 s |
| TDD-Motorsport-14B (v2, esta release) | 14B | Q4_K_M | 95,0 % | 4,44 s |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10 y 12 GB en Q4_K_M (peso de 9,00 GB más overhead de contexto a 16K-32K).
- GPU recomendadas a producción: NVIDIA L4 (la que usa el autor, latencia media 4,44 s); también viable en A10G, RTX 4090 o RTX 4080.
- GPU de consumo compatibles: RTX 3090, RTX 4090, RTX 4080; en equipos con 16 GB de VRAM encaja con margen para contexto.
- Opciones de despliegue: Ollama (`ollama run hf.co/Thedatadriver/tdd-motorsport-14b:Q4_K_M`), llama.cpp (`llama-server` con `--flash-attn on`, `--jinja`, `--reasoning-format deepseek`) y Modelfile incluido.
- Latencia declarada: 4,44 s de media en NVIDIA L4.
- vLLM y TGI: no confirmados por el autor; el repo solo documenta GGUF para llama.cpp y Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (TDD-Bench) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| TDD-Motorsport-14B (v2) | 14B | 16K-32K | 95,0 % | Apache 2.0 | GGUF/Ollama en HF |
| tdd-motorsport-8b (v8) | 8B | 16K (declarado en su repo) | 91,0 % | Apache 2.0 | GGUF/Ollama en HF |
| Qwen/Qwen3-14B (base) | 14B | no especificado en la info | no disponible | Apache 2.0 | HF |
| Otros modelos de automovilismo especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparación frente a modelos generalistas como Llama 3.1 8B o Mistral 7B en el benchmark del autor; el autor sólo compara con versiones previas de su propia familia.

## Limitaciones y advertencias

- Sesgos: el modelo está entrenado exclusivamente con datos de competición oficiales; puede presentar sesgo hacia categorías con más datos (Fórmula 1 y WEC).
- Alucinación: aunque aplica rechazo estricto, sigue siendo un modelo de lenguaje; el propio autor advierte de usar herramientas en vivo para resultados de carrera.
- Idiomas: sólo inglés; no está validado para castellano ni otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las salvaguardas del Qwen3-14B original.
- En producción: obligatorio fijar temperatura entre 0,1 y 0,2 para tool calling y SQL deterministas; sin herramientas de timing o SQL el modelo rechazará consultas de resultados no publicados.
- La auditoría Gate 2 reporta 10/10 sólo frente a una prueba de 10 prompts; la cobertura completa de 47 herramientas no está validada por terceros.
- Todos los resultados del benchmark son declarados por el autor y no han sido verificados externamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thedatadriver/tdd-motorsport-14b
- Modelo hermano 8B: https://huggingface.co/Thedatadriver/tdd-motorsport-8b
- Plataforma del autor: https://thedatadriver.app
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Dataset de evaluación: Thedatadriver/TDD-Motorsport-Bench-v1.0 (no disponible enlace directo; referencia en la model card)
