# RogueWeights/Loom-Core-350M-v1.4

## Resumen

Loom-Core-350M-v1.4 es un modelo de lenguaje de 333,8 millones de parámetros entrenado desde cero por RogueWeights, distribuido bajo licencia Apache-2.0 y publicado el 30 de diciembre de 2026. Se trata de un transformer con bucle ("looped transformer") de arquitectura propia `LoomVResLoopV14SO2`, que combina un preludio de 2 capas, un núcleo iterado de 4 capas repetido k veces y una salida de 2 capas, lo que da una profundidad efectiva de entre 12 y 68 capas con una dimensión oculta de 1536 y 24 cabezas de atención (6 KV).

El modelo está orientado a la investigación sobre razonamiento iterativo y a la carga de "cartuchos de conocimiento" (Knowledge Cartridges) de cero FLOPs y acoplables en caliente: 9 cartuchos FP32 plegados de entre 14,16 y 18,88 MB que no alteran los pesos base (0.0 de deriva). Su rasgo más peculiar es la compilación cruzada de cartuchos procedentes de donantes MoE fronterizos con tokenizadores incompatibles (Qwen3.5-397B, 248K de vocabulario; Ergo-1.1T, 262K) sobre un núcleo de 32K de vocabulario y 319,2 MB en cuantización GeoQ4, ejecutándose con 0 bytes de RAM del donante.

Es relevante ahora porque demuestra, en un tamaño muy reducido, técnicas poco habituales como puertas SO(2) que preservan la norma, rotaciones Householder que preservan V0, inducción esférica NoPE sin recorte y un compilador universal de conocimiento entre tokenizadores, además de servir como archivo de investigación abierto para análisis con la herramienta `scry`. La propia model card advierte de que este checkpoint está superado por la versión v1.5 y se conserva solo como registro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoomVResLoopV14SO2: transformer con bucle (2L preludio + 4L núcleo iterado × k + 2L salida), capas efectivas 12–68, d=1536, 24Q/6KV, SO(2) hiperesférico pitagórico + rotación Householder con preservación de V0 (n_blocks=2) |
| Parametros totales | 333,8 M (estimado de 1,34 GB en FP32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el tokenizador BPE es de 32K entradas de vocabulario, no de contexto) |
| Tipos de cuantizacion | FP32 (1,34 GB) y GeoQ4, cuantización de 4 bits con protección de salida (319,2 MB) |
| Idiomas soportados | no disponibles (la model card solo documenta inglés en los ejemplos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`weights_fp32.safetensors`), más cartuchos FP32 plegados |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucle de dos fases: 2 capas de preludio, un núcleo de 4 capas que se repite k veces (k entre 2 y 16 en las evaluaciones) y 2 capas de salida, hasta 68 capas efectivas. Incorpora una puerta de ángulo SO(2) que preserva exactamente la norma, una rotación Householder parametrizada que preserva V0 con n_blocks=2, e inducción esférica NoPE sin recorte con w=3. El entrenamiento usa inicialización geométrica segura (`--geo-init safe`), rebalanceo cada 500 pasos y monitorización continua con `scry-watch`. No se indica cuántos tokens de datos se usaron en total, pero los benchmarks comparan contra v1.3 con 3,67B tokens emparejados; tampoco se documenta composición del dataset, RLHF ni DPO.

La innovación destacada de v1.4 es la puerta de bucle `gate_z`, que sube de 0,00065 a 0,17792 (157×) y de 0,00113 a 0,17762 (274×) respecto a v1.3, corrigiendo el congelamiento de la puerta en bucles profundos. Los cartuchos son adaptadores plegados de FP32 que se aplican en inferencia sin coste computacional y sin modificar los pesos base; cuatro de ellos provienen de compilación cruzada con Behavioral Knowledge IR reversible en bytes (`binding_plus_realize`, w=1,5, sin etiquetas doradas) desde donantes de vocabulario distinto.

## Capacidades

