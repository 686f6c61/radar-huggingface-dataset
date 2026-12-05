# Tomd7/Ergo-1.0-Compact-GGUF

## Resumen

Ergo-1.0-Compact-GGUF es una release cuantizada y podada de forma no uniforme del modelo Amazon-FMR/Ergo, un transformer Mixture-of-Experts de 64 capas y 256 expertos enrutados por capa. La publica el usuario independiente Tomd7 (repositorio ergo-compact-lab) como derivado de los pesos abiertos de Amazon, y su objetivo es hacer desplegable en un solo nodo un modelo que en BF16 ocupa 2,2 TB. El resultado es un GGUF de 207,50 GB, aproximadamente 10,68 veces mas pequeno que el original.

La receta combina poda secuencial REAP con ponderacion por rareza de tokens, asignacion de entropia de enrutamiento SPARE y cuantizacion de precision mixta: Q8_0 para embeddings, atencion y capa densa, Q4_K para expertos compartidos, y IQ2_XXS/Q2_K para los expertos enrutados de las 63 capas MoE. El autor reporta una retencion de capacidad del 90,2 % frente al BF16 en 364 tareas de benchmarks publicos, con una caida media de 8,8 puntos porcentuales.

Es relevante porque demuestra que un MoE de escala frontier puede comprimirse mas de un orden de magnitud manteniendo la mayoria de su rendimiento, y porque apunta explicitamente a hardware de una sola maquina (96 GB de VRAM mas 176 GB de RAM, o 256 GB de memoria unificada). La licencia, sin embargo, es la Amazon Ergo Open-Weights License, no una licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (64 capas, 256 expertos enrutados por capa MoE, expertos compartidos) |
| Parametros totales | No disponible (el modelo base BF16 ocupa 2.215,67 GB; el derivado GGUF pesa 207,50 GB) |
| Parametros activos | No disponible (topologia MoE con 256 expertos enrutados por capa) |
| Longitud de contexto | No disponible (evaluado con NIAH a 1.650 y 3.212 tokens) |
| Tipos de cuantizacion | Precision mixta: Q8_0 (embeddings, output, atencion, capa densa), Q4_K (expertos compartidos), IQ2_XXS (expertos enrutados up; down en L5-L60), Q2_K (down en L1-L4 y L61-L63), F32/BF16 sin cuantizar (routers, norms, escalas residuales) |
| Idiomas soportados | No disponible (la model card menciona pruebas en italiano e ingles) |
| Licencia | Amazon Ergo Open-Weights License (con Acceptable Use Policy) |
| Formato de pesos | GGUF (1.149 tensores, 207.502.737.408 bytes) |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo es un transformer MoE de 64 capas con 256 expertos enrutados por capa y expertos compartidos adicionales, distribuido originalmente en BF16 (2,2 TB). La release Compact no reentrena ni hace fine-tuning: aplica un pipeline de compresion en cuatro fases sobre los pesos originales. La poda de expertos usa REAP secuencial con ponderacion por rareza de tokens, complementada con SPARE para asignar el presupuesto de entropia de enrutamiento entre capas. El resultado conserva 10.552 expertos enrutados en las 63 capas MoE, con una media de 167,5 de los 256 originales por capa.

