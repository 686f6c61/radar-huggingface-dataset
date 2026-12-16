# thegoddo/shakespeare-gpt

## Resumen

`thegoddo/shakespeare-gpt` es un transformer decoder-only a nivel de caracter entrenado desde cero sobre el corpus Tiny Shakespeare (aproximadamente 1,1 millones de caracteres). Lo desarrolla el autor de Hugging Face `thegoddo` (Biswajit Shaw) como proyecto de aprendizaje derivado del curso de machine learning de NeetCode, no como un modelo destinado a producción.

Con 816.000 parámetros, 4 bloques transformer, 4 cabezas de atención y una ventana de contexto de 64 caracteres, el modelo genera texto con apariencia de inglés moderno temprano pero sin contenido factual. Su relevancia es puramente educativa: sirve como referencia mínima y reproducible de un GPT funcional, con checkpoint en PyTorch plano y código de carga propio.

No es un modelo utilizable para tareas reales de generación de lenguaje: conoce solo 65 caracteres y su ventana de contexto es de 64 caracteres, lo que limita la coherencia a una o dos líneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT decoder-only, bloques transformer pre-LayerNorm, embeddings posicionales aprendidos |
| Parametros totales | 816K |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 caracteres |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en punto flotante) |
| Idiomas soportados | ingles (solo caracteres presentes en Tiny Shakespeare) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (checkpoint con `model`, `config`, `stoi`, `itos`) |

Detalles adicionales de configuracion: 4 bloques, 4 cabezas, dimension de modelo 128, MLP ReLU de 512 dimensiones, dropout 0,2, vocabulario de 65 caracteres construido a partir del texto de entrenamiento.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con bloques pre-LayerNorm y embeddings posicionales aprendidos, sin mecanismos de atención lineal ni decodificacion especulativa. La implementacion (`model/gpt.py`) fue adaptada desde las soluciones del curso NeetCode: se eliminaron el redondeo y el sembrado fijo usados por el evaluador del curso, y se vectorizaron las cabezas de atención.

El entrenamiento usa AdamW con learning rate 1e-3 y batch size 32 sobre el primer 90 % de Tiny Shakespeare (aproximadamente 1,1 millones de caracteres); el 10 % restante se reserva como validacion. El autor reporta una perdida de entropia cruzada de 1,446 nats/caracter en entrenamiento y 1,657 nats/caracter en validacion, promediada sobre 200 lotes aleatorios de cada particion del checkpoint `checkpoints/gpt.pt`. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto a nivel de caracter en estilo Early Modern English.
- Continuacion de prompts compuestos exclusivamente por caracteres del vocabulario de Tiny Shakespeare (65 caracteres).
- Generacion autoregresiva con ventana de 64 caracteres.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.
- No dispone de vision, audio ni multimodalidad.
- Multilingue: no; solo ingles y solo el subconjunto de caracteres del corpus.

## Casos de uso

- Docencia y formacion en transformers: el modelo permite mostrar de extremo a extremo como se construye, entrena y muestrea un GPT minimo, con un checkpoint pequeno que se entrena en minutos en CPU.
- Validacion de pipelines de tokenizacion a nivel de caracter: sirve para comprobar el flujo de construccion de vocabulario (`stoi`/`itos`), codificacion y decodificacion sobre un corpus pequeno y controlado.
- Pruebas de infraestructura de inferencia: util para verificar scripts de carga de checkpoints PyTorch planos, gestion de configuracion y generacion autoregresiva en entornos de desarrollo.
- Experimentos de comparacion de perdida: la perdida de validacion de 1,657 nats/caracter sirve como linea base para comparar variantes de arquitectura o hiperparametros sobre Tiny Shakespeare.
- Generacion de pastiche literario con fines creativos o de demostracion: produce texto con apariencia shakespeariana para ilustrar el comportamiento de un modelo de lenguaje pequeno.
- Reproduccion de ejercicios de cursos de machine learning: el repositorio incluye `main.py`, `sample.py`, `train.py` y `generate.py`, pensados para reproducir el entrenamiento y el muestreo paso a paso.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | Tiny Shakespeare (split validation) | Cross-entropy loss (nats/char) | 1,657 |

El autor reporta tambien una perdida de entrenamiento de 1,446 nats/caracter. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en punto flotante de 32 bits, dado el tamano de 816K parametros; cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requieren GPU; el entrenamiento completo se ejecuta en CPU (el autor indica aproximadamente 3 minutos para 300 pasos en CPU).
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en equipos sin GPU.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, TGI, llama.cpp ni Ollama; la carga requiere el codigo del repositorio (`model/gpt.py`) y el checkpoint `checkpoints/gpt.pt`.
- Latencia y throughput: no disponibles; al ser un modelo de 816K parametros y contexto de 64 caracteres, la generacion es practicamente instantanea en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| thegoddo/shakespeare-gpt | 816K | 64 caracteres | no disponible | Hugging Face, checkpoint PyTorch | Proyecto educativo, nivel de caracter |
| Modelos char-level de Karpathy (char-rnn) | no disponible | no disponible | no disponible | GitHub | Referencia clasica de generacion a nivel de caracter sobre Tiny Shakespeare |
| GPT-2 small | 124M | 1024 tokens | no disponible en la informacion | Hugging Face | Modelo BPE de proposito general, no comparable en tamano ni dominio |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que no se ofrece comparacion numerica de rendimiento.

## Limitaciones y advertencias

- Vocabulario restringido: solo acepta los 65 caracteres presentes en Tiny Shakespeare; cualquier prompt con otro caracter se rechaza.
- Contexto muy corto: 64 caracteres, por lo que no mantiene coherencia mas alla de una o dos lineas.
- Sin contenido factual: el texto generado es pastiche de ingles moderno temprano sin significado real.
- Entrenado sobre un unico corpus pequeno, con el sesgo estilistico y de dominio que ello implica.
- Licencia no disponible: no se especifican condiciones de uso comercial; conviene contactar con el autor antes de cualquier uso fuera de ambito educativo.
- No es un modelo de produccion: el propio autor lo describe como proyecto de aprendizaje, no como un modelo de lenguaje util.
- Checkpoint no compatible con `transformers`: requiere el codigo del repositorio para cargarse.
- Riesgo de alucinacion: no aplica en el sentido habitual, ya que el modelo no produce afirmaciones factuales, pero genera texto sin sentido.

## Enlaces

- Hugging Face: https://huggingface.co/thegoddo/shakespeare-gpt
- Curso NeetCode ML: https://neetcode.io
- Practica del curso: https://neetcode.io/practice?tab=coreSkills&topic=Machine+Learning
- Dataset Tiny Shakespeare (Karpathy): https://github.com/karpathy/char-rnn/tree/master/data/tinyshakespeare
