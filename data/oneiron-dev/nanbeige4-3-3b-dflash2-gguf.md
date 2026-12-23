# oneiron-dev/Nanbeige4.3-3B-DFlash2-GGUF

## Resumen

Nanbeige4.3-3B-DFlash2-GGUF es un modelo borrador (draft model) para decodificacion especulativa en llama.cpp, derivado del drafter oficial de Nanbeige4.3 3B y reentrenado por oneiron-dev. Su funcion no es generar texto de forma autonoma, sino proponer hasta 7 tokens candidatos que el modelo objetivo (Nanbeige4.3 3B) verifica en un unico paso, acelerando la generacion hasta 2,16 veces en un entorno de un solo usuario.

El modelo se distribuye en formato GGUF y esta pensado para integrarse en `llama-server` mediante el tipo de especulacion `draft-dflash2`. Con 973.141.248 parametros en los pesos completos y un coste adicional de aproximadamente 1,7 GB de VRAM sobre el modelo objetivo, es una pieza de infraestructura de inferencia mas que un asistente conversacional.

Su relevancia actual radica en que la decodificacion especulativa se ha consolidado como una tecnica practica para reducir latencia en GPUs de consumo, y este repositorio ofrece una alternativa entrenada especificamente para el ecosistema Nanbeige con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa (draft-dflash2), derivado del drafter oficial de Nanbeige4.3 3B |
| Parametros totales | 973.141.248 (metadatos del Hub) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma explicita; el archivo recomendado se denomina `full166k`, lo que sugiere soporte de hasta 166k tokens en el drafter |
| Tipos de cuantizacion | GGUF Q4_0 (archivo recomendado `Q4_0_D2-full166k-C4-Q4_0`); archivo alternativo `Q4_0-mix` con menor consumo de memoria |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador especulativo de tipo DFlash2, disenado para ejecutarse en paralelo al modelo objetivo Nanbeige4.3 3B. El mecanismo es el clasico de decodificacion especulativa: el drafter propone hasta 7 tokens candidatos, el modelo objetivo los verifica simultaneamente en un solo paso de forward y conserva el prefijo coincidente. El tipo de especulacion en llama.cpp es `draft-dflash2`, con parametros `--spec-draft-n-max 7` y `--spec-draft-p-min 0.05`.

El entrenamiento parte del drafter oficial de Nanbeige (`Nanbeige/Nanbeige4.3-3B-Dflash2`) y lo refina oneiron-dev. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El archivo recomendado utiliza el vocabulario completo, mientras que los recortes de vocabulario (trim) aplican solo a las cabezas de borrador mas pequenas. Requiere llama.cpp b13171 o superior.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre Nanbeige4.3 3B.
- Propuesta de hasta 7 tokens candidatos por paso, verificados en bloque por el modelo objetivo.
- Compatible con decodificacion greedy y con muestreo (anadiendo `--spec-draft-sampling probabilistic`, que mejoro el speedup de 1,91x a 2,03x en una prueba pequena).
- Soporte de contexto largo en el archivo recomendado (denominado `full166k`).
- Integracion con `llama-server` mediante `--spec-type draft-dflash2`.
- No es un modelo conversacional autonomo: no genera respuestas por si mismo ni soporta tool calling, agentes o vision.

## Casos de uso

- Aceleracion de inferencia en un solo usuario: desplegar Nanbeige4.3 3B con este drafter en `llama-server` para reducir la latencia de generacion hasta 2,16x en GPUs de consumo como la RTX 4090, manteniendo la calidad del modelo objetivo.
- Servidores locales de asistencia conversacional: en escenarios de un unico usuario (por ejemplo, un asistente personal en local), el drafter reduce el tiempo por token sin necesidad de infraestructura adicional.
- Evaluacion de pipelines de decodificacion especulativa: usar el repositorio como banco de pruebas para medir speedups con distintos parametros (`--spec-draft-n-max`, `--spec-draft-p-min`) en cargas IFEval o similares.
- Generacion de codigo interactiva en local: al reducir la latencia por token, mejora la experiencia en editores o terminales que consultan un modelo local para autocompletado o explicaciones.
- Prototipado de aplicaciones con contexto largo: el archivo `full166k` permite aprovechar ventanas de contexto extensas con menor coste de latencia en tareas de resumen o analisis de documentos.
- Investigacion sobre drafters especulativos: comparar este drafter reentrenado con el original de Nanbeige en terminos de speedup y consumo de memoria (1,7 GB frente a 1,0 GB del archivo `Q4_0-mix`).

