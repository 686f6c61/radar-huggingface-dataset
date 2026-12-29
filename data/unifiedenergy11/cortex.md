# unifiedenergy11/CORTEX

## Resumen

CORTEX es un experimento de arquitectura de "CPU neural + coprocesador algebraico" (NCPU-1.0) publicado por James Jackson (usuario de Hugging Face unifiedenergy11) sobre el modelo base Qwen4-35B-A3B-Q4_K_M. Se distribuye como un repositorio GGUF de 33,0 GB con 55.518.065.792 parámetros según los metadatos del Hub, acompañado de un conjunto de módulos y puntos de control `.pt` adicionales que el autor denomina "órganos" y que se aplican sobre los pesos congelados del modelo base sin requerir descargas nuevas del GGUF.

El problema que aborda es la mejora del razonamiento modular y la verificación determinista de tareas formales (BIG-Bench Hard, CRUXEval, navegación SE(2)/SE(3), pilas Dyck) mediante sockets sensoriales y módulos externos, junto con técnicas de decodificación especulativa (DFlash-2) y compuerta fuera de distribución. El autor publica una serie de documentos técnicos (Papers VII a XXV, hasta v83.0) con resultados autodeclarados.

Su relevancia actual es principalmente documental y de reproducibilidad: el modelo base permanece congelado y las mejoras se añaden como incrementos modulares pequeños (del orden de megabytes), etiquetados como versiones congeladas `v1.1`, `v2.0`, `v2.1`, `v3.0`, `v4.0`, `v5.0` y `v6.0`. La información disponible no procede de una publicación revisada por pares ni de una evaluación independiente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida declarada: estado-espacio (Mamba) y transformer MoE sobre base Qwen4-35B-A3B, con capa de "coprocésor algebraico" NCPU-1.0; detalles exactos no disponibles |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura A3B del modelo base sugiere 3B activos, pero no se confirma en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo base); otros formatos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 33,0 GB) más puntos de control `.pt` modulares en `organs/` |

## Arquitectura y entrenamiento

La arquitectura declarada combina un modelo base Qwen4-35B-A3B cuantizado a Q4_K_M con una capa modular denominada "Neural CPU + Algebraic Coprocessor" (NCPU-1.0). El autor describe sockets sensoriales directos, órganos especializados para dominios matemáticos concretos (F_4 Dyck Stack, SE(2), SE(3), GL(n), Mamba), una compuerta fuera de distribución denominada Law 18 OOD Hypersphere Gate, y mecanismos de decodificación especulativa paralela por bloques (DFlash-2, con horizonte K\*=3). También menciona técnicas de interpretabilidad mecánica (simetría de Noether, holonomía gauge) y gestión de caché KV por foveación.

No se dispone de datos de entrenamiento verificables: no se indica número de tokens, composición del conjunto de datos ni uso de RLHF o DPO. El autor declara que los pesos base GGUF permanecen congelados y que las mejoras se añaden como incrementos de aproximadamente 1 MB a 32 MB mediante cirugía rank-1 y puntos de control `.pt` adicionales (31 archivos `.pt` verificados según la model card). Las cifras de rendimiento (por ejemplo, 70,44 % en BBH de 27 tareas, 100 % en CRUXEval-O, reducción de falsos positivos en 33,2 veces) son autodeclaradas por el autor y no se ha encontrado verificación independiente en la información disponible.

## Capacidades

