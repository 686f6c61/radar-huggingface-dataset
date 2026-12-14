# VeroLM/NoTokenLM-Gen-5.5

## Resumen

NoTokenLM-Gen-5.5 es un modelo de lenguaje base desarrollado por VeroLM que prescinde por completo del tokenizador: trabaja directamente sobre bytes UTF-8, de modo que la entrada y la salida son secuencias de bytes sin vocabulario ni BPE intermedio. Para evitar el coste de un forward completo por cada byte, agrupa los bytes en parches de longitud variable (unos 6 bytes de media, máximo 16) y ejecuta el tronco principal una sola vez por parche, lo que reduce de forma notable el coste computacional de la generación.

Con 168,9 millones de parametros totales (incluida una tabla de embeddings hasheados de n-gramas de 19,9 M y un patcher de entropia congelado de 4,5 M), el modelo se entreno sobre aproximadamente 100.000 millones de bytes de texto con predominio del ingles, mas matematicas, codigo y frances. Su ventana de contexto es de 4.096 bytes, correspondiente a la ventana de entrenamiento.

Es relevante ahora porque explora una via alternativa a la tokenizacion clasica (modelos libres de tokenizador) combinando un tronco hibrido RWKV-7 con atencion con compuerta, segmentacion por entropia y un mecanismo de copia basado en automata de sufijos (ROSA). Se distribuye como modelo base, sin ajuste por instrucciones, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida byte-level sin tokenizador: encoder local convolucional, patching por entropia, tronco de 20 capas (5 x [RWKV-7, atencion con compuerta, RWKV-7, RWKV-7]) con d=768 y SwiGLU, decoder local con 4 bloques de atencion ventaneada |
| Parametros totales | 168,9 M (incluye tabla de embeddings hasheados de 19,9 M y patcher de entropia congelado de 4,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 bytes |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; la model card recomienda ejecutar en float32) |
| Idiomas soportados | Ingles y frances (entrenamiento con predominio del ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32, pesos EMA); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo procesa bytes crudos (0..255, con el byte 0 como fin de documento) y los enriquece con embeddings hasheados de n-gramas de orden 3 a 8 y caracteristicas de coincidencia de sufijos ROSA. Un encoder local (dos convoluciones y atencion ventaneada, d=256) produce representaciones por byte; un patcher de entropia congelado, basado en un pequeno modelo convolucional causal de bytes, abre un nuevo parche cuando la entropia predicha supera un umbral calibrado almacenado en `config.json`. Como las fronteras solo dependen de bytes ya vistos, son reproducibles en generacion.

El tronco opera sobre parches (d=768) con cinco bloques compuestos por capas RWKV-7 con residual de valor y una capa de atencion con compuerta, QK-norm y sin posiciones (NoPE). Solo los parches cerrados pasan del tronco al decoder, lo que permite cachear el estado del tronco y avanzarlo un paso por parche, abaratando la generacion. El decoder local (4 bloques de atencion ventaneada, d=256) emite logits de siguiente byte. El entrenamiento uso unos 100.000 millones de bytes con mezcla de texto en ingles, matematicas, codigo y frances; la model card no detalla si hubo RLHF o DPO (es un modelo base). Entre las innovaciones destacan el patching por entropia, ROSA (automata de sufijos en linea que alimenta el siguiente byte predicho y la longitud de coincidencia, con un pequeno refuerzo de logits a modo de mecanismo de copia) y DeepEmbed (escalado por byte de las activaciones de la FFN local).

## Capacidades

- Generacion de texto continuando una entrada dada (modelo base, no ajustado a instrucciones).
- Razonamiento y conocimiento general derivados del entrenamiento en texto en ingles con mezcla de matematicas y codigo.
- Generacion de codigo y contenido matematico dentro de la mezcla de entrenamiento.
- Manejo nativo de texto multilingue a nivel de bytes, con soporte efectivo de ingles y frances; al no haber vocabulario, no hay problemas de tokens fuera de vocabulario.
- Generacion controlada mediante `temperature`, `top_k`, `top_p`, muestreo greedy (`do_sample=False`), semilla y parada en fin de documento (`stop_at_eod`).
- Mecanismo de copia ROSA que favorece la reproduccion de secuencias ya vistas en el contexto.
- No dispone de tool calling, function calling, modo thinking, vision ni audio segun la informacion disponible.

