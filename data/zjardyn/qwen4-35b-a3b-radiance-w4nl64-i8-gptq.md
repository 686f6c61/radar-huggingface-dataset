# zjardyn/Qwen4-35B-A3B-Radiance-W4NL64-I8-GPTQ

## Resumen

Qwen4-35B-A3B-Radiance-W4NL64-I8-GPTQ es una conversión de pesos del modelo Qwen4-35B-A3B (arquitectura `qwen4_moe` de Qwen) a un contenedor propietario denominado Radiance, empaquetado en un único fichero `.rad` de 39,2 GiB. Lo publica el usuario zjardyn, no el equipo de Qwen, y su propósito es ofrecer una versión cuantizada del modelo base lista para servirse con el plugin `qwen4exp_fp8` del motor Radiance, que reproduce la arquitectura de Qwen3.8-Flash-Next.

El modelo base es un MoE de 35B parámetros totales con aproximadamente 3B activos (de ahí el sufijo A3B), e incluye una torre de visión. Esta conversión mantiene los 333 tensores de la torre de visión en bf16 sin cuantizar, mientras que aplica cuantización mixta al resto: expertos enrutados en w4nl (4 bits con codebook, grupo 64), lineales del tronco en int8 (grupo 128) y matrices de mezcla de hyper-connection y del módulo MTP en FP8 E4M3.

La relevancia de esta ficha es doble: por un lado documenta el estado de un modelo de la familia Qwen4 en formato cuantizado listo para producción; por otro, advierte de que se trata de un artefacto de terceros con licencia heredada de Qwen, sin benchmarks publicados y con un formato de pesos no estándar que exige el motor Radiance para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (`qwen4_moe`) con torre de visión, hyper-connections y módulo MTP; servido en el plugin `qwen4exp_fp8` (arquitectura de Qwen3.8-Flash-Next) |
| Parametros totales | 35B (según denominación del modelo base) |
| Parametros activos | ~3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados: w4nl, grupo 64, escala FP8 E4M3 + escala2 f32; tronco (attn_qg, attn_k, attn_v, attn_output, ssm_inz): int8 grupo 128; hyper-connection down: FP8 E4M3 grupo 128; hyper-connection up: FP8 E4M3 grupo 64; MTP fc: FP8 E4M3 grupo 128; torre de visión: bf16 sin cuantizar |
| Idiomas soportados | no disponible (la model card no los declara; el corpus de evaluación incluye muestras en árabe, griego, italiano, francés, ucraniano, hindi, indonesio, vietnamita, japonés, sueco, tailandés, checo, turco, bengalí, polaco, chino, danés, alemán, neerlandés, finés, húngaro, hebreo y ruso) |
| Licencia | qwen-license (heredada del modelo base) |
| Formato de pesos | Contenedor propietario Radiance `.rad` (fichero `q4m35b-w4nl64-i8-gptq.rad`, 39,2 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y unos 3B activos por token. La conversión Radiance preserva la estructura completa: expertos enrutados, lineales de atención, proyecciones de atención lineal (`linear_attn`), mezcla de hyper-connections (`hc_down`, `hc_up`), módulo de predicción multi-token (MTP) y torre de visión. Según la receta, el checkpoint original de Qwen4-35B-A3B se distribuye con expertos en bloque FP8, y esta conversión recodifica todas las reglas para que ningún tensor llegue al motor en bloque FP8: los expertos pasan a w4nl, el tronco a int8 y las matrices de mezcla y MTP a E4M3.

El proceso de cuantización se ejecuta en dos pasadas. La primera, documentada en la receta `qwen4moe35b-w4nl64-i8-gptq-v2.recipe`, aplica elección de código round-to-nearest (`rule=search`, sin GPTQ ni descenso por coordenadas) sobre los expertos, con transformación FWHT de 128 puntos y calibración. La segunda pasada, según la receta, aplica GPTQ con `cd=3` y calibración una vez que el modelo ya sirve. La model card no aporta datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO); solo describe el proceso de conversión.