La cuantizacion es no uniforme y sensible a la funcion de cada tensor. Las capas de borde (L1-L4 y L61-L63) mantienen sus proyecciones down en Q2_K, mientras que las capas intermedias (L5-L60) las bajan a IQ2_XXS, lo que arroja una tasa efectiva de aproximadamente 1,6-2,0 bits por peso en los expertos enrutados. Los routers se mantienen en BF16 y las probabilidades de experto en F32 para preservar la estabilidad del enrutamiento. Todo el codigo de poda, calibracion, ensamblado por streaming en GPU y conversion a GGUF esta publicado en el repositorio ergo-compact-lab. No se documenta en la informacion disponible si el modelo base recibio RLHF o DPO, ni el volumen o composicion de sus datos de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con cierre correcto de las etiquetas think (15/15 en la suite interna).
- Generacion de codigo en Python y C, con ejecucion real en HumanEval (86,6 % pass@1 en el derivado).
- Razonamiento matematico y resolucion de problemas numericos (87,0 % en GSM8K; 15/15 en la suite interna de matematicas, por encima del BF16).
- Salida JSON estricta (10/10 en la suite interna), apta para integracion en pipelines.
- Recuperacion de informacion en contexto largo, verificada con NIAH a 1.650 y 3.212 tokens.
- Capacidad multilingue limitada: respuestas fluidas en italiano segun el autor, aunque la evaluacion automatizada por palabras clave solo pasa 1/5.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en produccion: el modelo resuelve tareas HumanEval con 86,6 % pass@1 y mantiene el 90,5 % del rendimiento del BF16, suficiente para autocompletado, generacion de tests y revision de parches en un servidor unico.
- Razonamiento matematico y verificacion numerica: con 87,0 % en GSM8K y 15/15 en la suite interna de matematicas, encaja en pipelines de resolucion de problemas paso a paso donde la respuesta final debe ser un numero exacto.
- Extraccion estructurada de datos: la puntuacion perfecta en JSON estricto permite usarlo como extractor de entidades o generador de payloads validados por esquema en backends de ingestion.
- Analisis de documentos con contexto medio: la ventana verificada por NIAH (hasta 3.212 tokens) cubre resumen y QA sobre informes, contratos o tickets extensos en un solo paso.
- Despliegue on-premise con requisitos de soberania de datos: al caber en un nodo de 96 GB de VRAM mas 176 GB de RAM, permite ejecutar un MoE de escala frontier sin salida a la nube ni dependencia de APIs externas.
- Investigacion sobre compresion de modelos: el repositorio ergo-compact-lab publica los scripts de poda, calibracion y conversion, lo que lo convierte en banco de pruebas reproducible para estudiar el tradeoff entre tasa de bits y retencion de capacidad.
- Prototipado de asistentes multilingues en italiano: pese a la debil puntuacion en la comprobacion automatica por palabras clave, el autor reporta respuestas fluidas, por lo que sirve para validacion cualitativa antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Evaluacion pareada 1:1 contra Amazon-FMR/Ergo BF16 (2,2 TB) con temperature=0.0 y decodificacion sin perdida, sobre 364 tareas de benchmarks publicos:

| Benchmark | Tareas | Ergo BF16 | Ergo-1.0-Compact | Delta | Retencion | Acuerdo |
|---|---:|---:|---:|---:|---:|---:|
| HumanEval (pass@1) | 164 | 95,7 % | 86,6 % | -9,1 pp | 90,5 % | 88,4 % |
| GSM8K (match exacto) | 100 | 95,0 % | 87,0 % | -8,0 pp | 91,6 % | 88,0 % |
| MMLU-Pro (10 opciones) | 100 | 76,0 % | 67,0 % | -9,0 pp | 88,2 % | 85,0 % |
| Total estandar | 364 | 90,1 % | 81,3 % | -8,8 pp | 90,2 % | 87,4 % |

Suite interna de QA (52 tareas, think mode por defecto, max 2.048 tokens):

| Categoria | Ergo BF16 | Candidato G | Compact H-v2 |
|---|---:|---:|---:|
| Matematicas | 14/15 (93,3 %) | 12/15 (80,0 %) | 15/15 (100,0 %) |
| Codigo (Python + C) | 19/20 (95,0 %) | 18/20 (90,0 %) | 18/20 (90,0 %) |
| Cierre de think | 15/15 (100,0 %) | 15/15 (100,0 %) | 15/15 (100,0 %) |
| JSON estricto | 10/10 (100,0 %) | 10/10 (100,0 %) | 10/10 (100,0 %) |
| NIAH (1.650 y 3.212 tok) | 2/2 (100,0 %) | 2/2 (100,0 %) | 2/2 (100,0 %) |
| Italiano (keywords) | 2/5 (40,0 %) | 2/5 (40,0 %) | 1/5 (20,0 %) |
| Total automatizado | 47/52 (90,4 %) | 44/52 (84,6 %) | 46/52 (88,5 %) |
| Paridad exacta no italiana vs BF16 | 45/47 (95,7 %) | 42/47 (89,4 %) | 45/47 (95,7 %) |