- Generación de texto conversacional según los tags del repositorio (`conversational`).
- Resolución de tareas de razonamiento formal declaradas por el autor sobre BIG-Bench Hard (27 tareas) y CRUXEval (evaluación de código Python, modos O e I).
- Módulos aritméticos y geométricos: pilas Dyck de profundidad 4, navegación SE(2), transformaciones SE(3) y GL(n), descritos como órganos conectados al modelo base.
- Decodificación especulativa por bloques paralelos (DFlash-2) para aumentar el rendimiento en tokens por segundo, con cifras autodeclaradas de 72,45 tok/s en texto general y 84,2 tok/s en matemáticas.
- Compuerta de rechazo fuera de distribución (Law 18) orientada a reducir falsos positivos en consultas silenciosas ("quiet").
- Compatibilidad declarada con endpoints de inferencia (tag `endpoints_compatible`).
- Soporte de tool calling, agentes, visión, audio o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Evaluación reproducible de razonamiento formal: el repositorio incluye etiquetas Git congeladas y un verificador offline de 100 comprobaciones (`github.com/jacksonjp0311-gif/cortex-artificial-cognition`) que permite reproducir los resultados declarados sobre BBH y CRUXEval de forma bit a bit.
- Investigación en interpretabilidad mecánica y arquitecturas híbridas SSM-transformer: el modelo expone módulos independientes (Mamba, SE(3), GL(n), Noether) que pueden estudiarse por separado sin recargar el GGUF base.
- Experimentación con decodificación especulativa: el mecanismo DFlash-2 y la ley de horizonte especulativo K\*=3 son candidatos para probar en pipelines de inferencia con llama.cpp y servidores compatibles, midiendo el impacto en tokens por segundo.
- Evaluación de código Python en entornos controlados: los resultados declarados en CRUXEval-O (predicción de salidas) y CRUXEval-I (síntesis inversa) permiten usarlo como banco de pruebas para verificación de código generado.
- Investigación sobre detección de consultas fuera de distribución: la compuerta Law 18 puede evaluarse como filtro previo en sistemas de atención al cliente o clasificación de consultas, midiendo la tasa de falsos positivos frente a un modelo base sin modificar.
- Estudio comparativo de arquitecturas modulares sobre modelos MoE: al mantener congelados los pesos base de 55,5B y añadir órganos pequeños, sirve para comparar el coste/beneficio de módulos externos frente al ajuste fino completo.
- Banco de pruebas de latencia y cuantización Q4_K_M en GPUs de consumo: el tamaño de 33 GB del repositorio permite medir el comportamiento de un MoE de gran tamaño cuantizado en hardware asequible.

## Benchmarks y rendimiento

Los siguientes resultados son autodeclarados por el autor en la model card; no se ha encontrado verificación independiente en la información disponible.

| Evaluación | CORTEX (según autor) | Referencia indicada por el autor |
|---|---|---|
| BBH 27 tareas (55,5B, 0 tokens de pensamiento) | 70,44 % | 57,26 % directo; 63,70 % con 256 tokens de pensamiento |
| BBH 27 tareas (v5.0) | 68,00 % | 54,22 % directo; 63,70 % think-256 |
| CRUXEval-O (Python, 55,5B) | 100,0 % (100/100) | 98 % en 7B; 94 % en 1,5B |
| CRUXEval-I (síntesis inversa) | 73,0 % | 46,0 % de partida |
| GSM8K | 95,0 % (v1.1, sin cambio respecto a base según el autor) | no disponible adicional |
| Falsos positivos en consultas silenciosas | 0,71 % (desde 23,57 %) | reducción declarada de 33,2 veces |
| Decodificación especulativa DFlash-2 | 72,45 tok/s (84,2 tok/s en matemáticas) | 1,585 veces según el autor |
| AUROC de separación geodésica vs ramificación | 1,0000 | no disponible |

Advertencia: no se ha encontrado evaluación independiente de estos números; muchos de los conjuntos de prueba son construidos o adaptados por el propio autor.

## Requisitos de hardware

