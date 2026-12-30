# wangchong123321/HARP-Math-Granite-3.3-8B-SFT

## Resumen

HARP-Math-Granite-3.3-8B-SFT es un ajuste fino supervisado (SFT) del modelo base ibm-granite/granite-3.3-8b-base, publicado por el usuario wangchong123321 dentro del proyecto HARP-Math. Su objetivo no es el razonamiento matematico general, sino la generacion de problemas de matematicas de bachillerato chino bajo cuatro restricciones simultaneas (conocimiento, dificultad, competencia matematica y categoria de tarea MATH), ademas de la resolucion de esos mismos problemas.

El modelo tiene 8.170.835.968 parametros en bf16 (16,3 GB en el repositorio) y se distribuye como pesos completos ya fusionados, listos para cargar con transformers. El entrenamiento se hizo con LoRA sobre 25.021 ejemplos de formato ShareGPT (12.510 de generacion de problemas y 12.511 de resolucion) con una longitud de corte de 4096 tokens.

Es relevante para quienes construyen pipelines de generacion sintetica de problemas matematicos en chino o necesitan un modelo de 8B con licencia Apache 2.0, despliegue sencillo y un formato de salida estandarizado (enunciado, desarrollo y respuesta cerrados con una marca textual). Su alcance es deliberadamente estrecho: no sustituye a un modelo de matematicas de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Granite 3.3, base ibm-granite/granite-3.3-8b-base) |
| Parametros totales | 8.170.835.968 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens de corte en entrenamiento; el autor recomienda contexto de 8192 en inferencia |
| Tipos de cuantizacion | Pesos publicados en bf16; el entrenamiento uso cuantizacion NF4 de 4 bits. No se publican versiones GGUF ni cuantizaciones precalculadas |
| Idiomas soportados | Chino (zh), segun la model card y los metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos completos fusionados, bf16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Granite 3.3 de IBM, un transformer decoder-only de unos 8.170 millones de parametros. Sobre esa base se aplico un ajuste con LoRA de rango 16 y alpha 32, con adaptadores en q_proj, k_proj, v_proj y o_proj, entrenados con cuantizacion NF4 de 4 bits y fusionados posteriormente en un checkpoint completo en bf16. La optimizacion uso tasa de aprendizaje 1e-5 con planificador coseno, calentamiento del 5 %, una unica epoca, batch por dispositivo de 1 con acumulacion de gradiente de 16 y precision bf16.

Los datos son 25.021 ejemplos mixtos en formato ShareGPT (campo messages): 12.510 de generacion de problemas y 12.511 de resolucion, con un conjunto de validacion de 2.110 ejemplos. La seleccion de preferencias del proyecto se apoyo en una evaluacion en siete dimensiones realizada por un modelo denominado GPT-6.1 Sol, segun la documentacion del autor; existen 1.500 pares de preferencia y las puntuaciones completas de cinco candidatos por condicion se publican en el repositorio de datos asociado. No consta informacion sobre decodificacion especulativa ni otras optimizaciones de atencion en la documentacion disponible.

## Capacidades

