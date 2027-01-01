# rafikiaos/Qwen4-35B-A3B-GGUF-noimatrix

## Resumen

Qwen4-35B-A3B-GGUF-noimatrix es un repositorio de cuantizaciones GGUF no oficiales del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen. Lo publica el usuario rafikiaos el 12 de diciembre de 2026 y contiene cuatro variantes de pesos (Q6_K, Q5_K_M, Q4_K_M e IQ4_XS) generadas con llama.cpp sin matriz de importancia (imatrix), lo que permite ejecutar el modelo en GPUs que no pueden albergar el archivo Q8_0 público.

El objetivo declarado es servir a quienes usan llama.cpp con GPUs con VRAM limitada: la cuantización IQ4_XS reduce el uso de memoria en GPU un 42,2 % frente a Q8_0, mientras que Q4_K_M lo reduce un 36,8 %. El repositorio incluye además un conjunto de resultados medidos en 36 tareas (540 respuestas calificadas) y un script reproducible para verificar las tablas publicadas.

Con 55,5 mil millones de parámetros de pesos completos en los metadatos del Hub y una arquitectura MoE con 3 mil millones de parámetros activos (según el nombre), el modelo está orientado a generación de texto conversacional en inglés, con licencia Apache 2.0 y compatibilidad con endpoints de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE); arquitectura detallada no disponible |
| Parámetros totales | 55.518.065.792 (metadatos del Hub); denominación comercial: 35B totales / 3B activos |
| Parámetros activos | 3B (según el nombre del modelo; no verificado en la model card) |
| Longitud de contexto | Hasta 131.072 tokens en la orden de ejecución facilitada; máximo oficial no disponible |
| Tipos de cuantización | Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (sin matriz de importancia) |
| Idiomas soportados | Inglés (etiqueta del modelo); sin lista detallada disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); solo parte de texto, sin proyector de visión |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE), según las etiquetas del repositorio. Los archivos publicados contienen únicamente la parte de texto: no incluyen proyector de visión ni modelo borrador (draft model), que el autor convirtió por separado y no probó con estas cuantizaciones. Los pesos están cuantizados con llama.cpp en el commit `1579b0254`, a partir de la revisión `849378c8db` del modelo base.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; la model card no los describe. El proceso de cuantización se realizó sin matriz de importancia (no-imatrix), frente a las cuantizaciones con imatrix que suelen preservar mejor la calidad en bits bajos. El autor no compara contra cuantizaciones con imatrix y no evalúa los pesos originales sin cuantizar: la referencia es un archivo Q8_0 de otro publicador.

## Capacidades

- Generación de texto conversacional en inglés, con etiqueta `conversational` y compatible con endpoints.
- Razonamiento con etiquetas think: la orden de ejecución incluye `--reasoning-format deepseek`, aunque en las pruebas se pidió expresamente que no se generase razonamiento y 0 de 540 respuestas lo contuvieron.
- Tareas de código: el autor evaluó 5 tareas de programación; puntuación media de 0,873 a 0,922 según la cuantización.
- Ejecución de 36 tareas de evaluación de calidad, incluidas comparaciones juez y detección de violaciones de reglas estrictas.
- Generación multilingüe: no documentada; el repositorio declara únicamente inglés.
- Capacidades de visión: no incluidas en estos archivos GGUF.
- Soporte de tool calling, agentes, matemáticas o multi-step reasoning: no disponible en la documentación.

## Casos de uso

- Inferencia local en GPU con VRAM limitada: la cuantización IQ4_XS reduce el uso de memoria en GPU un 42,2 % respecto a Q8_0, lo que permite cargar el modelo con contexto de 131.072 tokens en GPUs donde Q8_0 no cabe.
- Despliegue con llama.cpp en servidor: la orden `llama-server -m ... --n-gpu-layers all --flash-attn on -ctk q8_0 -ctv q8_0 -c 131072` está documentada y probada por el autor en Linux; sirve para montar una API local de generación de texto.
- Evaluación de calidad de cuantizaciones: el repositorio permite reproducir las tablas (540 respuestas calificadas, 264 comparaciones de juez, 30 peticiones de velocidad) y verificar con `rebuild_tables.py` que la model card coincide con los datos, útil para estudios comparativos de cuantización.
- Generación de código en contextos de recursos limitados: la puntuación media en 5 tareas de código (0,873–0,922) indica un rendimiento utilizable en tareas de programación, aunque no se documentan pruebas de tool calling ni de integración en pipelines.
- Procesado de prompts largos: el autor midió velocidad de lectura con prompts de 28.338–28.347 tokens; Q4_K_M lee un 9,5 % más rápido que Q8_0 y IQ4_XS un 15,8 % más rápido en prompts de 1k, lo que favorece escenarios de análisis de documentos extensos.
- Selección de cuantización para entornos restringidos: las tablas de memoria tras carga frente a Q8_0 permiten decidir entre Q6_K (−19,5 %), Q5_K_M (−28,4 %), Q4_K_M (−36,8 %) e IQ4_XS (−42,2 %) según la GPU disponible.
- Validación reproducibilidad en CI: el flujo de GitHub Actions del repositorio `genesis-recipes` se ejecuta semanalmente y ejecuta comprobaciones automáticas de las tablas.

## Benchmarks y rendimiento

