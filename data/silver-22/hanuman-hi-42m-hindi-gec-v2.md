# silver-22/hanuman-hi-42m-hindi-gec-v2

## Resumen

hanuman-hi-42m-hindi-gec-v2 es un ajuste fino completo del modelo base hindi `ashishpatel26/hanuman-hi-42m`, un transformer causal de tipo Llama con 42.082.816 parametros, especializado en correccion de errores gramaticales (GEC) en hindi. Lo publica el usuario silver-22 bajo licencia Apache 2.0 y esta pensado para una unica tarea: recibir una frase hindi con errores y devolver la version corregida.

El modelo resuelve un problema acotado pero util: la correccion gramatical automatica en un idioma con relativamente pocos recursos y escasa cobertura en herramientas comerciales. Con solo 42 millones de parametros, su interes practico esta en el coste de despliegue (cabe en cualquier GPU consumer e incluso en CPU) y en la posibilidad de integrarlo en pipelines de preprocesado o edicion de texto sin depender de APIs externas.

La relevancia es doble: por un lado demuestra que un modelo pequeno ajustado con ~5.200 pares de entrenamiento puede reducir la perdida de validacion de 1,7486 a 0,3052; por otro, es un ejemplo de ajuste fino sobre un modelo base muy pequeno para una tarea linguistica concreta. No obstante, es un modelo experimental con cero descargas y sin benchmarks GEC publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (LlamaForCausalLM) |
| Parametros totales | 42.082.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el prompt de ejemplo usa frases cortas; no se documenta la ventana) |
| Tipos de cuantizacion | pesos en fp32 sin cuantizar; no se publican variantes GGUF/AWQ/GPTQ |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mas `spm.model` de SentencePiece; sin tokenizer de Hugging Face en el repo) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de arquitectura Llama con 42 millones de parametros, derivado de `ashishpatel26/hanuman-hi-42m` (revision `f998d86b0d`). El ajuste fino es completo (no LoRA ni adaptadores): todos los pesos se actualizaron durante el entrenamiento en precision fp32, y el repositorio raiz contiene el checkpoint con mejor perdida de validacion.

El entrenamiento uso el release Hindi GEC en su nivel `all`: 5.255 pares de entrenamiento procedentes de HiWikiEdits (derivados de revisiones de Wikipedia), tras deduplicacion y eliminacion de cualquier par que compartiera frase con los splits de validacion, dev o test. La validacion se hizo con 929 pares de HiWikiEdits valid; el split dev de IndiGEC (1.088 pares) solo se registro en logs y los splits de test nunca se usaron. Se optimizo con AdamW (lr 1e-06, warm-up 300 pasos, decaimiento coseno hasta 0,1x, batch 16, weight decay 0,01, grad-clip 1,0, semilla 42) durante un maximo de 8.000 pasos, con validacion cada 250 pasos y parada temprana con paciencia 6. El entrenamiento termino por alcanzar max_steps en el paso 8.000, con perdida de validacion de 0,3052 frente a 1,7486 del modelo base. La perdida se calculo solo sobre la frase corregida y el token de fin de secuencia (`</s>`, id 3).

El formato de prompt es fijo: `<hi>हिंदी व्याकरण सुधारें।` seguido de `अशुद्ध: {source}` y `शुद्ध:`; el modelo genera la correccion y el token id 3. Un detalle tecnico importante: no hay tokenizer de Hugging Face en el repositorio, se usa directamente el `spm.model` de SentencePiece, y el fin de secuencia debe pasarse como id 3, no como el texto `</s>`.

## Capacidades

- Correccion de errores gramaticales en hindi: recibe una frase con errores y devuelve la version corregida, incluyendo concordancia, orden de palabras y morfologia.
- Generacion de texto causal condicionada al prompt de correccion (es un modelo de lenguaje, no un clasificador).
- Normalizacion de espacios en la entrada (el ejemplo de uso hace `" ".join(sentence.split())` antes de construir el prompt).
- Generacion determinista recomendada (`do_sample=False`), adecuada para tareas de reescritura donde se busca estabilidad.
- Capacidad multilingue: no, solo hindi.
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso o modo de pensamiento: no soportado.
- Vision, audio u otras modalidades: no soportado.

## Casos de uso

