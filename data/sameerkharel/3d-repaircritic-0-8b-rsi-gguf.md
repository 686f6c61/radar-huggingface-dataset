# sameerkharel/3D-RepairCritic-0.8B-RSI-GGUF

## Resumen

3D-RepairCritic-0.8B-RSI-GGUF es la version cuantizada en formato GGUF del modelo sameerkharel/3D-RepairCritic-0.8B-RSI, un "critico" multimodal de 0,8B parametros (772.845.888 pesos segun los metadatos del Hub) especializado en evaluar y detectar reparaciones en escenas 3D, con integracion directa con un servidor MCP de Blender. Lo publica el usuario sameerkharel bajo licencia Apache 2.0 y esta pensado para ejecutarse en hardware muy modesto: CPUs de portatil, Apple Silicon o GPUs de 2 GB.

El modelo parte de Qwen3.5-0.8B y ha sido refinado mediante un proceso de "RSI" (recursive self-improvement) en cuatro generaciones, combinando destilacion supervisada de alta resolucion y ciclos de Vision GSPO con un oraculo autonomo de Blender. El resultado es un critico de razonamiento visual y de proceso que evalua si una reparacion geometrica es correcta, con un F1 de 93,8% en la categoria Real+Cloth (evaluacion completa) sobre 280 escenas de test no vistas.