- Generación de texto y conversación mediante el cartucho `chat_instruct` (d_ff=1024), con reducción de la perplejidad en SmolTalk de 6,329 a 4,749 (-24,96 %).
- Razonamiento iterativo multisalto: 100 % de acierto en cadenas de 1, 2 y 3 saltos para k=4..16, y 98,4 % ya en k=2.
- Trazas de código Python de 4 y 8 pasos (62,5 % en py4 con P2; 32,8 % en py8 con k=2), incluida generalización fuera de distribución.
- Razonamiento combinatorio con grupo S_5 en 4 pasos (25,0 % en P1, 9,4 % en P2).
- Copia exacta de longitud corta y triple (100 % en ambos casos, estable hasta 68 capas efectivas).
- Dominios especializados vía cartuchos: MLX y PyTorch, diseño experimental y estadística, álgebra lineal y tensores, shell/Git/SQL, Rust y C++, y causalidad.
- Contexto largo efectivo por iteración: no requiere ventana de atención ampliada, sino más iteraciones del bucle.
- Ejecución en Apple Silicon pura con MLX (hasta 264,6 tok/s en GeoQ4 con k=2).
- Auditoría estática de salud del modelo con `scry-watch`, sin GPU.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Investigación sobre transformers con bucle: la modelo card está pensada para analizar el efecto de la profundidad efectiva y la puerta de bucle, con rejillas k=2..16 y métricas de deriva. El checkpoint v1.4 sirve como referencia histórica frente a v1.5.
- Evaluación de compiladores de conocimiento entre tokenizadores: montar `q_stats_bal` y `e_rust_bal` sobre el núcleo para reproducir los resultados cruzados de 9/32 en EM codicioso con 0 bytes de RAM del donante.
- Asistente especializado en estadística: con `q_stats_bal` (donante Qwen3.5-397B) se obtienen 6/8 en B_A sellado y 3/16 en EM, útil en entornos educativos o de pruebas de concepto donde no se desea cargar un modelo grande.
- Generación de código de sistemas: `e_rust_bal` y `q_rust_bal` cubren casos de Rust y C++ (std::string_view, io_uring, Drop), con 4/8 y 7/8 en B_A sellado respectivamente, adecuados para autocompletado en entornos de desarrollo con hardware modesto.
- Despliegue en Apple Silicon para prototipado local: 264,6 tok/s en un Mac con k=2 y 143,3 tok/s con 4 cartuchos apilados, suficiente para pruebas interactivas de bajo coste.
- Auditoría de salud de modelos en CI: ejecutar `scry-watch --once` sobre los safetensors en CPU sin GPU para detectar cabezas muertas (0/192 en este checkpoint) y medir el Split-RAM emergente.
- Pruebas de razonamiento combinatorio: usar el checkpoint para validar pipelines de evaluación de reasoning sobre S_5 y trazas Python de varios pasos, con resultados publicados que permiten comparar.

## Benchmarks y rendimiento

Comparativa publicada en la model card frente a Loom-Core-350M-v1.3 con 3,67B tokens emparejados:

| Metrica | v1.3 | v1.4 |
|---|---|---|
| val_ppl final (P2) | 6,73 | 6,81 |
| Perplejidad en paso 500 | 59,79 | 38,71 (-35 %) |
| Saltos 1/2/3 no vistos (k=4..16) | 100/100/100 % | 100/100/100 % |
| Trazas Python de 4 pasos (py4, P2) | 59,4 % | 62,5 % |
| Python OOD de 8 pasos (py8, P2, k=2 / k=4) | 26,6 / 31,2 % | 32,8 / 31,2 % |
| S_5 4 pasos disjunto (P1 / P2) | 21,9 / 12,5 % | 25,0 / 9,4 % |
| Copia corta / 3× | 100 / 100 % | 100 / 100 % |
| Puerta de bucle gate_z (P1 / P2) | 0,00065 / 0,00113 | 0,17792 / 0,17762 |
| Salud estática scry (cabezas muertas) | 0/192 | 0/192 |
| Apple Silicon GeoQ4 (k=2 / k=4 / k=8) | — / 157,1 / — | 264,6 / 165,6 / 91,5 tok/s |

