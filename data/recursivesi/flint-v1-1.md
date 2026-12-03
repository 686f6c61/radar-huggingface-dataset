# RecursiveSI/flint-v1.1

## Resumen

Flint 1.1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Recursive, disenado especificamente para agentes de codigo. Cuenta con 39.800 millones de parametros totales y aproximadamente 2.500 millones activos por token, lo que lo situa en la categoria "40B-A2.5B". Su proposito es investigar bases de codigo, corregir errores, implementar funcionalidades y escribir tests dentro de flujos de trabajo agenticos multi-turno.

La arquitectura es un transformer decoder-only con 49 capas (2 densas seguidas de 47 MoE), atencion hibrida con 35 capas de ventana deslizante y 14 de atencion completa, y una ventana de contexto documentada de 262.144 tokens. El modelo soporta entrada y salida de texto, razonamiento explicito y uso de herramientas multi-turno, con compatibilidad con la API de OpenAI.

Esta version 1.1 parte del mismo modelo base preentrenado que Flint y mejora el rendimiento en tareas de codigo agentico, uso de herramientas y generalizacion entre distintos harnesses. Destaca por su robustez frente a cuantizacion de 4 bits y por reducir drasticamente los errores de llamada a herramientas en entornos de agentes de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mixture-of-experts |
| Parametros totales | 39.785.287.456 (39,8B) |
| Parametros activos | Aproximadamente 2,5B por token (incluyendo la cabeza de salida; el cuerpo activo solo es de unos 2,2B) |
| Longitud de contexto | 262.144 tokens (prompt y salida comparten la ventana) |
| Tipos de cuantizacion | BF16 (checkpoint principal); variantes cuantizadas de 4 bits NVFP4 preparadas por separado para NVIDIA y Apple Silicon |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); repo de 79,6 GB |

## Arquitectura y entrenamiento

Flint 1.1 es un transformer decoder-only con 49 capas: 2 densas iniciales seguidas de 47 capas MoE. Cada capa MoE contiene 256 expertos enrutados, de los cuales se seleccionan 6 por token, mas un experto compartido siempre activo. La atencion es hibrida: 35 capas usan ventana deslizante de 513 tokens (el token actual mas 512 precedentes) y 14 capas usan atencion completa. Emplea 32 cabezas de consulta y 4 cabezas clave/valor con dimension de cabeza 128, normalizacion QK RMSNorm por cabeza y attention sinks aprendidos por cabeza. La codificacion posicional es RoPE en las capas de ventana deslizante y ninguna en las capas de atencion completa. El vocabulario es de 150.144 tokens.

El modelo parte del mismo modelo base preentrenado que Flint. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El corte de conocimiento declarado es junio de 2026. La model card indica que el codigo de modelado para Transformers aun no esta incluido; el despliegue se realiza mediante el kit de SGLang incluido en el repositorio.

## Capacidades

- Generacion de texto y razonamiento explicito (modo thinking con `reasoning_content`).
- Codigo: investigacion de bases de codigo, correccion de bugs, implementacion de funcionalidades y escritura de tests.
- Uso de herramientas multi-turno con llamadas compatibles con la API de OpenAI (tool calling / function calling).
- Razonamiento agentico multi-paso dentro de harnesses de codigo (Pi, Mini-SWE-Agent, Claude Code, Cline, Codex).
- Generalizacion entre distintos harnesses de agentes de codigo.
- Instrucciones: alto rendimiento en IFEval (96,2%).
- Busqueda amplia: capacidad evaluada en WideSearch (66,6% Item F1).
- Entrada y salida exclusivamente de texto (sin vision ni audio).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de correccion de bugs en produccion: el modelo puede recibir un issue, explorar el repositorio, localizar el fallo y proponer un parche, apoyandose en sus 262.144 tokens de contexto para manejar bases de codigo grandes y en su soporte de tool calling para ejecutar comandos y tests.
- Implementacion de funcionalidades en pipelines de CI/CD: integrado como agente que lee el codigo, escribe la funcionalidad, genera tests y verifica el resultado mediante herramientas, con errores de llamada a herramientas inferiores al 0,4% en los harnesses evaluados.
- Generacion de tests automatizados: dado un modulo, el modelo puede inspeccionar dependencias, escribir casos de prueba y ejecutarlos mediante herramientas, aprovechando su entrenamiento especifico en tareas de testing.
- Asistente de codigo en IDE o terminal: con soporte de la API compatible con OpenAI, puede desplegarse como backend de asistentes tipo Claude Code o Cline, manteniendo tasas de resolucion del 91,0%-93,5% en tareas de codigo.
- Investigacion de bases de codigo desconocidas: su ventana de contexto larga y su capacidad de busqueda (WideSearch) permiten responder preguntas sobre arquitectura, dependencias y flujos internos de un repositorio extenso.
- Despliegue en entornos con recursos limitados: la variante de 4 bits NVFP4 conserva el rendimiento (reduccion de solo 1,2 puntos en tasa de resolucion) y esta pensada para runtimes NVIDIA y Apple Silicon, lo que facilita su uso en hardware menos exigente.
- Automatizacion de tareas de mantenimiento: migraciones de codigo, actualizacion de dependencias y refactorizaciones guiadas por instrucciones, con razonamiento multi-paso y verificacion mediante herramientas.

