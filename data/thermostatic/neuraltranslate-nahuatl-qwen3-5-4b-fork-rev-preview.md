# Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-fork-rev-preview

## Resumen

NeuralTranslate Nahuatl 4B Reverse Specialist es un modelo de traduccion automatica especializado en la direccion inversa (nahuatl a espanol), desarrollado por el usuario Thermostatic bajo el identificador `neuraltranslate-nahuatl-qwen3.5-4b-fork-rev-preview`. Se trata de un ajuste fino sobre una base Qwen 3.5 de 4B parametros, segun indica la etiqueta `qwen3_5` del repositorio, con un total real de 4.539.265.536 parametros en formato safetensors y un tamano de repositorio de 9,1 GB.

El modelo se presenta como un "Reverse Specialist" entrenado mediante destilacion de busqueda fork (fork-search distilled) sobre una variante AlphaZero, una tecnica poco habitual que sugiere un pipeline de refinamiento con busqueda estructurada y seleccion de rutas de decodificacion. La model card reporta una puntuacion dev `NAH->` de 39,13 (mejora de +0,95 respecto al estado pre-RL de 38,18) y un resultado combinado con decodificacion greedy enrutada y `fork-fwd` de 34,60 en dev y 33,74 en el conjunto bloqueado Meta BOUQuET test.

Es relevante por su nicho: la traduccion automatica de lenguas de bajos recursos como el nahuatl cuenta con pocos modelos abiertos y menos aun con evaluacion sobre conjuntos estandarizados como BOUQuET. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y la model card publica es extremadamente escueta, sin informacion sobre licencia, idiomas declarados ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen 3.5, segun tag `qwen3_5`); detalles no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican GGUF ni otras variantes) |
| Idiomas soportados | no disponible en metadatos; la model card sugiere nahuatl y espanol por el nombre y la tarea |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de una base Qwen 3.5 de 4B parametros (tag `qwen3_5`) y se ajusta como especialista en la direccion nahuatl a espanol. El subtitulo "AlphaZero Fork-Search Distilled" sugiere un proceso de entrenamiento que combina busqueda tipo fork (exploracion de multiples rutas de decodificacion) con destilacion de las mejores rutas seleccionadas, inspirado en esquemas de busqueda con recompensa similares a AlphaZero. La model card menciona una fase de RL (los resultados "Pre-RL" frente a "Dev `NAH->`") y una decodificacion "combined routed greedy with `fork-fwd`".

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o attention lineal. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Traduccion automatica nahuatl a espanol (direccion inversa), segun el nombre y la model card.
- Destilacion de busqueda fork: el modelo parece entrenado para reproducir rutas de decodificacion seleccionadas por busqueda, lo que puede mejorar la calidad en generacion de traducciones.
- Evaluacion reportada sobre el conjunto Meta BOUQuET (locked test), un benchmark de traduccion de lenguas de bajos recursos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues generales: no disponibles; el foco declarado es el par nahuatl-espanol.

## Casos de uso

- Traduccion de documentacion historica y etnografica: el modelo puede emplearse para verter textos en nahuatl clasico o moderno al espanol en proyectos de digitalizacion de archivos, aprovechando su especializacion en la direccion inversa.
- Preservacion linguistica y corpus paralelos: util para generar traducciones de referencia que alimenten corpus nahuatl-espanol en iniciativas de revitalizacion linguistica.
- Localizacion de materiales educativos: traduccion de contenidos escolares o divulgativos del nahuatl al espanol para comunidades hablantes y programas bilingues.
- Investigacion en traduccion de bajos recursos: como punto de partida o baseline para experimentos academicos sobre destilacion de busqueda y RL en pares linguisticos con pocos datos.
- Analisis de patrimonio cultural: traduccion asistida de poesia, mitologia y testimonios recogidos en nahuatl para su estudio por historiadores y antropologos.
- Prototipos de asistentes bilingues: integracion en interfaces de consulta donde el usuario plantea la pregunta en nahuatl y recibe respuesta en espanol, siempre con revision humana dada la escasez de validacion publica.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Dev `NAH->` | 39,13 |
| Pre-RL `NAH->` (referencia) | 38,18 |
| Mejora vs pre-RL | +0,95 |
| Combined routed greedy + `fork-fwd` (dev) | 34,60 |
| Combined routed greedy + `fork-fwd` (locked Meta BOUQuET test) | 33,74 |

No se especifica la metrica exacta (probablemente BLEU o chrF, no confirmado) ni se ofrecen comparaciones con otros modelos en la informacion disponible. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 9-10 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5-6 GB; en 4 bits: en torno a 3-4 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en fp16 con throughput alto; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia comoda en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) y en tarjetas de 8 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI y transformers para pesos safetensors; llama.cpp u Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuralTranslate Nahuatl 4B Reverse Specialist | 4,54 B | no disponible | Traduccion nahuatl-espanol (destilacion fork-search) | no disponible | Hugging Face (repo publico, 0 descargas) |
| Qwen 3.5 4B (base) | ~4 B | no disponible en esta ficha | Modelo generalista multilingue | segun Qwen (no confirmado aqui) | Ampliamente disponible |
| Otros modelos de traduccion de bajos recursos | no disponible | no disponible | Traduccion generica o multilingue | variable | variable |

No se dispone de datos de rendimiento comparables de terceros en la informacion proporcionada; la comparativa se limita a la base declarada y a la categoria de modelos de traduccion de bajos recursos.

## Limitaciones y advertencias

- Model card extremadamente escueta: sin licencia, sin idiomas declarados, sin detalles de dataset ni de proceso de entrenamiento.
- Cero descargas y cero likes: sin validacion comunitaria ni evidencia de uso en produccion.
- Riesgo de alucinacion y de traducciones inventadas en terminos o variantes dialectales poco representadas.
- Posible sobreajuste al conjunto de evaluacion BOUQuET; los resultados dev y test son cercanos, pero no hay evaluacion independiente.
- Restricciones de licencia para uso comercial: no disponibles, lo que impide asumir permisos de uso comercial.
- El nombre incluye "preview" y "fork-rev", lo que sugiere un estado experimental no definitivo.
- No se documentan sesgos conocidos, pero al ser un modelo de nicho y con pocos datos, es probable que herede sesgos de la base Qwen 3.5 y del corpus nahuatl empleado.
- Limitaciones de contexto e idioma: no disponibles; se desconoce la ventana real y el soporte de variantes del nahuatl.

## Enlaces

- Hugging Face: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-fork-rev-preview
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
