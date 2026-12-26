# nickzltk/barlo-client-community

## Resumen

`nickzltk/barlo-client-community` es un repositorio de conversiones de modelos de IA para Balatro, el juego de cartas de póker roguelike, destinadas al cliente Barlo Client. No es un modelo entrenado por el autor del repositorio, sino un espejo con formato convertido: el artefacto principal es AnteZero-16M, una política de aprendizaje por refuerzo desarrollada originalmente por happyPydog sobre el marco de simulación de namecallfilter/antezero.

El modelo resuelve un problema de decisión secuencial: elegir acciones de juego (cartas, tiendas, jokers) en partidas completas de Balatro. Se trata de una red neuronal de 16 millones de parámetros con arquitectura de tipo transformer ligero, no de un modelo de lenguaje: no genera texto ni mantiene conversaciones, sino que emite una distribución de acciones y una estimación de valor a partir de una observación estructurada del estado del juego.

Su relevancia es acotada pero concreta: ofrece un agente jugable de código abierto con pesos en formato safetensors, listo para cargarse mediante el runtime `candle-policy-v2`, con resultados de referencia publicados por el autor original y protocolo de observación/acción versionado, lo que facilita reproducir evaluaciones y comparar políticas en un entorno de investigación de RL aplicada a juegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AnteZero policy (red neuronal tipo transformer ligero, `policy/2`, runtime `candle-policy-v2`) |
| Parametros totales | Aproximadamente 16 millones (nombre del modelo: AnteZero-16M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre observaciones del estado del juego) |
| Tipos de cuantizacion | No disponible; los tensores se publican en float32 sin cuantizar |
| Idiomas soportados | No aplica (no es un modelo lingüístico) |
| Licencia | No declarada para los pesos originales; el software upstream AnteZero es MIT (Copyright 2026 namecallfilter) |
| Formato de pesos | safetensors (`antezero_16m/model.safetensors`) más metadatos en `model.json`; checkpoint original `model.pt` (65.796.787 bytes, SHA-256 `66a92e12...447a5d7e8`) |

## Arquitectura y entrenamiento

La política AnteZero usa `d_model=384`, 8 capas y 12 cabezas de atención, con embeddings separados para el mazo (deck) y el nivel de apuesta (stake), y una cabeza de valor HL-Gauss de 64 bins sobre el rango `[-2, 78]`. El repositorio no incluye el código de entrenamiento ni detalla la composición del dataset; el entrenamiento es responsabilidad del autor original del modelo (happyPydog) y no se documenta aquí el algoritmo de RL empleado ni el número de partidas o muestras de entrenamiento. El contrato de interfaz está versionado: esquemas de observación, acción y entorno v1, sobre el simulador de `namecallfilter/antezero` en el commit `4475dadcdebca50653143f1a6d8185f82c69ddc3`.

La conversión realizada por Barlo es puramente de formato: los tensores float32 de `model.pt` se trasladan a safetensors con los mismos valores y sin reentrenamiento. La política admite juego greedy sin búsqueda (sin MCTS ni rollout), lo que explica su baja huella de cómputo. No hay datos sobre RLHF, DPO ni ajuste por preferencias, dado que no es un modelo de lenguaje.

## Capacidades

- Toma de decisiones secuenciales en Balatro: selección de acciones de juego a partir de la observación estructurada del estado.
- Estimación de valor con cabeza HL-Gauss de 64 bins sobre el intervalo `[-2, 78]`.
- Condicionamiento por mazo y por nivel de apuesta (embeddings de deck y stake), con soporte para los 15 mazos.
- Juego greedy sin búsqueda, adecuado para inferencia de baja latencia.
- No dispone de generación de texto, tool calling, capacidades multimodales, modo de razonamiento explícito ni soporte multilingüe: no es un LLM.
- Compatible con el protocolo `barlo-safetensors-v2` y el runtime `candle-policy-v2` de Barlo Client.

## Casos de uso

