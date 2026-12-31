# superbolt-labs/Qwen3.6-27B-GGUF

## Resumen

SuperBolt Dynamic GGUF es un paquete de cuantizaciones GGUF de `Qwen/Qwen3.6-27B`, el modelo denso multimodal de Qwen de 27.320.697.856 parámetros. Lo publica `superbolt-labs`, un tercero que no participa en el entrenamiento original: su aportación es la cuantización, la matriz de importancia y la verificación. El repositorio ocupa 62,7 GB y contiene ocho escalones de cuantización (de `Q8_0` a `Q2_K_XL`), el proyector multimodal `Qwen3.6-27B-mmproj-BF16.gguf`, la matriz de importancia `model.imatrix.gguf` y los recibos de verificación `gguf_5domain_kld.json` y `SHA256SUMS.txt`.

El modelo base es un transformer denso de 64 capas con atención híbrida: 48 capas lineales/SSM con estado recurrente fijo y 16 capas de atención completa GQA. Esa proporción es la que explica el coste de caché KV (34,00 KiB por token en `Q8_0`, solo en las 16 capas de atención completa) y permite ventanas nativas de hasta 256K tokens con un consumo de memoria contenido. Al ser denso, no hay parámetros activos ni enrutado MoE: los 27,3 mil millones se ejecutan en cada token.

La relevancia práctica del paquete está en el método de cuantización y en la trazabilidad de la degradación. Cada escalón publica su divergencia KL media en FP64 frente a la referencia BF16, más el porcentaje de coincidencia Top-1 y el KLD desglosado por dominio (matemáticas, código, uso de herramientas). Con esa curva se decide el compromiso entre tamaño en disco y calidad; obviamente, las cuantizaciones de 2 y 3 bits (`Q2_K_XL`, `IQ3_XXS`) quedan por encima del umbral de calidad de 0,20 nats que SuperBolt aplica para publicar. El proyecto no ha recibido descargas ni «likes» en el momento de redactar esta ficha (30 de diciembre de 2026), por lo que debe tratarse como material recién publicado y poco contrastado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida: 64 capas, 16 de atención completa GQA y 48 lineales/SSM de estado recurrente fijo |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso, sin enrutado MoE) |
| Longitud de contexto | 256K tokens nativos por petición; el total acumulado de KV depende de streams concurrentes |
| Tipos de cuantizacion | Ocho escalones GGUF: `Q8_0`, `Q6_K_XL`, `Q5_K_XL`, `Q4_K_XL`, `IQ4_XS`, `Q3_K_XL`, `IQ3_XXS`, `Q2_K_XL`; han quedado fuera `IQ2_XXS` (0,2521 nats) e `IQ1_M` (0,3516 nats) |
| Idiomas soportados | No disponible (la metadatos del Hub indica idiomas no disponibles; la model card no los lista) |
| Licencia | Apache 2.0 (heredada del modelo base `Qwen/Qwen3.6-27B`) |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal `mmproj` en BF16 |

Tamaños y verificación de KLD de cada escalón, según la model card:

| Fichero GGUF | Tamano | KLD media | Top-1% | Math KLD | Coding KLD | Tool-Use KLD |
|---|---:|---:|---:|---:|---:|---:|
| `Qwen3.6-27B-SB-Q8_0.gguf` | 28,16 GiB | 0,0118 | 98,91 % | 0,0064 | 0,0182 | 0,0244 |
| `Qwen3.6-27B-SB-Q6_K_XL.gguf` | 24,87 GiB | 0,0167 | 98,45 % | 0,0080 | 0,0150 | 0,0467 |
| `Qwen3.6-27B-SB-Q5_K_XL.gguf` | 20,82 GiB | 0,0218 | 98,07 % | 0,0129 | 0,0196 | 0,0458 |
| `Qwen3.6-27B-SB-Q4_K_XL.gguf` | 18,95 GiB | 0,0328 | 96,89 % | 0,0289 | 0,0377 | 0,0560 |
| `Qwen3.6-27B-SB-IQ4_XS.gguf` | 17,73 GiB | 0,0359 | 96,25 % | 0,0309 | 0,0188 | 0,0899 |
| `Qwen3.6-27B-SB-Q3_K_XL.gguf` | 16,11 GiB | 0,0805 | 94,48 % | 0,0454 | 0,0605 | 0,1715 |
| `Qwen3.6-27B-SB-IQ3_XXS.gguf` | 14,84 GiB | 0,1079 | 93,18 % | 0,0709 | 0,0791 | 0,1970 |
| `Qwen3.6-27B-SB-Q2_K_XL.gguf` | 13,39 GiB | 0,1524 | 90,79 % | 0,1153 | 0,1438 | 0,2483 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 64 capas. De ellas, 48 son capas lineales o de tipo SSM que mantienen un estado recurrente de tamaño fijo y 16 son capas de atención completa con GQA. El coste de caché KV se concentra, por tanto, en esas 16 capas: 34,00 KiB por token en `Q8_0`, 64,00 KiB por token en BF16 y 18,00 KiB por token en `Q4_0`. Con esa tasa, un presupuesto de 24 GB de VRAM deja alrededor de 106K tokens de KV en `Q4_K_XL` y 50K en `Q5_K_XL`; con 32 GB se llega a 347K y 291K respectivamente, contabilizando capacidad agregada entre streams concurrentes.

