# superbolt-labs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16-GGUF

## Resumen
Repositorio de cuantizaciones GGUF dinámicas creadas por SuperBolt Labs sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, un MoE disperso híbrido Mamba-Transformer de 30B de parámetros totales y 3B activos, con 52 capas y 27.644.740 parámetros registrados en los metadatos del Hub. La colección proporciona una escalera de cuantizaciones orientada a sensibilidad (SuperBolt Dynamic) calibrada con una importance matrix de 5 dominios y verificada mediante divergencia KL exacta en FP64 frente a la referencia en BF16.

El modelo resuelve el problema de ejecutar un MoE grande con capacidad de contexto nativo de 256K en hardware de consumo y single-GPU, ofreciendo archivos desde 18,29 GiB hasta 32,91 GiB con métricas de fidelidad documentadas por dominio (matemáticas, código y tool use). Es relevante ahora porque combina la arquitectura híbrida Mamba-Transformer de NVIDIA —que reduce drásticamente el coste de KV cache— con cuantizaciones verificadas numéricamente, algo poco habitual en repositorios de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso híbrido Mamba-Transformer (`nemotron_h`), 52 capas, 6 capas de atención completa GQA y 23 capas lineales/SSM |
| Parametros totales | 30B (27.644.740 segun metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 256K nativo por peticion |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_XXS, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base NVIDIA) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
La arquitectura es un MoE disperso híbrido que combina capas Mamba/SSM con capas de atención completa (GQA). De las 52 capas, solo 6 usan atención completa; las 23 capas lineales/SSM mantienen estado recurrente fijo, lo que reduce la KV cache efectiva a `3.19 KiB/token` en Q8_0 (`6.00 KiB/token` en BF16 y `1.69 KiB/token` en Q4_0). Con 30B de parámetros totales y 3B activos, el coste de inferencia por token equivale al de un modelo denso de ~3B mientras conserva la capacidad representacional de un 30B.

Esta ficha corresponde a la cuantizacion, no al entrenamiento original. SuperBolt Labs aplica cuantizacion guiada por sensibilidad ("SuperBolt Dynamic") calibrada con una importance matrix de 5 dominios disjunta del conjunto de evaluación, y verifica cada fichero con divergencia KL exacta en FP64 contra la referencia BF16. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades
- Generacion de texto autoregresiva con ventana nativa de 256K tokens por peticion.
- Razonamiento y resolucion de problemas, con fidelidad verificada especificamente en el dominio de matematicas (Math KLD de 0,0015 en Q8_0/Q6_K_XL).
- Generacion de codigo, con KLD medido en el dominio de coding (0,0031 en Q8_0/Q6_K_XL).
- Tool calling y function calling, con metrica dedicada de Tool-Use KLD (0,0062 en Q8_0/Q6_K_XL).
- Compatibilidad con plantillas Jinja (`--jinja` en llama-server) para formateo de chat y herramientas.
- Soporte de KV cache cuantizada (Q8_0, Q4_0) y flash attention en llama.cpp.
- Capacidades multilingues: no disponible (no se declaran idiomas en el repo).
- Capacidades de vision o audio: no disponible.

## Casos de uso
- Asistente de codigo en local con contexto largo: con 131072 tokens de contexto configurados en `llama-server` y un KLD de coding de 0,0079 en Q4_K_XL, el modelo puede mantener repositorios completos en contexto para tareas de refactorizacion y revision.
- Orquestacion de agentes con tool calling: la ficha reporta KLD de tool use de 0,0062 en Q8_0 y 0,0130 en Q4_K_XL, lo que permite integrar el modelo en bucles multi-paso con llamadas a funciones sin degradacion apreciable del formato.
- Inferencia en single-GPU de 24 GB: el archivo IQ4_XS (18,54 GiB) deja 4,0 GiB para KV cache Q8_0 (1,30M tokens agregados en streams concurrentes) en una GPU de 24 GB, adecuado para servidores de desarrollo y estaciones de trabajo.
- Servicio de chat multi-turno con muchas sesiones concurrentes: la KV cache de 3,19 KiB/token en Q8_0 permite pools de 1,39M a 4,31M tokens segun el presupuesto de VRAM, lo que habilita atender decenas de conversaciones simultaneas en una sola GPU.
- Procesamiento de documentos extensos y resumen: la ventana nativa de 256K tokens permite ingerir contratos, informes o transcripciones largas sin troceado agresivo.
- Despliegue en entornos sin GPU de datacenter: las variantes Q3_K_XL (20,11 GiB) y Q2_K_XL (18,29 GiB) mantienen un Top-1% de coincidencia de 95,85% y 95,29% respectivamente frente a BF16, utiles cuando la VRAM es la restriccion principal.
- Evaluacion de cuantizaciones en pipelines de investigacion: los ficheros `gguf_5domain_kld.json` y `SHA256SUMS.txt` permiten reproducir y auditar la fidelidad de cada nivel de cuantizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona metricas de fidelidad de cuantizacion (KLD y Top-1% de coincidencia frente a BF16):

