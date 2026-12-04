# nmilian/tiny-pii-redactor-7m

## Resumen

tiny-pii-redactor-7m es un modelo de deteccion de informacion personal identificable (PII) desarrollado por nmilian, derivado del modelo kalyan-ks/ettin-17m-nemotron-pii mediante un proceso de compresion sin entrenamiento (sin pasos de gradiente). El resultado es un modelo de 6.965.418 parametros (6,69 MB en disco) que mantiene un rendimiento cercano al de su referencia sin comprimir (16,89M de parametros, 33 MB) en la tarea de token-classification para deteccion de entidades PII.

El modelo emplea una arquitectura ModernBERT de 7 capas con una cabeza NER, comprimida mediante poda de vocabulario alcanzable, factorizacion de embeddings de bajo rango (K=10240 exactos + R=32 cola SVD) y cuantizacion INT8 por fila, complementada con una regla de decodificacion manual de dos numeros almacenada en config.json. Esta disenado para ejecutarse nativamente en CPU mediante un binario Rust independiente basado en candle, sin necesidad de runtime de Python.

Su relevancia actual reside en la combinacion de tamano minimo, licencia MIT y ejecucion en CPU con latencia baja (~37 ms mediana por documento en un x86-64 de 6 nucleos), lo que lo hace adecuado para pipelines de redaccion de PII en entornos con recursos limitados o requisitos de privacidad estrictos. El modelo solo soporta ingles y esta especializado en la deteccion de 35 entidades PII de alto riesgo (con cobertura extendida a 55 entidades en la variante lossless).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (7 capas) con cabeza de token-classification (NER) |
| Parametros totales | 6.965.418 (variante flagship); 9.056.107 (variante lossless-9m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (limite del harness de evaluacion; no se especifica contexto maximo del modelo) |
| Tipos de cuantizacion | INT8 por fila (flagship y lossless); INT4 grupo-32 en embeddings + INT8 backbone (ultra-5mb); 8-bit |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano en disco | 6,69 MB (flagship); 8,72 MB (lossless-9m); 5,44 MB (ultra-5mb) |
| Tokenizer | BPE compactado (639 KB) |
| Modelo base | kalyan-ks/ettin-17m-nemotron-pii |
| Dataset de entrenamiento/evaluacion | nvidia/Nemotron-PII |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

El modelo parte de ettin-17m-nemotron-pii, un transformer ModernBERT de 7 capas con cabeza NER. La observacion clave del autor es que el 76,3% de los pesos del modelo base (12,89M) residen en los tok_embeddings [50368, 256], mientras que solo 4,00M corresponden a las 7 capas ModernBERT y la cabeza NER. Bajo la pre-tokenizacion de palabras y puntuacion empleada (\w+|[^\w\s], con local_rope_theta = 160000), 30.604 de las 50.368 entradas del vocabulario resultan inalcanzables (todos los tokens con prefijo de espacio Ġ, espacios en blanco, tokens de puntuacion multiple y slots de padding).

La compresion se realizo sin descenso de gradiente ni fine-tuning: poda de las filas inalcanzables y compactacion del DAG de merges BPE (50.009 a 19.405 merges), factorizacion de embeddings de bajo rango (K=10240 exactos + R=32 cola SVD) y cuantizacion post-entrenamiento INT8 por fila. Ademas, se anadio una regla de decodificacion manual de dos numeros almacenada en config.json que se aplica sobre la salida de la red. Las estadisticas de tokens y auditorias se obtuvieron del split train, los candidatos se eligieron sobre una porcion dev de 5.000 documentos y el slice sellado de 20k se uso solo para reportar. El autor documenta explicitamente que el intento inicial de Weight-Space Programming no funciono, por lo que el modelo se renombro de pii-wsp-ettin-7m a tiny-pii-redactor-7m.

## Capacidades

- Deteccion de PII: identificacion de 35 entidades PII de alto riesgo (variante flagship) y hasta 55 entidades (variante lossless-9m) mediante etiquetado token a token.
- Redaccion de texto: la regla de decodificacion eleva el rendimiento a 98,99% de F1 a nivel de caracter en las 35 entidades core.
- Token-classification / NER: tarea principal del pipeline, con etiquetas por token y spans exactos.
- Ejecucion en CPU sin Python: binario Rust basado en candle, con ~37 ms mediana por documento y ~60 ms de arranque en frio.
- Procesamiento por lotes en pipelines: pensado para integrarse en flujos de redaccion automatizada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- Generacion de texto, codigo o matematicas: no disponible (modelo discriminativo de etiquetado, no generativo).

## Casos de uso

- Redaccion de PII en logs de aplicaciones: el modelo puede procesar lineas o documentos de hasta 1024 tokens para enmascarar nombres, correos, telefonos y otras entidades antes de almacenar logs, con latencia de ~37 ms por documento en CPU.
- Anonimizacion previa a entrenamiento de modelos: integrado en pipelines de preprocesado para eliminar PII de corpus de texto en ingles antes de usarlos en fine-tuning, reduciendo riesgo legal y de privacidad.
- Cumplimiento de RGPD en ingesta de datos: ejecucion en CPU dentro del perimetro de la organizacion (sin envio a APIs externas) para detectar y redactar datos personales en documentos entrantes.
- Enmascarado en atencion al cliente: procesamiento de transcripciones o tickets en ingles para redactar datos sensibles antes de que lleguen a sistemas de analitica o agentes humanos.
- Filtrado en pipelines de datos abiertos: deteccion de PII en datasets publicos antes de su publicacion, usando la variante lossless-9m cuando se requiere cobertura de las 55 entidades.
- Despliegue en entornos edge o contenedores: la variante ultra-5mb (5,44 MB) permite incluir redaccion de PII en imagenes Docker minimas o dispositivos con memoria muy limitada (~53 MB de RSS pico para las variantes de 6,93M).
- Preprocesado en herramientas de linea de comandos: el CLI en Rust permite invocar la redaccion como paso de shell en scripts de procesamiento de texto en ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 20.000 documentos sinteticos sellados de nvidia/Nemotron-PII (test[10000:20000] US + test[60000:70000] formato internacional, ambos en ingles; 93.834 spans Core-35 / 170.703 spans All-55). El harness trunca a 1024 tokens; 64 de los 20.000 documentos son mas largos y los spans posteriores al corte cuentan como fallos.

| Variante | Core-35 F1 (por palabra) | Core-35 F1 (regla decod.) | Core-35 Char F1 | All-55 F1 (regla decod.) | Precision (Core-35) | Recall (Core-35) |
|---|---|---|---|---|---|---|
| Flagship Hybrid Q8 (6,93M) | 96,13% | 96,76% | 98,99% | 92,56% | 96,92% | 96,60% |
| Lossless Pruned Q8 (9,06M) | 96,44% | 97,03% | 99,11% | 93,03% | no disponible | no disponible |
| Ultra Q4/Q8 (6,93M) | 94,96% | 95,98% | 98,83% | 91,56% | no disponible | no disponible |
| Referencia ettin-17m (BF16) | 96,50% | 97,08% | 99,11% | 93,15% | no disponible | no disponible |

La metrica oficial del model-index corresponde a la variante flagship Q8: F1 exact-span micro de 96,76%, precision 96,92% y recall 96,60% en las 35 entidades core, y F1 de 92,56% en las 55 entidades. Bajo la misma regla de decodificacion, la variante flagship queda 0,3-0,4 puntos de F1 por debajo de la referencia sin comprimir.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en CPU; en GPU, las variantes de 6,93M ocupan ~53 MB de RSS pico y la lossless-9m ~61 MB (los pesos se expanden a f32 en carga, la cuantizacion reduce la descarga, no la memoria en runtime).
- GPU recomendadas: no disponible; el modelo esta disenado para CPU. Cualquier GPU consumer moderna (p. ej. RTX 4090) puede alojarlo con holgura, pero no se documentan requisitos de GPU.
- Cabe en cualquier CPU x86-64 moderna; el autor reporta ~37 ms mediana por documento en un procesador de 6 nucleos y ~60 ms de arranque en frio.
- Opciones de despliegue: binario Rust standalone basado en candle (sin runtime Python); el repositorio incluye el CLI en Rust. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ~37 ms mediana por documento (6 nucleos x86-64); throughput agregado no disponible.
- Memoria: ~53 MB de RSS pico para las variantes de 6,93M y ~61 MB para lossless-9m.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 Core-35 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-pii-redactor-7m (flagship) | 6,93M | 1024 tokens (harness) | 96,76% | MIT | Hugging Face + GitHub |
| tiny-pii-redactor lossless-9m | 9,06M | 1024 tokens (harness) | 97,03% | MIT | Hugging Face + GitHub |
| kalyan-ks/ettin-17m-nemotron-pii (referencia) | 16,89M | no disponible | 97,08% | no disponible en la informacion | Hugging Face |
| Modelos PII genericos de mayor tamano (p. ej. basados en BERT/RoBERTa) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa se limita a las variantes del propio autor y al modelo base; no se dispone de datos de benchmarks de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta rendimiento en otros idiomas.
- El benchmark es in-distribution: se evalua sobre documentos sinteticos de nvidia/Nemotron-PII, por lo que el rendimiento en texto real puede diferir.
- El harness de evaluacion trunca a 1024 tokens; los documentos mas largos pierden spans posteriores al corte (64 de 20.000 documentos afectados).
- La cobertura completa de 55 entidades solo se alcanza con la variante lossless-9m; la flagship cubre 35 entidades core.
- La cuantizacion reduce el tamano de descarga pero no la memoria en runtime ni la latencia, ya que los pesos se expanden a f32 al cargar.
- Los resultados del model-index estan marcados como no verificados (verified: false).
- Riesgo de alucinacion: al ser un modelo discriminativo de etiquetado, el riesgo se traduce en falsos positivos/negativos en la deteccion de PII, no en generacion de texto.
- Sesgos conocidos: no disponible.
- Licencia MIT: permite uso comercial, pero se recomienda validar el rendimiento en el dominio concreto antes de produccion.
- Dependencia de la regla de decodificacion manual de dos numeros en config.json; omitirla reduce el F1 (p. ej. de 96,76% a 96,13% en la flagship).
- Sin soporte documentado para tool calling, agentes ni generacion; no es adecuado para tareas generativas.

## Enlaces

- Hugging Face: https://huggingface.co/nmilian/tiny-pii-redactor-7m
- Modelo base: https://huggingface.co/kalyan-ks/ettin-17m-nemotron-pii
- Dataset: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Repositorio GitHub (CLI Rust, scripts de compresion, harness): https://github.com/nelsonmilian/tiny-pii-redactor
- Candle (framework Rust): https://github.com/huggingface/candle
- Blog sobre Weight-Space Programming: https://rikiyat.github.io/blog/weight-space-programming/
