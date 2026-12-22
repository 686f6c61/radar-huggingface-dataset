# palgin/Matilda-Quokka-1-40B-Heretic-ARA-Refine-INT8

## Resumen

Matilda-Quokka-1-40B-Heretic-ARA-Refine-INT8 es una cuantizacion a INT8 del checkpoint fusionado en FP16 Matilda-Quokka-1-40B-Heretic-ARA-Refine, derivado a su vez del modelo Quokka-1-40B de Maincode. Lo publica el usuario palgin (palginpav) y esta pensado para reducir el espacio en disco del checkpoint original manteniendo practicamente intactas las capacidades del modelo base. El pipeline declarado es image-text-to-text, por lo que el modelo combina un decodificador de lenguaje con una torre de vision.

La cuantizacion afecta a 600 proyecciones del decodificador, que pasan a INT8 simetrico con una escala FP16 cada 16 pesos; embeddings, cabeza de lenguaje y torre de vision permanecen en FP16, y el modulo relay se mantiene en FP32. El resultado ocupa 47,24 GB en safetensors, un 40,3 % menos que el checkpoint FP16, con una media de 9,55 bits por parametro incluyendo escalas y tensores retenidos. Segun las pruebas del autor, la perplexidad en WikiText-2 apenas cambia (10,3092 en FP16 frente a 10,3141 en INT8) y las respuestas coinciden en una muestra de 785 preguntas.

El modelo hereda de su base las modificaciones Heretic y ARA-Refine, orientadas a reducir el comportamiento de rechazo, lo que lo hace relevante para quienes necesitan un modelo conversacional con menos negativas, pero tambien implica riesgos de seguridad que conviene evaluar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con torre de vision y modulo relay (detalles no disponibles) |
| Parametros totales | 40B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 simetrico (600 proyecciones del decodificador, escala FP16 por cada 16 pesos); embeddings, lm_head y torre de vision en FP16; relay en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 47,24 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo fusionado FP16 Matilda-Quokka-1-40B-Heretic-ARA-Refine. La cuantizacion se aplico a 600 proyecciones del decodificador con INT8 simetrico y una escala FP16 por cada grupo de 16 pesos. El proceso de calibracion utilizo 32.768 tokens. Para las proyecciones se empleo GPTQ con una matriz de Gram de activaciones completa amortiguada y redondeo compensado en bloques de 128 columnas; ademas, sobre 4.096 tokens de calibracion reservados, cada fila de salida conservo el ajuste mejor entre GPTQ y una alternativa diagonal ponderada por activaciones.

Los embeddings, la cabeza de lenguaje y la torre de vision se mantienen en FP16, y el modulo relay en FP32. Incluyendo escalas y tensores retenidos, el almacenamiento medio es de 9,55 bits por parametro. El modelo base incorpora las modificaciones Heretic (reduccion de rechazos) y ARA-Refine, una extension de Heretic documentada en el repositorio del autor. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo original, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles (las pruebas del autor se limitan a tareas cortas en ingles).
- Procesamiento de imagenes y texto (pipeline image-text-to-text), con torre de vision en FP16.
- Razonamiento de un solo token en evaluacion greedy; el razonamiento extendido no ha sido probado segun el autor.
- Generacion de codigo: no evaluada en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Asistente conversacional en ingles con menor tasa de rechazos: el modelo hereda las modificaciones Heretic, que reducen las negativas del modelo base, por lo que puede gestionar conversaciones donde el modelo original rechazaria peticiones legitimas. Requiere revision de seguridad previa.
- Clasificacion y descripcion de imagenes: al ser un modelo image-text-to-text con torre de vision, puede recibir imagenes y generar descripciones o respuestas sobre ellas; la torre permanece en FP16, por lo que no pierde precision por la cuantizacion.
- Despliegue en infraestructura con VRAM limitada en disco: el checkpoint ocupa 47,24 GB frente a los ~79 GB del FP16, lo que facilita el almacenamiento y la distribucion en entornos con GPUs de 32 GB como las V100 usadas por el autor.
- Evaluacion comparativa de tecnicas de cuantizacion: el modelo publica metricas emparejadas frente al FP16 (perplexidad, KL de siguiente token), lo que lo convierte en un caso de estudio para investigar el impacto de INT8 con GPTQ en modelos de 40B.
- Fine-tuning o adaptacion ligera sobre un checkpoint cuantizado: al cargarse con compressed-tensors en Transformers, puede servir como base para experimentos que necesiten menor huella de almacenamiento, siempre que se acepte la expansion a FP16 en memoria.
- Investigacion sobre alineacion y rechazo: las modificaciones Heretic y ARA-Refine permiten estudiar el comportamiento de rechazo en modelos cuantizados, con la metrica de coincidencias de marcadores de rechazo (1/100 en ambos checkpoints).

