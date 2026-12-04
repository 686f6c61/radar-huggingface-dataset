# zjardyn/Qwen4-35B-A3B-Radiance-W6NL64-I8

## Resumen

Qwen4-35B-A3B-Radiance-W6NL64-I8 es una conversión del modelo Qwen4-35B-A3B de Alibaba Qwen a un contenedor en formato Radiance, un formato de pesos cuantizados propietario servido mediante el plugin `qwen4exp_fp8` del ecosistema Radiance. Lo publica el usuario zjardyn en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una reempaquetación cuantizada del modelo base: el autor toma los pesos en BF16/FP8 del release oficial y los recodifica en un único fichero `.rad` de 46,1 GiB.

El interés de esta ficha es acotado: sirve para quien quiera desplegar el modelo base Qwen4-35B-A3B en el stack Radiance con un contenedor ya cuantizado y con métricas de fidelidad documentadas frente a BF16. El autor reporta una divergencia de distribución (KL medio 0,0213) y una tasa de acuerdo top-1 del 94,3 % sobre 721.329 posiciones evaluadas. La torre de visión se elimina explícitamente (`vision_config.depth=0`), por lo que el contenedor es solo texto.

La relevancia es limitada y muy específica: cero descargas y cero likes en el momento de la consulta, licencia "other" con nombre `qwen-license`, y dependencia total del motor Radiance. No es un modelo para uso general ni para quien no esté dentro de ese ecosistema. La arquitectura subyacente es un MoE (mezcla de expertos) de Qwen4 con 35B de parámetros totales y 3B activos, según la nomenclatura del nombre del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) Qwen4, con torre de texto únicamente; plugin `qwen4exp_fp8` (arquitectura de Qwen3.8-Flash-Next) |
| Parámetros totales | 35B (según nomenclatura del modelo; no confirmado en la información disponible) |
| Parámetros activos | 3B (según nomenclatura del modelo; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Expertos enrutados w6nl (codebook de 6 bits) con grupo 64; tronco de atención en int8 con grupo 128; matrices de hyper-connection y MTP en FP8 E4M3; tabla n-gram con escala E4M3 fija |
| Idiomas soportados | no disponible (la evaluación de fidelidad incluye corpus multilingüe, pero no se declara lista oficial de idiomas) |
| Licencia | `other`, con nombre `qwen-license` (licencia de Qwen) |
| Formato de pesos | Contenedor Radiance `.rad` (fichero único `q4m35b-w6nl64-i8-v2.rad`, 46,1 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE). La model card describe el contenedor como resultado de `rad-convert` con arquitectura `qwen4exp`, que replica la de Qwen3.8-Flash-Next. La conversión aplica una receta de cuantización por capas: los expertos enrutados usan una tabla de códigos w6nl con grupo 64, transformada FWHT de 128, búsqueda de código por round-to-nearest y regla `search`; las proyecciones de atención (qg, k, v, output) pasan a int8 con grupo 128 y escala BF16; las matrices de hyper-connection, MTP y la tabla n-gram se codifican en FP8 E4M3. El checkpoint original trae expertos en block-FP8, que este build rechaza al cargar, por lo que todas las reglas recodifican desde BF16.

No hay entrenamiento nuevo ni ajuste fino: es una recodificación de pesos. El autor menciona que la receta completa incluye una segunda pasada con GPTQ, descenso por coordenadas (cd=3) y calibración, que se aplica después de servir el modelo, igual que en la receta de Flash-Next; el fichero publicado corresponde a la primera pasada, sin calibración. La evaluación de fidelidad se hizo sobre 462 documentos de texto plano y 721.329 posiciones puntuadas, con teacher forcing y filas de referencia top-512 más cola.

## Capacidades

- Generación de texto: heredadas del modelo base Qwen4-35B-A3B; no se documentan capacidades específicas en la model card.
- Razonamiento y matemáticas: el corpus de evaluación incluye `finemath-4plus`, lo que sugiere evaluación sobre contenido matemático, pero no se declaran capacidades explícitas.
- Código: el corpus de evaluación incluye `stackv2-edu` y `the-stack-smol-xl`, con buena fidelidad (KL medio 0,0077 y 0,0097 respectivamente), pero no se declara soporte de tool calling ni function calling.
- Capacidades multilingües: el corpus de evaluación cubre árabe, italiano, griego, español, japonés, hindi, checo, indonesio, bengalí, turco, francés, vietnamita, tailandés, sueco, polaco, neerlandés, alemán, chino, finés, danés, hebreo, húngaro y ruso; no se declara lista oficial de idiomas soportados.
- Visión: no soportada. La torre de visión se elimina explícitamente en la conversión.
- Modo thinking, tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en el stack Radiance: el caso de uso principal y casi único es servir el modelo base Qwen4-35B-A3B mediante el plugin `qwen4exp_fp8` con un contenedor ya cuantizado, evitando tener que ejecutar la receta de conversión uno mismo. Adecuado solo si el equipo ya opera Radiance.
- Evaluación de fidelidad de cuantización: el contenedor incluye métricas KL por fuente (stackv2-edu, arxiv, pubmed, fineweb-edu, etc.), útil para quien quiera comparar el impacto de la cuantización w6nl/int8 frente a BF16 en distintas categorías de texto.
- Generación de texto sobre código: la fidelidad medida en `stackv2-edu` (KL medio 0,0077, top-1 97,8 %) y `the-stack-smol-xl` (KL 0,0097, top-1 97,6 %) es la mejor del conjunto, lo que lo hace relativamente adecuado para tareas de completado o generación de código dentro del stack Radiance.
- Procesamiento de documentación científica: la fidelidad en `arxiv` (KL 0,0111, top-1 96,6 %) y `pubmed` (KL 0,0141, top-1 95,9 %) es alta, adecuada para resumen o extracción sobre literatura científica.
- Análisis de texto jurídico: el corpus incluye `caselaw` con KL medio 0,0251 y top-1 93,5 %, aceptable pero peor que el resto; útil para tareas de clasificación o extracción sobre jurisprudencia en inglés.
- Procesamiento multilingüe de calidad media: las lenguas con alfabetos no latinos (ruso KL 0,0734, chino KL 0,0504, hebreo KL 0,0544) muestran mayor degradación, por lo que el contenedor es menos adecuado para producción en esos idiomas.
- Investigación sobre formatos de pesos cuantizados: el fichero y la receta publicada sirven como referencia reproducible para estudiar el impacto de w6nl frente a FP8 block-128 en un MoE de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de fidelidad de cuantización frente a BF16:

| Métrica | Valor |
|---|---|
| KL medio | 0,0213 |
| KL mediana | 0,0057 |
| KL p99 | 0,247 |
| Acuerdo top-1 | 94,3 % |
| PPL candidato / referencia | 5,772 / 5,768 = 1,001 |

Fuentes con peor fidelidad (mayor KL medio): `fineweb2-hq/rus_Cyrl` (0,0734), `fineweb2-hq/hun_Latn` (0,0546), `wikipedia/he` (0,0544), `fineweb2-hq/dan_Latn` (0,0538), `wikipedia/fi` (0,0520). Fuentes con mejor fidelidad: `stackv2-edu` (0,0077), `the-stack-smol-xl` (0,0097), `arxiv` (0,0111).

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor pesa 46,1 GiB, por lo que se necesita al menos esa cantidad de memoria para cargarlo, más overhead del motor y de la caché KV. En la práctica, un GPU de 48 GB (A6000, L40S) queda muy justo; se recomienda 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200. Para consumer, no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) sin offload a CPU.
- Cabe en consumer GPU: no.
- Opciones de despliegue: exclusivamente el motor Radiance con el plugin `qwen4exp_fp8`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.rad` es propietario.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-W6NL64-I8 | 35B totales / 3B activos | no disponible | qwen-license | Radiance `.rad` | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | qwen-license | safetensors / FP8 block-128 | Hugging Face (oficial) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Radiance (receta de referencia) | no disponible |

La comparación relevante es contra el modelo base: este contenedor ofrece un fichero único de 46,1 GiB con fidelidad documentada, a cambio de perder la torre de visión y quedar atado al motor Radiance. Frente a otras alternativas de la misma categoría (MoE de ~35B con ~3B activos), no se dispone de datos en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de visión se elimina en la conversión, por lo que no admite entradas de imagen.
- Dependencia total del motor Radiance y del plugin `qwen4exp_fp8`; el fichero `.rad` no es cargable por vLLM, llama.cpp, Ollama ni TGI.
- Licencia `other` con nombre `qwen-license`: las condiciones de uso comercial dependen de la licencia de Qwen, que no se detalla en la información disponible; hay que consultarla antes de producción.
- Sin calibración en la primera pasada: el autor indica que la receta completa con GPTQ, cd=3 y calibración se aplica después de servir el modelo; el fichero publicado corresponde a la primera pasada, por lo que la fidelidad podría mejorar con la segunda.
- Mayor degradación en lenguas con alfabetos no latinos (ruso KL 0,0734, chino 0,0504, hebreo 0,0544) y en corpus literarios (`gutenberg` 0,0299, `pg19` 0,0247); no recomendado para producción en esos idiomas sin validación adicional.
- Riesgo de alucinación: inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos: no documentados en la información disponible.
- Contexto máximo: no disponible; no se puede planificar el uso en conversaciones largas sin consultar la model card del modelo base.
- Repositorio sin descargas ni likes y creado y actualizado el mismo día (2026-12-04); sin evidencia de uso en producción ni de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zjardyn/Qwen4-35B-A3B-Radiance-W6NL64-I8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de conversión: `/home/zhood/scratch/radiance-q4moe/data/recipes/qwen4moe35b-w6nl64-i8-hc8m-v2.recipe` (ruta local del autor, no accesible públicamente)
- Paper, blog, repositorio o demo del formato Radiance: no disponible en la información proporcionada.
