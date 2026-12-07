# YangYangGirl/ParVL-1B-Pv2-Pl1

## Resumen

ParVL-1B-Pv2-Pl1 es un checkpoint multimodal de tipo vision-language desarrollado por YangYangGirl dentro del proyecto ParVL, que explora el escalado paralelo y la asignacion expandible de computo en modelos multimodales. Se construye sobre el modelo base OpenGVLab/InternVL3_5-1B-Pretrained y aplica un esquema de dos ramas visuales que comparten backbone, cada una con prefijos KV especificos de rama, mas una rama de lenguaje. El modelo tiene 1.072.435.202 parametros y se distribuye como checkpoint completo en BF16, no como adaptador.

La relevancia de este checkpoint es experimental: forma parte de una suite de asignacion de computo (P_v=2, P_l=1) que permite comparar configuraciones de escalado paralelo en modelos multimodales pequenos. No esta pensado como modelo de produccion generalista, sino como material de investigacion reproducible con logs de entrenamiento publicados.

El modelo resuelve tareas de image-text-to-text, incluyendo descripcion de imagenes, razonamiento visual, matematicas visuales y OCR, con soporte para ingles y chino. Su licencia Apache-2.0 y su tamano contenido lo hacen accesible para experimentacion en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone compartido y ramas paralelas (2 ramas visuales con prefijos KV + 1 rama de lenguaje) |
| Parametros totales | 1.072.435.202 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint de referencia); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (un unico archivo, 2.144.957.508 bytes, dtype BF16, 709 tensores) |

## Arquitectura y entrenamiento

El modelo parte de InternVL3_5-1B-Pretrained y anade un esquema de escalado paralelo: dos ramas visuales que comparten el backbone, cada una con un prefijo KV de 96 tokens especifico de rama, y una rama de lenguaje. La agregacion entre ramas visuales se realiza mediante un MLP token-wise en el lado de la vision. La implementacion codifica la rama unica original como 0, lo que corresponde a P=1 en el paper.

El entrenamiento consistio en un SFT de parametros completos de una epoca sobre una submuestra de 1/20 de la coleccion SFT de InternVL3.5, aproximadamente 13B tokens y 4,6M instancias. El checkpoint publicado corresponde al paso 7000 (epoca 0,7801). Los logs de entrenamiento y la configuracion saneada del run estan disponibles en el repositorio GitHub del proyecto. No se documentan fases de RLHF o DPO especificas para este checkpoint.

## Capacidades

- Generacion de texto a partir de imagenes (image-text-to-text) y conversacion multimodal multi-turno.
- Razonamiento visual y matematico sobre imagenes (MathVista, MathVision, WeMath).
- Reconocimiento optico de caracteres y comprension de documentos (OCRBench, DocVQA, TextVQA).
- Comprension de graficos y tablas (ChartQA).
- Razonamiento logico visual (LogicVista) y conocimiento multimodal (MMMU).
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre escalado paralelo en modelos multimodales: el checkpoint sirve como punto de comparacion directo frente a configuraciones P_v=1 y otras asignaciones de computo de la suite ParVL, con logs reproducibles.
- Extraccion de caracteristicas visuales y de texto: la pipeline declarada es feature-extraction, por lo que puede emplearse para generar embeddings multimodales en tareas de recuperacion o clasificacion.
- Descripcion automatica de imagenes en ingles o chino: util para generar alt-text o metadatos en catalogos y repositorios bilingues.
- Analisis de documentos escaneados: con un DocVQA de 82,4 puede emplearse en pipelines de extraccion de informacion de facturas, formularios o recibos en entornos controlados.
- Lectura de graficos y tablas: con ChartQA de 72,9 es adecuado para prototipos de interpretacion de dashboards o informes financieros.
- Experimentacion academica con hardware limitado: sus ~1B parametros permiten ejecutar inferencia en una unica GPU consumer para validar hipotesis antes de escalar a modelos mayores.
- Pruebas de robustez y evaluacion comparativa: integrable en VLMEvalKit para reproducir el protocolo de nueve benchmarks del paper.

## Benchmarks y rendimiento

Resultados publicados por el autor, obtenidos con VLMEvalKit bajo el protocolo de nueve benchmarks del paper:

| Benchmark | Resultado |
|---|---:|
| MMMU | 39,9 |
| MathVista | 45,8 |
| MathVision | 21,7 |
| LogicVista | 25,7 |
| WeMath | 12,3 |
| ChartQA | 72,9 |
| TextVQA | 71,4 |
| DocVQA | 82,4 |
| OCRBench | 76,2 |

Agregados por categoria:

| Categoria | Resultado |
|---|---:|
| General | 39,9 |
| Math | 26,4 |
| OCR | 75,7 |
| All | 49,8 |

No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,2 GB solo para pesos, mas memoria de activaciones y cache KV. El autor advierte que la inferencia multi-rama incrementa el computo y la memoria de activaciones y cache KV aunque los parametros del backbone se compartan.
- VRAM practica estimada: entre 6 y 10 GB en BF16 dependiendo de la resolucion de imagen y la longitud de contexto (estimacion, no dato publicado).
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para BF16; A100 o H100 para lotes grandes o evaluacion a escala.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: el autor documenta un script de chat en el repositorio GitHub con PyTorch 2.6 y Transformers 4.55.0. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParVL-1B-Pv2-Pl1 | 1,07B | No disponible | Multimodal con 2 ramas visuales paralelas | Apache-2.0 | Hugging Face |
| InternVL3_5-1B-Pretrained (base) | ~1B | No disponible | Multimodal estandar de una rama | No disponible en la informacion | Hugging Face |
| Otros modelos ~1B multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion cuantitativa de rendimiento frente al modelo base u otras alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede alucinar y heredar sesgos del modelo base y de los datos de SFT.
- Puede producir respuestas inseguras o incorrectas; no ha sido validado para toma de decisiones de alto riesgo.
- La inferencia multi-rama aumenta el computo y la memoria de activaciones y cache KV aunque los parametros se compartan.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- La longitud de contexto no esta documentada, lo que dificulta planificar cargas con entradas largas.
- El checkpoint corresponde a un paso intermedio de entrenamiento (paso 7000, epoca 0,7801), no al final del schedule.
- Los datos de entrenamiento no se incluyen en el paquete.
- Aunque la licencia es Apache-2.0, el modelo deriva de InternVL3_5-1B-Pretrained e incluye componentes de Qwen3; conviene revisar el archivo LICENSE y las condiciones de los modelos upstream antes de uso comercial.
- El proyecto es experimental y con muy baja adopcion (0 descargas, 0 likes en el momento de la consulta), por lo que no hay validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YangYangGirl/ParVL-1B-Pv2-Pl1
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-1B-Pretrained
- Repositorio del proyecto ParVL: https://github.com/YangYangGirl/ParVL
- Logs de entrenamiento del checkpoint: https://github.com/YangYangGirl/ParVL/tree/main/training_logs/ParVL-1B-Pv2-Pl1/
- VLMEvalKit: https://github.com/open-compass/VLMEvalKit
- Paper de ParVL: no disponible como enlace directo en la informacion proporcionada
- Demo: no disponible
