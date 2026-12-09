# vantbhp/VME-LTF-Large-1.1

## Resumen

VME-LTF-Large-1.1 es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por el usuario independiente vantbhp, orientado al razonamiento educativo y de olimpiadas en vietnamita. Se construye como un ajuste fino del modelo denso de 24.000 millones de parametros `mistralai/Magistral-Small-2509` de Mistral AI, sobre el que se introduce una arquitectura de transformer con bucle (looped transformer) que repite un nucleo compartido para aumentar la profundidad efectiva sin incrementar el numero de parametros.

La innovacion principal es el esquema de profundidad recurrente en tiempo de inferencia: la red se organiza en un preludio de 10 capas, un nucleo compartido de 20 capas que se aplica en dos pasadas y una coda de 10 capas, lo que da 60 capas efectivas en modo de dos pasadas. El modelo conserva las capacidades multimodales y de razonamiento del modelo base, pero las especializa mediante un protocolo de post-entrenamiento en tres etapas (SFT multimodal, GRPO/RLVR contrastivo y Core-RPO en politica) sobre un dataset de matematicas y razonamiento verificado.

Es relevante porque combina tres elementos poco habituales en un mismo artefacto: profundidad recurrente en un modelo denso de 24B, un pipeline de RL verificable para matematicas y una publicacion de pesos GGUF especificos para el bucle en llama.cpp. La licencia es Apache-2.0 pura, lo que facilita su uso comercial, aunque el modelo esta claramente orientado al vietnamita y su ecosistema de validacion es todavia muy reducido (cero descargas y cero likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con bucle (looped transformer): preludio 10 capas + nucleo compartido 20 capas x 2 pasadas + coda 10 capas = 60 capas efectivas |
| Parametros totales | 24.011.361.280 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M-Looped, Q5_K_M-Looped, Q6_K-Looped (repo separado); safetensors en el repo principal |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en `vantbhp/VME-LTF-Large-1.1-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de Magister-Small-2509, un transformer denso multimodal de Mistral AI, y lo reestructura como un transformer con bucle. La red se divide en tres bloques: un preludio de 10 capas, un nucleo de 20 capas que se ejecuta dos veces compartiendo pesos y una coda de 10 capas. En modo de dos pasadas la profundidad efectiva es de 60 capas, mientras que el numero de parametros se mantiene en 24B. El autor reporta un parametro de mezcla aprendido `loop_alpha = -0.006109` y una normalizacion propia denominada VMERMSNorm con dimension oculta de 5120. Esta formulacion permite aumentar la capacidad de computo por token en inferencia sin crecer en parametros, un patron similar al de las tecnicas de profundidad recurrente de la literatura reciente.

El post-entrenamiento se estructura en tres etapas sobre el mismo dataset y calendario que otros modelos de la familia VME (VME-1.1 y VME-A3B-Large-1.1): primero un SFT multimodal con normalizacion por muestra de 1.200 pasos; despues un GRPO/RLVR contrastivo multi-entorno de 150 pasos con 128 pares de replay de matematicas verificados en politica; y finalmente un Core-RPO en politica de 220 pasos con `rpo_alpha=0.75`, un 28% de replay de la etapa 2 y unas metricas reportadas de `reward_accuracy=1.000` y `reward_margin=5.94`. El autor declara paridad verificada con CUDA Blackwell en la version GGUF, con una diferencia maxima de log-probabilidad de 0.0 y una perplejidad vietnamita en dos pasadas que baja de 3.5335 a 3.5270, sin filtraciones de caracteres CJK.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entradas de imagen y texto y produce respuestas textuales, heredando la torre visual del modelo base.
- Razonamiento matematico especializado: el post-entrenamiento con RLVR y replay de pares verificados apunta explicitamente a problemas de olimpiadas y matematicas escolares.
- Modo de razonamiento: el modelo base Magister incorpora capacidades de razonamiento extendido; la model card no detalla el uso de etiquetas think en esta variante.
- Soporte de tool calling y function calling: heredado del modelo base, aunque no se documenta explicitamente en la model card.
- Capacidades de agente y razonamiento multi-paso: previsible por la herencia del modelo base, sin validacion publicada en esta variante.
- Multilingue limitado: vietnamita e ingles declarados; no se garantiza un rendimiento solido en castellano.
- Profundidad recurrente configurable: el modo de dos pasadas (60 capas efectivas) es una capacidad de inferencia que puede ajustarse segun el presupuesto de computo.

## Casos de uso

- Tutoria de matematicas en vietnamita: el modelo puede resolver y explicar paso a paso problemas de olimpiadas y de curriculum escolar, aprovechando el entrenamiento con recompensas verificables sobre pares de soluciones correctas.
- Correccion automatica de ejercicios con imagen: al ser imagen-texto-a-texto, permite subir una foto de un examen manuscrito o impreso y obtener la resolucion y la justificacion en vietnamita.
- Generacion de material educativo: produccion de problemas resueltos, pistas graduadas y explicaciones para plataformas de aprendizaje, con el ingles como idioma secundario para versiones bilingues.
- Asistente de estudio con razonamiento multi-paso: conversaciones de varias vueltas donde el modelo descompone un problema, verifica resultados intermedios y justifica el resultado final.
- Evaluacion comparativa de tecnicas de profundidad recurrente: util como caso de estudio para investigadores que quieran medir el efecto del bucle en calidad frente a coste computacional, gracias a la publicacion de pesos GGUF especificos.
- Despliegue en local con llama.cpp: las cuantizaciones Q4_K_M, Q5_K_M y Q6_K con soporte de bucle permiten ejecutar el modelo en estaciones de trabajo sin GPU de datacenter, con paridad numerica declarada frente a la version de referencia.
- Prototipado de pipelines multimodales en vietnamita: integracion en aplicaciones de OCR educativo, resumen de apuntes o generacion de cuestionarios a partir de imagenes de libros de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de entrenamiento (`reward_accuracy=1.000`, `reward_margin=5.94`), una perplejidad vietnamita en dos pasadas de 3.5270 y una diferencia maxima de log-probabilidad de 0.0 en la verificacion GGUF frente a la referencia, sin comparaciones con MMLU, GSM8K, HumanEval ni otros conjuntos estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16 los 24B parametros requieren aproximadamente 48 GB de VRAM; en Q6_K alrededor de 20-22 GB; en Q5_K_M en torno a 17-19 GB; en Q4_K_M aproximadamente 14-16 GB, mas el coste de la cache KV y del codificador visual.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para BF16; A6000 48 GB, RTX 4090 24 GB o RTX 5090 para cuantizaciones Q4/Q5.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o Q5_K_M, y en GPUs de 16 GB solo con cuantizaciones mas agresivas no publicadas.
- Opciones de despliegue: transformers para safetensors; llama.cpp con los GGUF Looped publicados; vLLM y TGI no estan confirmados para esta arquitectura con bucle.
- Latencia y throughput: no disponibles. El modo de dos pasadas duplica el coste de computo del nucleo respecto a una pasada simple, por lo que la latencia por token sera superior a la de un transformer denso equivalente de 24B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VME-LTF-Large-1.1 | 24B | no disponible | Looped transformer denso | Apache-2.0 | Hugging Face (repo propio y GGUF) |
| mistralai/Magistral-Small-2509 | 24B (estimado por herencia) | no disponible | Transformer denso multimodal | Apache-2.0 | Hugging Face |
| Mistral Small 3.x | 24B | 32K-128K segun version | Transformer denso | Apache-2.0 | Hugging Face |
| Qwen2.5-VL-7B / 32B | 7B / 32B | 32K-128K segun version | Transformer denso multimodal | Apache-2.0 (mayoria de variantes) | Hugging Face |

La comparacion directa con benchmarks no es posible porque el autor no publica resultados. Frente al modelo base, la diferencia principal es la profundidad recurrente y el post-entrenamiento orientado a matematicas en vietnamita; frente a alternativas como Qwen2.5-VL, la ventaja declarada es la licencia Apache-2.0 pura y el soporte nativo de llama.cpp con bucle, mientras que la desventaja es la ausencia de evaluacion publica y un ecosistema practicamente inexistente.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicos: no hay evidencia independiente de que el bucle mejore al modelo base en tareas estandar.
- Ecosistema minimo: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Sesgo linguistico: el entrenamiento esta centrado en vietnamita e ingles; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Riesgo de alucinacion: como todo modelo de razonamiento matematico, puede producir cadenas de pasos plausibles con resultados incorrectos, especialmente fuera del dominio de entrenamiento.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones o documentos largos.
- Dependencia de una arquitectura no estandar: el bucle requiere soporte especifico en el runtime; vLLM, TGI y otras herramientas pueden no funcionar sin adaptaciones.
- Coste computacional oculto: el modo de dos pasadas duplica el computo del nucleo, por lo que el throughput real puede ser inferior al de un denso de 24B convencional.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias ni soporte.
- Fecha de creacion futura en los metadatos (2026-12-09): conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vantbhp/VME-LTF-Large-1.1
- GGUF Looped: https://huggingface.co/vantbhp/VME-LTF-Large-1.1-GGUF
- Modelo base: https://huggingface.co/mistralai/Magistral-Small-2509