- Correccion de texto en editores y correctores ortograficos para hindi: el modelo se invoca con la frase del usuario y devuelve la version corregida; su tamano de 42M permite ejecutarlo en el mismo dispositivo del usuario o en un servidor modesto.
- Preprocesado de corpus para NLP en hindi: normalizar frases de Wikipedia, redes sociales o articulos antes de alimentar otros modelos (traduccion, clasificacion, embeddings), reduciendo ruido gramatical.
- Herramienta de apoyo a la redaccion en aplicaciones educativas: sugerir correcciones a estudiantes de hindi con un modelo ligero que no requiere GPU dedicada.
- Moderacion y limpieza de contenido generado por usuarios: corregir automaticamente textos enviados en plataformas antes de publicarlos o indexarlos.
- Investigacion en GEC de bajos recursos: servir como linea base reproducible (checkpoints intermedios en `checkpoints/step-XXXXX/` y log completo en `logs/training_log.json`) para comparar con modelos mayores o con tecnicas de data augmentation.
- Pipeline de traduccion asistida: corregir la frase origen en hindi antes de traducirla, de modo que el traductor reciba una entrada gramaticalmente limpia.
- Prototipado rapido en entornos con CPU: al ser un modelo de 42M en fp32 (unos 168 MB de pesos), se puede desplegar en contenedores sin GPU para demos o pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdida de validacion (cross-entropy a nivel de token): 0,3052 en el paso 8.000 frente a 1,7486 del modelo base. El propio autor advierte que esta metrica no es una metrica GEC y que los checkpoints deberian evaluarse con F0.5, GLEU y exact match antes de extraer conclusiones.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 42,08M de parametros ocupan aproximadamente 168 MB de pesos; con activaciones y cache KV para frases cortas, el consumo total se mantiene por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; una RTX 4090, A100 o H100 esta enormemente sobredimensionada para este modelo.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050 Ti, RTX 3050, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: transformers con `LlamaForCausalLM` y SentencePiece; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de Hugging Face. No se publican pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos en GPU y de decenas a cientos de milisegundos en CPU para frases cortas, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanuman-hi-42m-hindi-gec-v2 | 42,08M | no disponible | GEC hindi | Apache 2.0 | Hugging Face, 0 descargas |
| ashishpatel26/hanuman-hi-42m (base) | ~42M | no disponible | LM hindi general | no disponible en la informacion | Hugging Face |
| Modelos GEC hindi de mayor tamano (p. ej. variantes de 1B-7B ajustadas para GEC) | 1B-7B | variable | GEC hindi | variable | no disponible en la informacion |

No se dispone de datos de benchmarks ni de otros modelos GEC hindi comparables en la informacion proporcionada, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Modelo muy pequeno (42M) entrenado con un dataset pequeno (~5.255 pares) de estilo edicion de Wikipedia: puede sobrecorregir, no detectar errores o alterar el significado de la frase.
- El mejor checkpoint se selecciono sobre un unico split de validacion, lo que aumenta el riesgo de sobreajuste a ese reparto concreto.
- La perdida de validacion no es una metrica GEC; no hay evidencia publicada de calidad real (F0.5, GLEU, exact match).
- Sin tokenizer de Hugging Face: la integracion requiere cargar `spm.model` manualmente y usar el id de token 3 como fin de secuencia; un uso incorrecto produce salidas truncadas o basura.
- Solo soporta hindi; no es multilingue ni admite instrucciones generales, tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion y de reescrituras no fieles al texto original, especialmente en frases largas o fuera del dominio Wikipedia.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; conviene revisar los terminos del dataset HiWikiEdits (el propio autor indica "upstream terms apply").
- Modelo experimental con cero descargas y cero likes: sin validacion por parte de la comunidad.
- No se documenta la longitud de contexto soportada; frases largas pueden degradar la calidad o superar la ventana del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silver-22/hanuman-hi-42m-hindi-gec-v2
- Modelo base: https://huggingface.co/ashishpatel26/hanuman-hi-42m
- Checkpoints intermedios: carpeta `checkpoints/step-XXXXX/` dentro del repositorio (pasos 1000 a 8000)
- Log de entrenamiento: `logs/training_log.json` dentro del repositorio
- Tokenizer SentencePiece: `spm.model` dentro del repositorio
