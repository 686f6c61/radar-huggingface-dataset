# superbolt-labs/Qwen3.6-35B-A3B-GGUF

## Resumen

SuperBolt Dynamic GGUF es una familia de cuantizaciones GGUF del modelo Qwen3.6-35B-A3B, publicada por superbolt-labs y pensada para su uso con llama.cpp. El modelo base es un MoE híbrido de atención dispersa con 35.000 millones de parámetros totales y unos 3.000 millones activos por token (35B total / 3B active), 40 capas y capacidad nativa de visión-lenguaje, con un proyector multimodal incluido en formato BF16. La cuantización está calibrada con una matriz de importancia disjunta de 5 dominios (imatrix) y verificada con divergencia KL en FP64 frente a la referencia BF16.

El problema que resuelve esta publicación es habilitar el despliegue local y en servidores modestos de un MoE multimodal de 35B: la escalera de cuantizaciones va desde 35,65 GiB (Q8_0) hasta 11,33 GiB (IQ2_XXS), con métricas de fidelidad medidas (KLD medio y Top-1% match) para cada nivel. Destaca por la transparencia de las "receipts": publica KLD por dominio (matemáticas, código, tool-use), el tamaño exacto de cada fichero y el presupuesto de KV cache resultante por GPU (24 GB y 32 GB) en Q8_0.

En cuanto a relevancia práctica, el modelo soporta una ventana nativa de 256K tokens en una sola petición, con solo 10 capas de atención completa (GQA) y 30 capas lineales/SSM de estado recurrente fijo, lo que reduce drásticamente el consumo de KV cache (10,62 KiB/token en Q8_0 frente a 20,00 KiB/token en BF16). Los cálculos de capacidad KV indicados reflejan el total agrupado entre peticiones concurrentes, no una única petición de más de 256K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención dispersa: 40 capas (10 capas de atención completa GQA + 30 capas lineales/SSM de estado recurrente fijo) |
| Parametros totales | 35B (metadatos Hub: 96.051.579 parámetros de pesos; el repo incluye varias cuantizaciones) |
| Parametros activos | ~3B por token (marcado como "35B total / 3B active" en la model card) |
| Longitud de contexto | 256K tokens nativos por petición; capacidad agrupada superior entre peticiones concurrentes |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_XXS (con imatrix de 5 dominios) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj-BF16.gguf y matriz de importancia model.imatrix.gguf |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.6-35B-A3B es un Mixture-of-Experts de tipo híbrido: de las 40 capas, 10 corresponden a atención completa con GQA y 30 son capas lineales con estado recurrente fijo, lo que reduce el coste de la ventana larga a una cache de estado constante. La variante multimodal cuenta con un proyector de visión-lenguaje nativo que SuperBolt distribuye como fichero independiente `Qwen3.6-35B-A3B-mmproj-BF16.gguf`, necesario para activar la entrada de imagen.

Esta publicación no es un entrenamiento nuevo, sino una cuantización post-entrenamiento. La técnica empleada es una cuantización guiada por sensibilidad ("SuperBolt Dynamic") calibrada con una matriz de importancia disjunta de 5 dominios (matemáticas, código, tool-use, y otros) y validada con divergencia KL exacta en FP64 contra el modelo BF16 de referencia. Los números proporcionados (KLD medio, Top-1% match, KLD por dominio) provienen de esta validación. La model card no documenta el corpus de entrenamiento original del modelo base, ni el proceso de RLHF/DPO, ni la composición del dataset del mismo: esos datos corresponden a la publicación oficial de Qwen y no están disponibles en la información proporcionada. La cuantización IQ1_M se descartó intencionadamente por superar el umbral de 0,20 nats KLD.

## Capacidades

- Generación de texto y razonamiento con 3B parámetros activos sobre 35B totales (eficiencia tipo MoE).
- Capacidad multimodal nativa (vision-language) mediante el proyector `mmproj-BF16.gguf`.
- Soporte de tool calling / function calling, medido explícitamente por dominio (Tool-Use KLD) en las métricas de cuantización.
- Adecuado para agentes y razonamiento multi-paso gracias a la ventana de 256K tokens y al modo de atención híbrida que reduce la cache KV.
- Capacidades de código y matemáticas, monitorizadas de forma separada en la evaluación (Math KLD, Coding KLD).
- Idiomas soportados: no disponible en la información proporcionada (los tags no listan idiomas).
- Etiquetas think: no se especifica en la model card si el modelo usa etiquetas de razonamiento; el tag llama.cpp y "text-generation" no lo confirman.
- Compatibilidad con llama.cpp (llama-server) y ecosistema GGUF; se proporcionan ficheros auxiliares de verificación (`gguf_5domain_kld.json`, `SHA256SUMS.txt`).