La fidelidad frente a BF16 se midió sobre el split público del corpus quant-challenge: 462 documentos de texto plano, 721.329 posiciones puntuadas en diez categorías, con evaluación teacher-forced y filas de referencia `top-512 + tail`. Los resultados globales son: KL media 0,0319, KL mediana 0,0085, KL p99 0,370, acuerdo top-1 del 93,1 % y ratio de perplejidad 5,766 / 5,768 = 1,000. Por fuente, el mejor resultado es stackv2-edu (KL media 0,0113, top-1 97,4 %) y el peor es fineweb2-hq/rus_Cyrl (KL media 0,0972, top-1 85,5 %). El rendimiento en ruso, chino (84,3 % top-1), hebreo (90,0 %) y finés (90,2 %) es notablemente inferior al de código y matemáticas (por encima del 94 %).

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de código: la evaluación de fidelidad muestra el mejor comportamiento en stackv2-edu (KL media 0,0113, top-1 97,4 %) y the-stack-smol-xl (top-1 97,0 %).
- Matemáticas: finemath-4plus alcanza top-1 94,9 % y KL media 0,0230.
- Visión: la torre de visión se conserva íntegra en bf16 (333 tensores sin cuantizar), por lo que el modelo mantiene capacidad multimodal de entrada de imagen.
- Razonamiento multi-paso y predicción multi-token: el módulo MTP se conserva cuantizado en E4M3.
- Soporte multilingüe: el corpus de evaluación incluye 24 lenguas; el comportamiento es heterogéneo (top-1 entre 84,3 % en chino y 97,4 % en código).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en producción: el modelo muestra la mayor fidelidad de cuantización en corpus de código (stackv2-edu y the-stack-smol-xl por encima del 97 % de acuerdo top-1), lo que lo hace adecuado para autocompletado, revisión y generación de parches en pipelines de CI/CD donde la pérdida frente a BF16 debe ser mínima.
- Análisis de documentación técnica y científica: con buen comportamiento en arxiv (top-1 95,8 %) y pubmed (95,0 %), puede emplearse para resumir artículos, extraer entidades y responder preguntas sobre literatura científica.
- Procesamiento de documentación legal: el corpus caselaw mantiene un top-1 del 92,3 %, suficiente para tareas de clasificación y extracción en flujos de revisión documental, siempre con revisión humana.
- Asistencia matemática y tutoría: finemath-4plus (top-1 94,9 %) permite resolver y explicar problemas paso a paso en entornos educativos.
- Procesamiento multimodal con imágenes: la torre de visión en bf16 permite tareas de descripción de imágenes, extracción de texto de capturas y respuesta a preguntas visuales sin la degradación que introduciría una cuantización de la torre.
- Atención al cliente multilingüe: el modelo cubre 24 lenguas en el corpus de evaluación, aunque con calidad desigual; es adecuado para mercados donde el idioma principal sea inglés, español, francés o italiano, y requiere validación específica en ruso, chino, hebreo y finés.
- Servicio de inferencia de bajo coste: al ser un MoE con ~3B parámetros activos y estar cuantizado a 4 bits en los expertos, el coste por token es reducido en comparación con un modelo denso de 35B, lo que lo hace apto para despliegues de alto volumen en el motor Radiance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo aporta métricas de fidelidad de cuantización frente a BF16:

| Metrica | Valor |
|---|---|
| KL media | 0,0319 |
| KL mediana | 0,0085 |
| KL p99 | 0,370 |
| Acuerdo top-1 | 93,1 % |
| Perplejidad candidato / referencia | 5,766 / 5,768 = 1,000 |

Las tres mejores fuentes por acuerdo top-1 son stackv2-edu (97,4 %), the-stack-smol-xl (97,0 %) y arxiv (95,8 %); las tres peores son fineweb2-hq/rus_Cyrl (85,5 %), fineweb2-hq/cmn_Hani (84,3 %) y fineweb2-hq/jpn_Jpan (88,4 %).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 39,2 GiB, por lo que se necesita al menos 40 GB de VRAM solo para los pesos; con overhead de KV cache y activaciones, se recomienda un mínimo de 48 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 141 GB o L40S 48 GB (esta última al límite).
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) con los pesos completos. No se dispone de información sobre variantes adicionales de cuantización que pudieran reducir el tamaño.
- Opciones de despliegue: exclusivamente el motor Radiance con el plugin `qwen4exp_fp8`; el formato `.rad` no es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B / ~3B | no disponible | qwen-license | safetensors (FP8 bloque 128) | Hugging Face |
| Qwen4-35B-A3B-Radiance-W4NL64-I8-GPTQ | 35B / ~3B | no disponible | qwen-license | `.rad` (w4nl + int8 + FP8) | Hugging Face (0 descargas) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de otros modelos comparables en la misma categoría (MoE de ~35B con ~3B activos) para establecer una comparación de rendimiento, contexto o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el modelo base Qwen puede heredar sesgos de sus datos de entrenamiento, no disponibles.
- Riesgo de alucinación: no cuantificado; la fidelidad medida (93,1 % de acuerdo top-1) implica que aproximadamente 7 de cada 100 tokens predichos difieren del modelo BF16, lo que puede amplificar errores en tareas de alta precisión.
- Limitaciones de contexto: la longitud de contexto no está declarada; no se puede garantizar el comportamiento en ventanas largas.
- Limitaciones de idioma: el rendimiento en ruso (85,5 % top-1), chino (84,3 %), japonés (88,4 %), hebreo (90,0 %) y finés (90,2 %) es inferior al de inglés y código; no debe asumirse calidad uniforme entre idiomas.
- Restricciones de licencia: la licencia `qwen-license` (etiquetada como `other` en Hugging Face) impone condiciones adicionales al uso comercial; debe revisarse el texto completo de la licencia de Qwen antes de desplegar en producción.
- Formato propietario: el contenedor `.rad` solo se carga con el motor Radiance y el plugin `qwen4exp_fp8`; no hay soporte en ecosistemas estándar (vLLM, llama.cpp, TGI), lo que limita la portabilidad y añade dependencia de un único runtime.
- Artefacto de terceros: publicado por zjardyn, no por Qwen; sin descargas ni likes en el momento de la consulta, sin validación comunitaria y sin benchmarks estándar publicados.
- La receta indica que el checkpoint original distribuía expertos en bloque FP8 y que esta conversión los recodifica; cualquier discrepancia entre el checkpoint fuente y la receta puede afectar a la reproducibilidad.
- El proceso de cuantización en dos pasadas (round-to-nearest en la primera, GPTQ + cd=3 en la segunda) no está validado de forma independiente; los resultados de fidelidad proceden del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zjardyn/Qwen4-35B-A3B-Radiance-W4NL64-I8-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
