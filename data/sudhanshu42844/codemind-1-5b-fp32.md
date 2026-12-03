# sudhanshu42844/codemind-1.5b-fp32

## Resumen

CodeMind 1.5B es un modelo de autocompletado de codigo especializado en rellenar el hueco entre lo que precede y lo que sigue al cursor (fill-in-the-middle, FIM) en Python, Java, JavaScript y TypeScript. Lo desarrolla Sudhanshu Shukla dentro de su laboratorio (Sudhanshu Shukla's AI Lab) y se distribuye bajo licencia Apache-2.0. Parte del modelo base Qwen2.5-Coder-1.5B, sobre el que se aplican dos etapas de entrenamiento: un ajuste supervisado con 2.000.000 de ejemplos FIM y un posterior alineamiento con DPO sobre 402 pares de preferencia generados a partir de la ejecucion de tests unitarios.

El interes del modelo reside en su tamano reducido (1.777 millones de parametros reales, 1.540 millones declarados) y en que esta pensado para ejecutarse en local, de modo que el codigo del usuario no abandona su maquina. Esta ficha cubre la version FP32 (pesos en float32, unos 7,1 GB), publicada el 2 de diciembre de 2026, que conserva los pesos originales tras las dos etapas de entrenamiento.

Arquitectonicamente es un transformer denso de tipo `Qwen2ForCausalLM` con 28 capas, atencion hibrida (ventana deslizante de 96 tokens en tres de cada cuatro capas y atencion causal completa en la cuarta) y 12 cabezas de atencion con 2 cabezas clave-valor (GQA). No incorpora modo thinking, vision ni tool calling nativo; su proposito es estrictamente la completacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso `Qwen2ForCausalLM` (28 capas, hidden size 1.536, 12 cabezas de atencion, 2 cabezas KV) |
| Parametros totales | 1.777.088.000 (dato real de safetensors); 1.540 millones declarados en la model card |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens en entrenamiento (SFT); contexto nativo del modelo base no detallado en la informacion disponible |
| Tipos de cuantizacion | No se publican cuantizaciones oficiales; los pesos se distribuyen en float32 y la model card sugiere bfloat16 para inferencia (unos 3,5 GB) |
| Idiomas soportados | Ingles (documentado); lenguajes de programacion: Python, Java, JavaScript, TypeScript |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (float32, `model.safetensors`, ~7,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-Coder-1.5B: transformer causal denso con 28 capas, atencion por grupos (GQA) con 12 cabezas de consulta y 2 de clave-valor, y embeddings de entrada y salida atados. La atencion es hibrida: tres de cada cuatro capas usan una ventana deslizante de 96 tokens y la cuarta emplea atencion causal completa, lo que reduce el coste computacional en secuencias largas. El entrenamiento se realizo en dos fases.

La primera fase fue un ajuste supervisado sobre 2.000.000 de ejemplos FIM en los cuatro lenguajes, con contexto de 512 tokens, 31.250 pasos de 64 ejemplos y unas 4,6 horas en Cloud TPU v6e. La segunda fase aplico DPO (perdida sigmoide, beta = 0,1) sobre 402 pares de preferencia construidos sin anotacion humana: para cada problema se muestrearon 8 completaciones (temperatura 0,9, top-p 0,95) y se ejecutaron sus tests unitarios con `python`, `node`, `tsc` + `node` o `javac` + `java`; los pares enfrentan una completacion que pasa los tests contra otra que falla. Se usaron 381 pares para entrenamiento y 21 en reserva, con una sola epoca, optimizador Adafactor (lr 5e-6) y 27 minutos en una TPU v6e. Estrictamente se trata de aprendizaje por refuerzo a partir de retroalimentacion de ejecucion, no de un reward model aprendido. La fase SFT tambien entreno adaptadores dispersos (mezcla de expertos de bajo rango, top-2 de 4, en las dos ultimas capas), pero esos adaptadores no forman parte de este checkpoint, y el DPO solo actualizo los pesos densos.

## Capacidades

- Completacion de codigo fill-in-the-middle (FIM) mediante los tokens `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>` heredados de Qwen2.5-Coder.
- Generacion de codigo en Python, Java, JavaScript y TypeScript.
- Generacion de texto autoregresiva estandar al ser un modelo causal (`text-generation`).
- Uso conversacional basico segun los tags del repositorio, aunque el entrenamiento se centra en FIM.
- No dispone de tool calling ni function calling nativo documentado.
- No dispone de soporte de agentes ni de razonamiento multi-paso explicito.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles como idioma natural; el resto de capacidades son de codigo.

## Casos de uso

- Autocompletado en el editor: el modelo rellena el cuerpo de una funcion a partir del prefijo y el sufijo del cursor usando FIM, lo que permite integrarlo en extensiones de VS Code, Neovim o JetBrains sin enviar codigo a la nube.
- Asistencia offline en entornos con requisitos de privacidad: al ejecutarse en local (unos 3,5 GB en bfloat16), encaja en equipos de desarrollo con politicas que prohiben enviar codigo a servicios externos, como banca o sanidad.
- Generacion de tests unitarios esbozados: dado el encabezado de una funcion y una llamada de ejemplo, el modelo puede proponer aserciones o casos de prueba, aunque deben revisarse por el riesgo de alucinacion.
- Relleno de fragmentos en refactorizaciones: en tareas de completar ramas de un `switch` o bloques `if/else` incompletos, el FIM resulta especialmente util porque el modelo ve el contexto posterior al hueco.
- Soporte en notebooks y scripts de ciencia de datos: completar celdas de Python con llamadas a pandas o numpy a partir de la celda anterior y la siguiente, con latencia baja en portatil.
- Generacion de codigo en pipelines de CI/CD: como paso de sugerencia o de autocompletado en revisiones, con validacion posterior obligatoria mediante ejecucion de tests, ya que el modelo no garantiza correccion.
- Prototipado rapido en JavaScript/TypeScript: completar funciones de utilidad en proyectos web pequenos donde no se justifica un modelo mayor.

## Benchmarks y rendimiento

| Etapa | Metrica | Resultado |
|---|---|---|
| SFT | Perplejidad de validacion en tokens del hueco (split FIM reservado) | 10,7 (perdida 2,571 → 2,370) |
| SFT | Muestra local HumanEval / HumanEval+ (10 tareas) | 4/10 · 4/10 |
| SFT | Muestra local MBPP / MBPP+ (8 tareas) | 2/8 · 1/8 |
| DPO | Precision de preferencia en pares reservados | 81% (17 de 21; azar = 50%) |
| DPO | Perdida DPO en reserva | 0,693 → 0,456 |
| DPO | Margen de recompensa en reserva | 0,82 |

Los resultados de generacion de codigo provienen de una muestra local de 18 tareas y no de benchmarks completos. La precision de preferencia mide como ordena el modelo una completacion correcta frente a una incorrecta, no es un pass@1, y no se ha ejecutado una comparacion pass@1 antes y despues del DPO sobre benchmarks completos.

## Requisitos de hardware

- VRAM estimada: unos 7,1 GB en float32; unos 3,5 GB en bfloat16; en cuantizaciones de 4 bits (no oficiales) podria bajar a 1,5-2 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para float32 (RTX 3070/4060 Ti o superiores); para bfloat16 basta con 4-6 GB (RTX 3060, RTX 4060, T4).
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6 GB o mas en bfloat16.
- Opciones de despliegue: `transformers` con `accelerate` (`device_map="auto"`), `text-generation-inference` (etiqueta del repo), y conversion a GGUF para llama.cpp u Ollama si se genera la cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo base de 1,5B sugiere decenas de tokens por segundo en GPU de consumo, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| CodeMind 1.5B (este) | 1,54B declarados / 1,777B reales | 512 en entrenamiento | Apache-2.0 | FIM en 4 lenguajes, ajuste DPO por ejecucion |
| Qwen2.5-Coder-1.5B (base) | 1,54B | 32.768 tokens (nativo del base) | Apache-2.0 | Generacion y FIM general, sin DPO especifico |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 32.768 tokens | Apache-2.0 | Instrucciones y chat, no especializado en FIM |
| CodeLlama-1.3B (referencia de tamano) | 1,3B | 16.384 tokens | Llama 2 custom | Generacion y FIM, sin datos de DPO por ejecucion |

La comparativa se limita al mismo rango de tamano; no se dispone de resultados de benchmarks completos de CodeMind que permitan una comparacion cuantitativa fiable frente a estos modelos.

## Limitaciones y advertencias

- Evaluacion muy reducida: los resultados provienen de 18 tareas y 21 pares reservados, no de benchmarks completos; no deben interpretarse como pass@1.
- Solo pesos densos: los adaptadores MoE de bajo rango entrenados en la fase SFT no estan incluidos en el checkpoint.
- Contexto de entrenamiento corto (512 tokens): la calidad en archivos largos no esta probada y puede degradarse.
- Enfoque a nivel de funcion: los problemas de preferencia son funciones autocontenidas; la completacion a nivel de repositorio no se ha evaluado.
- Riesgo de codigo incorrecto, inseguro o con licencias incompatibles, como en cualquier modelo de codigo; requiere revision y ejecucion de tests antes de produccion.
- Idioma natural limitado al ingles; no se documenta soporte de castellano.
- Licencia Apache-2.0 permisiva para uso comercial, pero sin garantias del autor.
- No dispone de tool calling, agentes ni modo thinking, lo que limita su uso en flujos agenticos.
- El modelo fue creado con fecha futura (diciembre de 2026) y tiene muy pocas descargas (92) y cero likes, lo que sugiere escasa validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sudhanshu42844/codemind-1.5b-fp32
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Laboratorio del autor: https://su394611-del.github.io/codemind/
- Dataset HumanEval+ (EvalPlus): https://huggingface.co/datasets/evalplus/humanevalplus
- Dataset MultiPL-E: https://huggingface.co/datasets/nuprl/MultiPL-E
- Paper de referencia FIM (arxiv:2207.14255): https://arxiv.org/abs/2207.14255
- Paper de DPO (arxiv:2305.18290): https://arxiv.org/abs/2305.18290
