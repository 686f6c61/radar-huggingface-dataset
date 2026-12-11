# tjarvis91/Qwen3-14B-quanted

## Resumen

Qwen3-14B-quanted es una cuantizacion extrema del modelo Qwen/Qwen3-14B, desarrollada por tjarvis91 (JE Horizon) y publicada bajo la libreria propia LookAtMyQuant (`lamq-1`). Comprime los 27.508 GiB del checkpoint original hasta 4.105 GiB, lo que supone una reduccion de 6.7 veces y un peso efectivo de 2.388 bits por parametro, con el objetivo declarado de permitir la ejecucion local de un modelo de 14.000 millones de parametros en GPUs de consumo de 4, 6, 8 y 16 GB sin errores de memoria.

La tecnica combina transformadas de Hadamard aleatorizadas (Sylvester y Paley RHT) para repartir los valores atipicos de los pesos, un esquema de trellis por filas con 4.096 estados y busqueda de Viterbi, y una asignacion de bits por sensibilidad KL que preserva mas precision en las capas criticas. El resultado se distribuye en formato propietario `lamq.json` con flujos de bits empaquetados en uint32, no en safetensors ni GGUF estandar.

Es relevante porque explora el limite practico de la cuantizacion sub-3 bits sobre un transformer denso de 14B, un terreno donde las soluciones convencionales (GGUF Q4, AWQ, GPTQ) no bajan de 4-5 bits sin degradacion severa. No obstante, el repositorio no incluye evaluaciones de calidad posteriores a la cuantizacion, solo metricas de error de reconstruccion de matrices, lo que limita su uso en produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-14B) |
| Parametros totales | 14.767.882.240 pesos cuantizados (282 matrices) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | 2.388 bits efectivos por peso; esquema mixto tr2 (2 bits), tr3 (3 bits) y lm4 (4 bits) segun capa |
| Idiomas soportados | en (segun metadatos del repositorio) |
| Licencia | no disponible |
| Formato de pesos | LookAtMyQuant `lamq-1` (`lamq.json` + bitstreams uint32 empaquetados); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-14B es un transformer denso de la familia Qwen3, pero la informacion proporcionada no detalla su configuracion interna (numero de capas, dimension oculta, atencion, etc.). Esta ficha se centra en el proceso de cuantizacion, que es la aportacion real del repositorio.

La cuantizacion aplica tres etapas. Primero, una transformada de Hadamard aleatorizada con vectores de signo Rademacher deterministas convierte los pesos en gaussianas casi independientes, reduciendo el impacto de los valores atipicos. Segundo, cada fila se codifica mediante un trellis de 4.096 estados con busqueda de Viterbi y un refinamiento de escala por minimos cuadrados, sustituyendo el redondeo escalar. Tercero, una asignacion de bits por sensibilidad KL mantiene 3-4 bits en proyecciones de valor, compuertas de router y capas de borde, mientras que las proyecciones MLP interiores bajan a 2 bits. No se documenta ningun entrenamiento adicional, ajuste fino ni RLHF sobre el modelo cuantizado; es una conversion post-entrenamiento.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen3-14B.
- Razonamiento y matematicas: capacidades del modelo base, aunque no verificadas tras la cuantizacion.
- Generacion de codigo: presumiblemente conservada del modelo original, sin validacion publicada.
- Soporte de tool calling y function calling: no confirmado en el repositorio, aunque el modelo base lo soporta.
- Razonamiento multi-paso y uso como agente: no evaluado en esta cuantizacion.
- Capacidades multilingues: los metadatos solo declaran `en`, aunque el modelo base es multilingue.
- Modo thinking: el modelo base Qwen3 lo incorpora mediante etiquetas think, pero no hay confirmacion de que se preserve en esta cuantizacion.

## Casos de uso

