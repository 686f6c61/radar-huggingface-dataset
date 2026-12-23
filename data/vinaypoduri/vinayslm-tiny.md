# vinaypoduri/vinayslm-tiny

## Resumen

VinaySLM (tiny) es un modelo de lenguaje de escala minima desarrollado por vinaypoduri como proyecto educativo, construido desde cero en PyTorch para ilustrar el funcionamiento completo de un Transformer decoder-only: tokenizacion, embeddings, self-attention causal, entrenamiento y generacion. No utiliza ninguna arquitectura preentrenada ni tokenizador BPE; todo el pipeline esta implementado manualmente y se distribuye como codigo personalizado dentro del propio repositorio de Hugging Face.

Con 466.176 parametros, una longitud de contexto de 32 tokens y un vocabulario de 255 entradas, el modelo esta entrenado sobre un corpus juguete de aproximadamente 600 tokens de frases sobre IA y programacion. El autor advierte explicitamente de que no es un modelo de calidad de produccion: sobreajusta severamente el corpus y su proposito es demostrar un pipeline correcto de Transformer, no generar texto util o generalizable.

Su relevancia es exclusivamente pedagogica y de referencia tecnica. Sirve como ejemplo minimo, reproducible y autocontenido de como se construye y exporta un modelo compatible con `transformers` con `trust_remote_code=True`, sin dependencias externas mas alla de `torch` y `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT, pre-LayerNorm) |
| Parametros totales | 466.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | no disponible (solo safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (entrenado con corpus en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 128 |
| Capas Transformer | 2 |
| Cabezas de atencion | 4 |
| Dimension feed-forward | 512 |
| Dropout | 0.0 |
| Codificacion posicional | Embeddings posicionales absolutos aprendidos |
| LM head | No atada al embedding de tokens |
| Vocabulario | 255 tokens (tokenizador word-level propio) |
| Decodificacion | Solo greedy (argmax), sin sampling |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only minimo con dos capas, cuatro cabezas de atencion, dimension de embedding de 128 y dimension feed-forward de 512. Emplea pre-LayerNorm, embeddings posicionales absolutos aprendidos y una LM head no atada al embedding de entrada. La decodificacion es exclusivamente greedy, sin muestreo estocastico ni tecnicas de decodificacion especulativa.

El tokenizador es un `WordTokenizer` propio, de nivel de palabra: convierte el texto a minusculas y lo divide en palabras y signos de puntuacion mediante una expresion regular. El vocabulario se construyo directamente a partir del corpus de entrenamiento y solo incluye los tokens especiales `<pad>`, `<unk>`, `<bos>` y `<eos>`. No se emplea BPE ni ningun tokenizador preentrenado.

El entrenamiento se realizo sobre un corpus juguete escrito a mano de frases sobre IA y programacion, con unos pocos cientos de tokens en total (aproximadamente 600). No hay informacion disponible sobre numero exacto de pasos, hiperparametros de optimizacion, regimen de RLHF o DPO, ni composicion detallada del dataset. El autor indica que el modelo memoriza el corpus y sobreajusta, por lo que no se debe interpretar como un modelo generalizable.

## Capacidades

- Generacion de texto autoregresiva en modo greedy (argmax) sobre prompts que se parezcan a frases del corpus de entrenamiento.
- Continuacion de texto a partir de un prompt: el tokenizador anade `<bos>` al inicio y no anade `<eos>` final, de modo que `generate()` continua desde el texto proporcionado.
- Reproduccion de frases memorizadas del corpus juguete cuando el prompt coincide o se aproxima a una frase de entrenamiento.
- Capacidad de ejecucion autocontenida mediante `trust_remote_code=True`, con el codigo del Transformer y del tokenizador incluido en el propio repositorio.
- No dispone de soporte de tool calling ni function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- No dispone de capacidades multilingues: el corpus esta en ingles y el vocabulario es de 255 tokens.
- No dispone de modo de razonamiento explicito, vision, audio ni otras modalidades.

## Casos de uso

- Docencia y aprendizaje de Transformers: el modelo permite recorrer de principio a fin el pipeline completo (tokenizacion, embeddings, self-attention causal, entrenamiento y generacion) con un codigo pequeno y legible, sin depender de arquitecturas preentrenadas.
- Validacion de pipelines de exportacion a Hugging Face: el script `scripts/export_hf.py` envuelve el artefacto entrenado en clases compatibles con `transformers` y verifica que la salida greedy coincide con la del modelo local, lo que sirve como prueba de integracion reproducible.
- Pruebas de integracion con `transformers` y `trust_remote_code`: util para verificar en entornos de desarrollo que la carga de modelos con codigo personalizado, tokenizador propio y `pipeline("text-generation")` funciona correctamente.
- Benchmarking de infraestructura de inferencia minima: con 466.176 parametros y contexto de 32 tokens, el modelo sirve para medir latencias base de frameworks y para comprobar el arranque de servidores de inferencia en entornos con recursos muy limitados.
- Ejemplo de referencia para tokenizadores word-level: permite estudiar las diferencias practicas entre un tokenizador word-level construido desde cero y un tokenizador BPE preentrenado en tareas de generacion.
- Material de apoyo en cursos y talleres: el modelo y su script de reproduccion (`prepare_data.py`, `train.py`, `export_hf.py`) permiten que los asistentes reproduzcan el entrenamiento completo en un portatil sin GPU dedicada.
- Base para experimentos controlados de sobreajuste: al estar entrenado sobre un corpus de ~600 tokens, es un caso extremo y bien documentado para estudiar memorizacion frente a generalizacion en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precision de entrenamiento (466.176 parametros en float32 equivalen a aproximadamente 1,9 MB de pesos, mas overhead de activaciones y contexto), por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente. En GPU, cualquier modelo consumer (por ejemplo, RTX 3060 o superior) ejecuta la inferencia sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (carga directa, `AutoModelForCausalLM` o `pipeline("text-generation")`). No hay informacion disponible sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el formato safetensors con codigo personalizado no es directamente compatible con llama.cpp u Ollama sin conversion.
- Latencia y throughput estimados: no disponible. Dado el tamano minimo y el contexto de 32 tokens, la latencia esperada es de milisegundos por generacion en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables publicadas para este modelo. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (modelos minimos de proposito educativo o de juguete), indicando los datos no disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VinaySLM (tiny) | 466.176 | 32 tokens | MIT | Hugging Face, `trust_remote_code=True` | Transformer decoder-only educativo, corpus de ~600 tokens |
| vinaypoduri/vinayslm-small | no disponible | no disponible | no disponible | Hugging Face | Sucesor orientado a question answering segun la model card |
| Alternativas educativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han identificado datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sobreajuste severo: el modelo memoriza un corpus juguete de aproximadamente 600 tokens y no generaliza. Prompts cercanos a una frase de entrenamiento suelen reproducirla literalmente; prompts novedosos producen continuaciones de baja calidad o repetitivas.
- No es un modelo de calidad de produccion: el propio autor lo declara explicitamente. No debe usarse en aplicaciones reales de generacion de texto.
- Contexto muy limitado: 32 tokens de longitud de contexto, insuficiente para cualquier tarea conversacional o de documento.
- Vocabulario minimo: 255 tokens de nivel de palabra, construido solo con el corpus de entrenamiento; cualquier palabra fuera del vocabulario se mapea a `<unk>`.
- Idioma: el corpus esta en ingles; no hay soporte multilingue ni datos de idiomas declarados en el Hub.
- Decodificacion restringida: solo greedy (argmax), sin sampling, beam search ni tecnicas de decodificacion avanzada.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero las continuaciones son poco fiables por memorizacion y sobreajuste.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo no es funcionalmente util para produccion.
- Requiere `trust_remote_code=True`: la carga ejecuta codigo personalizado incluido en el repositorio (`configuration_vinayslm.py`, `modeling_vinayslm.py`, `tokenization_vinayslm.py`), lo que implica revisar dicho codigo antes de ejecutarlo en entornos sensibles.
- Sin datos de cuantizacion, benchmarks, latencia ni throughput publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vinaypoduri/vinayslm-tiny
- Sucesor (question answering): https://huggingface.co/vinaypoduri/vinayslm-small
- Repositorio del proyecto VinaySLM: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
