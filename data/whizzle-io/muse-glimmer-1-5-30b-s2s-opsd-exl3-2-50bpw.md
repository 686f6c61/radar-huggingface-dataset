# whizzle-io/Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-2.50bpw

## Resumen

Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-2.50bpw es una cuantizacion mixta de precision de tipo EXL3 (ExLlamaV3) realizada sobre el modelo base Meta `Muse-Glimmer-1.5-30B`, fusionado con un LoRA de autodestilacion denominado S2S-OPSD (r=16, alpha=32, capas L24..L51). El autor de la cuantizacion es whizzle-io y el modelo base pertenece a meta-models, publicado bajo licencia Apache 2.0. El objetivo es reducir la huella de memoria del modelo de 30B a unos 8,30 GB de pesos en GPU manteniendo la calidad mediante una asignacion optimizada de bits por tensor.

La relevancia actual reside en que permite ejecutar un modelo de 30B en GPUs de consumo con cuantizacion de aproximadamente 2,50 bits por peso (2,42 bpw efectivos en GPU mas 4h), preservando el tower de vision a 6 bpw y los embeddings en BF16 sin cuantizar. El repositorio ocupa 12,5 GB en disco y los pesos completos en metadatos del Hub suman 6.220.355.968 parametros. La cuantizacion se calibra con trazas autogeneradas en dominio y una medicion empirica de sensibilidad por tensor.

El modelo esta orientado a tareas de codigo, matematicas y razonamiento, con mejoras declaradas por el autor frente al modelo base en LiveCodeBench v6, AIME 2025+2026 y AA-Omniscience v1.1, ademas de reduccion del numero de tokens generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B; cuantizacion EXL3 sobre transformer) |
| Parametros totales | 6.220.355.968 (pesos en metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3) mixta, 2,50 bpw; tower de vision a 6 bpw; embeddings en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, compatible con exllamav3) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un entrenamiento desde cero. El modelo base es Meta `Muse-Glimmer-1.5-30B`, sobre el que el autor fusiona un LoRA de autodestilacion S2S-OPSD con rango 16, alpha 32 y aplicado en las capas L24 a L51. La fusion del LoRA se realiza en FP32 de forma declarada como sin perdida antes de la cuantizacion.

El proceso de cuantizacion EXL3 combina una traza de calibracion autogenerada en dominio (250 secuencias de 2048 tokens), una medicion empirica de sensibilidad por tensor con forma LDLQ, y una asignacion convexa exacta de medios bits mediante trellis (`k_step 0.5`, desempate en `k_proj+v_proj`, codebook `mul1`). Los embeddings `embed_tokens` se mantienen en BF16 sin cuantizar y el tower de vision se preserva a 6 bpw para inferencia multimodal. La huella efectiva en GPU es de aproximadamente 8,30 GB de pesos (2,42 bpw mas 4h).

## Capacidades

- Generacion de texto y razonamiento, con mejoras declaradas en tareas de codigo y matematicas frente al modelo base.
- Generacion de codigo evaluada en LiveCodeBench v6.
- Razonamiento matematico evaluado en AIME 2025+2026.
- Capacidad multimodal: el tower de vision se conserva a 6 bpw, por lo que el modelo mantiene inferencia con imagenes.
- Reduccion del numero de tokens generados en las tareas evaluadas (hasta -13,0% en LiveCodeBench v6 y -10,1% en AIME).
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo muestra un 58,0% greedy en LiveCodeBench v6 tras la fusion S2S-OPSD, lo que lo hace adecuado para asistencia de codigo en pipelines de desarrollo con un consumo de memoria de 8,30 GB en GPU.
- Resolucion de problemas matematicos: con un 70,0% greedy en AIME 2025+2026 y una reduccion del 10,1% en tokens generados, es util en entornos de evaluacion matematica automatizada donde el coste por consulta importa.
- Inferencia multimodal en GPU de consumo: al preservar el tower de vision a 6 bpw, permite tareas de descripcion de imagenes o analisis visual en hardware limitado.
- Despliegue en estaciones de trabajo con una sola GPU: la huella de 8,30 GB cabe en GPUs de 12-16 GB, lo que facilita prototipado local de un modelo de 30B.
- Evaluacion de conocimiento y deteccion de alucinaciones: el autor reporta una reduccion de la tasa de alucinacion del 44,68% al 39,66% en AA-Omniscience v1.1, util en tareas de verificacion factual.
- Servicio de generacion de texto de bajo coste: la cuantizacion a 2,50 bpw reduce el coste de VRAM por instancia, permitiendo mayor densidad de despliegue en servidores con multiples GPUs.
- Investigacion sobre cuantizacion: el modelo sirve como referencia reproducible del metodo EXL3 con calibracion autogenerada y asignacion trellis de medios bits.