## Benchmarks y rendimiento

| Metrica | Nanbeige4.3 3B solo | Con DFlash2 (este drafter) | Mejora |
|---|---|---|---|
| Tokens/s (ponderado) | 125,89 | 272,42 | 2,16x |
| Speedup con muestreo probabilistico | 1,91x (sin flag) | 2,03x (con flag) | +6,3% relativo |
| Memoria GPU adicional | - | ~1,7 GB | - |
| Memoria GPU pico (benchmark) | - | 5714 MiB | - |

Condiciones del benchmark: RTX 4090, un usuario, 80 prompts IFEval, decodificacion greedy, ajustes de benchmark (no los valores por defecto del servidor). El archivo alternativo `Q4_0-mix` consume aproximadamente 1,0 GB adicional, pero se midio con prompts distintos, por lo que no es posible comparar directamente cual de los dos archivos es mas rapido.

## Requisitos de hardware

- VRAM adicional para el drafter: aproximadamente 1,7 GB sobre lo que ocupa Nanbeige4.3 3B (archivo recomendado); aproximadamente 1,0 GB con el archivo `Q4_0-mix`.
- Memoria GPU pico medida en el benchmark: 5714 MiB en total con el modelo objetivo en Q6_K y el drafter recomendado.
- GPU recomendada: RTX 4090 (medicion oficial). Cualquier GPU con VRAM suficiente para Nanbeige4.3 3B Q6_K mas ~1,7 GB adicionales deberia poder ejecutarlo.
- Cabe en GPU de consumo: si, siempre que la tarjeta tenga margen de memoria para el modelo objetivo y el drafter.
- Opciones de despliegue: `llama-server` con `--spec-type draft-dflash2` (llama.cpp b13171 o superior). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 125,89 tokens/s en solitario frente a 272,42 tokens/s con el drafter (RTX 4090, un usuario, 80 prompts IFEval, greedy).
- Nota: el speedup es tipico de un solo usuario; para servir a multiples usuarios puede ser mas rapido usar decodificacion por lotes (batch decoding).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-DFlash2-GGUF (este) | 973.141.248 | ~166k (archivo `full166k`) | 272,42 tokens/s con Nanbeige4.3 3B | Apache 2.0 | Hugging Face (GGUF) |
| Nanbeige/Nanbeige4.3-3B-Dflash2 (drafter original) | No disponible | No disponible | Ligeramente inferior en la prueba del autor; menor consumo de memoria (~1,0 GB con `Q4_0-mix`) | No disponible | Hugging Face |
| Nanbeige4.3 3B (modelo objetivo, sin drafter) | No disponible en esta ficha | No disponible | 125,89 tokens/s | No disponible | Hugging Face |

La comparativa se limita al ecosistema Nanbeige porque el drafter no funciona con otros modelos. Para otros modelos objetivo, el autor indica que se puede consultar la seccion "Drafters" del arbol de modelos en Hugging Face.

## Limitaciones y advertencias

- El drafter es exclusivo para Nanbeige4.3 3B; no funciona con otros modelos.
- El speedup solo aplica tipicamente a un unico usuario; en cargas multiusuario el batch decoding puede ser mas rapido.
- Verificar varios tokens a la vez puede alterar empates cercanos entre tokens, de modo que el texto generado puede cambiar respecto a la decodificacion greedy sin drafter. Si se necesita exactamente el texto que produce Nanbeige por si solo, hay que prescindir del drafting.
- El archivo recomendado consume ~1,7 GB adicionales de VRAM; en tarjetas con memoria ajustada conviene usar el archivo `Q4_0-mix` (~1,0 GB), aunque no hay comparacion directa de velocidad entre ambos.
- Requiere llama.cpp b13171 o superior; versiones anteriores no soportan `draft-dflash2`.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del drafter.
- El modelo esta etiquetado para ingles y chino; no hay evidencia de soporte para otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Nanbeige4.3 3B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Nanbeige4.3-3B-DFlash2-GGUF
- Modelo base Nanbeige4.3 3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Drafter original de Nanbeige: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- GGUF del modelo objetivo: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Nanbeige4.3-3B-DFlash2-GGUF/resolve/main/oneiron-release.json
