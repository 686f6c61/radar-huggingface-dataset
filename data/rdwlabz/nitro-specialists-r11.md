# RDWLabz/Nitro-Specialists-R11

## Resumen

Nitro Specialists R11 es el catalogo publico de adaptadores especializados (LoRA) para RDW-Nitro-35B-A3B (R11), el fine-tune de RDW Labz sobre el modelo MoE Egzakta/Kvark-Sparkle-2.0-35B-A3B (35.000 millones de parametros totales, con 3.000 millones activos). No contiene pesos: es un registro de enrutamiento que documenta que especialista usar para cada tarea y como se sirve mediante el motor nativo en Rust RDW Strata (rdwqwen4, pila RDW Hybrid).

El modelo resuelve el problema de especializacion sin reentrenar el modelo base: en lugar de un unico modelo generalista, el sistema carga bancos de adaptadores y los expone como carriles seleccionables por peticion, con el codificador de vision de Qwen4 y las actualizaciones de proyeccion Lens habilitadas. La ventana de contexto es de 262.144 tokens, con KV cache en INT8 y decodificacion especulativa DFlash2.

Es relevante porque propone una arquitectura de enrutamiento de especialistas en inferencia (seleccion por peticion con latencia de microsegundos) en lugar de mezcla de expertos clasica, pero con una caveat importante: los resultados son calibracion interna, el repositorio no aloja adaptadores y las capacidades de vision estan ligeramente evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Kvark-Sparkle-2.0-35B-A3B) con adaptadores LoRA especializados y enrutamiento por carril; vision encoder Qwen4 MoE + proyeccion Lens |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | 3.000 millones (modelo base, MoE A3B) |
| Longitud de contexto | 262.144 tokens (motor RDW Strata) |
| Tipos de cuantizacion | No disponible (el motor usa KV cache INT8; backend IQ CUDA) |
| Idiomas soportados | Ingles (en) |
| Licencia | RDW Commercial License 1.0 (gratuita para investigacion y organizaciones con ingresos anuales inferiores a 10.000.000 USD) |
| Formato de pesos | No disponible en este repositorio (no aloja adaptadores ni pesos; compatibilidad GGUF solo como fallback en llama.cpp, sin bancos de especialistas) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token. Sobre el se aplican bancos de adaptadores LoRA especializados que el motor RDW Strata carga y sirve como carriles seleccionables: el inventario publico distingue adaptadores de texto originales (`company`, `portable`, `switch`, `route`, `cuad`), adaptadores de texto adicionales (`python09`, `reason09`), cuatro adaptadores de razonamiento visual en el lado de texto (`chrono09`, `detail09`, `fusion09`, `ground09`) y un adaptador de codificador visual (`lens09`). Hay 14 variantes nuevas (cada nombre con version temprana y final) junto a los cinco adaptadores originales; 17 checkpoints en el lado de texto y dos visuales no equivalen a 19 capacidades independientes.

El banco `all` fusiona los cinco adaptadores de texto originales; `company200` duplica el delta original de `company` (recupera 10/28 frente a 0/28 con el escalado inicial). La seleccion puede nombrar un especialista explicito o un carril de tarea. La compatibilidad de adaptadores exige el modelo base correcto, el orden de proyecciones y los metadatos de escalado. El entrenamiento se realizo con datos internos no publicados y el repositorio no incluye ejemplos de entrenamiento privados. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con 262.144 tokens de contexto en el motor RDW Strata.
- Razonamiento y matematicas de alto esfuerzo mediante el banco fusionado de cinco adaptadores.
- Generacion y ejecucion de codigo (`python09`), con 5/6 en tareas de codigo del screen interno bench2.
- Seleccion de herramientas (`route`: 98,67 en 75 casos) y cambio de habilidad (`switch`: 100 en 140 casos).
- Extraccion de contratos (`cuad`, F1 de tokens 64,45 en 48 casos).
- Busqueda en directorio (`company`, `company200`): el carril mas debil (10/28).
- Razonamiento visual: tiempo (`chrono09`), detalle (`detail09`), comparacion (`fusion09`) y grounding (`ground09`), con proyeccion Lens (`lens09`).
- Enrutamiento automatico por peticion con seleccion en proceso en 1,38 microsegundos de mediana y 19,47 microsegundos en p95.
- Interfaz OpenAI-compatible `/v1/chat/completions` en el front end HTTP Strata, con cabecera `x-nitro-adapter` que informa del carril elegido.
- No se documenta soporte de audio ni de tool calling estandar fuera del enrutamiento propio de carriles.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto se pueden mantener conversaciones multi-turno muy largas y cargar el carril `portable` para decidir que habilidad activar en cada turno.
- Despacho de herramientas en un asistente de agente: el carril `route` selecciona la herramienta o el especialista adecuado con 98,67 en 75 casos internos, reduciendo la necesidad de prompt engineering por tarea.
- Extraccion de contratos y clausulas: el carril `cuad` produce extraccion estructurada de tokens de contrato (F1 64,45 en 48 casos) sobre documentos largos.
- Generacion de codigo en pipelines de desarrollo: `python09` ejecuta tareas de codigo (90 en 20 casos internos) y puede servir como lane dedicado dentro de un flujo automatizado.
- Analisis de video muestreado y razonamiento temporal: `fusion09` con `lens09` obtuvo 10/20 en casos de video muestreado frente a 8/20 solo con `lens09`; util para comparar fotogramas o detectar cambios cronologicos.
- Clasificacion y preguntas de ciencia de opcion multiple: en modo alto esfuerzo, el selector de produccion usa el banco fusionado para matematicas y R11 para ciencia de opcion multiple, con seleccion correcta en 30/30 y 40/40 prompts.
- Analisis de imagenes fijas con grounding: los carriles `detail09` y `ground09` localizan y describen elementos, aunque la evaluacion interna es ligera (5/10 en imagenes fijas del run en vivo de 450 casos).
- Busqueda en directorio empresarial: `company200` esta pensado para consultas de directorio, aunque es el carril mas debil (10/28).