| GGUF | Tamano | Mean KLD | Top-1% | Math KLD | Coding KLD | Tool-Use KLD |
|---|---:|---:|---:|---:|---:|---:|
| SB-Q8_0 | 32,91 GiB | 0,0038 | 98,16% | 0,0015 | 0,0031 | 0,0062 |
| SB-Q6_K_XL | 32,90 GiB | 0,0038 | 98,16% | 0,0015 | 0,0031 | 0,0062 |
| SB-Q5_K_XL | 26,14 GiB | 0,0071 | 97,42% | 0,0028 | 0,0065 | 0,0093 |
| SB-Q4_K_XL | 23,97 GiB | 0,0107 | 96,89% | 0,0033 | 0,0079 | 0,0130 |
| SB-IQ4_XS | 18,54 GiB | 0,0173 | 96,30% | 0,0076 | 0,0130 | 0,0196 |
| SB-Q3_K_XL | 20,11 GiB | 0,0208 | 95,85% | 0,0094 | 0,0148 | 0,0257 |
| SB-IQ3_XXS | 18,48 GiB | 0,0185 | 95,95% | 0,0078 | 0,0135 | 0,0213 |
| SB-Q2_K_XL | 18,29 GiB | 0,0264 | 95,29% | 0,0130 | 0,0184 | 0,0268 |
| SB-IQ2_XXS | 18,29 GiB | 0,0198 | 95,79% | 0,0091 | 0,0149 | 0,0188 |
| SB-IQ1_M | 18,29 GiB | 0,0198 | 95,79% | 0,0091 | 0,0149 | 0,0188 |

## Requisitos de hardware
- VRAM para inferencia: de 18,29 GiB (IQ1_M, IQ2_XXS, Q2_K_XL) a 32,91 GiB (Q8_0, Q6_K_XL) en pesos, mas la KV cache a `3,19 KiB/token` en Q8_0 o `1,69 KiB/token` en Q4_0.
- GPU de 24 GB: IQ4_XS (18,54 GiB) deja 4,0 GiB de KV cache Q8_0, aproximadamente 1,30M tokens agregados. En esta clase de tarjeta entran tambien IQ3_XXS y IQ2_XXS.
- GPU de 32 GB: Q4_K_XL (23,97 GiB) deja 6,5 GiB de KV Q8_0 (2,15M tokens agregados).
- GPU de 48 GB: Q8_0 y Q6_K_XL (32,91 GiB) dejan 13,1 GiB de KV Q8_0 (4,31M tokens agregados). Igualmente recomendables Q5_K_XL y Q3_K_XL.
- GPU de datacenter recomendadas: A100 40/80 GB, H100 80 GB para las variantes Q8_0 o Q6_K_XL con contextos largos y concurrencia alta.
- GPU de consumo: la familia cabe en tarjetas de 24 GB con IQ4_XS o inferiores, y en tarjetas de 16 GB solo con configuraciones muy justas (no verificadas en la informacion disponible).
- Despliegue: llama.cpp, concretamente `llama-server` con los parametros de la receta `-ngl 99 -fa 1 -c 131072 -ctk q8_0 -ctv q8_0 --jinja --host 0.0.0.0 --port 8080`. No se documentan recetas para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, la comparativa relevante es entre los propios niveles de cuantizacion de esta misma familia (ver tabla de benchmarks) y frente al modelo base BF16 `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, que constituye la referencia de fidelidad.

| Criterio | Esta cuantizacion | Base BF16 | Alternativas |
|---|---|---|---|
| Parametros | 30B / 3B activos | 30B / 3B activos | no disponible |
| Contexto | 256K nativo | 256K nativo | no disponible |
| Licencia | other | other | no disponible |
| Formato | GGUF | safetensors | no disponible |

## Limitaciones y advertencias
- La licencia figura como "other" y proviene del modelo base NVIDIA. Es necesario revisar los terminos del repositorio `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` antes de cualquier uso comercial o redistribucion.
- No se declaran idiomas soportados; no hay garantia documentada de rendimiento fuera del ingles en la informacion disponible.
- No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K), solo metricas de fidelidad frente a BF16. Un KLD bajo no implica que el modelo base no alucine.
- Cualquier cuantizacion introduce divergencia respecto al modelo original: incluso en IQ1_M e IQ2_XXS el Top-1% cae al entorno del 95,8%, y en Q2_K_XL al 95,29% con un Math KLD de 0,0130.
- La variante IQ1_M no reduce tamano frente a IQ2_XXS ni Q2_K_XL (todas en 18,29 GiB) y presenta peor Top-1% que Q3_K_XL, por lo que no es recomendable por debajo de ese nivel sin comprobar el caso de uso.
- Los tokens agregados de KV reflejan capacidad combinada en streams concurrentes, no una ventana unica superior a 256K por peticion.
- Repositorio recien creado (31 de diciembre de 2026), con 0 descargas y 0likes: no hay evidencia comunitaria de produccion ni verificacion independiente de las metricas.
- El modelo base pertenece a la familia Nemotron y puede estar sujeto a restricciones adicionales de la licencia NVIDIA no detalladas en esta ficha.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Coleccion SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/nvidia-nemotron-35-lightning-30b-a3b-6b35b7aef7e719c78a4508b2
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