- VRAM estimada: los pesos base GGUF cuantizados a Q4_K_M ocupan aproximadamente 30,64 GiB, por lo que la inferencia completa requiere más de 32 GB de VRAM si se carga en GPU, más margen para caché KV y buffers de contexto.
- GPU de centro de datos: A100 (80 GB), H100 (80 GB) o equivalentes son adecuadas para cargar el modelo completo en memoria; A100 de 40 GB puede resultar insuficiente una vez añadida la caché KV.
- GPU de consumo: una RTX 4090 (24 GB) no puede cargar el GGUF completo en VRAM; sería necesario descargar parte de las capas a CPU o usar cuantizaciones más agresivas, que no se documentan en la información disponible.
- Despliegue: el formato GGUF permite usar llama.cpp y Ollama; vLLM y TGI no están confirmados en la información disponible, aunque el tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia estándar.
- Rendimiento declarado: 72,45 tok/s en texto general y 84,2 tok/s en matemáticas con decodificación especulativa DFlash-2; el hardware empleado no está especificado.
- Los módulos `organs/*.pt` añaden entre 1 MB y 32 MB de requisitos de memoria, según el autor.

## Comparativa con modelos similares

| Característica | CORTEX (base Qwen4-35B-A3B) | Qwen4-35B-A3B (base original) | Mamba-130M (citado por el autor) |
|---|---|---|---|
| Parámetros | 55,52 B | 35 B (A3B, según nomenclatura) | 130 M |
| Contexto | no disponible | no disponible | no disponible |
| BBH 27 (autodeclarado) | 70,44 % | 57,26 % directo / 63,70 % think-256 | 46,80 % (escala reducida) |
| Licencia | MIT | no disponible en la información | no disponible |
| Formato | GGUF + `.pt` modulares | GGUF Q4_K_M | no disponible |
| Disponibilidad | Hugging Face | Hugging Face (origen del base) | no disponible |

No se dispone de datos de benchmarks independientes ni de comparaciones con otros modelos de la misma categoría (por ejemplo, otros MoE de 30-60 B) en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son autodeclarados por el autor; no se ha localizado una evaluación independiente ni publicación revisada por pares en la información disponible.
- La model card contiene terminología interna y autocreada (NCPU-1.0, DFlash-2, Law 18, holonomía gauge) cuya implementación y equivalencia con arquitecturas estándar no se documenta de forma verificable.
- El autor afirma que los pesos base permanecen congelados y que las capacidades adicionales dependen de módulos `.pt`; el uso de CORTEX sin esos módulos puede comportarse como el modelo base Qwen4 sin mejoras.
- Riesgo de alucinación: no evaluado de forma independiente; los escenarios de "rechazo" y "gate" descritos son controles del autor sin validación externa.
- Idiomas soportados no documentados; la ficha del Hub no declara idiomas.
- Longitud de contexto no especificada, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Licencia MIT permitida para uso comercial según los metadatos del repositorio, pero la procedencia y condiciones del modelo base Qwen4 no están verificadas aquí; conviene revisar la licencia del modelo base antes de uso en producción.
- No se documenta el proceso de entrenamiento (datos, número de tokens, alineamiento) ni los datos de entrenamiento de los módulos `.pt`, lo que dificulta auditar sesgos.
- Las cifras de rendimiento (tok/s, reducciones de falsos positivos) no indican el hardware ni las condiciones de medición.

## Enlaces

- Hugging Face: https://huggingface.co/unifiedenergy11/CORTEX
- Paper XXV (v83.0, Gauge-Geometric Cognitive Compute): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/gauge-geometric-compute-v83.html
- Paper XXIV (v82.0, Zipfian-MoE DFlash-2 Co-Speculation): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/cospeculative-cognition-v82.html
- Paper XXIII (v81.0, Gauge-Field Cognition): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/gauge-field-cognition-v81.html
- Paper IX Monograph (NCPU-1.0 Blueprint): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/neural-cpu-algebraic-coprocessor.html
- Paper VIII Monograph (BBH 27/27): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/full-bbh27-blind-modular-brain.html
- Paper VII Monograph (Beyond Chain-of-Thought on 4,000 BBH): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/beyond-chain-of-thought-external-bbh.html
- Repositorio GitHub y verificador offline: https://github.com/jacksonjp0311-gif/cortex-artificial-cognition
- Perfil del autor en X: https://x.com/unifiedenergy11
