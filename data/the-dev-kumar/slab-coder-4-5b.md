# the-dev-kumar/slab-coder-4.5b

## Resumen

slab-coder-4.5b es un modelo de lenguaje especializado en código, publicado por the-dev-kumar y desarrollado por TheOrionic como modelo de investigación. Se distribuye como pesos preentrenados (no ajustados para chat) y su propósito es la compleción de texto y código. Su principal singularidad es arquitectónica: combina un backbone transformer compacto de 0,93B parámetros con una memoria entrenada de 3,62B parámetros implementada como capas de "slabs", lo que da un total de aproximadamente 4,55B parámetros.

El modelo no es un modelo de Transformers estándar y no se ejecuta con las librerías habituales (transformers, vLLM o llama.cpp). Requiere el motor propio mpengine, escrito en Rust, que permite ejecutarlo en máquinas sin GPU y con 8 GB de RAM mediante conversión a int8. Esta característica lo hace relevante para entornos con recursos muy limitados o para investigación sobre arquitecturas alternativas a la atención densa.

Con una ventana de contexto de 4.096 tokens y 419B tokens de entrenamiento (68% código, 20% inglés, 10% matemáticas y 2% hindi), el modelo se posiciona como una prueba de concepto de memoria parametrizada entrenada, no como un competidor directo de los modelos de código comerciales. Sus resultados en HumanEval (30,5) y MBPP (36,8) quedan por debajo de alternativas mucho más pequeñas en parámetros pero con más tokens de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone compacto y capas de memoria "slab" (router + atención sobre filas entrenadas) |
| Parametros totales | 4,55B (0,93B backbone + 3,62B memoria) |
| Parametros activos | No aplica como MoE clásico; el router selecciona 4 slabs por token |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | int8 (q8) mediante mpengine; no se documentan otras |
| Idiomas soportados | Inglés (entrenamiento con 2% de hindi, sin soporte declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | msgpack (parámetros Flax); tokenizer en JSON |
| Capas x anchura, cabezas | 24 x 1792, 14 cabezas |
| Capas de memoria / slabs totales | 8 capas de memoria, 16 slabs, 3.072 slabs en total |
| Tamano de slab | 4.096 filas de clave y valor entrenadas |
| Tokens de entrenamiento | 419B |
| Tamano del repo | 11,0 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con 24 capas y anchura 1792 con 14 cabezas de atención, pero sustituye el bloque feed-forward en dos de las capas por una memoria entrenada. Cada capa de memoria contiene slabs: tablas de 4.096 filas de claves y valores que son parámetros entrenados, no texto. Un router selecciona 4 slabs por token y el token atiende sobre las filas de esos slabs. En total hay 8 capas de memoria con 16 slabs cada una, sumando 3.072 slabs. La memoria no almacena texto recuperable; sus filas son pesos del modelo.

El entrenamiento utilizó 419B tokens de datasets públicos con una composición de aproximadamente 68% código, 20% inglés, 10% matemáticas y 2% hindi. Se eliminaron documentos que declaraban una identidad de modelo o que solapaban con benchmarks conocidos de código y matemáticas, una práctica de descontaminación explícita. No se documenta el uso de RLHF, DPO ni ajuste por instrucciones; el modelo es estrictamente preentrenado para compleción. El entrenamiento se realizó con Cloud TPUs de Google mediante el programa TPU Research Cloud (TRC). No se especifican detalles sobre la función de pérdida más allá de la entropía cruzada reportada (1,333 nats por token en held-out) ni sobre técnicas como decodificación especulativa.

## Capacidades

- Generación y compleción de texto y código en inglés, orientada a continuar prompts como firmas de función o fragmentos de código.
- Compleción de código en Python verificada por el autor en el motor mpengine (compleción greedy de un prompt corto).
- Razonamiento matemático básico derivado del 10% de datos de matemáticas en el entrenamiento.
- Capacidad multilingüe muy limitada: inglés como idioma principal y presencia marginal de hindi (2%), sin evaluación publicada.
- No es un modelo de chat: no hay ajuste por instrucciones ni formato conversacional.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explícito (thinking mode), visión ni audio.
- El router de memoria permite, en teoría, lecturas parciales de slabs (`--slab-rows 32`) para reducir el coste de inferencia, aunque el autor advierte que los pesos no fueron entrenados para ello y no se ha medido la pérdida en ese régimen.

## Casos de uso

- Investigación sobre arquitecturas de memoria parametrizada: el modelo sirve como banco de pruebas para estudiar cómo un router sobre slabs entrenados sustituye a capas feed-forward densas, comparando pérdida y calidad frente a transformers equivalentes.
- Compleción de código en entornos sin GPU: con mpengine y conversión a int8, el modelo cabe en 8 GB de RAM y puede ofrecer autocompletado local en estaciones de trabajo modestas o servidores de bajo coste.
- Prototipado de asistentes de código offline: al no requerir GPU ni servicios en la nube, se puede integrar en herramientas de edición que necesiten sugerencias de código sin conexión.
- Evaluación de motores de inferencia alternativos: mpengine es un motor en Rust con conversión a int8 y lectura parcial de slabs, útil para comparar latencia y consumo de memoria frente a llama.cpp u otros motores en el mismo hardware.
- Docencia y experimentación académica: la licencia Apache 2.0 y el tamaño manejable permiten usar el modelo en cursos sobre arquitecturas transformer, routing y memorias entrenadas.
- Generación de fragmentos de código para pruebas unitarias o scaffolding: dado su rendimiento limitado en HumanEval y MBPP, es adecuado para borradores que un desarrollador revisará, no para generación autónoma en producción.
- Estudio de descontaminación de datasets: el modelo documenta la eliminación de documentos que solapan con benchmarks, lo que lo convierte en un caso de referencia para investigar prácticas de limpieza de datos.

## Benchmarks y rendimiento

Resultados del arnés propio del autor, decodificación greedy, primer intento:

| Modelo | HumanEval | MBPP |
|---|---|---|
| slab-coder-4.5b | 30,5 | 36,8 |
| Qwen2.5-Coder-1.5B base (≈13x más tokens de entrenamiento) | 39,6 | 53,0 |

Pérdida en held-out: 1,333 (entropía cruzada, nats por token). En el motor mpengine, con conversión int8 (8,3 GB) y una máquina con 8 GB de RAM sin GPU, la velocidad en una prueba no optimizada fue de aproximadamente 1 token/s. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el flujo documentado; el modelo se ejecuta en CPU. En int8 ocupa 8,3 GB de pesos, por lo que requiere al menos 8 GB de RAM (el autor lo ejecutó en una máquina con 8 GB).
- GPU recomendadas: no se documenta soporte de GPU en mpengine; el flujo oficial es CPU.
- Cabe en GPU de consumo: no hay datos publicados sobre ejecución en GPU; el motor documentado es CPU-only.
- Opciones de despliegue: exclusivamente mpengine (Rust, compilación con `cargo build --release`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 1 token/s en la prueba no optimizada del autor, con lecturas completas de slab y con `--slab-rows 32`. No hay cifras de latencia por token ni de throughput en otros hardware.
- Almacenamiento: el repo pesa 11 GB (pesos Flax en msgpack); tras conversión a int8, 8,3 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | MBPP | Licencia | Motor |
|---|---|---|---|---|---|---|
| slab-coder-4.5b | 4,55B (0,93B backbone + 3,62B memoria) | 4.096 | 30,5 | 36,8 | Apache 2.0 | mpengine |
| Qwen2.5-Coder-1.5B base | 1,5B | 32.768 | 39,6 | 53,0 | Apache 2.0 | transformers, vLLM, llama.cpp, etc. |
| Qwen2.5-Coder-7B base | 7B | 32.768 | no disponible en la información | no disponible en la información | Apache 2.0 | transformers, vLLM, llama.cpp, etc. |

La comparación directa con Qwen2.5-Coder-1.5B base es la única que aporta el autor: pese a tener aproximadamente tres veces más parámetros totales, slab-coder-4.5b obtiene resultados inferiores en HumanEval y MBPP, y su contexto es ocho veces menor. La ventaja diferencial no es la calidad, sino la posibilidad de ejecución en CPU con 8 GB de RAM mediante un motor propio. No se dispone de datos de benchmarks para Qwen2.5-Coder-7B en la información proporcionada.

## Limitaciones y advertencias

- Un solo entrenamiento y una sola semilla; los conjuntos de prueba son pequeños, por lo que los resultados tienen alta varianza y no deben generalizarse.
- Sin entrenamiento ni evaluación de seguridad: las salidas pueden ser incorrectas, inseguras u ofensivas.
- No es un modelo de chat ni está ajustado por instrucciones; usarlo en un pipeline conversacional requiere envoltorio propio y no está validado.
- Contexto de solo 4.096 tokens, insuficiente para tareas de repositorio completo o conversaciones largas.
- Idiomas: solo inglés declarado; el 2% de hindi no constituye soporte multilingüe evaluado.
- Riesgo de alucinación en código: los benchmarks (30,5 HumanEval) indican que más de dos tercios de las compleciones no pasan las pruebas, por lo que no es apto para generación autónoma en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento provienen de datasets públicos cuyos términos debe verificar el usuario.
- Dependencia de un motor no estándar (mpengine): no hay soporte en ecosistemas consolidados, lo que limita integración, herramientas y mantenimiento a largo plazo.
- El modo `--slab-rows 32` no fue entrenado y su pérdida no se ha medido; usarlo puede degradar la calidad de forma no cuantificada.
- El formato de pesos es msgpack (Flax), no safetensors ni GGUF, lo que complica la interoperabilidad.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/the-dev-kumar/slab-coder-4.5b
- Motor mpengine (GitHub): https://github.com/theorionic/mpengine
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
