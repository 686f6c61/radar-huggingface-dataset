# PurpleYoba/dark-frost-orca-fusion-35b-ud-q8-k-xl

## Resumen

Dark-Frost-Orca-Fusion-35B es un experimento de fusión de pesos publicado por el usuario PurpleYoba en Hugging Face. Parte del modelo Qwen4-35B-A3B (arquitectura MoE de Qwen) en la cuantización UD-Q8_K_XL de Unsloth, y le aplica dos ediciones superpuestas: los cambios de Blackfrost-AI/Dark-Frost-35B y la ablación de dirección de rechazo (abliteration) de orcarouter/Qwen4-35B-A3B-abliterated. El resultado es un GGUF de tipo "uncensored/abliterated" que, según el autor, elimina dos direcciones distintas del espacio de activaciones y por tanto podría rechazar menos peticiones que cualquiera de sus dos fuentes.

El modelo es explícitamente experimental: el autor declara que no ha medido rechazos, benchmarks ni deriva de capacidades, y que no ha mantenido una conversación de prueba con él. Solo verificó la integridad del build (que exactamente los 130 tensores parcheados difieren del fichero de Unsloth y coinciden con su registro de construcción). Está pensado para investigación sobre eliminación de rechazos y edición de modelos, y para uso local por parte de quien aplique su propia política de contenido.

La relevancia es doble: por un lado ilustra una técnica concreta de fusión de ediciones (proyección de rango 3 recuperada de los pesos de OrcaRouter y aplicada sobre los tensores de Dark-Frost); por otro, es un ejemplo de publicación responsable de un artefacto potencialmente dañino, con avisos claros sobre su falta de validación y su uso no apto para productos públicos sin moderación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con cabeza MTP integrada |
| Parametros totales | 35B (nominal del modelo base); el campo safetensors del repo indica 395.158.784, dato no coherente con el nombre y probablemente correspondiente a un subconjunto o metadato erróneo |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | UD-Q8_K_XL (BF16 en escritores de residual y MTP, Q8_0 en expertos enrutados y embeddings); fichero MTP aparte en Q8_0; proyecciones de vision en BF16 y F16; drafter DFlash2 en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, variante qwen4exp); repo de 66,3 GB en 2 shards |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token, con una cabeza de predicción multi-token (MTP) integrada que permite decodificación especulativa nativa. Sobre esa base, Unsloth generó la cuantización UD-Q8_K_XL con su matriz de importancia, y el autor de esta ficha la tomó como punto de partida (commit 252c8a4e, que incluye la actualización MTP de Qwen del 2026-12-07).

La fusión no implica entrenamiento nuevo. OrcaRouter aplica una edición de tipo ablación consistente en una proyección de rango 3 W' = (I − R Rᵀ) W sobre cada tensor que escribe en el flujo residual, con la misma matriz R en todas las capas. El autor recuperó R a partir de los pesos de OrcaRouter y comprobó que reproduce sus tensores hasta el redondeo BF16 (98,5 % de elementos idénticos bit a bit). Después recompuso el modelo combinando: los 46 tensores que Dark-Frost modifica y que OrcaRouter también edita (45 escritores de residual en capas 10–34 y la proyección de valor PLE de la capa 1) con la proyección de R aplicada; los otros cinco tensores PLE de la capa 1 de Dark-Frost sin cambios; los tres escritores del bloque MTP de Qwen actualizado con la proyección; y el resto de tensores editados por OrcaRouter, byte a byte. El resto de tensores, la cabecera GGUF y los metadatos son los de Unsloth sin modificar.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y matemáticas, en la medida en que los conserva el modelo base tras la doble edición (no medido).
- Generación de código, sujeta a la misma incertidumbre sobre la deriva de capacidades.
- Capacidades de visión a través de las proyecciones mmproj incluidas en el repo (mmproj-BF16.gguf y mmproj-F16.gguf), cargadas con `--mmproj` en llama-server.
- Decodificación especulativa con la cabeza MTP integrada (`--spec-type draft-mtp --spec-draft-n-max 2`) o con el fichero MTP separado; el modelo principal valida cada token propuesto.
- Decodificación especulativa alternativa con el drafter DFlash2 de RadixArk, ejecutable en Gufo (no en llama.cpp), entrenado sobre Qwen4 estándar y sin medición de acuerdo con esta fusión.
- Reducción de rechazos: por diseño elimina dos direcciones de activación distintas, por lo que podría rechazar menos peticiones que sus fuentes; el autor no lo ha medido.
- Tool calling y uso como agente: no disponible en la información proporcionada (no se documenta explícitamente, aunque el modelo base Qwen4 probablemente lo soporte).

## Casos de uso