## Benchmarks y rendimiento

Resultados publicados en la model card (temperatura 1.0, top-p 0.95, top-k 20):

| Benchmark | Flint 1.1 | Metrica |
|---|---|---|
| Terminal-Bench 2.1 | 64,5% | pass@1, media de 5 intentos (Terminus 2) |
| SWE-bench Pro v2 | 91,5% | pass@1, media de 5 intentos |
| SWE-bench Verified | 76,6% | pass@1, media de 5 intentos (mini-swe-agent) |
| MCP-Atlas (filtrado) | 66,8% | pass@0.75, subconjunto filtrado 407/500 |
| WideSearch | 66,6% | Item F1 |
| IFEval | 96,2% | pass@1, media de 5 intentos |

Generalizacion de tool calling (6 harnesses, 200 tareas cada uno, un intento): tasas de resolucion del 91,0%-93,5% y errores de llamada a herramientas no ejecutables de hasta el 0,4%.

Robustez a cuantizacion (media de 6 harnesses, 200 tareas cada uno): BF16 92,0% frente a 4 bits NVFP4 90,8% (reduccion de 1,2 puntos), con errores de tool call de 0,1% en BF16 y 0,0% en 4 bits. En Flint la reduccion fue de 3,4 puntos (81,6% a 78,2%).

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos en MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 ocupa aproximadamente 80 GB (repo de 79,6 GB); las variantes de 4 bits reducen sustancialmente el requisito, aunque no se especifica el tamano exacto en la informacion disponible.
- GPU recomendadas: una GPU B300 o H200 por replica segun la model card; el kit de SGLang incluye scripts `serve_b300.sh` y `serve_h200.sh`.
- GPU de consumo: no se indica compatibilidad con GPUs de consumo en la informacion proporcionada; las variantes cuantizadas para Apple Silicon sugieren despliegue en equipos Mac.
- Opciones de despliegue: SGLang mediante el kit incluido en el repositorio (contenedor Docker); la API es compatible con OpenAI. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Presupuesto de salida recomendado: al menos 32.768 tokens para problemas dificiles, incluyendo el razonamiento.

## Comparativa con modelos similares

La informacion disponible solo permite comparar Flint 1.1 con su version anterior, Flint, sobre el mismo modelo base:

| Modelo | Parametros | Contexto | Rendimiento agentico | Cuantizacion 4 bits | Licencia |
|---|---|---|---|---|---|
| Flint 1.1 | 39,8B totales / ~2,5B activos | 262.144 tokens | 92,0% de resolucion media (BF16) | 90,8% de resolucion (reduccion de 1,2 puntos) | Apache 2.0 |
| Flint | 39,8B totales / ~2,5B activos (mismo base) | No disponible | 81,6% de resolucion media (BF16) | 78,2% (reduccion de 3,4 puntos) | Apache 2.0 |

No se dispone de datos de benchmarks frente a modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica en la model card; como modelo generativo de codigo, puede producir parches o llamadas a herramientas incorrectas, aunque la tasa de errores de tool call reportada es muy baja (hasta 0,4%).
- Idiomas soportados: no se especifican; el modelo esta orientado a tareas de codigo y su comportamiento en otros idiomas no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base preentrenado del que parte.
- Despliegue: el codigo de modelado para Transformers no esta incluido; el uso requiere el kit de SGLang y hardware de gama alta (B300 o H200) para BF16.
- Contexto: prompt y salida comparten la ventana de 262.144 tokens, por lo que conversaciones largas reducen el espacio disponible para la generacion.
- Preservacion del razonamiento: es necesario conservar el `reasoning_content` devuelto en el historial de conversacion para mantener el rendimiento.
- Fecha de corte de conocimiento: junio de 2026; el modelo puede desconocer cambios posteriores en APIs, librerias o practicas.

## Enlaces

- Hugging Face: https://huggingface.co/RecursiveSI/flint-v1.1
- Perfil del autor en Hugging Face: https://huggingface.co/RecursiveSI
- Motor local (GitHub): https://github.com/recursive-oss/rec
- Documentacion: https://docs.recursive.com/getting-started