## Benchmarks y rendimiento

Datos declarados por el autor comparando la fusion S2S-OPSD en BF16 frente al modelo base de Meta:

| Benchmark | Base | S2S-OPSD BF16 | Diferencia |
|---|---|---|---|
| LiveCodeBench v6 (100), greedy | 49,0% | 58,0% | +9,0 |
| LiveCodeBench v6 (100), Avg@4 | 52,25% | 55,50% | +3,25 |
| LiveCodeBench v6, tokens | referencia | -13,0% | -13,0% |
| AIME 2025+2026 (60), greedy | 60,0% | 70,0% | +10,0 |
| AIME 2025+2026 (60), Avg@4 | 65,00% | 67,92% | +2,92 |
| AIME 2025+2026, tokens | referencia | -10,1% | -10,1% |
| AA-Omniscience v1.1 (300) | -13,33 | -10,33 | +3,0 |
| AA-Omniscience v1.1, alucinacion | 44,68% | 39,66% | -5,02 |

No se han publicado resultados de benchmarks de la version cuantizada EXL3 a 2,50 bpw en la informacion disponible; las cifras anteriores corresponden a la fusion en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,30 GB de pesos en GPU (2,42 bpw mas 4h); los embeddings en BF16 se mantienen en RAM del host con TabbyAPI y Whizzfer `mg2` (0,00 GB de VRAM adicional).
- GPU recomendadas: no disponible de forma explicita; por la huella de 8,30 GB cabe en GPUs de 12 GB o superiores.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM.
- Opciones de despliegue: ExLlamaV3, TabbyAPI y Whizzfer `mg2` (mencionados en la model card); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas para este formato EXL3.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-2.50bpw | 6.220.355.968 | no disponible | LiveCodeBench v6 58,0% greedy; AIME 70,0% greedy (fusion BF16) | apache-2.0 | Hugging Face, 0 descargas |
| meta-models/Muse-Glimmer-1.5-30B (base) | no disponible | no disponible | LiveCodeBench v6 49,0% greedy; AIME 60,0% greedy | apache-2.0 | Hugging Face |
| Otras cuantizaciones EXL3 de Muse-Glimmer | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,50 bpw puede degradar la calidad respecto a la version BF16; no hay benchmarks publicados de la version cuantizada que lo confirmen o descarten.
- La calibracion se basa en trazas autogeneradas en dominio, por lo que el rendimiento fuera de ese dominio puede ser inferior.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: el autor reporta un 39,66% en AA-Omniscience v1.1, lo que sigue siendo una tasa elevada.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base pertenece a meta-models y debe respetarse su licencia original.
- Caveat para produccion: la cuantizacion EXL3 requiere ExLlamaV3 o motores compatibles; no es directamente cargable en otros runtimes sin conversion.
- El repositorio tiene 0 descargas y 1 like, lo que indica poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/whizzle-io/Muse-Glimmer-1.5-30B-S2S-OPSD-EXL3-2.50bpw
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card)
- Cuantizador: turboderp-org/exllamav3 (MIT, referenciado en la model card)
- Scripts de calibracion y optimizacion mencionados: `sc_trace.py`, `sc_measure.py`, `sc_optimize.py` (no se proporcionan URLs)
- Motores mencionados: TabbyAPI y Whizzfer `mg2` (no se proporcionan URLs)