## Casos de uso

- Generacion de texto creativo y continuacion de documentos: el modelo continua fragmentos de texto de forma coherente a nivel local, adecuado para prototipos de escritura asistida con prompts de hasta 4.096 bytes.
- Investigacion en modelos libres de tokenizador: sirve como referencia reproducible para estudiar segmentacion por entropia, embeddings de n-gramas y mecanismos de copia con ROSA.
- Procesamiento de texto multilingue a nivel de bytes: al operar sobre UTF-8 crudo, puede manejar alfabetos y simbolos sin depender de un vocabulario predefinido, util para experimentos con idiomas poco representados.
- Generacion de codigo en entornos de investigacion: la mezcla de entrenamiento incluye codigo, lo que permite experimentar con completado de fragmentos en cuadernos y pipelines de prueba, no en produccion critica.
- Educacion y demostraciones: su tamano (168,9 M) y su licencia Apache-2.0 permiten desplegarlo en cuadernos Colab/Kaggle/Jupyter para ilustrar arquitecturas hibridas RWKV y modelos byte-level.
- Experimentos de eficiencia en inferencia: el esquema de cache por parches y el tronco ejecutado una vez por parche lo hacen util para medir el ahorro frente a modelos byte-por-byte.
- Analisis de robustez frente a errores de codificacion: al trabajar con bytes, permite estudiar el comportamiento ante caracteres multibyte cortados (la model card recomienda decodificar con `errors="replace"`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a una seccion de evaluacion, pero no se incluyen cifras numericas de MMLU, HumanEval, GSM8K ni similares en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: al tratarse de 168,9 M de parametros en fp32, los pesos ocupan aproximadamente 0,68 GB; con estados de cache y activaciones, la inferencia cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para pruebas.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: la model card solo documenta el uso con `transformers` (version 4.46 y 5.23 probadas) y `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la naturaleza byte-level con codigo personalizado hace improbable su soporte directo en esos motores.
- Latencia y throughput: no disponibles; la model card solo indica que la generacion es barata porque el tronco se ejecuta una vez por parche (media de 6 bytes) con estado cacheado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (byte-level sin tokenizador) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue ordenes ni mantiene formatos de conversacion de forma fiable.
- Ventana de contexto limitada a 4.096 bytes, muy inferior a la de modelos transformer contemporaneos.
- Soporte idiomatico efectivo limitado a ingles y frances; el resto de idiomas no esta garantizado pese al procesamiento byte-level.
- Riesgo de alucinacion y de incoherencia en generaciones largas, como muestran los ejemplos de la model card (textos que derivan y repiten frases).
- Posible corte de caracteres multibyte al final de una generacion; es necesario decodificar con `errors="replace"`.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de usarlo en produccion.
- Recomendado ejecutar en float32; no se documentan cuantizaciones ni su impacto en calidad.
- Licencia Apache-2.0 permite uso comercial, pero al ser un modelo base sin evaluacion publicada de sesgos, no se recomienda su despliegue en produccion sin evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VeroLM/NoTokenLM-Gen-5.5
- Checkpoint de preentrenamiento intermedio: https://huggingface.co/VeroLM/NoTokenLM-Gen-5.5-Preview
- Cuaderno interactivo (Colab/Kaggle/Jupyter): https://huggingface.co/VeroLM/NoTokenLM-Gen-5.5/blob/main/notebook.ipynb
- Imagen de portada: https://huggingface.co/VeroLM/NoTokenLM-Gen-5.5/resolve/main/5-5.png