| Métrica | Q8_0 (referencia) | Q6_K | Q5_K_M | Q4_K_M | IQ4_XS |
|---|---|---|---|---|---|
| Puntuación media en 5 tareas de código | 0,922 | 0,920 | 0,907 | 0,873 | 0,873 |
| Memoria en GPU tras carga vs. Q8_0 | — | −19,5 % | −28,4 % | −36,8 % | −42,2 % |
| Velocidad de lectura vs. Q8_0 (prompt 1k) | — | +1,0 % | −1,9 % | +9,5 % | +15,8 % |
| Velocidad de lectura vs. Q8_0 (prompt 28k) | — | −3,1 % | +1,9 % | +5,6 % | +7,7 % |
| Violaciones de reglas estrictas (3 ejecuciones) | 1 | 1 | 1 | 2 | 4 |
| Preferencia del juez (archivo / Q8_0) | — | 21 / 37 | 34 / 24 | 29 / 31 | 35 / 27 |
| Perplejidad frente a Q8_0 | — | no disponible | no disponible | no disponible | +0,24 % (peor) |

Datos adicionales de las pruebas: la puntuación de las 36 tareas no separa las versiones (el rango de todos los archivos se solapa: el mínimo más alto es 0,942 y el máximo más bajo es 0,947); 6 de 36 tareas fallaron en todas las ejecuciones en todos los archivos, incluido Q8_0; la velocidad de escritura de cada versión queda dentro del 0,7 % del mediano de Q8_0. La mayor diferencia de perplejidad entre dos versiones es 0,0301, con incertidumbre declarada de ±0,097 por valor. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se publica el valor absoluto de VRAM; solo los porcentajes de reducción frente a Q8_0 (−19,5 % Q6_K, −28,4 % Q5_K_M, −36,8 % Q4_K_M, −42,2 % IQ4_XS), medidos con contexto de 131.072 tokens y las opciones `-ctk q8_0 -ctv q8_0`.
- Memoria de sistema calculada (no medida) para la tabla por capas: 10,7 GiB = 20,48 millones de valores × 4,5 bits.
- GPU recomendadas: no disponible; solo se probó en una máquina, en Linux.
- GPU de consumo: el autor indica que la página está orientada a GPUs que no pueden contener Q8_0; no especifica qué modelos concretos caben.
- Opciones de despliegue: llama.cpp, mediante `llama-server` con `--n-gpu-layers all --flash-attn on --jinja --reasoning-format deepseek --threads 8 --parallel 1 -c 131072 -ctk q8_0 -ctv q8_0`. No se probaron otros runtimes ni clientes.
- Latencia y throughput: no se publican tiempos absolutos. La velocidad de escritura es prácticamente idéntica a Q8_0 (mediana dentro del 0,7 % en ambos tamaños de prompt); la lectura varía entre −3,1 % y +15,8 % según versión y tamaño de prompt.
- No probado: peticiones en paralelo, CPU-only, offload parcial, otras GPUs, sistemas distintos de Linux, otras builds de llama.cpp y prompts más largos que 28.347 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B GGUF no-imatrix (este repo) | 55,5B totales (metadatos); 3B activos según nombre | hasta 131.072 tokens en la orden de ejecución | Puntuación 0,873–0,922 en 5 tareas de código | Apache 2.0 | Hugging Face (17.617 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos según nombre | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Archivo Q8_0 de otro publicador (referencia) | mismo modelo base | no aplica | 0,922 en 5 tareas de código; 1 violación de reglas | no disponible | usado como referencia en las pruebas |

No se ofrecen comparaciones con modelos de otros fabricantes; no disponible.

## Limitaciones y advertencias

- Cuantizaciones no oficiales y sin matriz de importancia: el autor declara explícitamente que no compara contra cuantizaciones con imatrix y que no probó los pesos originales sin cuantizar.
- Riesgo de alucinación: no evaluado; los resultados se refieren a las tareas privadas del autor, que no son regradables.
- Las puntuaciones de tareas no distinguen entre versiones (rangos solapados), y 6 de 36 tareas fallaron siempre, también con Q8_0.
- El juez es un modelo local pequeño; sus 66 comparaciones por versión no son independientes.
- Perplejidad no reproducible: el texto usado es privado y la columna está marcada como «reported»; la herramienta declara una incertidumbre de ±0,097 por valor.
- Orden de ejecución fijo con Q8_0 primero: posible efecto de orden en las velocidades de lectura.
- Idiomas: solo inglés declarado; sin datos de otros idiomas.
- Solo parte de texto: sin proyector de visión ni draft model; ambos se convirtieron por separado y nunca se probaron con estos archivos.
- No probado: prompts más largos que ~28,3k tokens, peticiones en paralelo, visión, uso solo con CPU, offload parcial, otras GPUs, otros sistemas operativos, otras builds de llama.cpp ni otros runtimes.
- Licencia Apache 2.0, sin restricciones comerciales adicionales documentadas por el autor de la cuantización.
- La orden de ejecución publicada no se volvió a ejecutar desde una descarga limpia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/rafikiaos/Qwen4-35B-A3B-GGUF-noimatrix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artículo y FAQ del autor: https://rafikiaos.com/models/qwen4-35b-a3b-gguf/
- Repositorio de recetas y flujo de comprobaciones: https://github.com/genesis-recipes
- Papers, demos y blogs oficiales del modelo base: no disponible