## Benchmarks y rendimiento

| Metrica | ARA-Refine FP16 | INT8 |
|---|---:|---:|
| Respuestas correctas en 785 preguntas muestreadas | 709 | 709 |
| Perplexidad WikiText-2 raw | 10,3092 | 10,3141 |
| KL medio de siguiente token frente a FP16 en 4.080 posiciones | 0 | 0,000176 |
| KL medio de primer token frente a FP16 en 160 prompts retenidos | 0 | 0,0000391 |
| Coincidencias de marcadores de rechazo Heretic | 1/100 | 1/100 |

Ademas, en texto conectado, 4.066 de 4.080 predicciones top coincidieron entre ambos checkpoints. El autor indica que estas pruebas cubren tareas cortas en ingles; el razonamiento extendido, la generacion de codigo y la vision no han sido evaluadas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la ruta de carga con compressed-tensors expande los pesos a FP16 y necesita aproximadamente 79 GB de memoria mas el overhead de ejecucion; los ahorros de almacenamiento no se traducen directamente en ahorros de VRAM.
- GPUs recomendadas: el autor probo el modelo en cuatro V100 de 32 GB con un device_map manual que reparte las 96 capas entre las cuatro GPUs.
- Cabe en GPU de consumo: no disponible; con 79 GB de memoria necesaria, no cabe en una GPU consumer individual.
- Opciones de despliegue: Transformers con el loader compressed-tensors (probado con Transformers 5.18.0, compressed-tensors 0.20.1, Accelerate 1.15.0 y PyTorch 2.14.1). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Matilda-Quokka-1-40B-Heretic-ARA-Refine-INT8 | 40B (no verificado) | no disponible | safetensors INT8 (47,24 GB) | Apache 2.0 | Cuantizacion del checkpoint FP16; misma precision en 785 preguntas |
| Matilda-Quokka-1-40B-Heretic-ARA-Refine | 40B (no verificado) | no disponible | safetensors FP16 (~79 GB) | Apache 2.0 | Checkpoint base sin cuantizar; requiere ~79 GB de memoria |
| Maincode Matilda-Quokka-1-40B | 40B (no verificado) | no disponible | no disponible | no disponible | Modelo original de Maincode; sin modificaciones Heretic |

No se dispone de datos de benchmarks estandar ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base tiene comportamiento de rechazo reducido y puede producir respuestas inseguras; el autor lo advierte explicitamente.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Las pruebas de calidad se limitan a tareas cortas en ingles; el razonamiento extendido, la generacion de codigo y la vision no estan evaluadas.
- Idiomas soportados no disponibles; no hay evidencia de capacidades multilingues.
- La carga con compressed-tensors expande los pesos a FP16, por lo que el requisito real de memoria (~79 GB) es muy superior al tamano en disco (47,24 GB).
- El modelo requiere trust_remote_code y codigo Python personalizado; el autor recomienda revisar los archivos antes de habilitarlo.
- Licencia Apache 2.0: permite uso comercial, pero las modificaciones Heretic pueden tener implicaciones de seguridad que conviene revisar.
- No hay datos sobre longitud de contexto, por lo que no se puede garantizar el comportamiento en conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/palgin/Matilda-Quokka-1-40B-Heretic-ARA-Refine-INT8
- Modelo base: https://huggingface.co/palgin/Matilda-Quokka-1-40B-Heretic-ARA-Refine
- Modelo Quokka original de Maincode: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Documentacion ARA-Refine: https://github.com/palginpav/heretic/blob/master/docs/ara-refine.md
- Perfil del autor: https://github.com/palginpav
