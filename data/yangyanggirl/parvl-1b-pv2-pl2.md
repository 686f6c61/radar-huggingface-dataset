# YangYangGirl/ParVL-1B-Pv2-Pl2

## Resumen

ParVL-1B-Pv2-Pl2 es un checkpoint multimodal de tipo vision-lenguaje publicado por YangYangGirl como parte de la suite de asignacion de computo *ParVL* (Parallel Scaling and Expandable Compute Allocation for Multimodal LLMs). Se construye sobre el modelo base OpenGVLab/InternVL3_5-1B-Pretrained y aplica una arquitectura de escalado paralelo: tanto el lado de vision como el de lenguaje reutilizan un backbone compartido a traves de dos flujos de prefijo KV especificos de rama, con agregacion aprendida token a token. La variante Pv=2, Pl=2 indica dos ramas en vision y dos en lenguaje, con longitudes de prefijo KV de 96 y 48 respectivamente.

El modelo tiene 1.080.040.452 parametros totales en BF16 y se distribuye como checkpoint completo, no como adaptador. Su relevancia radica en que explora una via alternativa al escalado tradicional de parametros: aumentar la capacidad efectiva mediante ramas paralelas que comparten pesos, manteniendo el coste de almacenamiento del backbone pero incrementando el computo de inferencia. Esto lo situa como un caso de estudio interesante para investigadores que trabajan en eficiencia de modelos multimodales y en estrategias de asignacion dinamica de computo.