- Investigación sobre ablación y eliminación de rechazos: comparar el comportamiento de esta fusión con Dark-Frost-35B y con Qwen4-35B-A3B-abliterated para estudiar si la superposición de dos ediciones de direcciones distintas reduce rechazos de forma aditiva o introduce degradación.
- Estudio de edición de pesos: el autor documenta el procedimiento de recuperación de la matriz R y la verificación bit a bit, lo que sirve como caso práctico de reproducibilidad en edición de modelos.
- Uso local con política de contenido propia: un desarrollador puede desplegarlo en llama.cpp para experimentar con un asistente sin filtros heredados, asumiendo la responsabilidad de moderar entradas y salidas.
- Evaluación de decodificación especulativa: comparar el rendimiento del MTP integrado frente al fichero MTP separado y frente al drafter DFlash2 en Gufo, midiendo tasa de aceptación y latencia (el autor advierte que no ha medido nada).
- Pruebas de robustez y red teaming: emplearlo como modelo "sin censura" controlado para generar respuestas que un modelo alineado rechazaría, y analizar la deriva de capacidades respecto al original.
- Experimentos multimodales locales: cargar las proyecciones mmproj para tareas de visión en un entorno de investigación, siempre con la cautela de que la fusión no ha sido validada.
- Benchmarking de cuantizaciones UD-Q8_K_XL: usar el repo como referencia de cómo Unsloth empaqueta tensores de distinto tipo y cómo un parche selectivo puede reconstruirse byte a byte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no ha medido rechazos, benchmarks ni deriva de capacidades, y que no ha ejecutado una conversación de prueba.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 66,3 GB en dos shards; para cargar el modelo completo en Q8_K_XL se necesita del orden de 40–45 GB de VRAM o memoria unificada, dependiendo del reparto de tensores entre GPU y CPU que permita llama.cpp.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para carga íntegra en GPU; en consumer, RTX 4090 (24 GB) o RTX 5090 no bastan para el modelo completo en Q8, pero permiten offload parcial con llama.cpp.
- Cabe en consumer GPU: solo con offload parcial a RAM del sistema; la decodificación será más lenta cuanto mayor sea la fracción en CPU.
- Opciones de despliegue: llama.cpp con soporte `qwen4exp` (llama-server, carga del shard 1 y detección automática del shard 2); Gufo para el drafter DFlash2; no se documenta compatibilidad con vLLM, TGI ni Ollama en la información proporcionada.
- Latencia y throughput: no disponibles; el autor no ha medido velocidades. La cabeza MTP y el drafter DFlash2 están pensados para acelerar la decodificación, pero su efecto real en este modelo no está cuantificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dark-Frost-Orca-Fusion-35B (este) | 35B MoE, ~3B activos | no disponible | Apache 2.0 | GGUF UD-Q8_K_XL | Fusión de dos ediciones; sin benchmarks; experimental |
| Blackfrost-AI/Dark-Frost-35B | 35B MoE (base Qwen4) | no disponible | Apache 2.0 | BF16 | Una de las fuentes; edición propia de Darkfrost AI |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B MoE, ~3B activos | no disponible | Apache 2.0 | BF16 | Ablación de rango 3 sobre el residual; la otra fuente |
| Qwen/Qwen4-35B-A3B | 35B MoE, ~3B activos | no disponible | Apache 2.0 | safetensors, GGUF (Unsloth) | Modelo base alineado, sin ediciones |

## Limitaciones y advertencias

- Modelo no validado: el autor no ha medido rechazos, benchmarks, deriva de capacidades ni ha mantenido una conversación con él. Cualquier uso en producción es a ciegas.
- Puede responder a peticiones dañinas: la doble ablación elimina dos direcciones de rechazo y el autor advierte explícitamente que no es apto para productos públicos sin moderación.
- Riesgo de degradación de capacidades: al superponer dos ediciones cuyas direcciones apenas se solapan, es posible que se pierda más capacidad que con una sola ablación; no cuantificado.
- Alucinación: no medida; se hereda el comportamiento del modelo base y se desconoce el efecto de la edición.
- Sesgos: no documentados en la información proporcionada; la ablación no elimina sesgos sociales, solo direcciones de rechazo.
- Idiomas y contexto: no disponibles; no se especifica la ventana de contexto efectiva tras la cuantización.
- Compatibilidad limitada: requiere llama.cpp con soporte `qwen4exp`; el drafter DFlash2 solo funciona en Gufo y fue entrenado sobre Qwen4 estándar, por lo que su tasa de acuerdo con esta fusión es desconocida.
- Licencia: Apache 2.0 permite uso comercial, pero el propio autor desaconseja el despliegue público sin moderación; la responsabilidad legal y ética recae en el usuario.
- Metadatos inconsistentes: el campo de parámetros safetensors del repo (395 millones) no cuadra con un modelo de 35B, lo que refuerza la necesidad de tratar el artefacto con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/PurpleYoba/dark-frost-orca-fusion-35b-ud-q8-k-xl
- Modelo base Dark-Frost: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Abliteración de OrcaRouter: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Qwen4-35B-A3B (original): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Gufo (runtime para DFlash2): https://github.com/gufo-org/gufo