Su relevancia ahora es practica: demuestra que un modelo de 0,8B cuantizado a 4 bits (~500 MB) puede servir de componente de evaluacion dentro de un flujo agentico de Blender sin depender de GPUs dedicadas, lo que abre la puerta a criticos ligeros en pipelines de edicion 3D asistida por IA en equipos de sobremesa. El modelo existe desde el 26 de diciembre de 2026 y cuenta con 0 descargas y 0 likes en el momento de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-0.8B, con proyector de vision BF16-mmproj) |
| Parametros totales | 772.845.888 (~0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (~500 MB) y Q8_0 (~850 MB), ademas del proyector de vision BF16-mmproj |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se apoya en Qwen3.5-0.8B como backbone con capacidad de vision, al que se anade un proyector visual (BF16-mmproj, obligatorio para el pipeline multimodal). Los tags del repositorio apuntan a un modelo conversacional ("conversational") orientado a inferencia de borde y CPU. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo distintivo es el procedimiento de refinamiento "RSI" en cuatro generaciones documentado por el autor. La Gen 0 es el Qwen3.5-0.8B sin tocar, con un 0,0% de F1 en todas las metricas. La Gen 1 aplica destilacion supervisada balanceada a alta resolucion, llegando a 84,4% en Real+Cloth Full F1 y 0,0% de falsas alarmas en escenas limpias. La Gen 2 introduce un primer bucle RSI con Vision GSPO autominado sobre fallos detectados, subiendo a 76,2% en la variante img-only pero disparando las falsas alarmas al 48,9%. La Gen 3, con un segundo bucle RSI que incorpora un oraculo autonomo de Blender y Vision GSPO, alcanza 93,8% en Real+Cloth Full F1, 77,1% en Proc Full F1 y vuelve a 0,0% de falsas alarmas. La evaluacion se hizo sobre 280 escenas de test bloqueadas y no vistas.

## Capacidades

- Evaluacion visual de escenas 3D: deteccion de reparaciones geometricas en categorias "Real+Cloth" y "Process".
- Razonamiento multimodal: combinacion de imagen renderizada de la escena con contexto textual para emitir un juicio.
- Integracion con Blender MCP: pensado para operar como critico dentro de un bucle de Blender controlado por un agente.
- Inferencia en CPU y dispositivos de borde mediante llama.cpp, Ollama y otros runners GGUF.
- Modo conversacional (tag "conversational" en el Hub).
- Soporte de endpoints compatibles (tag "endpoints_compatible").
- No se documentan capacidades de tool calling, agentes multi-paso ni otros idiomas distintos de los no disponibles.

## Casos de uso

- Critico en bucles de reparacion 3D asistida: colocado como evaluador dentro de un flujo de Blender MCP, rechaza o valida las propuestas de geometria hasta que la escena cumple, evitando que un modelo generador de 3D alucine reparaciones sin verificar.
- Control de calidad en pipelines de activos 3D: el modelo puntua si un modelo tiene geometria rota o cosidos defectuosos antes de pasar a produccion, con 0,0% de falsas alarmas en escenas limpias segun la Gen 3.
- Automatizacion en portatiles sin GPU: con el Q4_K_M de ~500 MB y proyector BF16-mmproj corre en CPU, ideal para artistas que trabajan en equipos con 8-16 GB de RAM y 2 GB de VRAM.
- Sistemas de vision por proceso (Process F1): deteccion de fallos en el procedimiento de reparacion, no solo en el resultado final, util para generar dataset de instrucciones que guien al siguiente paso.
- Agentes locales con memoria ligera: al integrarlo via llama-server, un agente puede auditar renders a baja resolucion sin salir del equipo.
- Prototipado de investigacion en auto-mejora recursiva: el autor publica las cifras de cuatro generaciones, sirviendo como referencia reproducible para estudios sobre RSI y Vision GSPO en modelos sub-1B.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 280 escenas de test bloqueadas y no vistas:

| Generacion | Real+Cloth Img-Only F1 | Real+Cloth Full F1 | Proc Img-Only F1 | Proc Full F1 | Falsas alarmas en limpias |
|---|---:|---:|---:|---:|---:|
| Gen 0: Qwen3.5-0.8B sin tocar | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| Gen 1: destilacion SFT alta resolucion | 57,1% | 84,4% | 55,6% | 69,7% | 0,0% |
| Gen 2: RSI loop 1 (Vision GSPO autominado) | 76,2% | 83,1% | 61,4% | 74,9% | 48,9% |
| Gen 3: RSI loop 2 (oraculo Blender autonomo + Vision GSPO) | 67,5% | 93,8% | 64,2% | 77,1% | 0,0% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks semanticos generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~500 MB en Q4_K_M, ~850 MB en Q8_0, mas el proyector BF16-mmproj (tamano no disponible en la model card).
- GPUs recomendadas: cualquier GPU consumer con 2 GB de VRAM o mas, incluida la gama baja; el autor indica "plain laptop CPUs, Apple Silicon, or 2 GB GPUs".
- Cabe en consumer GPU: si, practicamente cualquier GPU actual (RTX 4060 y superiores sobran; incluso iGPU con varios GB).
- Opciones de despliegue: llama-server / llama.cpp (orden recomendado: `llama-server -hf sameerkharel/3D-RepairCritic-0.8B-RSI-GGUF:Q4_K_M --port 8080`), Ollama y runners GGUF en general.
- Latencia y throughput: no disponibles. El autor solo afirma que corre "smoothly" en CPU de portatil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| 3D-RepairCritic-0.8B-RSI (GGUF) | 0,8B | no disponible | 93,8% F1 Real+Cloth Full, 0,0% falsas alarmas (Gen 3) | Apache 2.0 | Publicado el 26-12-2026, 0 descargas |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | 0,0% F1 en las pruebas del autor | no disponible en la fuente | Base conocida |
| Alternativas de critico visual 3D sub-1B | no disponible | no disponible | no disponible | no disponible | No disponibles en la informacion |

## Limitaciones y advertencias

- Estado muy incipiente: 0 descargas y 0 likes. No hay evidencia de uso en produccion ni de la comunidad.
- La evaluacion del autor es autoinformada (Gen 3: 93,8% Real+Cloth Full F1), sin replicacion independiente.
- Las categorias evaluadas son especificas (Real+Cloth, Process, 280 escenas). No hay datos de generalizacion a otros dominios 3D ni a escenas fuera de Blender.
- El proyector visual es obligatorio; olvidarlo produce resultados degradados o directamente sin funcionalidad de imagen.
- En Gen 2 se observo un pico de 48,9% de falsas alarmas en escenas limpias; conviene usar Gen 3 o la build final, y calibrar umbrales antes de usar en produccion.
- No se documentan sesgos, idiomas soportados ni contexto maximo; se recomienda validar en el caso concreto.
- Licencia Apache 2.0 permite uso comercial, pero el autor no aporta texto adicional con restricciones ni clausulas. Nota: al ser Apache 2.0 deberia poder usarse en produccion, con la cautela de que no hay garantia documentada sobre datos de entrenamiento.
- No se especifica el gatillo ni el contrato de instrucciones concreto para promptear la evaluacion; el usuario debe inferirlo del modelo base y de la integracion con Blender MCP.

## Enlaces

- https://huggingface.co/sameerkharel/3D-RepairCritic-0.8B-RSI-GGUF
- https://huggingface.co/sameerkharel/3D-RepairCritic-0.8B-RSI
- No se han encontrado otros enlaces relevantes en la informacion proporcionada.
