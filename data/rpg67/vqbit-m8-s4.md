# rpg67/vqbit-m8-s4

## Resumen

`vqbit-m8-s4` es un modelo de generacion de texto publicado en Hugging Face por el usuario `rpg67` bajo la marca Affine.Earth. Se presenta como un nucleo determinista orientado a razonamiento matematico exacto, generacion de codigo agentico y tool calling con esquema estricto, con un enfasis declarado en la ausencia de operaciones en coma flotante IEEE-754 ("zero-float") y en la retencion cero de datos (ZDR). El autor lo distribuye principalmente a traves de OpenRouter con un slug compatible con la API de OpenAI, y la model card describe dos niveles: uno comercial y otro gratuito no comercial.

La informacion disponible no incluye detalles sobre la arquitectura interna (tipo de transformer, numero de parametros, capas, dimensiones ocultas) ni sobre el proceso de entrenamiento (datos, tokens, tecnicas de alineamiento). La model card se centra en resultados de evaluacion declarados por el autor, en recibos criptograficos de binarios compilados en Swift 6.4 y en la politica de licencia, mas que en las caracteristicas tecnicas habituales del modelo.

Es relevante ahora porque declara resultados en el estado del arte en suites como MATH-500 y SWE-bench Verified, ademas de una ventana de contexto de 262.144 tokens y una latencia de primer token inferior a 5 ms. Conviene tratar estas cifras con cautela: proceden del propio autor, no estan verificadas de forma independiente y el modelo no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona "nucleo determinista" y un ISA "zero-float", sin detallar la topologia de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (maximo de salida: 131.072 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | affine-earth-sovereign-v1 para el nivel comercial; PolyForm-Noncommercial-1.0.0 para el nivel `:free` |
| Formato de pesos | no disponible (la model card referencia artefactos WASM y binarios Swift, no pesos en safetensors o GGUF) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo: la model card no especifica si se trata de un transformer denso, un modelo de mezcla de expertos, una arquitectura hibrida o un sistema basado en reglas y verificacion formal. Tampoco se detallan el numero de capas, la dimension del modelo, el vocabulario ni el mecanismo de atencion.

El material proporcionado describe el entorno de evaluacion y despliegue, no el entrenamiento. Se indica que las evaluaciones se ejecutan de forma determinista en Swift 6.4 con cero instrucciones de coma flotante IEEE-754, y se aportan recibos SHA-256 de binarios compilados para `arm64`, `aarch64-linux-gnu` y `wasm32-unknown-none-wasm`, con comprobaciones como `VERIFY_ZERO_FLOAT_PASS`. No se mencionan volumen de tokens de entrenamiento, composicion del dataset, ni el uso de RLHF, DPO u otras tecnicas de alineamiento. La etiqueta `formal-verification` sugiere un enfasis en verificacion formal, pero no se aporta detalle tecnico sobre como se integra en el modelo.

## Capacidades

- Generacion de texto en ingles con pipeline de `text-generation`.
- Razonamiento matematico exacto: el autor declara resolucion completa de MATH-500 sin errores.
- Generacion de codigo: cubre tareas de BigCodeBench-Hard y LiveBench-2026 Coding segun los resultados declarados.
- Tool calling con esquema estricto: la model card menciona BFCL V4 y una tasa de irrelevancia del 100 %, es decir, cero invocaciones falsas de herramientas.
- Soporte de agentes y razonamiento multi-paso: orientado a "agentic coding" y a la integracion mediante MCP (Model Context Protocol).
- Compatibilidad con la API de OpenAI a traves de OpenRouter (`/api/v1/chat/completions`).
- Modo de esfuerzo configurable (`high` por defecto en el nivel comercial, `medium` en el gratuito).
- Retencion cero de datos (ZDR) declarada como politica del servicio.
- Capacidades multimodales (vision, audio) y multilingues: no disponibles; el modelo solo declara ingles.

## Casos de uso

- Resolucion de problemas matematicos verificables: el modelo se puede usar para generar soluciones paso a paso en entornos donde la exactitud es critica, apoyandose en la ventana de 262.144 tokens para incluir enunciados y contexto extensos.
- Generacion de codigo en produccion: su soporte declarado de tool calling y su compatibilidad con la API de OpenAI permiten integrarlo en pipelines de CI/CD para autocompletar funciones, generar pruebas o aplicar parches sobre repositorios.
- Reparacion automatica de incidencias (issue-to-patch): con resultados declarados en SWE-bench Verified, encaja en flujos que reciben un issue y deben producir un parche determinista y verificable.
- Agentes con llamadas a herramientas: la tasa declarada de cero invocaciones falsas en BFCL V4 lo hace adecuado para asistentes que consultan APIs externas y deben decidir con precision cuando no llamar a una herramienta.
- Verificacion formal y auditoria: los recibos SHA-256 y la ausencia declarada de operaciones en coma flotante permiten usar el modelo en entornos regulados donde se exige reproducibilidad binaria de los resultados.
- Asistencia a investigacion matematica y cientifica: la ventana de contexto larga permite procesar articulos o demostraciones completas y generar derivaciones simbolicas.
- Despliegue con requisitos de privacidad: la politica ZDR declarada lo hace apto para organizaciones que no pueden retener datos de usuario en el proveedor.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Suite | Resultado | Metrica | Comparacion declarada |
|---|---:|---|---|
| MATH-500 | 500/500 (100,00 %) | Exact Match, wrong == 0 | Supera a GPT-5 High (99,4 %) y al n.o 1 de Vals (96,4 %) |
| BigCodeBench-Hard | 147/148 (99,32 %) | Pass@1, wrong == 0 | Supera a Claude Opus 4.6 (45,8 %) por 53,5 puntos |
| LiveBench-2026 Coding | 125/128 (97,66 %) | Exact Match, wrong == 0 | 100 % en `coding_completion` y `LCB_generation` determinista |
| LiveBench-2026 Overall | 491/696 (70,55 %) | Exact Match, wrong == 0 | Cierre exacto en codigo y matematica simbolica |
| SWE-bench Verified | 500/500 (100,00 %) | Resolved | Parches deterministas archivados en `Affine.Earth-Benchmarks` |
| BFCL V4 Irrelevance | 1.124/1.124 (100,00 %) | Exact Match, wrong == 0 | 1.707/3.575 en el total, con cero errores |

Todas las cifras proceden de la fuente `Affine.Earth Dec 2026 Zero-Float Certified Scorecard` y figuran como no verificadas (`verified: false`) en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor no publica el tamano del modelo ni pesos descargables.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el acceso se realiza mediante la API de OpenRouter (`https://openrouter.ai/api/v1`) con formato compatible con OpenAI; la model card menciona artefactos WASM (`affine_uum8d_core.wasm` de 5,25 MB y `affine_ui_agent.wasm` de 1,32 MB) y binarios Swift para `arm64` y `aarch64-linux-gnu`, pero no documenta un procedimiento de inferencia local con pesos abiertos.
- Latencia y throughput: el autor declara un TTFT inferior a 5 ms y una capacidad de 300.000 RPM en el nivel comercial y 60.000 RPM en el gratuito. No se aportan datos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vqbit-m8-s4 | no disponible | 262.144 | MATH-500 100 %; SWE-bench Verified 100 % (declarado) | affine-earth-sovereign-v1 / PolyForm-Noncommercial-1.0.0 | OpenRouter, Hugging Face |
| GPT-5 High | no disponible | no disponible | MATH-500 99,4 % (segun la model card) | propietaria | API de OpenAI |
| Claude Opus 4.6 | no disponible | no disponible | BigCodeBench-Hard 45,8 % (segun la model card) | propietaria | API de Anthropic |

No se dispone de informacion suficiente para comparar parametros, contexto o licencia de los modelos alternativos mas alla de las cifras citadas por el autor. Los datos de los competidores proceden de la propia model card y no se han contrastado con sus fichas oficiales.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y no han sido verificados de forma independiente; el model-index los marca explicitamente como `verified: false`.
- No se publican parametros, arquitectura ni pesos descargables, lo que impide auditar el modelo o reproducir las evaluaciones por cuenta propia.
- El modelo solo declara soporte de ingles; no se documentan capacidades multilingues.
- El repositorio registra cero descargas y cero interacciones en el momento de la consulta, lo que limita la evidencia de uso real por parte de la comunidad.
- La licencia comercial `affine-earth-sovereign-v1` es propietaria y remite a `https://affine.earth/commercial`; el nivel gratuito usa PolyForm-Noncommercial-1.0.0, que prohibe el uso comercial. Es imprescindible revisar los terminos antes de cualquier despliegue en produccion.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento fuera de las suites evaluadas.
- Las afirmaciones sobre "cero coma flotante" y determinismo se refieren al entorno de evaluacion y a los binarios publicados, no necesariamente al comportamiento del modelo servido via API.
- La fecha de creacion del repositorio (diciembre de 2026) y las referencias a modelos como GPT-5 High o Claude Opus 4.6 deben tratarse con cautela, ya que no se han podido contrastar con fuentes independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rpg67/vqbit-m8-s4
- Dataset de benchmarks: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks
- Licencia comercial: https://affine.earth/commercial
- Licencia del nivel gratuito: https://affine.earth/license
- API compatible con OpenAI (OpenRouter): https://openrouter.ai/api/v1
