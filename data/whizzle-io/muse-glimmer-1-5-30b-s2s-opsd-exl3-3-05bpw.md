# whizzle-io/Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-3.05bpw

## Resumen

Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-3.05bpw es una cuantizacion mixta de precision en formato ExLlamaV3 (EXL3) del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `whizzle-io`. La cuantizacion se ha optimizado empiricamente minimizando la divergencia KL (KLD) sobre una traza de calibracion autogenerada del propio dominio, con asignacion convexa de bits por tensor (trellis de medio bit, codebook `mul1`) y una media efectiva de 3,05 bits por peso.

El punto diferencial frente a una cuantizacion convencional es que el checkpoint incorpora el merge en FP32 de un LoRA de autodestilacion propio denominado S2S-OPSD (`r=16`, `alpha=32`, capas L24..L51), aplicado antes de cuantizar. Segun la model card, ese merge mejora el modelo base en BF16 antes de la cuantizacion: LiveCodeBench v6 pasa de 49,0% a 58,0% en modo greedy, AIME 2025+2026 de 60,0% a 70,0% y AA-Omniscience v1.1 de -13,33 a -10,33, con reducciones de tokens generados del 13,0% y 10,1% respectivamente.

El resultado ocupa aproximadamente 10,17 GB de pesos en GPU (14,3 GB de repositorio en safetensors), lo que permite servir un modelo de clase 30B en GPUs de consumo con cuantizacion de 3 bits. La torre de vision se conserva a 6 bits y los embeddings se mantienen en BF16 sin cuantizar, alojados en RAM del host por TabbyAPI y Whizzfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Muse Glimmer; detalles internos no disponibles) |
| Parametros totales | 30B nominales en el modelo base; 7.153.740.160 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), mixta de precision, 3,05 bpw medios; embeddings en BF16; torre de vision a 6 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, requiere ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, un transformer de aproximadamente 30B parametros con licencia Apache 2.0. Sobre el se aplica, en el checkpoint cuantizado, un LoRA de autodestilacion sin verificador (S2S-OPSD) con rango 16, alpha 32, aplicado en las capas 24 a 51, que se fusiona en precision FP32 antes de la cuantizacion. La model card no detalla la arquitectura interna del transformer base (numero de capas, dimensiones, atencion), ni los datos de preentrenamiento, ni si hubo RLHF o DPO.

El procedimiento de cuantizacion consta de tres pasos documentados: (1) generacion de una traza de calibracion autogenerada del dominio, 250 secuencias de 2048 tokens mediante `sc_trace.py`; (2) medicion empirica de sensibilidad por tensor con forma LDLQ mediante `sc_measure.py --shaped`; y (3) asignacion convexa exacta de bits en pasos de medio bit con trellis, mediante `sc_optimize.py --k_step 0.5 --tie "k_proj+v_proj"` y codebook `mul1`. Los `embed_tokens` se dejan en BF16 (`-eb 16`) y la torre de vision se cuantiza a 6 bits (`-vb 6`) para mantener la inferencia multimodal.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es de proposito general y el LoRA S2S-OPSD refuerza el razonamiento en codigo y matematicas segun las metricas declaradas.
- Generacion de codigo: evaluado con LiveCodeBench v6, con mejora declarada de +9,0 puntos en greedy tras el merge en BF16.
- Razonamiento matematico: evaluado con AIME 2025+2026, con mejora declarada de +10,0 puntos en greedy.
- Conocimiento y calibracion: evaluado con AA-Omniscience v1.1, con reduccion de la tasa de alucinacion de 44,68% a 39,66% en BF16.
- Multimodalidad: la torre de vision se conserva a 6 bpw, por lo que el checkpoint mantiene capacidad de inferencia multimodal (tipos de entrada concretos no disponibles).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: el checkpoint ocupa unos 10,17 GB de pesos en GPU, por lo que puede servirse en una unica GPU de consumo de 12-16 GB con ExLlamaV3 y usarse como asistente de autocompletado y generacion de codigo con un rendimiento en LiveCodeBench v6 declarado del 58,0% en greedy.
- Razonamiento matematico en entornos sin red: con 70,0% en AIME 2025+2026 en greedy (segun la model card, tras el merge en BF16), es adecuado para resolver problemas de competicion en estaciones de trabajo aisladas con una GPU de gama alta de consumo.
- Despliegue multimodal en una sola GPU: al conservarse la torre de vision a 6 bpw, el modelo puede servir tareas de descripcion de imagenes o extraccion de informacion de capturas en un servidor con una RTX 4090 o similar.
- Servidor de inferencia con TabbyAPI: la model card indica que TabbyAPI y Whizzfer (`mg2`) mantienen los embeddings BF16 en RAM del host con 0,00 GB de VRAM adicional, lo que reduce el consumo efectivo en GPU y facilita servir el modelo junto a otros procesos.
- Evaluacion comparativa de cuantizaciones: el checkpoint sirve como referencia reproducible para medir el impacto de EXL3 a 3,05 bpw frente al modelo base en BF16, dado que la model card documenta el pipeline de calibracion y los scripts empleados.
- Prototipado de agentes de codigo con presupuesto de memoria limitado: la reduccion declarada del 13,0% en tokens generados en LiveCodeBench reduce el coste por consulta en pipelines de generacion de parches, aunque el soporte de tool calling no esta documentado.
- Investigacion sobre autodestilacion (OPSD): el merge S2S-OPSD con rango 16 y capas L24..L51 es un caso concreto y documentado para estudiar el efecto de LoRAs de autodestilacion sobre modelos cuantizados.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la comparacion del modelo base en BF16 frente al mismo modelo con el merge S2S-OPSD aplicado (antes de cuantizar). No se han publicado resultados de benchmarks del checkpoint EXL3 cuantizado en la informacion disponible.

