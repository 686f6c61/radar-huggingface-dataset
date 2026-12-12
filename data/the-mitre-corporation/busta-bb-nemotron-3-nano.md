# the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano

## Resumen

BUSTA-BB-Nemotron-3-Nano es un ajuste fino del modelo NVIDIA Nemotron 3 Nano 30B-A3B BF16, desarrollado por The MITRE Corporation para predecir valores de registros de entrada en bloques basicos de x86-64. El modelo recibe el desensamblado de un bloque basico y un estado de registro de salida deseado, y devuelve predicciones estructuradas de los valores de registro de entrada, etiquetando cada registro como conocible o desconocible. Forma parte de la familia BUSTA-BB, que incluye tambien una variante sobre Qwen3-1.7B.

Se trata de un modelo de arquitectura Nemotron-H (hibrida, con capas de atencion y componentes de estado recurrente segun la nomenclatura del modelo base) con 31.577.937.344 parametros totales, de los cuales aproximadamente 3.000 millones estarian activos en cada paso al tratarse de un modelo MoE (segun la denominacion A3B del modelo base). El ajuste se realizo mediante GRPO con adaptadores LoRA de bajo rango, posteriormente fusionados en los pesos finales.

Su relevancia radica en que aborda una tarea de razonamiento sobre ejecucion de bajo nivel (analisis de binarios, ingenieria inversa) con un modelo de gran tamano y contexto amplio, obteniendo una tasa de respuesta valida del 99,8% y una cobertura del 99,5% en el conjunto de evaluacion del paper. El modelo esta liberado bajo la NVIDIA Nemotron Open Model License y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida, segun nomenclatura del modelo base); MoE con aproximadamente 3B parametros activos |
| Parametros totales | 31.577.937.344 |
| Parametros activos | aproximadamente 3.000 millones (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el modelo base admite cuantizacion GGUF/AWQ pero no se documenta para este ajuste) |
| Idiomas soportados | ingles (en) |
| Licencia | NVIDIA Nemotron Open Model License (pesos derivados); las contribuciones propias de MITRE (deltas de pesos y documentacion) bajo Apache-2.0 |
| Formato de pesos | safetensors (bfloat16, 13 shards, aproximadamente 59 GB); adaptador LoRA separado de 207 MB |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron 3 Nano 30B-A3B BF16, un modelo de arquitectura hibrida Nemotron-H con mezcla de expertos y aproximadamente 3.000 millones de parametros activos sobre 31.577.937.344 totales. Sobre esa base, MITRE aplico un ajuste fino supervisado mediante Group Relative Policy Optimization (GRPO) con adaptadores LoRA de bajo rango, que posteriormente se fusionaron en los pesos completos. El repositorio principal contiene los pesos fusionados; el adaptador aislado esta disponible por separado y aplicado sobre el modelo base reproduce exactamente estos pesos.

Los datos de entrenamiento provienen de ejecuciones emuladas de bloques basicos extraidos de binarios Windows Portable Executable (PE) del corpus Assemblage. El objetivo de entrenamiento puntua las predicciones de registros de entrada y las etiquetas conocible/desconocible. Los conjuntos de entrenamiento, validacion y prueba estan disjuntos por funcion de origen. El dataset distribuido contiene 17.801 ejemplos (15.243 de entrenamiento, 2.076 de validacion y 482 de prueba) procedentes de 31 binarios fuente con licencias permisivas. La innovacion principal es el uso de GRPO para una tarea de razonamiento sobre ejecucion de bajo nivel, con etiquetado explicito de incertidumbre (registros desconocibles).

## Capacidades

- Prediccion de valores de registro de entrada para un bloque basico x86-64 a partir de su desensamblado y un estado de registro de salida deseado.
- Etiquetado de cada registro devuelto como conocible o desconocible, reflejando casos en los que multiples valores de entrada son consistentes con el mismo estado de salida.
- Generacion de salida estructurada (predicciones de registro parseables), con una tasa de respuesta valida del 99,8% en la evaluacion del paper.
- Razonamiento sobre comportamiento de bajo nivel de programas (program-reasoning) limitado a bloques basicos individuales.
- Capacidad conversacional segun la pipeline de text-generation, heredada de la base Nemotron.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Analisis de malware y ingenieria inversa: dado el desensamblado de un bloque basico sospechoso y un estado de salida observado, el modelo propone los valores de registro de entrada plausibles, ayudando al analista a reconstruir flujos de datos sin ejecutar el binario.
- Verificacion de parches y regresiones: comparar las predicciones de registros de entrada antes y despues de un cambio en un bloque permite detectar alteraciones semanticas en rutinas criticas de binarios PE.
- Generacion de casos de prueba para emuladores y desensambladores: las predicciones conocibles sirven como entradas candidatas para validar la correctitud de emuladores x86-64 en bloques concretos.
- Triaje automatizado en pipelines de analisis de binarios: integrar el modelo como paso de preanalisis que etiqueta registros desconocibles para priorizar la revision manual, gracias a su alta cobertura (99,5%) y tasa de respuesta valida (99,8%).
- Investigacion en razonamiento sobre ejecucion de programas: uso como banco de pruebas para estudiar como modelos grandes con RL (GRPO) aprenden semantica de bajo nivel, comparando con la variante Qwen3-1.7B del mismo paper.
- Ensenanza de arquitectura x86-64 y analisis de binarios: generar explicaciones candidatas de estados de registro para bloques didacticos, siempre con verificacion independiente por parte del estudiante o docente.
- Deteccion de ofuscacion: identificar bloques donde el modelo marca muchos registros como desconocibles puede senalar transformaciones que rompen la trazabilidad del flujo de datos.

