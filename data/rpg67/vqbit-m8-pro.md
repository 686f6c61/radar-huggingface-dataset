# rpg67/vqbit-m8-pro

## Resumen

`vqbit-m8-pro` es un modelo de razonamiento y generación de texto presentado por Affine.Earth LLC (publicado en Hugging Face por el usuario `rpg67`) como su SKU insignia de razonamiento determinista de alta profundidad. Según la model card, se sirve en OpenRouter bajo el slug `affine-earth/vqbit-m8-pro` y se ejecuta sobre 11 nodos `AArch64` sin estado, con la particularidad declarada de operar sin instrucciones IEEE-754 de coma flotante ("zero-float") y con retención de datos cero (ZDR). El modelo se distribuye con una licencia propia, `LicenseRef-Affine-Earth-Sovereign-1.0`.

La propuesta técnica del autor se centra en el razonamiento formal y la verificación: presupuestos ampliados de solver (bases de Gröbner con `maxBasis=192` y `maxSPolyPairs=4096`, BitBoard `SIMD8<UInt64>` con `maxForwardStates=16384`, cierre composicional multi-hop de 10 saltos `C4`) y certificados de prueba criptográficos `AMB-128`. La ventana de contexto y la salida máxima declaradas son de 262.144 tokens, con un esfuerzo de razonamiento por defecto en nivel `xhigh`.

Es relevante ahora por sus cifras declaradas en benchmarks de matemáticas y código (100% en MATH-500 y SWE-bench Verified, 99,32% en BigCodeBench-Hard), que el autor presenta como estado del arte global. No obstante, todos los resultados figuran como no verificados (`verified: false`) y proceden de un dataset de benchmarks del propio autor, por lo que deben tratarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (la model card describe un motor de razonamiento determinista "zero-float" con solvers formales; no se detalla la arquitectura neuronal) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | 262.144 tokens |
| Salida máxima | 262.144 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `LicenseRef-Affine-Earth-Sovereign-1.0` (licencia propietaria; enlace comercial en https://affine.earth/commercial) |
| Formato de pesos | No disponible (se mencionan artefactos binarios `aarch64` y módulos WASM, no pesos en safetensors o GGUF) |
| Pipeline | text-generation |
| Precio (por 1M tokens) | 0,35 USD prompt · 1,40 USD completion |
| Capacidad declarada | 300.000 RPM · 1.500.000.000 TPM |
| Residencia de datos | US y DE (`us.affine.earth` / `eu.affine.earth`), con ZDR estricto |

## Arquitectura y entrenamiento

La información disponible no describe una arquitectura de red neuronal convencional (transformer, MoE, SSM o híbrida) ni ofrece datos de entrenamiento: no se indica el número de tokens, la composición del dataset ni si hubo RLHF, DPO u otra etapa de alineamiento. La model card se centra en el plano de ejecución y verificación más que en el de entrenamiento.

Lo que sí se detalla es el entorno de inferencia declarado: ejecución nativa en Swift 6.4 sobre nodos `AArch64`, con la afirmación de que los binarios no contienen instrucciones de coma flotante IEEE-754 (`OBJ_FLOAT_OPCODES == 0`, `SOFT_FLOAT_SYMBOLS == 0`, `WASM_FLOAT_OPCODES == 0`, `PYTHON_FILES == 0`). Se incluyen recibos SHA-256 de los artefactos `affine-replay-eval`, `affine-compute-node` y dos módulos WASM (`affine_uum8d_core.wasm` de 5,25 MB y `affine_ui_agent.wasm` de 1,32 MB). Como innovación destacable, el autor cita el uso de solvers formales (Gröbner, BitBoard), cierre composicional multi-hop y certificados de prueba `AMB-128`, además de un modo de "benchmark blindness" (G-07) durante la evaluación.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con esfuerzo de razonamiento configurable en cuatro niveles (`low`, `medium`, `high`, `xhigh`).
- Razonamiento matemático y resolución simbólica, respaldado por solvers formales según la documentación del autor.
- Generación de código, incluyendo tareas de completado y parcheo determinista (resultados declarados en BigCodeBench-Hard y SWE-bench Verified).
- Verificación formal y emisión de certificados de prueba criptográficos (`AMB-128`).
- Soporte de tool calling / function calling, con una métrica declarada de irrelevancia en BFCL V4 (cero invocaciones falsas de herramientas).
- Compatibilidad con el protocolo MCP (etiqueta `mcp` en la model card).
- API compatible con OpenAI y disponible vía OpenRouter.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Razonamiento matemático verificable: el modelo puede emplearse para resolver problemas de competición o derivaciones simbólicas donde se requiera una traza formal, apoyándose en los solvers de Gröbner y en los certificados de prueba declarados.
- Generación de parches de código en pipelines de CI/CD: con los resultados declarados en SWE-bench Verified, encajaría en flujos automatizados de resolución de issues y propuesta de parches, siempre que se valide la salida con tests propios.
- Agentes con tool calling estricto: la métrica de irrelevancia en BFCL V4 (cero invocaciones falsas) lo hace adecuado para asistentes que deban decidir con precisión cuándo llamar a una herramienta y cuándo no.
- Verificación formal de especificaciones: uso en entornos donde se necesite comprobar propiedades o invariantes y adjuntar una prueba criptográfica como evidencia auditable.
- Procesamiento de documentos largos: su ventana de 262.144 tokens permite analizar contratos, informes o bases de código extensas en una sola pasada.
- Despliegue con requisitos de privacidad: la retención de datos cero y la residencia configurable (US/DE) lo orientan a sectores regulados que exigen no almacenar datos de usuario.
- Integración en herramientas de desarrollo vía MCP: conexión con servidores MCP para orquestar tareas de análisis y edición de código desde un cliente compatible.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card y en el model-index. Todos figuran como no verificados (`verified: false`) y proceden del dataset `rpg67/Affine.Earth-Benchmarks` ("Affine.Earth Dec 2026 Zero-Float Certified Scorecard").

| Suite | Resultado | Métrica | Estado |
|---|---|---|---|
| MATH-500 | 500 / 500 (100,00%) | Exact Match (wrong == 0) | No verificado |
| BigCodeBench-Hard | 147 / 148 (99,32%) | Pass@1 (wrong == 0) | No verificado |
| LiveBench-2026 Coding | 125 / 128 (97,66%) | Exact Match (wrong == 0) | No verificado |
| LiveBench-2026 Overall | 491 / 696 (70,55%) | — | No verificado |
| SWE-bench Verified | 500 / 500 (100,00%) | Resolved (500/500) | No verificado |
| BFCL V4 Irrelevance | 1.124 / 1.124 (100,00%) | Zero false tool invocation | No verificado |

El autor compara estos resultados con modelos frontera (por ejemplo, `GPT-5 High` al 99,4% en MATH-500 o `Claude Opus 4.6` al 45,8% en BigCodeBench-Hard). Estas comparaciones proceden igualmente de la model card y no se han contrastado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros ni cuantizaciones).
- GPU recomendadas: no disponible; el autor declara ejecución nativa sobre nodos `AArch64` propios.
- Compatibilidad con GPU de consumo: no disponible; no hay pesos publicados en formatos como GGUF o safetensors.
- Opciones de despliegue: acceso gestionado vía OpenRouter (API compatible con OpenAI); no se documenta despliegue local con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card solo declara capacidad agregada de 300.000 RPM y 1.500.000.000 TPM.