| Benchmark | Base BF16 | Con S2S-OPSD (BF16) | Variacion |
|---|---|---|---|
| LiveCodeBench v6 (100), greedy | 49,0% | 58,0% | +9,0 puntos |
| LiveCodeBench v6 (100), Avg@4 | 52,25% | 55,50% | +3,25 puntos |
| LiveCodeBench v6, tokens generados | referencia | -13,0% | reduccion |
| AIME 2025+2026 (60), greedy | 60,0% | 70,0% | +10,0 puntos |
| AIME 2025+2026 (60), Avg@4 | 65,00% | 67,92% | +2,92 puntos |
| AIME 2025+2026, tokens generados | referencia | -10,1% | reduccion |
| AA-Omniscience v1.1 (300) | -13,33 | -10,33 | +3,0 puntos |
| AA-Omniscience v1.1, alucinacion | 44,68% | 39,66% | -5,02 puntos |

Metricas de verificacion del checkpoint declaradas en la model card: `actual_gpu_weights_gb` = 10,167 y `total_safetensors_gb` = 14,308.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,17 GB de pesos en GPU segun la model card (2,96 bits por peso efectivos mas 5 puntos de overhead), con los embeddings BF16 en RAM del host si se usa TabbyAPI o Whizzfer (`mg2`). El repositorio completo en disco ocupa 14,3 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por el tamano de pesos, encaja en GPUs de 12-16 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090) siempre que haya margen para cache KV; el margen exacto depende de la longitud de contexto, que no esta documentada.
- Cabe en GPU de consumo: si, con 12 GB o mas de VRAM, sujeto al margen para cache KV y a la RAM del host necesaria para los embeddings BF16.
- Opciones de despliegue: ExLlamaV3 (requerido por el formato EXL3), TabbyAPI y Whizzfer (`mg2`) segun la model card. vLLM, llama.cpp, Ollama y TGI no se mencionan como compatibles con EXL3 en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni resultados del propio checkpoint cuantizado frente a otras cuantizaciones del mismo modelo base). Como referencia estructural, el unico punto de comparacion documentado es el modelo base `meta-models/Muse-Glimmer-1.5-30B` en BF16, frente al cual el merge S2S-OPSD reporta las mejoras de la tabla de benchmarks anterior.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-3.05bpw | 30B nominales (7.153.740.160 en metadatos) | no disponible | Apache 2.0 | EXL3 / safetensors | ~10,17 GB en GPU |
| meta-models/Muse-Glimmer-1.5-30B | 30B nominales | no disponible | Apache 2.0 | BF16 | Modelo base sin cuantizar |
| Otros modelos de 30B de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 3,05 bpw introduce perdida de precision frente al BF16; la model card no publica benchmarks del checkpoint EXL3, solo del modelo con el merge en BF16, por lo que la degradacion real de la cuantizacion no esta cuantificada.
- Riesgo de alucinacion: la propia model card reporta una tasa de alucinacion del 39,66% en AA-Omniscience v1.1 tras el merge (frente al 44,68% del base), lo que sigue siendo un valor alto para uso en produccion sin verificacion.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Compatibilidad restringida: el formato EXL3 exige ExLlamaV3 y no es directamente portable a otros motores de inferencia como llama.cpp, Ollama o vLLM segun la informacion disponible.
- Dependencia de la torre de vision a 6 bpw y de los embeddings BF16 en RAM del host: el consumo real de memoria depende de la configuracion del servidor de inferencia.
- Repositorio con muy poca traccion (0 descargas y 1 like en el momento de la consulta) y autor no verificado como organizacion oficial de Meta; conviene validar el checkpoint antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los terminos de Meta deben verificarse de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/whizzle-io/Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-3.05bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizador ExLlamaV3: https://github.com/turboderp-org/exllamav3
