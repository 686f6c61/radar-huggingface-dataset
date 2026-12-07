# YangYangGirl/ParVL-1B-Pv4-Pl2

## Resumen

ParVL-1B-Pv4-Pl2 es un checkpoint multimodal de tipo vision-lenguaje de 1.091 millones de parametros (1,09 B) publicado por el usuario YangYangGirl dentro de la suite de asignacion de computo ParVL, asociada al articulo *ParVL: Parallel Scaling and Expandable Compute Allocation for Multimodal LLMs*. El modelo parte del checkpoint preentrenado OpenGVLab/InternVL3_5-1B-Pretrained y aplica sobre el una fina sintonia supervisada de parametros completos durante una epoca parcial. Su interes no reside en el rendimiento bruto, sino en la propuesta arquitectonica: escalar en paralelo mediante multiples ramas de vision y lenguaje que comparten el backbone.

La variante concreta que nos ocupa es la configuracion `P_v=4, P_l=2`, es decir, cuatro flujos de vision y dos flujos de lenguaje, con prefijos KV especificos por rama de 96 y 48 tokens respectivamente y agregacion token a token mediante MLP. El paquete es un checkpoint BF16 completo (no un adaptador), con 769 tensores y un unico fichero SafeTensors de 2.183.248.420 bytes.

Es relevante ahora porque explora una via poco frecuente para aumentar capacidad efectiva en modelos pequenos sin disparar el numero de parametros del backbone: en lugar de crecer en profundidad o anchura, se replica la ruta de computo y se agrega la salida. La contrapartida, reconocida por el autor, es un mayor coste de activaciones y de cache KV en inferencia. La licencia es Apache-2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de InternVL3.5, con 4 ramas de vision y 2 de lenguaje que comparten backbone y usan prefijos KV por rama |
| Parametros totales | 1.091.576.838 (1,09 B) |
| Parametros activos | no aplica (no es MoE; el escalado es por ramas paralelas, no por expertos dispersos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el checkpoint se distribuye en BF16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un unico fichero BF16, 769 tensores) |
| Longitud de prefijo KV | 96 tokens en vision, 48 en lenguaje |
| Agregacion | MLP token a token en el lado de vision y en el de lenguaje |
| Checkpoint de entrenamiento | paso 7000 (epoca 0.7801) |
| Tamano del repo | 2,2 GB |
| Entorno de referencia | PyTorch 2.6, Transformers 4.55.0 |

## Arquitectura y entrenamiento

El modelo hereda el diseno de InternVL3.5 en su variante de 1B: un codificador visual acoplado a un modelo de lenguaje, con el pipeline `image-text-to-text` de Transformers y codigo personalizado (`internvl_parscale_chat`). Sobre esa base, ParVL introduce el escalado paralelo: en lugar de una unica pasada por el backbone, se instancian cuatro flujos de vision y dos de lenguaje que comparten los pesos del backbone pero mantienen prefijos KV propios (96 tokens para vision, 48 para lenguaje). Las salidas de las ramas se combinan mediante una MLP de agregacion token a token en cada lado. El resultado es un modelo con el mismo numero de parametros del backbone pero con una ruta de computo mas ancha y paralela.

El entrenamiento consistio en una sintonia supervisada de parametros completos de una epoca sobre una submuestra de 1/20 de la coleccion SFT de InternVL3.5, aproximadamente 13.000 millones de tokens y 4,6 millones de instancias. El checkpoint publicado corresponde al paso 7000, equivalente a la epoca 0.7801. No se documentan en la informacion disponible fases de RLHF o DPO, ni la composicion detallada del dataset mas alla de esa referencia. Los registros de entrenamiento saneados se publican en el repositorio GitHub del proyecto, en `training_logs/ParVL-1B-Pv4-Pl2`.

## Capacidades

