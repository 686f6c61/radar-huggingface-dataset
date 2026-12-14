# unmukto/obadh-lm

## Resumen

obadh-lm es un modelo de lenguaje a nivel de palabra, con arquitectura transformer decoder-only de 20,9 millones de parametros, desarrollado por unmukto para el teclado Bangla Obadh. Su proposito no es la generacion de texto libre, sino resolver dos tareas concretas dentro de un teclado movil: puntuar candidatos de correccion para una palabra escrita en romanizacion laxa y predecir la siguiente palabra. El modelo esta disenado para ejecutarse en el dispositivo, sin acceso a red, bajo las restricciones de memoria de una extension de teclado en iOS.

La eleccion de un vocabulario de palabras completas (200.000 entradas) en lugar de subpalabras responde a la necesidad de resolver ambas tareas con una unica consulta en una distribucion de salida, evitando multiples pasos de decodificacion por palabra. Para mantener el presupuesto de parametros, emplea embeddings adaptativos ligados por bandas de frecuencia, lo que reduce las tablas de 64M a 8,0M de parametros y deja espacio para 12 capas de anchura 320.

El modelo se entrena sobre 39,0 millones de frases (431 millones de tokens) procedentes de literatura, noticias, Wikipedia en bangla y fuentes conversacionales. El fichero de dispositivo ocupa 31,1 MB y, en un iPad Pro con M4, anadir una palabra al contexto cuesta aproximadamente 1 ms. Es relevante ahora porque demuestra que un modelo de lenguaje diminuto, especializado y cuantizado puede superar claramente a un modelo n-grama en prediccion de siguiente palabra en un escenario de produccion real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only a nivel de palabra |
| Parametros totales | 20,9M (transformer 12,9M, tablas de palabras 8,0M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 palabras |
| Tipos de cuantizacion | no disponible (el autor menciona modelo cuantizado y fichero de dispositivo de 31,1 MB, sin detallar el esquema) |
| Idiomas soportados | bangla (bn) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio PyTorch); existe un formato de dispositivo propio para el teclado, no detallado |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con anchura d = 320, atencion con 5 cabezas de query y 1 cabeza de clave/valor (grouped-query attention) con posiciones rotatorias, feed-forward SwiGLU de 864 unidades ocultas y RMSNorm con pre-norm y sin sesgos. El vocabulario de 200.000 palabras mas los tokens de inicio de frase y desconocido se ordena por frecuencia y se divide en bandas en 8.000 y 32.000 palabras; la banda i tiene anchura 320/4^i (320, 80 y 20 respectivamente). Las mismas tablas sirven de embedding de entrada y de softmax de salida (adaptive input and softmax ligados, siguiendo a Baevski y Auli, 2019), y la cabeza puntua la banda 0 directamente mas un logit por banda de cola.

El entrenamiento usa 39,0 millones de frases (431 millones de tokens incluyendo inicios de frase) de literatura privada (25,7M frases), noticias (8,9M), Wikipedia en bangla (4,3M) y fuentes conversacionales (81.098 frases con peso 5). El corpus se divide por documento para evitar fugas entre train, desarrollo y test. Un segundo flujo conversacional de 3,3 millones de frases (31,0 millones de tokens) se emplea solo durante el ultimo 20% del entrenamiento. Se aplico descontaminacion eliminando 46.746 frases que compartian un 5-grama con los conjuntos de evaluacion. El diseno "profundo y estrecho" se valido con un A/B test en configuracion reducida: 14,3% top-1 frente a 13,1% de un diseno anterior de 18M parametros con embedding de anchura completa, posiciones aprendidas y LayerNorm.

## Capacidades

- Prediccion de siguiente palabra a nivel de palabra sobre un vocabulario fijo de 200.000 terminos bangla.
- Puntuacion y ranking de candidatos de correccion para una palabra escrita en romanizacion laxa, condicionado a la frase previa.
- Correccion automatica contextual (decidir si reemplazar lo escrito por un candidato).
- Manejo de formas coloquiales y regionales del bangla presentes en el corpus conversacional.
- Inferencia en dispositivo sin red, con lectura del fichero mapeado en memoria.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No soporta vision ni audio.
- No es un modelo multilingue: solo bangla.

## Casos de uso

