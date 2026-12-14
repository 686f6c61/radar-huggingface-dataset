# Omega-Factory/Inkling-2-Mini-Turbo-GGUF

## Resumen

Inkling-2-Mini-Turbo-GGUF es una distribucion cuantizada y podada del modelo base thinkingmachines/Inkling-2-Mini, publicada por Omega-Factory. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 24 capas y enrutamiento top-8 sobre 120 expertos enrutados, que suma aproximadamente 24.850 millones de parametros. Esta version concreta aplica una poda de expertos (de 128 a 120) seguida de cuantizacion GGUF en tres niveles: Q8_0, Q4_K_M e IQ3_S.

El objetivo del artefacto es reducir el peso en disco de 52,23 GB (BF16) a 13,78 GB en la variante recomendada Q4_K_M, una compresion del 73,6 %, manteniendo el rendimiento en benchmarks de razonamiento y matematicas dentro del margen de error estadistico respecto al modelo base. La model card documenta evaluaciones pareadas con intervalos de confianza al 95 % y test de McNemar para cuantificar los cambios a nivel de item.

Es relevante porque permite desplegar un modelo MoE de casi 25.000 millones de parametros en hardware mas modesto, con contexto declarado de 1.048.576 tokens y soporte para llama.cpp, llama-server y Ollama. La licencia Apache 2.0 facilita el uso comercial, aunque el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), 24 capas, 120 expertos enrutados, top-8 |
| Parametros totales | 24.541.118.784 (metadatos Hub); 24.857.146.368 segun model card |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (declarado en model card) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, IQ3_S (BF16 de referencia) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano en disco (Q4_K_M) | 13.780.370.656 bytes (13,78 GB) |
| Tamano en disco (Q8_0) | 26,19 GB |
| Tamano en disco (IQ3_S) | 12,05 GB |
| Tamano BF16 de referencia | 52,23 GB |
| Repo total | 92,5 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini (rev fcd43a4241eb) |
| Tipo de derivacion | Poda de expertos + cuantizacion |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 24 capas. El modelo base dispone de 128 expertos enrutados con enrutamiento top-8; esta version Turbo aplica una poda que reduce el numero de expertos de 128 a 120, seguida de cuantizacion GGUF. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion principal de este artefacto no esta en el entrenamiento sino en el proceso de compresion: la model card documenta verificacion SHA-256 por fichero, evaluaciones pareadas BF16 frente a cada nivel de cuantizacion, intervalos de confianza al 95 % y recuento de flips de McNemar (items que pasan de correctos a incorrectos y viceversa). Este nivel de trazabilidad permite distinguir la varianza de evaluacion de una degradacion real. La model card advierte explicitamente de que los deltas positivos pequenos en muestras de 200 preguntas son varianza normal y no una mejora sobre BF16.

## Capacidades

- Generacion de texto en ingles con soporte conversacional multi-turno.
- Razonamiento y resolucion de problemas de matematicas (evaluado en GSM8K y MATH-500).
- Razonamiento de sentido comun y conocimiento general (evaluado en ARC-Challenge).
- Inferencia local mediante llama.cpp, llama-server y Ollama.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Contexto largo declarado de hasta 1.048.576 tokens.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo thinking ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Despliegue local de razonamiento matematico: con Q4_K_M en 13,78 GB, el modelo cabe en GPUs de consumo alto y permite resolver problemas de nivel GSM8K/MATH-500 sin conexion a la nube, util para entornos con requisitos de privacidad.
- Asistente conversacional en ingles sobre llama-server: el binario `llama-server` expone una API HTTP en el puerto 8080 que se puede integrar en aplicaciones web de chat con contexto largo.
- Procesamiento de documentos extensos: el contexto declarado de 1.048.576 tokens permite ingerir libros o expedientes completos en una sola pasada, siempre que el backend y la memoria disponible lo soporten.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye tres niveles (Q8_0, Q4_K_M, IQ3_S) con benchmarks pareados, lo que sirve como caso de estudio para decidir el equilibrio entre tamano y precision en produccion.
- Prototipado en Ollama: el comando `ollama run hf.co/Omega-Factory/Inkling-2-Mini-Turbo-GGUF` permite levantar el modelo en minutos para pruebas de concepto.
- Investigacion sobre poda de expertos: la documentacion de derivacion (poda 128 a 120 expertos mas cuantizacion) y los flips de McNemar son material util para estudiar el impacto de la compresion en modelos MoE.
- Servicio de generacion de texto con licencia permisiva: Apache 2.0 permite integrar el modelo en productos comerciales sin obligaciones de copyleft.