## Benchmarks y rendimiento

Resultados de la Tabla 1 del paper sobre 635 ejemplos retenidos del split de prueba. La tasa valida mide el porcentaje de salidas parseables; la cobertura, el porcentaje de registros esperados predichos; las tres ultimas columnas, la exactitud en valores conocibles, en etiquetas conocible/desconocible y en valores desconocibles.

| Modelo | Valida | Cobertura | Valor conocible | Etiquetas | Valor desconocible |
| --- | ---: | ---: | ---: | ---: | ---: |
| Qwen3-1.7B (base) | 97,2% | 77,8% | 73,2% | 59,5% | 6,3% |
| BUSTA-BB-Qwen3-1.7B | 94,1% | 89,4% | 85,3% | 72,8% | 10,2% |
| Nemotron-3-Nano (base) | 72,0% | 68,3% | 63,3% | 58,4% | 9,3% |
| BUSTA-BB-Nemotron-3-Nano | 99,8% | 99,5% | 95,2% | 91,2% | 11,8% |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 63 GB solo para pesos, mas memoria para KV cache y activaciones; se recomienda al menos 80 GB por GPU o reparto multi-GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; en configuracion multi-GPU, pares de A100 o RTX 4090 con parallelismo de tensor.
- Cabe en GPU de consumo: no en bfloat16. Con cuantizacion de 4 bits (no documentada para este ajuste) podria aproximarse a 16-20 GB, pero requeriria validar la calidad tras cuantizar.
- Opciones de despliegue: transformers con `device_map="auto"` (metodo documentado), y potencialmente vLLM o TGI si el codigo custom de Nemotron-H esta soportado; llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Alternativa ligera: el adaptador LoRA de 207 MB sobre el modelo base permite reutilizar una instancia ya desplegada de Nemotron 3 Nano.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (valida / cobertura) | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| BUSTA-BB-Nemotron-3-Nano | 31,6B totales, ~3B activos | no disponible | 99,8% / 99,5% | NVIDIA Nemotron Open Model License | Hugging Face |
| BUSTA-BB-Qwen3-1.7B | 1,72B | no disponible | 94,1% / 89,4% | Apache-2.0 (fine-tune) | Hugging Face |
| Nemotron-3-Nano (base) | 31,6B totales, ~3B activos | no disponible | 72,0% / 68,3% | NVIDIA Nemotron Open Model License | Hugging Face |
| Qwen3-1.7B (base) | 1,72B | no disponible | 97,2% / 77,8% | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La evaluacion cubre unicamente bloques basicos individuales de binarios Windows PE; el rendimiento en otras arquitecturas, en ejecucion multi-bloque y en programas completos no se ha medido.
- El modelo puede omitir registros, devolver salidas malformadas o dar valores incorrectos; cada prediccion debe tratarse como candidata y verificarse de forma independiente cuando la correccion sea critica.
- La exactitud en valores desconocibles es baja (11,8%), lo que limita la utilidad de esa etiqueta en produccion.
- Solo soporta ingles.
- Los sesgos conocidos no estan documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a la generacion de valores de registro; el etiquetado conocible/desconocible mitiga parcialmente pero no elimina el riesgo.
- Restricciones de licencia: los pesos son obra derivada de NVIDIA Nemotron 3 Nano y se redistribuyen bajo la NVIDIA Nemotron Open Model License, que impone condiciones para redistribuir derivados; las contribuciones de MITRE estan bajo Apache-2.0. Verificar los terminos antes de uso comercial.
- El modelo esta pensado para investigacion sobre razonamiento de comportamiento de bajo nivel; no se documenta su uso en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano
- Adaptador LoRA: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano-LoRA
- Dataset BUSTA-BB-Execution: https://huggingface.co/datasets/the-mitre-corporation/BUSTA-BB-Execution
- Modelo base NVIDIA Nemotron 3 Nano 30B-A3B BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Variante Qwen3-1.7B del mismo paper: https://huggingface.co/Qwen/Qwen3-1.7B
- Paper BUSTA (arXiv:2610.36288): https://arxiv.org/abs/2610.36288
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