- Generacion de texto e imagen-a-texto conversacional en ingles y chino.
- Razonamiento multimodal sobre imagenes: descripcion, respuesta a preguntas visuales y analisis de escenas.
- Comprension de documentos y OCR: el modelo evalua DocVQA, TextVQA, ChartQA y OCRBench, lo que indica soporte para texto en imagen, tablas y graficos.
- Razonamiento matematico visual: evaluado en MathVista, MathVision, WeMath y LogicVista, con resultados modestos pero presentes.
- Razonamiento logico visual (LogicVista).
- Extraccion de caracteristicas (`feature-extraction` entre las etiquetas del modelo).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito, vision adicional o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en catalogos de producto: el modelo acepta una imagen y una pregunta en ingles o chino y devuelve una descripcion; su tamano de 1,09 B permite ejecutarlo en entornos con recursos limitados para generar fichas de producto a partir de fotografias.
- Extraccion de texto en documentos escaneados: con 82,8 en DocVQA y 76,0 en OCRBench, es adecuado para digitalizar facturas, formularios o tickets en pipelines por lotes donde no se requiere un modelo de gran escala.
- Lectura de graficos y tablas: su 72,2 en ChartQA lo hace util para responder preguntas sobre imagenes de graficos en informes o paneles de analitica, integrado como paso previo a un sistema de extraccion estructurada.
- Asistencia educativa en matematicas visuales: con 44,8 en MathVista puede apoyar la resolucion guiada de problemas que incluyen diagramas, siempre con supervision humana dado su 17,4 en MathVision.
- Prototipado de investigacion en escalado paralelo: al ser un checkpoint de una suite con configuraciones `P_v`/`P_l` variables, sirve para reproducir y comparar asignaciones de computo en modelos multimodales pequenos.
- Moderacion o triaje de imagenes en ingles y chino: clasificacion y descripcion rapida de contenido visual en flujos de revision, aprovechando el soporte bilingue declarado.
- Demo interactiva de vision-lenguaje: el script `scripts/chat.py` del repositorio permite montar una interfaz de pregunta-respuesta sobre imagen con un solo comando, util para validacion interna.

## Benchmarks y rendimiento

Resultados obtenidos con VLMEvalKit bajo el protocolo de nueve benchmarks del articulo:

| Benchmark | Puntuacion |
|---|---:|
| MMMU | 40,6 |
| MathVista | 44,8 |
| MathVision | 17,4 |
| LogicVista | 27,5 |
| WeMath | 11,5 |
| ChartQA | 72,2 |
| TextVQA | 71,1 |
| DocVQA | 82,8 |
| OCRBench | 76,0 |

| Agregado | Puntuacion |
|---|---:|
| General | 40,6 |
| Math (media de cuatro benchmarks) | 25,3 |
| OCR (media de cuatro benchmarks) | 75,5 |
| All (media equiponderada de los nueve) | 49,3 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 2,2 GB solo para pesos; hay que anadir activaciones y cache KV, que el autor advierte que aumentan por el diseno multi-rama (cuatro flujos de vision y dos de lenguaje, con prefijos KV de 96 y 48 tokens).
- En cuantizacion de 8 bits o 4 bits la huella de pesos bajaria aproximadamente a 1,1 GB y 0,6 GB respectivamente, aunque no se documentan ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: cabe con holgura en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; para lotes grandes o contexto visual multiple son preferibles A100 o H100 por memoria y ancho de banda.
- Despliegue: la via documentada es Transformers 4.55.0 con PyTorch 2.6 y el codigo personalizado `internvl_parscale_chat`; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParVL-1B-Pv4-Pl2 | 1,09 B | no disponible | Multimodal con 4 ramas de vision y 2 de lenguaje sobre InternVL3.5-1B | Apache-2.0 | Hugging Face |
| OpenGVLab/InternVL3_5-1B-Pretrained | ~1 B | no disponible | Multimodal base de una sola rama | no disponible en la informacion proporcionada | Hugging Face |
| Otros modelos de ~1 B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base InternVL3.5-1B, del que este checkpoint deriva.

## Limitaciones y advertencias

- El autor reconoce riesgo de alucinacion: el modelo puede generar descripciones o respuestas incorrectas sobre la imagen.
- Hereda sesgos del modelo base InternVL3.5 y de los datos de SFT; no se documenta ningun proceso de mitigacion.
- No ha sido validado para toma de decisiones de alto impacto; su uso en dominios criticos requiere supervision humana.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado ni declarado.
- La inferencia multi-rama incrementa el coste computacional y la memoria de activaciones y cache KV aunque los parametros del backbone se compartan, lo que puede encarecer el despliegue frente a un modelo de una sola rama del mismo tamano.
- Los resultados en razonamiento matematico visual son bajos (WeMath 11,5; MathVision 17,4), por lo que no es adecuado para tareas matematicas exigentes sin verificacion.
- Requiere codigo personalizado (`custom_code`, `internvl_parscale_chat`) y versiones concretas de PyTorch y Transformers, lo que complica la integracion en stacks estandar.
- Licencia Apache-2.0 permite uso comercial, pero el modelo incorpora componentes de Qwen3 y deriva de InternVL3.5; conviene revisar el fichero `LICENSE` y las condiciones de esos componentes.
- El autor solicita citar el articulo publico de ParVL y InternVL3.5 al utilizar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YangYangGirl/ParVL-1B-Pv4-Pl2
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-1B-Pretrained
- Repositorio del proyecto ParVL: https://github.com/YangYangGirl/ParVL
- Registros de entrenamiento del checkpoint: https://github.com/YangYangGirl/ParVL/tree/main/training_logs/ParVL-1B-Pv4-Pl2/
- VLMEvalKit: https://github.com/open-compass/VLMEvalKit