Resultados de cartuchos con k=4 y 0,0 de deriva: `chat_instruct` baja SmolTalk de 6,329 a 4,749 (-24,96 %) con replay_kl=0,00345; `mlx_pytorch` baja perplejidad de 3,63 a 3,28 (-9,6 %); `exp_design` de 10,90 a 10,61; `tensor_math` de 5,80 a 5,69; `bash_git_sql` de 8,87 a 8,84. En compilación cruzada, la pila `q_stats_bal + e_rust_bal` alcanza 9/32 de EM codicioso (9× la base, 1/32) con +1,79 % de perplejidad neutra.

No se han publicado resultados de benchmarks como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Inferencia en FP32: 1,34 GB de pesos, cómoda en GPU de consumo con 4 GB o más (RTX 4090, RTX 3060, etc.).
- Inferencia en GeoQ4: 319,2 MB de pesos; es la configuración recomendada para Apple Silicon y equipos con poca memoria.
- GPU recomendadas: no se especifican modelos concretos en la card; el soporte nativo documentado es Apple Silicon vía MLX. La auditoría `scry` funciona en CPU pura sin GPU.
- Opciones de despliegue: runtime `loom` (CLI `loom pull`, `loom native console`, `loom native generate`), MLX en Apple Silicon y `scry` para auditoría estática. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento observado en Apple Silicon con GeoQ4: 264,6 tok/s en k=2, 165,6 tok/s en k=4, 91,5 tok/s en k=8 y 143,3 tok/s con 4 cartuchos apilados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / profundidad efectiva | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Loom-Core-350M-v1.4 | 333,8 M | 12–68 capas efectivas | Apache-2.0 | HF, 38 descargas | Archivo de investigación, superado por v1.5 |
| Loom-Core-350M-v1.5 | no disponible | no disponible | no disponible | HF | Versión recomendada por el propio autor |
| Qwen3.5-397B | no disponible | no disponible | no disponible | no disponible | Usado solo como donante de cartuchos |
| Ergo-1.1T | no disponible | no disponible | no disponible | no disponible | Usado solo como donante de cartuchos |

No se dispone de modelos comparables del mismo tamaño y categoría con datos publicados en la información disponible.

## Limitaciones y advertencias

- Checkpoint de archivo de investigación superado por v1.5: el propio autor desaconseja su uso para chat, servicio o cartuchos, y pide usar v1.5 o superior.
- Estado de "pilot" experimental: los cartuchos de compilación cruzada se presentan como pilotos, no como funciones estables.
- Ecosistema propio: depende de las herramientas `rogueweights-loom` y `rogueweights/scry` (v0.6.0+) y de MLX en Apple Silicon; la compatibilidad con pilas estándar (Hugging Face Transformers, vLLM) no está documentada.
- Idiomas no documentados: no hay información sobre soporte multilingüe; los ejemplos de la card están en inglés.
- Ventana de contexto no documentada: no puede saberse a priori el tamaño de contexto nativo.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de veracidad ni de uso adversario.
- Pobreza de métricas estándar: no hay resultados de MMLU, HumanEval ni GSM8K, lo que dificulta comparar con modelos convencionales.
- Descargas muy bajas (38) y un solo "like": modelo poco validado por la comunidad.
- Resultados de la puerta de bucle y de S_5 disjunto empeoran en P2 en algunos casos (9,4 % frente a 12,5 % en v1.3), por lo que el avance no es uniforme.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse NOTICE por si incluye atribuciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/RogueWeights/Loom-Core-350M-v1.4
- Versión recomendada v1.5: https://huggingface.co/RogueWeights/Loom-Core-350M-v1.5
- Repositorio `scry`: https://github.com/rogueweights/scry
- Repositorio `loom`: https://github.com/rogueweights/loom
- Sitio de RogueWeights: https://rogueweights.com