El autor documenta el analisis de errores de HumanEval: de las 17 perdidas pareadas, 5 se debieron a que el razonamiento en etiquetas think agoto el limite de 3.072 tokens antes de emitir el bloque de codigo final, 3 fueron erratas de un solo caracter en puntuacion por IQ2_XXS, y las 9 restantes reflejan degradacion real de razonamiento por la compresion 10,68x.

## Requisitos de hardware

- VRAM estimada: el autor indica un objetivo de 96 GB de VRAM mas 176 GB o mas de RAM en un solo nodo, o bien sistemas con 256 GB de memoria unificada. El fichero GGUF completo ocupa 207,50 GB.
- GPU recomendadas: 1x RTX PRO 6000 Blackwell de 96 GB como referencia explicita del autor; configuraciones multi-GPU de centro de datos (A100, H100) con 96 GB o mas de VRAM agregada y offload a RAM del sistema.
- GPU de consumo: no cabe en ninguna GPU consumer actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB) sin offload masivo a RAM, lo que degradaria severamente el throughput.
- Opciones de despliegue: llama.cpp y sus derivados (formato GGUF nativo); Ollama es viable si soporta el tamano del fichero y el offload configurado. vLLM y TGI no se mencionan en la informacion disponible para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-1.0-Compact (este) | MoE 64 capas, 256 expertos/capa, 207,50 GB en GGUF | No disponible | 81,3 % en total estandar; 86,6 % HumanEval | Amazon Ergo Open-Weights License | Hugging Face, 0 descargas |
| Amazon-FMR/Ergo BF16 | MoE 64 capas, 256 expertos/capa, 2.215,67 GB | No disponible | 90,1 % en total estandar; 95,7 % HumanEval | Amazon Ergo Open-Weights License | Hugging Face |
| antirez/ergo-gguf | Derivado GGUF del mismo base, 368,14 GB | No disponible | No disponible | No disponible | Hugging Face |
| Candidato G (variante intermedia del mismo pipeline) | 207,52 GB | No disponible | 84,6 % en suite interna; 44/52 | No disponible | Referenciado en la model card |

## Limitaciones y advertencias

- Perdida de calidad medible: 8,8 puntos porcentuales de media en benchmarks publicos y 9,1 pp en HumanEval respecto al BF16. No es un sustituto equivalente del modelo original.
- Erratas de tokenizacion: la cuantizacion IQ2_XXS introduce errores de un solo caracter en puntuacion dentro de codigo generado, documentados en 3 de las 17 perdidas de HumanEval.
- Razonamiento truncado: el modo thinking puede consumir el presupuesto de generacion antes de emitir la respuesta final; el autor lo observo en 5 de 17 fallos con un limite de 3.072 tokens. En produccion conviene ampliar max_tokens o desactivar el modo thinking.
- Multilingue debil: solo 1/5 en la comprobacion automatica de italiano, aunque el autor atribuye el fallo a coincidencia literal de palabras clave. No hay datos de otros idiomas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la compresion agresiva puede amplificarlo en dominios de cola larga, aunque no se cuantifica en la model card.
- Restricciones de licencia: la Amazon Ergo Open-Weights License con su Acceptable Use Policy condiciona el uso comercial y la redistribucion. Es obligatorio revisar los terminos antes de desplegar en produccion; no es una licencia permisiva tipo Apache o MIT.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia. No hay evidencia de validacion independiente de los resultados reportados por el autor.
- Contexto no especificado: la model card no declara la longitud maxima de contexto del modelo base, solo pruebas NIAH hasta 3.212 tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tomd7/Ergo-1.0-Compact-GGUF
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Repositorio de codigo de compresion: https://github.com/tedin7/ergo-compact-lab
- Derivado GGUF alternativo citado: https://huggingface.co/antirez/ergo-gguf