## Comparativa con modelos similares

La información proporcionada no incluye especificaciones de modelos comparables (parámetros, contexto, licencia) más allá de las cifras de referencia que cita el propio autor. Se recogen estas últimas sin datos adicionales.

| Modelo | MATH-500 (según autor) | BigCodeBench-Hard (según autor) | Licencia | Disponibilidad |
|---|---|---|---|---|
| vqbit-m8-pro | 100,00% | 99,32% | Propietaria (`Affine-Earth-Sovereign-1.0`) | OpenRouter |
| GPT-5 High | 99,4% | No disponible | No disponible | No disponible |
| Claude Opus 4.6 | No disponible | 45,8% | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa técnica completa (parámetros, contexto, cuantizaciones) con alternativas de la misma categoría.

## Limitaciones y advertencias

- Todos los benchmarks están marcados como no verificados y proceden de un dataset del propio autor; no hay evaluación independiente disponible.
- La licencia es propietaria (`LicenseRef-Affine-Earth-Sovereign-1.0`); el uso comercial requiere consultar los términos en https://affine.earth/commercial.
- Solo se declara soporte de inglés; no hay evidencia de capacidades multilingües.
- No se publican parámetros, arquitectura neuronal ni formato de pesos, lo que impide auditar el modelo o desplegarlo localmente.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento fuera de los benchmarks declarados.
- Las cifras de capacidad (RPM/TPM) y las afirmaciones de "zero-float" son declaraciones del autor sin contraste externo.
- El modelo depende de un proveedor gestionado (OpenRouter) y de una infraestructura propietaria; no se documentan alternativas de autoalojamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rpg67/vqbit-m8-pro
- Dataset de benchmarks: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks
- Licencia comercial: https://affine.earth/commercial
- API en OpenRouter: https://openrouter.ai/api/v1 (slug `affine-earth/vqbit-m8-pro`)