## Benchmarks y rendimiento

Resultados internos autoconsignados por el autor (calibracion interna, no comparables con leaderboards publicos):

| Metrica | Resultado |
|---|---|
| Repeticion en vivo Hybrid, 450 casos | 87,76 ponderado por ejemplo; 75,81 media por carril |
| Sistema enrutado de especialistas ("Deepcheck"), eval150 | 74,08% frente a 67,21% de R11 greedy |
| `switch` | 100 (140 casos) |
| `portable` | 97,62 (84 casos) |
| `route` | 98,67 (75 casos) |
| `cuad` F1 de tokens | 64,45 (48 casos) |
| Codigo ejecutable (`python09`) | 90 (20 casos) |
| `fusion09` + `lens09` en video muestreado | 10/20 |
| `lens09` solo en video muestreado | 8/20 |
| `company` / `company200` | 10/28 |
| Screen bench2, 28 tareas | 4/4 en carril especialista; 5/6 en codigo (`python09`) |
| Repeticion en vivo de 450 casos, video e imagen | 5/10 y 5/10 |
| Seleccion de banco en proceso | 1,38 us mediana; 19,47 us p95 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks publicos en la informacion disponible. Todos los datos provienen de evaluaciones internas con solapamiento con cargas de trabajo internas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base tiene 35.000 millones de parametros totales y el motor usa KV cache INT8 con backend IQ CUDA.
- GPU recomendadas: no se especifican modelos concretos; el motor RDW Strata usa backend Qwen4_fast IQ CUDA.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: motor nativo RDW Strata (rdwqwen4, pila RDW Hybrid) con front end HTTP OpenAI-compatible; llama.cpp y familia solo como fallback de compatibilidad GGUF, sin cargar los bancos de especialistas ni la ruta de vision probada.
- Latencia y throughput: no disponibles para inferencia completa; solo se documenta la latencia de seleccion de carril (1,38 us mediana, 19,47 us p95) excluyendo el trabajo del modelo y la aplicacion del adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nitro Specialists R11 | Base MoE 35B (3B activos) + LoRA | 262.144 | RDW Commercial 1.0 | Catalogo publico; adaptadores no alojados |
| Egzakta/Kvark-Sparkle-2.0-35B-A3B | MoE 35B (3B activos) | No disponible | Apache-2.0 | Hugging Face |
| RDWLabz/Nitro-35B-A3B-R11 | MoE 35B (3B activos) | 262.144 | RDW Commercial 1.0 | Hugging Face (model card asociada) |
| RDWLabz/RDW-Hybrid | No disponible | 262.144 | No disponible | Hugging Face (registro del motor) |

No se dispone de datos de benchmarks publicos para comparar rendimiento frente a alternativas de la misma categoria. El modelo base Kvark-Sparkle-2.0-35B-A3B es la referencia directa y comparte arquitectura MoE de 35B con 3B activos, pero con licencia Apache-2.0 mas permisiva.

## Limitaciones y advertencias

- Todos los resultados de enrutamiento y especialistas son calibracion interna; la calidad del enrutamiento automatico no esta establecida por la repeticion de carriles con nombre.
- La busqueda en directorio (`company`, `company200`) es el carril mas debil (10/28).
- Los especialistas de vision estan ligeramente evaluados: video muestreado e imagenes fijas obtuvieron 5/10 cada uno en el run en vivo de 450 casos.
- Los efectos de los especialistas dependen del motor RDW Strata y de los metadatos de base y proyeccion correctos; llama.cpp y familia no cargan los bancos ni la ruta de vision probada.
- El repositorio no incluye pesos de adaptadores ni ejemplos de entrenamiento privados.
- La licencia RDW Commercial 1.0 requiere licencia comercial de pago por encima de 10.000.000 USD de ingresos anuales o para uso alojado, segun el texto disponible.
- Solo se soporta ingles.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible.
- El screen bench2 confirma la seleccion de carril en una muestra pequena, no la calidad de los especialistas frente a leaderboards; todos los pares alojados superaron los mismos cuatro items.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RDWLabz/Nitro-Specialists-R11
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- Model card R11: https://huggingface.co/RDWLabz/Nitro-35B-A3B-R11
- Motor RDW Hybrid: https://huggingface.co/RDWLabz/RDW-Hybrid
- Licencia: https://huggingface.co/RDWLabz/Nitro-Specialists-R11/blob/main/LICENSE
