# the-dev-kumar/slab-coder-4.5b-32k

## Resumen

slab-coder-4.5b-32k es un modelo de generación de texto orientado a código desarrollado por TheOrionic (publicado en Hugging Face por el usuario the-dev-kumar). Se trata de un fine-tune supervisado del modelo base slab-coder-4.5b, al que se le ha extendido la ventana de contexto hasta 32.768 tokens mediante YaRN (factor 8) y se le ha aplicado un primer ajuste con datos de agentes y conversación. Es un modelo de investigación, no un producto listo para producción.

La característica diferencial es su arquitectura: un backbone transformer compacto de 0,93B parámetros combinado con una memoria entrenada de 3,62B parámetros que sustituye el bloque feed-forward en dos capas. Un router selecciona 4 slabs (tablas de 4.096 filas entrenadas de clave y valor) por token, y el token atiende sobre esas filas. La memoria no contiene texto: sus filas son parámetros aprendidos.

Es relevante por su planteamiento arquitectónico poco habitual (memoria parametrizada con enrutamiento por token) y por su enfoque de entrenamiento en tareas de agente y shell. Sin embargo, el propio autor advierte que los pesos publicados no han sido evaluados, que como agente es débil y que no ha recibido entrenamiento ni evaluación de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con backbone compacto y memoria entrenada (slabs enrutados) en 2 capas |
| Parámetros totales | 4,55B (0,93B backbone + 3,62B memoria) |
| Parámetros activos | no disponible (no es MoE; el router selecciona slabs, no expertos) |
| Longitud de contexto | 32.768 tokens (YaRN, factor 8) |
| Tipos de cuantización | q8 en mpengine (conversión `--dtype q8`); otras no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Flax parameters en `model.msgpack` (11 GB), más `model.config.json` y `tokenizer.json` |

Otros datos: 24 capas x anchura 1792, 14 cabezas; 8 capas de memoria y 16 slabs en total, 3.072 slabs; tokenizer byte-level BPE de 65.536 tokens.

## Arquitectura y entrenamiento

El modelo combina un backbone transformer de 24 capas y anchura 1792 con 14 cabezas de atención, y una memoria entrenada que reemplaza el bloque feed-forward en dos de las capas. La memoria se organiza en 3.072 slabs, cada uno con 4.096 filas de clave y valor entrenadas. Para cada token, un router elige 4 slabs y el token atiende sobre sus filas. No es un modelo de Transformers estándar: requiere el motor propio mpengine, escrito en Rust, para su conversión y ejecución.

El entrenamiento se realizó en tres fases: primero el modelo de 4k, después 13B tokens a 32k de contexto; a continuación un fine-tune supervisado sobre 3,06B tokens de datos de agentes y chat, con la pérdida calculada solo sobre los turnos del asistente; y finalmente 77 pasos adicionales sobre un pequeño conjunto de tareas de agente de shell para que los comandos salgan en el formato correcto. Los datos fueron filtrados por licencia, se redactaron secretos y direcciones de correo, y se eliminaron filas que reclamaban una identidad de modelo. El corpus incluye AgentLogs de RISEN Lab (CC BY 4.0), trayectorias de SWE-agent (MIT), conjuntos de tool calling (Apache-2.0, CC BY 4.0, MIT) y tareas de shell resueltas por openbmb/MiniCPM5-2B (Apache-2.0). El entrenamiento contó con Cloud TPUs de Google TRC.

## Capacidades

- Generación de texto y código en inglés, con formato de prompt basado en tokens especiales (`<|system|>`, `<|user|>`, `<|assistant|>`, `<|shell|>`, `<|/shell|>`, `<|end|>`).
- Soporte de tool calling, según los conjuntos de datos de entrenamiento empleados.
- Ejecución de comandos de shell en el formato esperado, gracias al ajuste final de 77 pasos.
- Razonamiento multi-turno orientado a tareas de agente, con contexto de hasta 32.768 tokens.
- Capacidad de truncar la lectura de slabs (`--slab-rows 32`) para reducir coste, aunque estos pesos no fueron entrenados para ello y la pérdida resultante no se ha medido.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) según la información disponible.

## Casos de uso

