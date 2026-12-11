# silver-22/hanuman-hi-42m-hindi-gec-v6

## Resumen

hanuman-hi-42m-hindi-gec-v6 es un ajuste fino completo del modelo base hindi `ashishpatel26/hanuman-hi-42m` (42 millones de parametros), especializado en correccion de errores gramaticales (GEC) en hindi. Lo publica el usuario silver-22 bajo licencia Apache 2.0 y su proposito es recibir una frase en hindi con errores y devolver una version corregida. Se trata de un modelo pequeno, de tipo causal-LM con arquitectura Llama, disenado para una unica tarea y con un formato de prompt muy concreto.

El modelo parte de un transformer decoder-only de 42.082.816 parametros en precision fp32, sin cuantizacion. El ajuste se realizo sobre 5.255 pares de entrenamiento del corpus HiWikiEdits (derivado de revisiones de Wikipedia), con 929 pares de validacion, y se detuvo por early stopping en el paso 5.000; el modelo publicado en la raiz del repositorio corresponde al mejor checkpoint de validacion (paso 3.750, perdida de validacion 0,2877 frente a 1,7486 del modelo base).

Su relevancia es practica: demuestra que un modelo de 42M puede especializarse en una tarea linguistica concreta con recursos modestos. No obstante, su tamano y la naturaleza del dataset (ediciones de Wikipedia) limitan su alcance: no es un modelo de proposito general ni un asistente conversacional, sino una herramienta de postprocesado de texto hindi. La longitud de contexto no esta documentada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (causal-LM) |
| Parametros totales | 42.082.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), tokenizador SentencePiece `spm.model` |
| Modelo base | ashishpatel26/hanuman-hi-42m (commit f998d86b0d) |
| Tamano del repositorio | 1,0 GB |
| Precision de los pesos | fp32 (sin cuantizacion) |
| Token de fin de secuencia | id 3 (`</s>`) |
| Token de padding | id 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Llama con 42M de parametros, heredada del modelo base hindi de ashishpatel26. El ajuste fino fue completo (no LoRA ni adaptadores), en precision fp32, con optimizador AdamW (lr 1e-06, warm-up de 300 pasos, decaimiento coseno hasta 0,1x, weight decay 0,01, grad-clip 1,0, batch de 128, semilla 42). El entrenamiento se planifico hasta 32.000 pasos con validacion cada 250 pasos y early stopping con paciencia 6; se detuvo a los 5.000 pasos.

Los datos de entrenamiento son 5.255 pares del corpus HiWikiEdits (tier `all`), tras deduplicacion y eliminacion de cualquier par que compartiera frase con los conjuntos de validacion, dev o test. La validacion uso 929 pares de HiWikiEdits; el split dev de IndiGEC (1.091 pares) solo se registro en logs y nunca se uso para tomar decisiones. La perdida se calculo unicamente sobre la frase corregida y el token `</s>`, no sobre el prompt. El formato de prompt es fijo: un prefijo en hindi seguido de `अशुद्ध: {source}` y `शुद्ध:`, y el modelo genera la correccion hasta el id de token 3. No hay innovaciones de decodificacion especulativa ni atencion lineal documentadas.

## Capacidades

- Correccion de errores gramaticales en hindi: recibe una frase con errores y genera una version corregida.
- Generacion de texto causal condicionada a un prompt fijo con etiquetas en hindi.
- Funciona como corrector de una sola pasada sobre la frase de entrada.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- Capacidad multilingue limitada al hindi; no se documentan otros idiomas.
- No dispone de modo de razonamiento explicito, vision ni audio.
- El tokenizador debe usarse directamente como SentencePiece (`spm.model`); no hay tokenizer de Hugging Face en el repositorio.

## Casos de uso

- Postprocesado de texto generado por otros modelos: usar este corrector como segunda etapa para limpiar frases en hindi producidas por un LLM mayor, reduciendo errores gramaticales antes de publicar.
- Normalizacion de contenido colaborativo: corregir articulos o entradas de Wikipedia en hindi editadas por usuarios, aprovechando que el entrenamiento proviene de revisiones reales de Wikipedia.
- Preprocesado en pipelines de NLP en hindi: limpiar corpus de entrada antes de tareas de traduccion, analisis de sentimiento o indexacion de busqueda.
- Herramienta de asistencia a la escritura: integrar en un editor de texto que sugiera correcciones a redactores en hindi, con revision humana posterior.
- Filtrado de calidad de datasets: detectar y corregir pares de frases mal formadas en la construccion de corpus paralelos o de entrenamiento.
- Prototipado y experimentacion academica: servir como linea base ligera de GEC en hindi para comparar tecnicas de ajuste fino con un coste computacional minimo.
- Despliegue en entornos con recursos limitados: al tener 42M de parametros en fp32, cabe en CPU y en GPU de gama baja para tareas por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdida de validacion a nivel de token (0,2877 en el mejor checkpoint, frente a 1,7486 del modelo base) y advierte explicitamente de que esta perdida no es una metrica de GEC; recomienda evaluar con F0,5, GLEU y exact match antes de extraer conclusiones.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar en fp32 y tener 42M de parametros, los pesos ocupan aproximadamente 168 MB; con activaciones y overhead de runtime, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU para inferencia por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de memoria, e incluso en CPU.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y cualquier runtime compatible con safetensors. No se documentan variantes GGUF para llama.cpp u Ollama, aunque al ser fp32 se podrian convertir.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanuman-hi-42m-hindi-gec-v6 | 42M | no disponible | GEC hindi | Apache 2.0 | Hugging Face |
| ashishpatel26/hanuman-hi-42m (base) | 42M | no disponible | LM hindi general | no disponible en la informacion | Hugging Face |
| Modelos GEC hindi de mayor tamano | no disponible | no disponible | GEC hindi | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo pequeno (42M) entrenado con un dataset pequeno y de estilo edicion de Wikipedia: puede sobrecorregir, no detectar errores o alterar el significado de la frase.
- El mejor paso de validacion se selecciono sobre un unico split de validacion, lo que aumenta el riesgo de sobreajuste a esa distribucion.
- La perdida de validacion reportada no es una metrica de GEC; no hay evidencia publicada de calidad real (F0,5, GLEU, exact match).
- El formato de prompt es estricto y especifico; usarlo de otra forma puede degradar la salida.
- El token de fin debe ser el id 3, no el texto `</s>`; un manejo incorrecto del tokenizador puede truncar o corromper la salida.
- Solo soporta hindi; no se documentan capacidades multilingues.
- No hay tokenizer de Hugging Face en el repositorio; es necesario cargar `spm.model` con SentencePiece.
- Riesgo de alucinacion y de cambios de significado no cuantificado; se recomienda revision humana antes de usar en produccion.
- Licencia Apache 2.0: permite uso comercial, pero los terminos del corpus HiWikiEdits subyacente aplican y deben revisarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silver-22/hanuman-hi-42m-hindi-gec-v6
- Modelo base: https://huggingface.co/ashishpatel26/hanuman-hi-42m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
