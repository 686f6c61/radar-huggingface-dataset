# shibatch/tinyqwen4dense2m

## Resumen

Tiny Qwen4 dense with MTP es un modelo de generacion de texto de tipo experimental, desarrollado por el usuario de Hugging Face shibatch, que reproduce una arquitectura estilo Qwen4 (Gated DeltaNet, Qwen Sparse Attention y cuatro flujos residuales con compuertas) entrenada desde inicializacion aleatoria sobre el dataset TinyStories. Se trata de un ejercicio de investigacion sobre arquitecturas hibridas de secuencia y decodificacion especulativa, no de un checkpoint oficial de Qwen ni de un modelo ajustado por instrucciones.

El modelo consta de un backbone de 2.000.888 parametros y un drafter NextN de 556.352 parametros para prediccion multi-token (MTP). Se entreno durante 1 epoca sobre la particion completa de entrenamiento de TinyStories (2.119.489 filas, 154.107 actualizaciones) con una longitud de contexto de 512 tokens. Su relevancia radica en que demuestra, a escala minima, el funcionamiento conjunto de Qwen Sparse Attention, Gated DeltaNet y MTP en un entorno reproducible con Transformers y llama.cpp.

Es un modelo solo para ingles, orientado a continuacion de historias infantiles, con licencia MIT y pesos disponibles en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet con compuertas de salida sigmoideas, Qwen Sparse Attention (QSA) y cuatro flujos residuales con compuertas; drafter NextN para MTP |
| Parametros totales | 2.000.888 (backbone) + 556.352 (drafter NextN) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (se publica GGUF en F16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF (con MTP) |

## Arquitectura y entrenamiento

El backbone combina Gated DeltaNet con compuertas de salida sigmoideas, un mecanismo de Qwen Sparse Attention cuyo presupuesto de tokens cubre por completo los 512 tokens de contexto en esta prueba de contexto corto, y cuatro flujos residuales con compuertas. El drafter NextN de 556.352 parametros permite decodificacion especulativa multi-token (MTP) en llama.cpp mediante el tipo de especulacion `draft-mtp`.

El entrenamiento parte de inicializacion aleatoria y se realiza durante 1 epoca sobre la particion completa de entrenamiento de TinyStories: 2.119.489 filas y 154.107 actualizaciones. La perdida autorregresiva en validacion fue de 1.446 (perplejidad 4.24). En cinco pruebas codiciosas con llama.cpp (revision `b74d39007538b9785dba36efee303149a0acb4f6`), el drafter acepto 127 de 369 tokens propuestos (34,4%), y las secuencias generadas con MTP activado y desactivado fueron identicas. No se han documentado fases de RLHF ni DPO.

## Capacidades

- Generacion de texto y continuacion de historias en ingles, orientada a prompts del estilo "Once upon a time".
- Decodificacion especulativa mediante drafter NextN (MTP) en llama.cpp.
- Compatibilidad con la API de generacion estandar de Transformers (el generador autorregresivo original funciona sin los tensores `mtp.*`).
- Soporte de endpoints compatibles (tag `endpoints_compatible`).
- No dispone de modo de razonamiento explicito, vision, audio, tool calling ni capacidades de agente.

## Casos de uso

- Experimentacion academica con arquitecturas hibridas: permite estudiar el comportamiento conjunto de Gated DeltaNet, Qwen Sparse Attention y flujos residuales con compuertas a escala minima y con coste de computo despreciable.
- Validacion de decodificacion especulativa: el GGUF con MTP sirve para medir tasas de aceptacion del drafter NextN (34,4% en las pruebas del autor) en un entorno controlado.
- Pruebas de integracion de llama.cpp: util para verificar compatibilidad de la opcion `--spec-type draft-mtp` y la paridad entre la implementacion de Transformers y la de llama.cpp.
- Generacion de historias infantiles sinteticas: el modelo produce continuaciones de cuentos cortos en ingles a partir de prompts simples, util como generador de datos de juguete.
- Benchmarking de pipelines de inferencia: por su tamano minimo, sirve para probar configuraciones de servidores de inferencia, scripts de despliegue y pruebas de regresion en CI sin consumo de GPU relevante.
- Docencia y divulgacion: ejemplo reproducible para explicar el funcionamiento interno de attention dispersa, SSM/DeltaNet y drafter MTP con un modelo que cabe en cualquier equipo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida AR en validacion (held-out) | 1.446 |
| Perplejidad en validacion | 4.24 |
| Tasa de aceptacion del drafter MTP | 127/369 tokens (34,4%) en 5 pruebas codiciosas |
| Paridad MTP on/off | secuencias codiciosas identicas en las 5 pruebas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en F16 para el backbone y el drafter (pesos del orden de 5 MB en total, segun el recuento de parametros), por lo que cabe en cualquier GPU consumer, CPU o incluso en dispositivos embebidos.
- GPU recomendadas: cualquiera; no se requiere GPU dedicada. Funciona en CPU con llama.cpp.
- Cabe en GPU consumer: si, en todas las gamas (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--spec-type draft-mtp --spec-draft-n-max 3 -c 512`), Transformers con el script `example_generate.py` del repositorio.
- Latencia y throughput estimados: no disponibles; el autor indica que las pruebas de MTP verifican el uso del drafter, no garantizan aceleracion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con modelos equivalentes. Como referencias de la misma categoria (modelos diminutos entrenados sobre TinyStories) podrian citarse variantes de la familia TinyStories, pero no se dispone de informacion verificada en la documentacion proporcionada para establecer una comparativa numerica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shibatch/tinyqwen4dense2m | 2.000.888 + 556.352 (drafter) | 512 | MIT | Hugging Face, GGUF |
| Alternativas TinyStories | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental entrenado desde cero sobre un unico dataset (TinyStories); no es un checkpoint oficial de Qwen ni un modelo ajustado por instrucciones.
- Solo soporta ingles y esta especializado en continuacion de historias infantiles; el rendimiento fuera de ese dominio sera muy limitado.
- Contexto maximo de 512 tokens; la prueba de QSA no evalua calidad en contexto largo, ya que el presupuesto de tokens cubre todo el contexto.
- Riesgo elevado de alucinacion y de incoherencia fuera de prompts del estilo TinyStories.
- La tasa de aceptacion del drafter MTP (34,4%) no garantiza aceleracion; el autor lo senala explicitamente.
- Requiere una revision concreta de llama.cpp (`b74d39007538b9785dba36efee303149a0acb4f6`) para el soporte MTP.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para produccion por su tamano y dominio restringido.
- El recuento de parametros de Hugging Face no esta verificado; no debe inferirse el tamano de los pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/shibatch/tinyqwen4dense2m
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Revision de llama.cpp probada: `b74d39007538b9785dba36efee303149a0acb4f6`