## Casos de uso

- Asistente multimodal local en estación de trabajo con una sola GPU de 24 GB: usando `Q4_K_XL` (21,71 GiB) con KV cache en Q8_0 quedan unos 0,8 GB para el contexto, suficiente para tareas con prompts medios; el proyector BF16 añade pocas capas pero es necesario para entrada de imagen.
- Atención al cliente automatizada con conversaciones largas: la ventana de 256K tokens y las 30 capas de estado recurrente fijo permiten mantener diálogos de días enteros sin explotar la memoria, y la caché Q8_0 (10,62 KiB/tok) hace viable atender varias sesiones concurrentes en una sola GPU de 48 GB.
- Generación de código en producción con tool calling: el soporte de function calling y la métrica específica de Tool-Use KLD permiten elegir la cuantización (por ejemplo Q5_K_XL, 25,19 GiB, con Tool-Use KLD de 0,0381) que mejor equilibra calidad y presupuesto.
- Agentes de automatización con herramientas externas: el modelo puede encadenar pasos de razonamiento y llamar a APIs, y su naturaleza híbrida (10 capas de atención completa + 30 lineales) reduce el coste por token frente a un transformer denso equivalente.
- Análisis de imágenes y documentos junto con texto: el proyector multimodal permite incorporar imágenes en un pipeline de extracción y resumen sin depender de API externa, usando la ventana larga para adjuntar numerosas páginas o capturas.
- Despliegue de inferencia en servidores de 32 GB de VRAM con contexto amplio: `Q5_K_XL` deja 5,3 GB para KV (511K tokens agrupados) y `Q6_K_XL` (29,29 GiB) deja 1,2 GB (116K), lo que permite atender varias conversaciones simultáneas con precisión Q8_0.
- Investigación y evaluación reproducible: los ficheros `gguf_5domain_kld.json`, `SHA256SUMS.txt` y la matriz de importancia permiten reproducir la verificación de calidad y auditar la cuantización antes de desplegarla.
- Prototipado en hardware limitado (16-24 GB) con `IQ3_XXS` o `Q2_K_XL`, que reducen el modelo a 15,53 o 14,39 GiB a costa de un aumento de KLD (0,0495 y 0,0816 nats respectivamente).

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni benchmarks equivalentes. Proporciona, en su lugar, métricas de fidelidad de la cuantización (KLD y Top-1% match frente al BF16) por dominio:

| Fichero GGUF | Tamaño | KLD medio | Top-1% | Math KLD | Coding KLD | Tool-Use KLD |
|---|---:|---:|---:|---:|---:|---:|
| SB-Q8_0 | 35,65 GiB | 0,0139 | 98,02% | 0,0077 | 0,0130 | 0,0381 |
| SB-Q6_K_XL | 29,29 GiB | 0,0154 | 97,80% | 0,0064 | 0,0151 | 0,0436 |
| SB-Q5_K_XL | 25,19 GiB | 0,0151 | 97,53% | 0,0088 | 0,0120 | 0,0381 |
| SB-Q4_K_XL | 21,71 GiB | 0,0207 | 96,84% | 0,0164 | 0,0207 | 0,0409 |
| SB-IQ4_XS | 19,32 GiB | 0,0245 | 96,34% | 0,0159 | 0,0185 | 0,0554 |
| SB-Q3_K_XL | 17,91 GiB | 0,0387 | 95,45% | 0,0266 | 0,0363 | 0,0687 |
| SB-IQ3_XXS | 15,53 GiB | 0,0495 | 94,25% | 0,0309 | 0,0454 | 0,0707 |
| SB-Q2_K_XL | 14,39 GiB | 0,0816 | 92,25% | 0,0512 | 0,0707 | 0,1272 |
| SB-IQ2_XXS | 11,33 GiB | 0,1391 | 89,32% | 0,0930 | 0,1447 | 0,1480 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización. Q8_0 35,65 GiB, Q6_K_XL 29,29 GiB, Q5_K_XL 25,19 GiB, Q4_K_XL 21,71 GiB, IQ4_XS 19,32 GiB, Q3_K_XL 17,91 GiB, IQ3_XXS 15,53 GiB, Q2_K_XL 14,39 GiB, IQ2_XXS 11,33 GiB. A esto hay que sumar la KV cache (10,62 KiB/tok en Q8_0; 20,00 KiB/tok en BF16; 5,62 KiB/tok en Q4_0) y el proyector multimodal.
- GPU recomendadas: el propio autor publica presupuestos para 24 GB y 32 GB. Para contexto amplio en una sola petición (256K) se recomienda GPU de 48 GB o superior con Q8_0 (la model card indica que en 48 GB quedan 10,4 GB de KV, equivalente a 1,02M tokens agrupados). Para servir múltiples peticiones concurrentes en 32 GB, las cuantizaciones Q4_K_XL, IQ4_XS y Q3_K_XL dejan entre 8,8 GB y 12,6 GB de KV (847K a 1,24M tokens agrupados). No se detallan modelos concretos de GPU (A100, H100, RTX 4090).
- Cabe en GPU de consumo: sí, con cuantizaciones de 11,33-19,32 GiB (IQ2_XXS, Q2_K_XL, IQ3_XXS, Q3_K_XL) en tarjetas de 16-24 GB; Q4_K_XL (21,71 GiB) encaja justo en 24 GB con KV reducida.
- Opciones de despliegue: llama.cpp, concretamente `llama-server` (ejemplo en la model card: `llama-server -m ... --mmproj ... -ngl 99 -fa 1 -c 131072 -ctk q8_0 -ctv q8_0 --jinja`). No se mencionan vLLM, Ollama, TGI ni otros motores en la información disponible.
- Latencia y throughput estimados: no disponible; no se publican mediciones de tokens/s.