- Teclado movil con correccion contextual: el modelo puntua cada candidato generado por el motor de romanizacion segun la frase previa, de modo que `karon` se resuelve como কারণ en el contexto adecuado y no por frecuencia global. Es adecuado por su latencia de aproximadamente 1 ms por palabra en iPad Pro M4 y su tamano de 31,1 MB.
- Barra de sugerencias de siguiente palabra: con cero letras escritas de la siguiente palabra, coloca la palabra correcta en primera posicion entre el 14 y el 17% de las veces en cuatro conjuntos de test, frente al 6-11% del modelo n-grama anterior.
- Autocorreccion durante la escritura: tras dos letras escritas, la palabra correcta aparece entre las tres primeras en el 67-72% de los casos, lo que permite ofrecer correcciones fiables a mitad de palabra.
- Aplicaciones de escritura en bangla sin conectividad: al ejecutarse integramente en el dispositivo, es apto para entornos con red intermitente o requisitos de privacidad, ya que el texto no sale del terminal.
- Procesamiento de texto conversacional bangla: el flujo de entrenamiento conversacional con peso 5 lo hace util para normalizar o completar mensajes informales en herramientas de mensajeria.
- Filtrado y normalizacion de entradas en pipelines de datos bangla: puede puntuar la verosimilitud de secuencias de palabras para detectar texto anomalo o mal romanizado antes de un procesamiento posterior.
- Prototipado de motores de prediccion de bajo coste: sirve como referencia reproducible (codigo de preparacion de datos, entrenamiento, evaluacion y exportacion en el repositorio GitHub) para equipos que quieran replicar el enfoque en otros idiomas.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas de tarea, no benchmarks estandar:

| Metrica | obadh-lm | Modelo n-grama anterior |
|---|---|---|
| Top-1 siguiente palabra, 0 letras escritas (4 conjuntos de test) | 14-17% | 6-11% |
| Top-3 correccion tras 2 letras escritas | 67-72% | no disponible |
| Top-1 siguiente palabra, test Dakshina, config. reducida 9M (A/B) | 14,3% | 13,1% (diseno 18M anterior) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de dispositivo ocupa 31,1 MB; la inferencia completa en PyTorch con pesos safetensors requiere del orden de decenas de MB, muy por debajo de cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; esta disenado para CPU de movil. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) lo ejecuta con holgura.
- Cabe en cualquier GPU consumer y en telefonos y tablets; el caso de referencia es un iPad Pro con M4.
- Opciones de despliegue: el autor proporciona un formato de dispositivo propio con lectura mapeada en memoria para el teclado Obadh; el repositorio PyTorch permite cargar los safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 1 ms por palabra anadida al contexto en iPad Pro M4; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| obadh-lm | 20,9M | 64 palabras | Word-level, bangla, en dispositivo | MIT | Hugging Face y GitHub |
| Modelo n-grama previo de Obadh | no disponible | no disponible | N-grama de palabras | no disponible | Integrado en el motor Obadh |
| LLM multilingues pequenos (menos de 1B) | cientos de millones | miles de tokens | Subword, multilingue | variable | Hugging Face |

La comparacion directa solo es posible con el modelo n-grama anterior del mismo proyecto, que obadh-lm supera en top-1 de siguiente palabra (14-17% frente a 6-11%). Frente a LLM multilingues pequenos, obadh-lm sacrifica generalidad y cobertura idiomatica a cambio de latencia y huella de memoria muy inferiores.

## Limitaciones y advertencias

- Vocabulario fijo de 200.000 palabras: las palabras fuera de ese conjunto se mapean a desconocido, lo que limita neologismos, nombres propios y variantes no vistas.
- Solo bangla: no hay soporte para otros idiomas ni para mezcla de codigos.
- Contexto muy corto (64 palabras), insuficiente para documentos largos o conversaciones con mucho historial.
- Riesgo de sugerencias incorrectas en dominios especializados (tecnico, juridico, cientifico) poco representados en el corpus.
- El corpus de literatura es privado y la licencia de las noticias no esta registrada, lo que puede afectar a la reproducibilidad y a la auditoria de derechos.
- La descontaminacion por 5-gramas dejo pasar solapamientos mas debiles, segun reconoce el propio autor, por lo que las cifras de evaluacion podrian estar ligeramente optimistas.
- No apto para generacion de texto libre de calidad ni para tareas de razonamiento, codigo o matematicas.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos del teclado.
- El formato de dispositivo propietario limita la portabilidad fuera del ecosistema Obadh.

## Enlaces

- Hugging Face: https://huggingface.co/unmukto/obadh-lm
- Repositorio GitHub del modelo: https://github.com/unmukto-org/obadh-lm
- Motor del teclado Obadh: https://github.com/unmukto-org/obadh_engine
- Referencia de adaptive input and softmax: Baevski y Auli, 2019 (no se proporciona URL en la informacion disponible)
- Referencia de diseno profundo y estrecho: Liu et al., 2024 (no se proporciona URL en la informacion disponible)
- Referencia del corpus BanglaTLit: Fahim et al., 2024 (no se proporciona URL en la informacion disponible)
- Referencia del corpus de comentarios de YouTube: Sazzed, 2020 (no se proporciona URL en la informacion disponible)