Puesto que SuperBolt solo cuantiza, no hay datos de entrenamiento originales en la ficha: no se indica el número de tokens, la composición del corpus ni si hubo RLHF o DPO. Lo que sí describe el autor es el proceso de cuantización: matriz de importancia calibrada con un conjunto disjunto de cinco dominios (`imatrix`), asignación dinámica de sensibilidad por tensor («SuperBolt Dynamic») y verificación de la divergencia KL en FP64 frente a la referencia BF16, con recibos publicados en `gguf_5domain_kld.json`. SuperBolt fija un límite de calidad de 0,20 nats de KLD media en los cinco dominios y excluye del repositorio los escalones que lo superan.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub), incluyendo razonamiento multi-turno.
- Procesamiento multimodal de entrada: el repositorio incluye `Qwen3.6-27B-mmproj-BF16.gguf`, proyector para entrada de imagen, con soporte de la función `--mmproj` de `llama-server`.
- Uso de herramientas: el autor publica una métrica específica de fidelidad en KLD por dominio «Tool-Use», lo que indica soporte nativo de *function calling*.
- Razonamiento matemático y de código, verificado de forma separada en los dominios `Math` y `Coding`.
- Contexto largo: hasta 256K tokens nativos por petición, con gestión de múltiples streams concurrentes.
- Plantilla de chat compatible con Jinja (las recetas usan `--jinja`).
- Idiomas soportados: no disponibles; la model card no detalla la lista de idiomas.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 256K tokens de contexto nativo; en `Q5_K_XL` sobre una GPU de 32 GB quedan unos 9,7 GB de KV, suficientes para un historial de varios cientos de miles de tokens agregados entre sesiones concurrentes.
- Análisis de documentos extensos con imagen intercalada: la inclusión del proyector `mmproj` en BF16 permite pasar capturas, diagramas o páginas escaneadas junto a texto largo, por ejemplo contratos con anexos gráficos.
- Generación de código en local: el escalón `Q4_K_XL` mantiene un KLD de 0,0377 en el dominio de código con 18,95 GiB de pesos, un compromiso razonable para asistencia de programación sin conexión en estaciones de trabajo.
- Agente con herramientas en producción: el repo puntúa explícitamente el dominio `Tool-Use` (0,0244 nats en `Q8_0`, 0,0560 en `Q4_K_XL`); esa métrica permite decidir qué escalón usar en pipelines donde los errores de llamada a función son costosos.
- Investigación reprodubible de cuantización: los recibos `gguf_5domain_kld.json` y `SHA256SUMS.txt`, junto con la matriz de importancia expuesta, permiten comparar metodologías de cuantización (K-quants frente a I-quants) y validar la integridad de los ficheros descargados.
- Despliegue con latencia controlada en servidor propio: `llama-server` con `-ngl 99`, atención Flash (`-fa 1`) y KV cuantizada a `Q8_0` reduce el coste de memoria del contexto sin recuantizar los pesos.
- Procesamiento de repositorios completos: con 256K tokens nativos se pueden cargar ficheros fuente y documentación de un componente entero en una sola petición para revisión de código o generación de pruebas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). El único indicador numérico disponible es la fidelidad frente a la referencia BF16 en términos de divergencia KL y coincidencia Top-1, ya recogida en la tabla de especificaciones. Para la referencia BF16 conviene consultar la página de `Qwen/Qwen3.6-27B`, cuyos datos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: los pesos GGUF van de 13,39 GiB (`Q2_K_XL`) a 28,16 GiB (`Q8_0`). Hay que sumar la caché KV (34,00 KiB por token con `Q8_0`, 18,00 KiB con `Q4_0`), más el proyector multimodal en BF16 y los búferes de cómputo de `llama.cpp`.
- GPU de 24 GB: la model card tabula capacidad KV disponible de 1,7 GB (50K tokens) con `Q5_K_XL`, 3,6 GB (106K) con `Q4_K_XL`, 4,8 GB (143K) con `IQ4_XS`, 6,4 GB (192K) con `Q3_K_XL`, 7,7 GB (230K) con `IQ3_XXS` y 9,1 GB (274K) con `Q2_K_XL`. Los escalones `Q6_K_XL` y `Q8_0` no aparecen tabulados para 24 GB, lo que indica que no caben con holgura.
- GPU de 32 GB: capaces de cargar `Q8_0` con 2,3 GB de KV (70K tokens) o `Q6_K_XL` con 5,6 GB (169K tokens); en escalones menores el margen para contexto y concurrencia es amplio.
- GPUs profesionales: el paquete no está limitado a categorías concretas, pero por tamaño encaja en tarjetas de 24-32 GB o superiores; en placas como A100 40 GB, H100 80 GB o similares se puede usar `Q8_0` con 256K tokens de contexto sin recurrir a cuantización de KV agresiva. No hay mediciones publicadas para modelos concretos de GPU.
- Consumo: el repositorio completo ocupa 62,7 GB en disco, por lo que la descarga selectiva de un único escalón y su `mmproj` es lo recomendable.
- Despliegue: soporte de `llama.cpp` y `llama-server` (receta publicada con `-ngl 99 -fa 1 -c 131072 -ctk q8_0 -ctv q8_0 --jinja`), y compatibilidad con el ecosistema que consume GGUF como Ollama. No hay mención a vLLM ni a TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones de tokens por segundo.

