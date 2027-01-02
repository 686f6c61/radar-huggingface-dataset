# NicholasKin/Nik-120M

## Resumen

Nik-120M (publicado como Nik-120M-base-Preview) es un modelo de lenguaje base de tipo transformer denso, decoder-only, desarrollado por NicholasKin y entrenado desde cero con una pila propia en C++/CUDA. Con 129 millones de parametros, 16 capas, ancho de 768 y una ventana de contexto de 8.192 tokens, esta disenado para investigacion a pequena escala y experimentacion orientada a entornos con recursos limitados, no como asistente en la nube.

El modelo se entrena exclusivamente con prediccion del siguiente token sobre un corpus de aproximadamente 2,48 mil millones de tokens, de los cuales se consumieron 2,40 mil millones en la primera ronda (97.656 actualizaciones). No ha recibido ajuste por instrucciones ni optimizacion de preferencias, por lo que es un checkpoint base en sentido estricto.

Su relevancia actual reside en que demuestra un flujo completo de preentrenamiento reproducible con arquitectura personalizada (GQA, SwiGLU, RMSNorm con QK-Norm, RoPE) y un optimizador propio denominado Argo PEM16, ademas de publicar diagnosticos de perplejidad y pruebas de recuperacion de contexto largo que documentan con honestidad las limitaciones de un modelo de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (16 capas, ancho 768, 12 cabezas de consulta y 4 de KV con GQA, dimension de cabeza 64, SwiGLU de ancho 2048, RMSNorm con QK-Norm, RoPE con theta 10.000, embeddings de entrada y salida compartidos) |
| Parametros totales | 129.002.240 (aproximadamente 129M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | chino (zh) e ingles (en), segun las etiquetas del repositorio |
| Licencia | no disponible |
| Formato de pesos | safetensors en BF16 (aproximadamente 258 MB) |
| Vocabulario | 36.864 tokens |
| Libreria | PyTorch |
| Checkpoint | R1 base final en el paso 97.656, cursor de entrenamiento 2.399.993.856 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso con 16 capas, dimension de modelo 768 y atencion con consultas agrupadas (12 cabezas de consulta y 4 de clave-valor, dimension de cabeza 64). Emplea SwiGLU en el bloque feed-forward con ancho intermedio de 2048, normalizacion RMSNorm con QK-Norm, codificacion posicional rotatoria RoPE con theta 10.000 y embeddings de entrada y salida compartidos, con un vocabulario de 36.864 tokens.

El entrenamiento se realizo por prediccion del siguiente token sobre fragmentos contiguos de 8.192 tokens, procesando 24.576 tokens por actualizacion (micro-lote 3 x secuencia 8.192 x acumulacion de gradiente 1). El corpus R1 formal contiene 2.476.710.286 posiciones de token en 1.555.277 documentos, de las que se consumieron 2.399.993.856 sin reciclar la secuencia. Se ejecutaron 97.656 actualizaciones con calentamiento lineal de 1.000 pasos hasta una tasa de aprendizaje de 1e-4 y decaimiento coseno hasta 1e-5. El optimizador es Argo PEM16 (beta 0,5, rho 0,98, epsilon 1e-9, semilla 2026) con recorte global de norma de gradiente a 1,0 y decaimiento de pesos de 0,01 aplicado solo a los 65 parametros matriciales, no a los 65 vectores de normalizacion. El calculo usa BF16 con acumulacion en FP32 para productos matriciales y reducciones criticas. El corpus limpio R2 de 13,18 mil millones de tokens no se utilizo en este modelo.

## Capacidades

- Generacion de texto autoregresiva en chino e ingles, propio de un modelo base sin ajuste por instrucciones.
- Prediccion del siguiente token con contexto de hasta 8.192 tokens, con mejora medible de la perplejidad al aumentar la ventana (44,469 a 128 tokens; 33,069 a 512; 28,710 a 2.048; 27,249 a 8.192).
- Conocimiento cultural y de sentido comun basico en chino: 5 de 8 aciertos en la categoria de cultura general en una prueba interna de 60 preguntas.
- Aprendizaje en contexto limitado a nivel estadistico: la prueba sintetica de aguja muestra que no recupera de forma fiable un dato arbitrario situado miles de tokens antes.
- Servir como punto de partida para preentrenamiento continuado, ajuste fino supervisado o experimentacion con arquitecturas y optimizadores propios.
- No dispone de soporte de tool calling, function calling, modo agente ni razonamiento multi-paso entrenado.
- No dispone de capacidades de vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion sobre recetas de preentrenamiento: el modelo permite reproducir y comparar variantes de arquitectura (GQA, QK-Norm, RoPE) y de optimizador (Argo PEM16 frente a AdamW) a una escala de 129M parametros y 2,4 mil millones de tokens, con coste de calculo asequible.
- Ajuste fino supervisado para tareas concretas de dominio: al ser un checkpoint base con pesos en BF16 y 258 MB, se puede adaptar con LoRA o ajuste completo a clasificacion, etiquetado o generacion controlada en chino e ingles.
- Experimentacion en entornos de investigacion con GPU de consumo: cabe en tarjetas de gama media para inferencia y en una sola RTX 3080 Ti o superior para ajuste fino con precision mixta, segun la propia documentacion del autor.
- Pruebas de evaluacion de contexto largo: los diagnosticos de aguja sintetica permiten medir la degradacion de la recuperacion de informacion entre 512 y 8.192 tokens y validar mejoras de atencion o de posicionamiento.
- Generacion de texto exploratoria con muestreo: con temperatura 0,8, top-k 40 y top-p 0,9 produce chino e ingles localmente fluidos, util para prototipos de completado de texto donde no se requiera precision factual.
- Linea base de comparacion interna: sirve como referencia de perplejidad (27,249 en prueba congelada) y bits por byte UTF-8 (1,31488) frente a los modelos previos Nik-60M (1,73011) y Nik-60M extendido a 4K (1,65454).
- Demostracion de inferencia con pila propia: el autor entrena con un stack nativo C++/CUDA, por lo que el modelo sirve para validar el funcionamiento de ese entorno de ejecucion en Windows y en maquinas en la nube.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Perplejidad en prueba congelada a 8.192 tokens | 27,249 | Frente a 64,943 del checkpoint del paso 7.627 |
| Perplejidad en flujo de desarrollo fijo a 8.192 tokens | 27,903 | Consistente con la prueba congelada |
| Perplejidad a 128 / 512 / 2.048 / 8.192 tokens | 44,469 / 33,069 / 28,710 / 27,249 | Mejora al ampliar la ventana |
| Bits por byte UTF-8 crudo | 1,31488 | Frente a 1,73011 de Nik-60M Base y 1,65454 de Nik-60M extendido a 4K |
| Prueba interna de cloze de 60 preguntas (48 en chino, 12 en ingles) | 21/60 = 35% | Azar: 25%; muestra pequena, intervalo de confianza solapado con el azar |
| Categoria de cultura general (8 preguntas) | 5/8 | Poesia, modismos, comprension lectora y aritmetica cerca del azar |
| Prueba sintetica de aguja en 512-8.192 tokens | 0/36 aciertos en primer puesto sobre 36.864 tokens; 8/36 restringido a 12 candidatos; 1/9 a 8.192 tokens | Recuperacion de largo alcance debil |
| Generacion libre con decodificacion codiciosa en 12 prompts | 12/12 alcanzan el limite de 96 tokens sin token de fin de texto; 68% de n-gramas de 4 tokens repetidos | Bucles frecuentes; el muestreo reduce la repeticion |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son diagnosticos internos del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 258 MB (unos 129M de parametros), por lo que se requiere alrededor de 1 GB de VRAM sumando activaciones y cache de contexto a 8.192 tokens. La informacion disponible no especifica factores de cuantizacion adicionales.
- GPU recomendadas: la informacion disponible no indica GPU de datacenter concretas; el autor menciona una RTX 3080 Ti en una maquina en la nube para la fase final del entrenamiento y una fase inicial en Windows.
- Cabe en GPU de consumo: si, dado el tamano de los pesos; con cuantizacion int8 o int4 seria aun mas reducido, aunque no se publican pesos cuantizados.
- Opciones de despliegue: no disponible; el modelo se publica en formato safetensors con libreria PyTorch y no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nik-120M (este modelo) | 129M | 8.192 tokens | PPL 27,249 en prueba congelada a 8.192 tokens; 1,31488 bits por byte UTF-8 | no disponible | Hugging Face, safetensors BF16, PyTorch |
| Nik-60M Base (modelo previo del autor) | 60M | no disponible | 1,73011 bits por byte UTF-8 | no disponible | no disponible en la informacion proporcionada |
| Nik-60M extendido a 4K (modelo previo del autor) | 60M | 4.096 tokens (inferido del nombre) | 1,65454 bits por byte UTF-8 | no disponible | no disponible en la informacion proporcionada |
| Alternativas publicas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con los modelos previos del mismo autor; no se han facilitado datos de modelos comparables de terceros.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni optimizacion de preferencias: no debe usarse directamente como asistente conversacional.
- Riesgo alto de repeticion en decodificacion codiciosa: el 12/12 de las generaciones alcanzo el limite de 96 tokens sin token de fin de texto y el 68% de los n-gramas de 4 tokens fueron repeticiones, con bucles frecuentes. El muestreo reduce la repeticion pero no elimina errores factuales ni deriva logica.
- Recuperacion de contexto largo no fiable: en la prueba de aguja no selecciono la palabra correcta en primer lugar en ninguna de las 36 pruebas sobre el vocabulario completo y solo 1 de 9 a 8.192 tokens restringiendo a los 12 candidatos.
- Razonamiento debil: en la prueba de cloze de 60 preguntas obtuvo un 35% frente al 25% del azar, con muestra pequena y intervalo de confianza solapado con el azar; poesia, modismos, comprension lectora y aritmetica estan cerca del nivel de adivinacion.
- Idiomas: las etiquetas indican chino e ingles; no hay datos sobre otros idiomas.
- Licencia no especificada en la informacion disponible: no se puede confirmar el uso comercial sin consultar el repositorio.
- Modelo en estado experimental y de vista previa (base-preview), con etiquetas que incluyen experimental y custom-architecture: no se garantiza estabilidad de interfaz ni soporte de despliegue en motores de inferencia estandar.
- El recuento de parametros figura como no verificado en la metadatos del repositorio y el tamano del repositorio es de 3,1 GB, muy superior a los 258 MB de pesos en BF16, lo que sugiere artefactos adicionales no descritos.
- La evaluacion procede de diagnosticos internos del autor y no de leaderboards publicos, por lo que la comparabilidad externa es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/NicholasKin/Nik-120M
- README en chino simplificado: README.zh-CN.md (referenciado en la model card; no se ha proporcionado URL directa)
- Paper, blog, repositorio de codigo y demos: no disponible en la informacion proporcionada.