- Agente automático en Barlo Client: carga directa de `antezero_16m/model.safetensors` con `model.json` para que el cliente juegue partidas completas sin intervención humana, aprovechando el cumplimiento del contrato `barlo-safetensors-v2`.
- Benchmark reproducible de políticas de RL: comparar nuevas políticas frente a AnteZero-16M usando el mismo protocolo de observación/acción y el panel fijo de evaluación reportado por el autor.
- Investigación en RL aplicada a juegos de decisión imperfecta: servir como línea base con arquitectura explícita (`d_model=384`, 8 capas, 12 cabezas) y resultados publicados para contrastar variantes.
- Análisis offline de partidas: ejecutar la política en modo greedy sobre semillas registradas y estudiar las decisiones tomadas por mazo y apuesta.
- Prototipado de integraciones de clientes alternativos: el formato safetensors con metadatos JSON permite implementar runtimes compatibles en Rust (candle) u otros backends sin depender del código Python original.
- Demostración educativa de sistemas de agentes en entornos cerrados: ejemplifica el ciclo observación-política-acción con un modelo pequeño (16M) que no requiere GPU.
- Validación de pipelines de conversión de checkpoints: el repositorio documenta hashes, revisión original y formato de conversión, útil como caso de prueba de trazabilidad de artefactos.

## Benchmarks y rendimiento

El autor original reporta 3.604 victorias en 8.010 partidas en Gold Stake (44,99 %) considerando los 15 mazos, con juego greedy sin búsqueda. Barlo indica explícitamente que se trata de resultados declarados por el autor sobre un panel fijo reutilizado durante el desarrollo y no reproducidos de forma independiente por el propio Barlo.

| Metrica | Valor | Fuente |
|---|---|---|
| Tasa de victoria, Gold Stake, 15 mazos | 44,99 % (3.604 / 8.010) | Autor original (happyPydog), no reproducido por Barlo |
| Modo de inferencia evaluado | Greedy, sin búsqueda | Autor original |
| Comparativas con otras políticas | No disponibles en la información proporcionada | - |

## Requisitos de hardware

- VRAM estimada: muy baja; con unos 16 millones de parámetros en float32 la huella de pesos ronda los 65 MB, y en conjunto con buffers de observación cabría en cualquier GPU básica o incluso en CPU.
- GPU recomendadas: cualquiera por encima de un modelo de gama de entrada; no se justifica el uso de A100, H100 o RTX 4090 por encima de lo necesario para buffers y paralelismo de partidas.
- Cabe en GPU consumer sin restricciones prácticas; también es viable la inferencia en CPU.
- Opciones de despliegue: runtime `candle-policy-v2` de Barlo Client (Rust/candle). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnteZero-16M (nickzltk/barlo-client-community) | ~16M | No aplica | 44,99 % victorias Gold Stake (autor original, no reproducido) | Pesos sin licencia declarada; software upstream MIT | Hugging Face, formato safetensors |
| AnteZero-16M original (happyPydog/AnteZero-16M) | ~16M | No aplica | Mismo resultado reportado | No declarada | Hugging Face, `model.pt` |
| Otras políticas de Balatro | No disponibles | No disponibles | No disponible | No disponible | No disponibles |

No se dispone de información de otras políticas comparables en la documentación aportada. La comparación útil es entre el espejo convertido y el original, que comparten valores de tensores y difieren únicamente en formato y contrato de carga.

## Limitaciones y advertencias

- Los resultados de rendimiento (44,99 % en Gold Stake) son declarados por el autor original sobre un panel fijo y no han sido reproducidos de forma independiente; deben interpretarse con cautela.
- La licencia de los pesos originales no estaba declarada en el momento de la conversión; solo el software upstream AnteZero es MIT. Para cualquier uso más allá del espejo atribuido, conviene contactar con el autor original.
- El repositorio no es de entrenamiento y no reclama autoría sobre el modelo original; los datos de entrenamiento y el procedimiento de RL no se documentan aquí.
- El modelo no es un LLM: no genera texto, no soporta herramientas, no tiene capacidades multilingües ni modo de razonamiento; cualquier expectativa en ese sentido está fuera de su diseño.
- Al operar en modo greedy sin búsqueda, la política puede ser subóptima frente a métodos con MCTS o rollout, a costa de una latencia mucho menor.
- El contrato de interfaz está versionado (`policy/2`, esquemas v1); incompatibilidades de versión con Barlo Client pueden impedir la carga.
- No se publican análisis de sesgos, tasas de alucinación (no aplica) ni comportamiento en escenarios fuera de la distribución de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/nickzltk/barlo-client-community
- Modelo original: https://huggingface.co/happyPydog/AnteZero-16M
- Cliente Barlo: https://github.com/nickzltk/barlo-client
- Marco upstream AnteZero: https://github.com/namecallfilter/antezero