## Comparativa con modelos similares

No hay en la información proporcionada datos de rendimiento de `Qwen/Qwen3.6-27B` en BF16 ni comparativas con otros modelos de tamaño parecido, así que las cifras de calidad en la tabla siguiente son únicamente fidelidad frente a la referencia, no rendimiento absoluto.

| Criterio | SuperBolt Qwen3.6-27B (GGUF) | Modelo base Qwen3.6-27B | Otros GGUF de terceros |
|---|---|---|---|
| Parametros | 27.320.697.856 | 27.320.697.856 | No disponible |
| Contexto | 256K nativos por petición | 256K nativos (según la ficha del autor) | No disponible |
| Calidad medida | KLD en FP64 frente a BF16; 0,0118 en `Q8_0` y 0,0328 en `Q4_K_XL` | Referencia | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Habitualmente derivada de la del base |
| Disponibilidad | Repositorio publicado por `superbolt-labs`; 0 descargas y 0 «likes» en la fecha de la ficha | Repositorio de Qwen | No disponible |
| Metodo de cuantizacion | Matriz de importancia de 5 dominios y sensibilidad dinámica por tensor | No aplica | No disponible |

## Limitaciones y advertencias

- Repositorio de terceros: `superbolt-labs` no es el autor del modelo base; cualquier cambio de comportamiento frente al BF16 de referencia está acotado por los KLD publicados, pero no ha sido auditado por la comunidad (0 descargas, 0 «likes»).
- La elección del escalón importa: en `Q2_K_XL` la coincidencia Top-1 cae al 90,79 % y el KLD de uso de herramientas sube a 0,2483 nats; `Q3_K_XL` y `IQ3_XXS` también degradan de forma apreciable el dominio de herramientas (0,1715 y 0,1970 nats). No conviene usar escalones de 3 bits o menores en cargas con llamadas a función.
- Los escalones `IQ2_XXS` e `IQ1_M` se descartaron por superar el umbral de calidad del autor, de modo que no existe una versión fiable por debajo de 13,39 GiB.
- Sesgos conocidos: no disponibles en la información proporcionada; habría que consultar la ficha de `Qwen/Qwen3.6-27B`.
- Riesgo de alucinación: no cuantificado en la model card; la métrica de KLD mide fidelidad frente a la referencia, no veracidad.
- Idioma: no se lista el conjunto de idiomas soportados; el rendimiento en idiomas distintos de los usados en el entrenamiento original no está documentado.
- Licencia Apache 2.0: permisiva para uso comercial, sin restricciones específicas descritas, pero conviene revisar la ficha del modelo base por si añade cláusulas.
- El proyector multimodal va en BF16 y no está cuantizado, por lo que su huella en VRAM se suma a la del escalón elegido.
- La ventana útil depende de la GPU: en 24 GB el contexto disponible baja a 50K tokens con `Q5_K_XL`, muy lejos de los 256K nominales.
- No hay recetas publicadas para vLLM ni TGI, ni mediciones de latencia o throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/Qwen3.6-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Colección de la familia SuperBolt: https://huggingface.co/collections/superbolt-labs/qwen36-27b-6b359071265deeba03dc08cc
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Ficheros de verificación (en el repositorio): `gguf_5domain_kld.json`, `SHA256SUMS.txt`, `model.imatrix.gguf`, `Qwen3.6-27B-mmproj-BF16.gguf`