- Generación de código asistida en editor: el modelo completa funciones a partir de un prompt como `def fibonacci(n):`, con temperatura 0 para resultados deterministas y contexto suficiente para archivos de tamaño medio.
- Prototipado de pipelines de agente: su formato de tokens `<|shell|>` y su ajuste en trayectorias de SWE-agent permiten experimentar con bucles de ejecución de comandos, siempre con supervisión humana.
- Investigación sobre arquitecturas de memoria parametrizada: sirve como banco de pruebas para estudiar el enrutamiento de slabs y comparar con atención densa o MoE.
- Evaluación de tool calling en entornos controlados: los conjuntos de entrenamiento incluyen tool calling, lo que permite medir su comportamiento en llamadas a funciones.
- Generación de scripts de shell en tareas acotadas: el ajuste específico de formato facilita producir comandos con la sintaxis esperada, aunque la fiabilidad es limitada.
- Fine-tuning posterior sobre dominios concretos: al ser Apache-2.0 y tener un backbone pequeño, es viable reentrenar o ajustar sobre datos propios con recursos moderados.
- Docencia y experimentación con motores de inferencia alternativos: su ejecución mediante mpengine (Rust) permite estudiar flujos de conversión y cuantización q8 fuera del ecosistema Transformers.

## Benchmarks y rendimiento

El autor indica explícitamente que estos pesos no fueron evaluados. El checkpoint 77 pasos anterior (fase 2) obtuvo los siguientes resultados con el harness propio del autor y decodificación greedy:

| Benchmark | Resultado (checkpoint previo, no estos pesos) |
|---|---|
| HumanEval | 33,5 |
| MBPP | 36,8 |

No se han publicado resultados de benchmarks de los pesos publicados en la información disponible. Tampoco hay comparativas con modelos similares.

## Requisitos de hardware

- Tamaño de pesos: 11 GB en `model.msgpack` (Flax). La conversión a q8 en mpengine reduce el espacio en disco y la memoria necesaria, aunque el factor exacto no está documentado.
- VRAM estimada: no disponible con precisión; con q8 y 4,55B parámetros totales, se puede estimar en el orden de 5-7 GB, pero es una estimación, no un dato del autor.
- GPU recomendadas: no disponible. El motor mpengine se compila con Cargo (`cargo build --release`), por lo que se puede ejecutar en CPU y, presumiblemente, en GPU, pero no se especifican requisitos.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas con 8-12 GB o más en q8, pero no hay confirmación del autor.
- Opciones de despliegue: exclusivamente mpengine (https://github.com/theorionic/mpengine). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos, y la arquitectura con memoria parametrizada y motor propio hace difícil una comparación directa con modelos transformer estándar de tamaño similar.

## Limitaciones y advertencias

- Los pesos publicados no han sido evaluados; los únicos números disponibles corresponden a un checkpoint anterior.
- Como agente es débil: en las pruebas de tareas de shell del autor resolvió pocas tareas.
- Sin entrenamiento ni evaluación de seguridad: las salidas pueden ser incorrectas, inseguras u ofensivas.
- Entrenamiento con una sola ejecución y una sola semilla, con conjuntos de prueba pequeños; los resultados no son estadísticamente robustos.
- Solo soporta inglés.
- No es un modelo de Transformers: requiere mpengine y un proceso de conversión previo; no funciona con las herramientas habituales del ecosistema.
- El truncado de slabs (`--slab-rows 32`) no fue entrenado y su pérdida no se ha medido; puede degradar la calidad de forma impredecible.
- Los datos de entrenamiento provienen de conjuntos públicos; es responsabilidad del usuario verificar que sus términos encajan con el uso previsto.
- Licencia Apache-2.0 permite uso comercial, pero las advertencias anteriores desaconsejan su uso en producción sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/the-dev-kumar/slab-coder-4.5b-32k
- Modelo base: https://huggingface.co/the-dev-kumar/slab-coder-4.5b
- Motor de inferencia mpengine: https://github.com/theorionic/mpengine
- Dataset AgentLogs de RISEN Lab: no disponible (enlace no proporcionado)
- Repositorio de SWE-agent: no disponible (enlace no proporcionado)
