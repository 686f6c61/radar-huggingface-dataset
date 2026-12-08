# w732857315/nncoss-Qwen3-0.6B-school

## Resumen

nncoss Qwen3-0.6B school-r1 es un ajuste fino por LoRA del modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario w732857315 en el contexto del proyecto nncoss. El modelo parte de los pesos de Qwen3-0.6B (751.632.384 parametros reales segun safetensors) y aplica una unica ronda de rejection-sampling fine-tuning (RFT) sobre un banco de preguntas de nivel escolar (K-12) redactado por el propio autor. El resultado se publica en dos formatos: un checkpoint estandar en safetensors de precision f32 y un paquete Q4 propietario con extension `.nncoss` pensado para el motor de inferencia homonimo.

El objetivo declarado no es crear un modelo generalista, sino un experimento controlado y reproducible para medir el efecto de una ronda de autoaprendizaje por rejection sampling sobre una base muy pequena (0.6B parametros). El autor documenta explicitamente que se trata de un modelo de comparacion a escala reducida, con 891 ejemplos de entrenamiento efectivos y un banco de evaluacion propio de 427 preguntas, y advierte que los resultados no deben extrapolarse a benchmarks publicos.

Su relevancia practica es limitada pero concreta: sirve como referencia abierta (Apache-2.0) para quien quiera estudiar pipelines de RFT sobre modelos pequenos, y como ejemplo de empaquetado de un LLM en un formato de un solo archivo ejecutable tanto en nativo como en WebAssembly. La ventana de contexto heredada de Qwen3-0.6B no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) |
| Parametros totales | 751.632.384 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f32 (safetensors) y Q4 (paquete `.nncoss`, calibrado con GPTQ y destilado 300 pasos) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (f32) y `.nncoss` (Q4, un unico archivo con decoder y tokenizer.json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B, un transformer decoder-only denso de aproximadamente 0.75B parametros. Sobre esa base se aplica un ajuste LoRA con rank 16, alpha 32, learning rate `1e-4` y 1 epoca. El entrenamiento parte de un banco de preguntas escolares redactado por el autor: 1.161 preguntas de entrenamiento y 427 de retencion (holdout). Se recolectaron 849 registros de tarea en cuatro condiciones (pensamiento / no pensamiento x con herramienta / sin herramienta), de los cuales se conservaron 575 trayectorias que superaron la validacion por respuesta o por test. A las trayectorias sin herramienta se les anadio contexto de herramienta y se filtro por longitud total no superior a 2.600 tokens, quedando 891 ejemplos efectivos de entrenamiento.

Tras el merge de LoRA, el modelo se calibra con GPTQ y se somete a 300 pasos de destilacion para producir el paquete Q4. El proceso de rejection sampling implica que solo se conservan las trayectorias cuya respuesta final coincide con la esperada o pasa una comprobacion automatica, lo que actua como filtro de calidad sin necesidad de un reward model externo. No se documenta en la informacion disponible el uso de RLHF, DPO ni datos de preentrenamiento adicionales; el ajuste se limita al corpus escolar descrito.

## Capacidades

- Generacion de texto en chino e ingles, orientada a preguntas de nivel escolar.
- Razonamiento de multiples pasos con modo de pensamiento (etiquetas think) y modo sin pensamiento, ambos contemplados en el entrenamiento.
- Uso de herramientas (tool calling) en el protocolo definido por el autor; las trayectorias con y sin herramienta formaron parte del corpus.
- Resolucion de problemas con verificacion por test, segun el esquema de validacion de trayectorias.
- Ejecucion en nativo (x86_64 con AVX2 y pool de hilos) y en WebAssembly (wasm32, ruta escalar).
- Empaquetado en un unico archivo `.nncoss` que incluye decoder y tokenizer, cargable por el motor nncoss.
- No se documentan capacidades de vision, audio ni agentes multi-turno de largo horizonte.

## Casos de uso

- Estudio de pipelines de rejection sampling: el modelo y su dataset companion permiten reproducir la ronda de RFT sobre una base pequena y comparar la tasa de acierto antes y despues, con las 427 preguntas de holdout como referencia.
- Evaluacion de empaquetado Q4: sirve para probar el motor nncoss y su formato de archivo unico en escenarios de despliegue embebido, comparando la salida del paquete Q4 con el checkpoint f32.
- Inferencia en navegador o en el borde: al compilar el motor a wasm32 y cargar el paquete Q4 (330 MB), se puede ejecutar el modelo en un runtime WebAssembly sin GPU, util para demos educativas o entornos sin aceleracion.
- Prototipado de tutoria escolar automatizada en chino e ingles: el modelo esta ajustado sobre preguntas K-12 y puede emplearse como base para un asistente de practica, siempre con supervision humana y validacion de respuestas.
- Referencia para ajustes LoRA de bajo coste: con rank 16 y una sola epoca, el recetario sirve como plantilla para experimentos de fine-tuning sobre modelos sub-1B en hardware consumer.
- Banco de pruebas de tool calling en modelos pequenos: el corpus incluye trayectorias con protocolo de herramienta, lo que permite medir la fiabilidad del uso de herramientas en un modelo de 0.6B.
- Docencia e investigacion en compresion: la combinacion GPTQ mas destilacion de 300 pasos es un ejemplo reproducible de cuantizacion post-entrenamiento sobre un modelo diminuto.

## Benchmarks y rendimiento

| Metrica | Base Qwen3-0.6B Q4 | school-r1 | Notas |
|---|---|---|---|
| Precision en condicion "no pensamiento + herramienta" | 55,0 % | 76,5 % | Sobre el banco propio del autor; protocolo de herramienta especifico |
| Preguntas de conocimiento (opcion multiple) | referencia | descenso de 11-13 puntos porcentuales | Mismo banco propio |

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores proceden exclusivamente del banco de preguntas redactado por el autor y no son comparables con evaluaciones estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint f32 ocupa 3,0 GB en disco y requiere del orden de 3-4 GB de memoria para cargarse; el paquete Q4 ocupa 330 MB y reduce sustancialmente el requisito, aunque no se documenta la VRAM exacta en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para f32; para Q4 basta con GPUs de gama baja o incluso CPU. No se especifican modelos concretos (A100, H100, RTX 4090) en la documentacion.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas para f32, y en configuraciones mas modestas para Q4.
- Opciones de despliegue: motor nncoss (CLI `nncoss chat`, `nncoss tui`, `nncoss web`), wasmtime para el target wasm32, y transformers para el checkpoint safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se indica que en x86_64 con AVX2 se activan vectorizacion y pool de hilos, mientras que otras arquitecturas nativas y wasm32 usan ruta escalar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nncoss Qwen3-0.6B school-r1 | 751.632.384 | no disponible | Apache-2.0 | Hugging Face, formato safetensors y `.nncoss` | Ajuste RFT sobre banco escolar propio |
| Qwen/Qwen3-0.6B (base) | ~0,6B | no disponible en esta ficha | Apache-2.0 | Hugging Face | Modelo generalista original; referencia directa del ajuste |
| Otros ajustes LoRA de Qwen3-0.6B | ~0,6B | no disponible | variable | Hugging Face | No se dispone de comparativa cuantitativa en la informacion proporcionada |

La comparacion con alternativas de la misma categoria (modelos sub-1B ajustados para tareas escolares) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de escala reducida y de un solo turno: el autor lo describe explicitamente como un experimento de comparacion, no como sustituto de un modelo generalista.
- El corpus de entrenamiento es un banco escolar redactado por el autor, con 891 ejemplos efectivos; el sesgo tematico y de estilo es por tanto muy marcado.
- Perdida de rendimiento en conocimiento: el propio autor reporta un descenso de 11-13 puntos porcentuales en preguntas de conocimiento de opcion multiple tras el ajuste.
- Los resultados de mejora (55,0 % a 76,5 %) solo son validos para el banco propio y el protocolo de herramienta definido; no deben extrapolarse a otros benchmarks.
- Riesgo de alucinacion elevado en un modelo de 0.6B, especialmente fuera del dominio escolar; requiere verificacion de respuestas en cualquier uso en produccion.
- Cobertura linguistica limitada a chino e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera pobre.
- El paquete Q4 depende del motor nncoss y de su formato propietario; no es directamente cargable por otras herramientas de inferencia.
- Los archivos publicados no estan incluidos en la validacion CI del proyecto nncoss, segun indica el autor.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse los avisos de licencia y atribucion correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/w732857315/nncoss-Qwen3-0.6B-school
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/w732857315/nncoss-qwen3-0.6b-school-r1-data
- Repositorio del motor nncoss: https://github.com/732857315/nncoss
- Documentacion de experimentos: `docs/brain-experiments.md` y `docs/decisions.md` dentro del repositorio anterior