El checkpoint corresponde al paso 7000 (epoca 0.7801) de un SFT de parametros completos de una epoca sobre una submuestra de 1/20 de la coleccion SFT de InternVL3.5, aproximadamente 13B tokens y 4.6M instancias. La licencia es Apache-2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (InternVL) con escalado paralelo ParVL (ramas compartidas con prefijos KV) |
| Parametros totales | 1.080.040.452 |
| Parametros activos | No aplica (no es MoE; el escalado es por ramas paralelas, no por expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint distribuido en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (un unico archivo de 2.160.175.648 bytes, 769 tensores en BF16) |

## Arquitectura y entrenamiento

ParVL parte de InternVL3.5-1B y anade un esquema de escalado paralelo en el que las ramas de vision y lenguaje comparten un backbone comun pero mantienen flujos de prefijo KV independientes. En esta configuracion Pv=2, Pl=2, cada lado dispone de dos ramas con longitudes de prefijo KV de 96 (vision) y 48 (lenguaje), y la salida se combina mediante una MLP de agregacion token a token especifica de cada lado. El resultado es un modelo con 1.080 millones de parametros almacenados pero con un coste de activaciones y cache KV superior al de un modelo denso equivalente, ya que la inferencia debe procesar multiples ramas.

El entrenamiento consistio en un SFT de parametros completos de una epoca sobre aproximadamente el 5% de la coleccion SFT de InternVL3.5, es decir, unos 13B tokens y 4.6M instancias. No se documentan fases de RLHF o DPO en la informacion disponible. El checkpoint liberado es el paso 7000, correspondiente a la epoca 0.7801, y los registros de entrenamiento saneados estan publicados en el repositorio GitHub del proyecto. La model card no detalla innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla del propio mecanismo de ramas paralelas.

## Capacidades

- Generacion de texto e image-text-to-text: descripcion de imagenes, respuesta a preguntas visuales y conversacion multimodal.
- Razonamiento matematico sobre imagenes: resuelve problemas de MathVista y MathVision, aunque con resultados modestos.
- Razonamiento logico visual: evaluado en LogicVista y WeMath.
- Comprension de documentos y OCR: lectura de documentos (DocVQA), graficos (ChartQA) y texto en imagen (TextVQA, OCRBench).
- Soporte multilingue limitado a ingles y chino.
- Capacidad conversacional multi-turno declarada en los tags del modelo.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta modo thinking, vision adicional, audio ni otras modalidades.

## Casos de uso

- Extraccion de texto en imagenes y documentos escaneados: el modelo obtiene 76.0 en OCRBench y 82.5 en DocVQA, por lo que es adecuado para pipelines de digitalizacion de facturas, formularios o tickets donde se necesita transcribir texto con contexto visual.
- Preguntas y respuestas sobre graficos y tablas: con 72.6 en ChartQA, puede emplearse para interpretar informes financieros o dashboards y responder consultas sobre tendencias y valores concretos.
- Asistencia a usuarios sobre capturas de pantalla: al ser conversacional y multimodal, puede gestionar interacciones multi-turno en las que el usuario adjunta imagenes de interfaz y pide ayuda paso a paso.
- Prototipado de investigación en eficiencia multimodal: sirve como banco de pruebas para estudiar el equilibrio entre ramas paralelas, coste de cache KV y calidad, comparandolo con el InternVL3.5-1B base.
- Descripcion automatica de imagenes para accesibilidad: generacion de textos alternativos en catalogos o repositorios de imagenes en ingles o chino.
- Filtrado y moderacion de contenido visual: clasificacion y descripcion de imagenes en flujos de revision, siempre con supervision humana dada la tasa de error del modelo en tareas de razonamiento.
- Educacion asistida: resolucion guiada de problemas matematicos visuales en entornos de baja exigencia, dado su rendimiento de 44.1 en MathVista.

## Benchmarks y rendimiento

Resultados publicados en la model card, obtenidos con VLMEvalKit bajo el protocolo de nueve benchmarks del paper:

| Benchmark | Resultado |
|---|---:|
| MMMU | 41.1 |
| MathVista | 44.1 |
| MathVision | 20.4 |
| LogicVista | 26.8 |
| WeMath | 10.1 |
| ChartQA | 72.6 |
| TextVQA | 71.4 |
| DocVQA | 82.5 |
| OCRBench | 76.0 |

Agregados por categoria:

| Categoria | Resultado |
|---|---:|
| General | 41.1 |
| Math | 25.4 |
| OCR | 75.6 |
| All | 49.4 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,2 GB solo para pesos; con activaciones y cache KV de multiples ramas, el consumo real es superior y no esta cuantificado en la informacion disponible.
- El checkpoint se distribuye unicamente en BF16; no se ofrecen variantes cuantizadas oficiales, por lo que el despliegue en VRAM reducida requeriria cuantizacion manual.
- Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090 en BF16, siempre que el overhead de las ramas paralelas no exceda la memoria disponible.
- GPU de datacenter recomendadas: A100, H100 o L40S para lotes mayores y mayor throughput.
- Opciones de despliegue: la model card referencia un script `scripts/chat.py` del repositorio GitHub con PyTorch 2.6 y Transformers 4.55.0. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y el uso de `custom_code` complica la integracion con servidores de inferencia estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| ParVL-1B-Pv2-Pl2 | 1.080 M | No disponible | Apache-2.0 | Ramas paralelas Pv=2, Pl=2; All 49.4 en protocolo de nueve benchmarks |
| InternVL3.5-1B (base) | ~1B | No disponible en la informacion | Apache-2.0 (heredada) | Modelo base del que deriva ParVL; sin ramas paralelas |
| Otros VLM de ~1B | No disponible | No disponible | No disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

La comparacion cuantitativa frente al InternVL3.5-1B base no esta publicada en la informacion disponible, por lo que no es posible determinar la ganancia neta del escalado ParVL a partir de los datos facilitados.

## Limitaciones y advertencias

- Riesgo de alucinacion: la propia model card advierte de que el modelo puede inventar contenido y producir respuestas incorrectas.
- Sesgos heredados: puede reproducir sesgos del modelo base InternVL3.5-1B y de los datos de SFT.
- No validado para decisiones de alto riesgo: no debe usarse en contextos medicos, legales o financieros sin supervision humana.
- Cobertura idiomatica limitada a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Coste computacional incrementado: aunque los parametros del backbone se comparten, la inferencia multi-rama aumenta el computo y la memoria de activaciones y cache KV.
- Rendimiento debil en matematicas y razonamiento logico: WeMath 10.1, MathVision 20.4 y LogicVista 26.8 indican limitaciones claras en tareas de razonamiento complejo.
- Dependencia de codigo personalizado (`custom_code`): requiere la version de Transformers y el entorno de referencia (PyTorch 2.6, Transformers 4.55.0), lo que puede complicar el despliegue en produccion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo incluye componentes de Qwen3 y deriva de InternVL3.5; conviene revisar el archivo LICENSE y las condiciones de los modelos upstream.
- Sin datos de contexto maximo ni de cuantizacion oficial, lo que limita la planificacion de despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YangYangGirl/ParVL-1B-Pv2-Pl2
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-1B-Pretrained
- Repositorio GitHub de ParVL: https://github.com/YangYangGirl/ParVL
- Registros de entrenamiento del checkpoint: https://github.com/YangYangGirl/ParVL/tree/main/training_logs/ParVL-1B-Pv2-Pl2/
- VLMEvalKit: https://github.com/open-compass/VLMEvalKit
