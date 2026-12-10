# UraionLabs/MiniCPM5-2B-oQ6e

## Resumen

MiniCPM5-2B-oQ6e es una cuantizacion de precision mixta en formato MLX del modelo OpenBMB/MiniCPM5-2B, publicada por Uraion Labs. El modelo base, desarrollado por OpenBMB, es un transformer de arquitectura LlamaForCausalLM con 2.516.756.480 parametros totales (1.981.982.720 no de embedding), 42 capas y atencion con Grouped-Query Attention (16 cabezas Q, 2 cabezas KV, dimension de cabeza 128). Su ventana de contexto nativa alcanza los 131.072 tokens, lo que lo situa en una categoria poco habitual para su tamano.

Esta variante concreta aplica el flujo de cuantizacion oMLX oQe con asignacion de sensibilidad guiada por matriz de importancia. Parte de una base de 6 bits y eleva a 8 bits 28 capas de proyeccion sensibles (autoatencion temprana y proyecciones MLP), manteniendo la cabeza de salida en 6 bits. El resultado son aproximadamente 6,3 bits efectivos por peso y un checkpoint de 1,95 GB, disenado para inferencia local en Macs con Apple Silicon mediante oMLX o mlx-lm.

La relevancia de esta ficha reside en dos factores: por un lado, el modelo base compite con modelos de 3B y 4B en su categoria segun la evaluacion propia de OpenBMB (media de 53,9 en su conjunto de pruebas); por otro, la cuantizacion permite ejecutar un modelo de contexto largo y capacidades agenticas en hardware de consumo Apple sin renunciar a las capas mas sensibles en precision superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (`llama`), transformer decoder-only con GQA |
| Parametros totales | 2.516.756.480 (~2,52B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Parametros no de embedding | 1.981.982.720 (~1,98B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | oQ6e: base 6 bits, mixta 6/8 bits (28 capas a 8 bits), lm_head a 6 bits, grupo 64, modo affine, tensores no cuantizados en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors |
| Capas | 42 |
| Configuracion de atencion | GQA: 16 cabezas Q / 2 cabezas KV, head dim 128 |
| Bits efectivos por peso | ~6,3 |
| Tamano del checkpoint | 1,95 GB (1.995,44 MB) |
| Dataset de calibracion | `oqe_code_multilingual` (294 muestras) |
| Runtime objetivo | Apple Silicon macOS (oMLX, mlx-lm) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer decoder-only estandar de tipo Llama, con 42 capas y atencion GQA que reduce drasticamente el coste de memoria del KV cache: 2 cabezas KV frente a 16 cabezas Q. Esta configuracion, junto con los 131.072 tokens de contexto, permite mantener conversaciones o documentos extensos en memoria sin recurrir a tecnicas de atencion dispersa ni arquitecturas hibridas. Al ser una arquitectura Llama estandar, es compatible de forma directa con los runtimes de inferencia habituales.

El entrenamiento del modelo original se realizo con el curriculo de datos UltraData de OpenBMB, que incluye Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de los conjuntos SFT y RL especificos de agentes y razonamiento indica un ajuste posterior orientado a tool calling, generacion de salida estructurada y flujos de asistente de codigo. No se dispone del numero exacto de tokens de entrenamiento ni del detalle de la mezcla en la informacion proporcionada. La cuantizacion de Uraion Labs no modifica los pesos del modelo base mas alla de la precision numerica: aplica una matriz de importancia para decidir que capas conservan 8 bits, calibrando con 294 muestras del dataset `oqe_code_multilingual`.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento y resolucion de problemas, reforzado mediante el conjunto UltraData-RL-2609 del entrenamiento original.
- Generacion y asistencia de codigo, apoyada en UltraData-Code y en el calibrado multilingue de la cuantizacion.
- Tool calling y function calling: el modelo base esta disenado para alta precision en llamadas a funciones y generacion de salida estructurada.
- Flujos agenticos y razonamiento multi-paso, con datos SFT especificos de agentes (UltraData-SFT-Agent-2609).
- Capacidades matematicas, derivadas del conjunto UltraData-Math.
- Multilinguee limitado a ingles y chino.
- Ejecucion local en Apple Silicon con oMLX y mlx-lm, sin dependencia de GPU dedicada.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en un IDE o CLI sobre un Mac con Apple Silicon para autocompletar, explicar y refactorizar codigo, aprovechando el contexto de 131k tokens para razonar sobre repositorios completos sin enviar codigo a servicios externos.
- Agente de automatizacion con tool calling: al soportar function calling y haber sido entrenado con datos agenticos, puede orquestar llamadas a APIs, ejecutar pasos intermedios y generar salidas estructuradas en un pipeline local de automatizacion.
- Analisis de documentos largos: contratos, informes o expedientes de decenas de miles de tokens caben en una sola ventana, lo que permite resumen, extraccion de entidades y preguntas y respuestas sin fragmentacion ni perdida de contexto.
- Atencion al cliente sobre dispositivo: conversaciones multi-turno con historial extenso pueden mantenerse en memoria en un portatil Apple, con la ventaja de privacidad de no transmitir datos a la nube.
- Prototipado rapido de agentes: investigadores pueden iterar sobre disenos de agentes en un Mac sin aprovisionar GPU, usando oMLX o mlx-lm y el checkpoint de 1,95 GB.
- Procesamiento de codigo multilinguee: la calibracion `oqe_code_multilingual` y el entrenamiento en UltraData-Code favorecen tareas de traduccion entre lenguajes, generacion de tests y revision de parches en entornos con mezcla de idiomas de programacion.
- Despliegue en edge con requisitos de privacidad: al ejecutarse en macOS sobre Apple Silicon y con licencia Apache-2.0, encaja en productos donde el procesamiento debe permanecer en el dispositivo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita una media de 53,9 en el conjunto de evaluacion propio de OpenBMB para el modelo base, sin desglose por tarea ni comparacion numerica con otros modelos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 1,95 GB; con el KV cache para contexto largo la huella crece de forma apreciable. Para 131k tokens con 42 capas, 2 cabezas KV y head dim 128, el KV cache en BF16 ronda los 5,5 GB, por lo que se recomienda al menos 16 GB de memoria unificada para contextos muy largos y 8 GB para contextos moderados.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante MLX. No es compatible con CUDA ni con GPUs NVIDIA o AMD.
- GPU de consumo: si, en cualquier Mac con chip de la serie M; los modelos con 16 GB o mas de memoria unificada son los mas adecuados para aprovechar el contexto completo.
- Opciones de despliegue: oMLX (runtime de alto throughput) y mlx-lm. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual, al estar en formato MLX safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| MiniCPM5-2B-oQ6e (esta ficha) | ~2,52B | 131.072 | 6/8 bits mixta, 1,95 GB | Apache-2.0 | MLX (Apple Silicon) |
| MiniCPM5-2B-oQ8e | ~2,52B | 131.072 | 8 bits uniforme, 2,49 GB | Apache-2.0 | MLX (Apple Silicon) |
| MiniCPM5-2B-oQ4e | ~2,52B | 131.072 | 4/5/6 bits mixta, 1,38 GB | Apache-2.0 | MLX (Apple Silicon) |
| OpenBMB/MiniCPM5-2B (base) | ~2,52B | 131.072 | BF16 original | Apache-2.0 | Multiples runtimes |

La comparacion con modelos de otras familias (Qwen, Llama, Gemma en el rango de 2B a 4B) no esta disponible en la informacion proporcionada, mas alla de la afirmacion de OpenBMB de que el modelo base es competitivo con modelos de 3B y 4B.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al entrenarse con datos web y de codigo, es esperable heredar sesgos de esas fuentes.
- Alucinacion: como todo modelo generativo de 2B, presenta riesgo de fabricar hechos, APIs o referencias, especialmente en contextos largos donde la recuperacion de detalles es mas fragil.
- Cuantizacion: la precision mixta de 6/8 bits introduce una perdida de calidad respecto al BF16 original, no cuantificada en la model card. Las capas sensibles se preservan a 8 bits, pero el lm_head a 6 bits puede afectar a la calibracion de probabilidades.
- Compatibilidad: el checkpoint solo funciona en Apple Silicon con MLX; no puede desplegarse en servidores CUDA ni en runtimes genericos sin conversion previa.
- Contexto largo: aunque la ventana es de 131.072 tokens, el coste de memoria del KV cache y la degradacion de la atencion en posiciones lejanas limitan la calidad practica en el extremo superior.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets de entrenamiento citados.
- Madurez: el repositorio tiene 19 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ6e
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Variante oQ8e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ8e
- Variante oQ5e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ5e
- Variante oQ4e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ4e
- Variante oQ3.5e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3.5e
- Variante oQ3e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3e
- Variante oQ2.7e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2.7e
- Variante oQ2e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2e
- Runtime oMLX: https://github.com/jundot/omlx
- Runtime mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms/mlx_lm
- Paper referenciado (arxiv:2506.07900): https://arxiv.org/abs/2506.07900
- Paper referenciado (arxiv:2602.09003): https://arxiv.org/abs/2602.09003