## Benchmarks y rendimiento

Resultados de la model card (evaluacion pareada, 200 items por categoria, decodificacion greedy con temperature 0.0 y seed 42):

| Variante | ARC-MC | GSM8K | MATH-500 | Estado |
|---|---:|---:|---:|---|
| Base-BF16 | 95,00 % | 84,50 % | 54,50 % | Referencia |
| Q8_0 | 95,50 % (+0,50 pp) | 84,50 % (+0,00 pp) | 51,50 % (-3,00 pp) | Casi sin perdida |
| Q4_K_M | 95,50 % (+0,50 pp) | 83,50 % (-1,00 pp) | 55,50 % (+1,00 pp) | Recomendada |
| IQ3_S | 95,00 % (+0,00 pp) | 81,00 % (-3,50 pp) | 52,50 % (-2,00 pp) | Edge restringido |

Intervalos de confianza al 95 % para Q4_K_M: ARC-MC [-2,10; 3,10], GSM8K [-5,17; 3,17], MATH-500 [-2,93; 4,93]. Todos cruzan cero, por lo que la model card concluye que la build no se separa estadisticamente del BF16 a este tamano de muestra.

## Requisitos de hardware

- VRAM estimada: el tamano en disco no equivale a VRAM; la model card advierte de que el consumo real depende de arquitectura, backend, batch y longitud de contexto. Como referencia, Q4_K_M ocupa 13,78 GB en disco y Q8_0 26,19 GB.
- GPU recomendadas: la model card menciona que el build fue evaluado en una NVIDIA H200; para Q4_K_M es razonable una GPU con 24 GB o mas (RTX 4090, A10G, L40S), aunque no se confirma en la informacion disponible.
- GPU de consumo: Q4_K_M e IQ3_S podrian caber en GPUs de 16-24 GB; Q8_0 requiere 32 GB o mas. No confirmado por el autor.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama. Con `-ngl 99 -fa on` para descargar todas las capas en GPU con Flash Attention.
- Latencia y throughput: no disponibles.
- Nota: con contexto de 1.048.576 tokens, la cache KV puede dominar el consumo de memoria; se recomienda perfilado de memoria pico antes de produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Turbo Q4_K_M | ~24,5 B (MoE, 120 expertos top-8) | 1.048.576 | Apache 2.0 | GGUF | Poda + cuantizacion, benchmarks pareados publicados |
| Inkling-2-Mini (base BF16) | ~24,8 B (MoE, 128 expertos top-8) | no disponible en esta ficha | no disponible | safetensors (presumible) | Modelo de referencia sin comprimir |
| Alternativas de ~24 B densas | ~24 B | variable | variable | GGUF | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La poda de expertos (128 a 120) y la cuantizacion introducen cambios a nivel de item: en Q4_K_M se rompieron 3 items de ARC, 10 de GSM8K y 7 de MATH-500, aunque se arreglaron otros.
- El contexto declarado de 1.048.576 tokens no esta validado en la informacion disponible; el consumo de cache KV a esa longitud puede ser prohibitivo.
- Los benchmarks se basan en 200 items por categoria; los intervalos de confianza cruzan cero y no demuestran equivalencia exacta con BF16.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini, no incluida en esta ficha.
- El campo `base_model_relation` del Hub se establece como `quantized` por limitacion de valores aceptados, aunque la derivacion real incluye poda; la model card lo aclara.
- El repositorio ocupa 92,5 GB en total; descargar solo el fichero necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Inkling-2-Mini-Turbo-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pagina de release y benchmarks: https://omega-factory.ai/models/inkling-2-mini-turbo-gguf-v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