- Ejecucion local en GPUs de 4-8 GB: el objetivo principal del autor es correr un 14B en tarjetas consumer modestas (GTX 1650, RTX 3050) o portatiles sin VRAM suficiente para el modelo completo. Adecuado por el tamano empaquetado de 4.105 GiB.
- Prototipado offline en Windows 11: el autor menciona compatibilidad con flujos multi-GPU en Windows sin NVLink mediante Pool Forge, util para desarrolladores que trabajan en estaciones locales.
- Pruebas de concepto con Apple Silicon via MLX: los tags indican soporte de MLX, lo que permite experimentar en Macs con memoria unificada.
- Investigacion sobre cuantizacion sub-3 bits: el repositorio sirve como referencia tecnica para estudiar trellis, Hadamard y asignacion de bits por sensibilidad.
- Generacion de texto de baja latencia en entornos con RAM limitada: al reducir el peso a ~4 GB, cabe en memoria de sistemas con 8-16 GB de RAM.
- Evaluacion comparativa de calidad frente a GGUF Q4: util para medir la perdida real de un esquema de 2.388 bits frente a cuantizaciones convencionales, aunque requiere que el usuario realice las pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye metricas de reconstruccion de pesos:

| Metrica | Valor medido |
|---|---|
| Tamano original | 27.508 GiB |
| Tamano empaquetado | 4.105 GiB |
| Compresion | 6.7x |
| Bits efectivos por peso | 2.388 bpw |
| RMSE relativo medio (matrices rotadas) | 0.2046 |
| RMSE relativo maximo | 0.26287 |
| Integridad de shards y checksums | PASS |

No hay datos de MMLU, HumanEval, GSM8K ni de perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en el esquema empaquetado, con margen para overhead del runtime.
- GPUs recomendadas: RTX 3050, RTX 3060, RTX 4060, RTX 4070 y superiores; el autor menciona explicitamente GPUs de 4, 6, 8 y 16 GB.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o mas segun el autor, aunque el rendimiento real dependera del backend.
- Opciones de despliegue: el formato `lamq-1` requiere la libreria LookAtMyQuant (`pip install git+https://github.com/ShinMegamiBoson/lookatmyquant.git`); no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| tjarvis91/Qwen3-14B-quanted | 14.7B | 4.105 GiB (2.388 bpw) | no disponible | no disponible | lamq-1 |
| Qwen/Qwen3-14B (original) | 14B | 27.508 GiB (BF16) | no disponible | no disponible en esta ficha | safetensors |
| Cuantizaciones GGUF Q4 de Qwen3-14B | 14B | ~9 GB | no disponible | segun autor original | GGUF |

La comparativa con cuantizaciones GGUF, AWQ o GPTQ es limitada porque no se han publicado evaluaciones de calidad de esta version. El principal diferencial es el tamano (menos de la mitad de un GGUF Q4) y el principal riesgo es la falta de validacion de capacidades.

## Limitaciones y advertencias

- No hay evaluaciones de calidad posteriores a la cuantizacion: el RMSE de 0.2046 medio y 0.26287 maximo sugiere una perdida notable de fidelidad de pesos, pero no se traduce en metricas de tarea.
- Formato propietario: requiere la libreria LookAtMyQuant, lo que limita la portabilidad frente a GGUF o safetensors.
- Licencia no disponible: no se puede confirmar el uso comercial; ademas, la licencia del modelo base Qwen3-14B debe verificarse por separado.
- Idioma declarado solo `en`: el soporte multilingue del modelo base no esta garantizado tras la cuantizacion.
- Riesgo de alucinacion: no medido; en cuantizaciones sub-3 bits suele aumentar.
- Repositorio sin descargas ni likes y creado en 2026-12-11: no hay evidencia de comunidad ni de validacion independiente.
- Compatibilidad de despliegue muy restringida: sin soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- El autor promociona herramientas propias (PyRe GPU, Pool Forge) en la model card, lo que conviene tener en cuenta al evaluar la independencia de las afirmaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tjarvis91/Qwen3-14B-quanted
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Libreria LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- JE Horizon: https://jehorizon.com/
- Pool Forge: https://jehorizon.com/poolforge/
- PyRe GPU: https://jehorizon.com/pyre/
- PyRe GPU en Microsoft Store: https://apps.microsoft.com/detail/9MZPG0LSZS31
- YouTube del autor: https://www.youtube.com/@J.E.HERIZONLLC
- Discord del autor: https://discord.gg/PtuHZDv5ju