## Comparativa con modelos similares

La publicación no incluye comparativas oficiales frente a otros modelos, y la información proporcionada no enumera alternativas concretas de la misma categoría (MoE 35B multimodal). A modo orientativo, la categoría natural es la de modelos MoE de ~30-40B como Qwen3-MoE o Mistral-MoE, pero no hay datos de rendimiento de esos modelos en la información disponible. Comparativa explícita:

| Modelo | Parámetros totales/activos | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (SuperBolt GGUF) | 35B / ~3B | 256K | Apache-2.0 | GGUF (llama.cpp) | KLD y Top-1% publicados; sin benchmarks estándar |
| Qwen3.6-35B-A3B base (BF16) | 35B / ~3B | 256K (según model card del cuantizador) | Apache-2.0 | safetensors | Referencia de fidelidad; sin benchmarks estándar en la info |
| Otros MoE ~35B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo; no hay información de evaluación de sesgo en la model card.
- Riesgo de alucinación: inherente a modelos de lenguaje; la cuantización introduce, además, pérdida de fidelidad creciente por debajo de Q5_K_XL (KLD de 0,0207 nats en Q4_K_XL; 0,1391 en IQ2_XXS; Tool-Use KLD de 0,1480 en IQ2_XXS), lo que puede degradar el uso de herramientas en cuantizaciones bajas.
- La cuantización IQ1_M fue retirada intencionadamente por superar el umbral de 0,20 nats KLD; cualquier uso por debajo de IQ2_XXS conlleva un riesgo de calidad no validado por el autor.
- Limitación de contexto: el tope nativo por petición es de 256K tokens; los totales de KV indicados en la model card (por ejemplo 1,02M tokens en 48 GB) son capacidad agrupada entre peticiones concurrentes, no una única petición de esa longitud.
- No se dispone de lista de idiomas soportados; conviene validar el idioma de destino antes de producción.
- El proyector multimodal es obligatorio para entrada de imagen y consume VRAM adicional; sin él, el modelo funciona solo con texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.6-35B-A3B y las condiciones de los ficheros auxiliares (`model.imatrix.gguf`, receipts) si se redistribuyen.
- El uso en producción con `llama-server` requiere verificar compatibilidad de versión de llama.cpp (flags `-fa 1`, `-ctk/-ctv q8_0`, `--jinja`), no mencionadas en la información sobre versiones mínimas.
- La información sobre el repositorio (descargas 0, likes 0, creado el 31 de diciembre de 2026) indica una publicación reciente; no hay historial de uso ni feedback de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Colección SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/qwen36-35b-a3b-6b35a34fb270c686823b1358
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Aviso de la model card sobre KLD: fichero `gguf_5domain_kld.json` y `SHA256SUMS.txt` publicados en el repositorio (enlace directo no disponible).