- Generacion de problemas de matematicas de bachillerato chino bajo cuatro restricciones explicitas: conocimiento, dificultad, competencia matematica y categoria de tarea MATH.
- Resolucion de problemas matematicos en chino, con salida estructurada en enunciado, desarrollo y respuesta.
- Salida con formato estandarizado: las secciones se cierran con una marca textual de fin de proposito definida por el autor.
- Conversacion multiturno mediante la plantilla de chat de Granite 3, que debe aplicarse explicitamente.
- Generacion de texto en chino en el dominio matematico; no se documenta soporte para otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de bancos de problemas para plataformas de preparacion de examenes en chino: se invoca el modelo indicando conocimiento, dificultad, competencia y categoria MATH, y la salida ya viene separada en enunciado, desarrollo y respuesta.
- Creacion de datos sinteticos de entrenamiento: el modelo puede producir pares problema-solucion en lote para alimentar el ajuste de otros modelos matematicos, con control por dificultad para equilibrar la distribucion del dataset.
- Evaluacion de modelos correctores: como genera problemas con solucion verifiable en formato fijo, sirve para construir conjuntos de prueba en chino para modelos de resolucion matematica.
- Aumento de conjuntos de datos educativos: partiendo de un temario y un nivel de dificultad dados, se generan problemas nuevos sobre el mismo conocimiento para ampliar la cobertura de un corpus existente.
- Clasificacion y calibracion de dificultad en plataformas adaptativas: la restriccion de dificultad explicita permite pedir variantes calibradas de un mismo concepto para distintos perfiles de estudiante.
- Prototipado local en una GPU de consumo: al ser un 8B en bf16, se puede integrar en pipelines de generacion en un entorno propio sin depender de una API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 16,3 GB solo de pesos, mas el margen de la cache KV; en la practica conviene disponer de 20-24 GB.
- VRAM con cuantizacion de 8 bits: del orden de 8-10 GB; en 4 bits, del orden de 5-6 GB. Estas cifras son estimaciones, no estan publicadas por el autor.
- GPU recomendadas: A100 40 GB, H100, L40S o cualquier GPU con 24 GB o mas para bf16 sin cuantizar; RTX 4090 y RTX 3090 son suficientes en bf16 con contexto moderado.
- GPU de consumo: cabe en GPUs de 24 GB en bf16 y en GPUs de 8-12 GB si se cuantiza, aunque el modelo solo se distribuye en bf16 y habria que cuantizarlo uno mismo.
- Opciones de despliegue: transformers con `device_map="auto"` (forma documentada por el autor); tambien son compatibles aceleradores de inferencia estandar sobre safetensors como vLLM o TGI, y llama.cpp u Ollama tras conversion a GGUF. No hay versiones GGUF publicadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Granite-3.3-8B-SFT | 8.17B | 4096 (entrenamiento), 8192 recomendado | Generacion de problemas y resolucion, matematicas de bachillerato en chino | Apache 2.0 | Hugging Face |
| ibm-granite/granite-3.3-8b-base | 8.17B | No disponible en la informacion proporcionada | Modelo base generalista multilingue | Apache 2.0 | Hugging Face |
| Otros modelos matematicos de 7-8B | No disponible | No disponible | Razonamiento matematico general | No disponible | No disponible |

Datos de rendimiento comparativo: no disponible.

## Limitaciones y advertencias

- Dominio restringido: es un modelo de generacion de problemas bajo condiciones para matematicas de bachillerato chino, no un solucionador general; su uso fuera de ese dominio no esta validado.
- Idioma: solo chino. No hay evidencia de comportamiento en castellano y no se debe asumir calidad fuera del chino.
- Ruido en la seleccion de datos: el filtrado de preferencias depende de evaluaciones en siete dimensiones realizadas por un modelo automatico, lo que introduce ruido de juicio segun el propio autor.
- Riesgo de alucinacion: como cualquier modelo generativo de 8B, puede producir enunciados coherentes pero con desarrollo o respuesta incorrectos; los resultados matematicos deben verificarse.
- Contexto: el entrenamiento se corto a 4096 tokens; aunque el autor recomienda 8192 en inferencia, el comportamiento mas alla de la longitud de entrenamiento no esta validado.
- Plantilla de chat: es obligatorio aplicar la plantilla de chat de Granite 3; usarlo sin plantilla degrada la calidad de la salida.
- Parametros de generacion recomendados: temperatura 0,8 y max_new_tokens 4096.
- Licencia: Apache 2.0, permite uso comercial, pero conviene revisar las condiciones de los datos y del modelo base.
- Popularidad muy baja (119 descargas, 0 me gusta) y publicacion reciente: poca validacion externa todavia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Granite-3.3-8B-SFT
- Dataset asociado (1.500 pares de preferencia y puntuaciones en siete dimensiones): https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
