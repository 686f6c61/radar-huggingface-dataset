# reaperdoesntknow/DualMind-GGUF

## Resumen

DualMind-GGUF es la version cuantizada en formato GGUF del modelo DualMind, un modelo de lenguaje de 1.700 millones de parametros desarrollado por Convergent Intelligence LLC (Research Division) y publicado por el usuario reaperdoesntknow en Hugging Face. El modelo implementa una arquitectura de razonamiento de "doble cognicion": genera un razonamiento libre en un bloque `<explore>`, lo somete a una autocrítica adversarial en un bloque `<examine>` y, finalmente, sintetiza una respuesta limpia en un bloque `<response>`. Esta estructura convierte el razonamiento en un proceso dialectico interno dentro de unos pesos compartidos.

El modelo se deriva de la cadena de destilacion Qwen3-1.7B → DistilQwen3 (uncensored) → Disctil (refinado con DISC) → TKD desde Qwen3-30B-A3B-Thinking → DualMind SFT sobre el dataset LogicInference_OA. Esta version GGUF esta pensada para inferencia local en CPU y GPUs de gama baja (a partir de 6 GB de VRAM), con cuatro niveles de cuantizacion (F16, Q8_0, Q5_K_M y Q4_K_M) compatibles con llama.cpp, Ollama y LM Studio.

Su relevancia actual reside en la propuesta de "inteligencia convergente" del autor: obtener capacidades de razonamiento y autocorreccion en un modelo pequeno mediante destilacion estructurada y un bucle interno de critica, en lugar de escalar el numero de parametros. La licencia Apache 2.0 facilita su adopcion comercial y su experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B) con bucle de razonamiento explicito explore/examine/response |
| Parametros totales | 2.031.739.904 (segun safetensors del modelo base); la model card indica 1.7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base se distribuye en SafeTensors/BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only derivado de Qwen3-1.7B. Su rasgo diferencial es la arquitectura de "doble cognicion", que estructura la generacion en tres fases etiquetadas: `<explore>` para razonamiento sin restricciones, derivacion y especulacion; `<examine>` para autocrítica adversarial y deteccion de errores; y `<response>` para la sintesis final a partir del dialogo interno. Segun el autor, se trata de "dialecticas multi-modelo colapsadas en pesos compartidos".

La cadena de entrenamiento documentada es: Qwen3-1.7B → DistilQwen3 (variante sin censura) → Disctil (refinada con DISC) → destilacion de conocimiento desde Qwen3-30B-A3B-Thinking (TKD) → SFT de DualMind sobre el dataset LogicInference_OA. El autor menciona fundamentos matematicos propios (calculo de discrepancia y destilacion topologica del conocimiento) documentados en la model card del modelo base y en papers con DOI. Esta version GGUF preserva, segun el autor, las "fronteras estructurales" aprendidas durante el entrenamiento independientemente de la precision de la cuantizacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en varios pasos mediante el bucle interno explore → examine → response.
- Autocrítica y deteccion de errores dentro del propio proceso de generacion (fase `<examine>`).
- Razonamiento logico y matematico, con enfasis en tareas de inferencia logica (entrenado sobre LogicInference_OA).
- Generacion de codigo: no se documenta de forma explicita en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: el bucle interno de razonamiento es compatible con flujos multi-paso, aunque no se documenta integracion con frameworks de agentes.
- Capacidades multilingues: solo ingles declarado.
- Capacidad especial: modo de "pensamiento" estructurado con etiquetas `<explore>`, `<examine>` y `<response>`.
- Vision y audio: no disponibles.

## Casos de uso

- Razonamiento logico y matematico local: el modelo esta entrenado sobre LogicInference_OA y su bucle explore/examine le permite abordar demostraciones y derivaciones paso a paso en equipos sin GPU dedicada, gracias a las cuantizaciones Q4_K_M (1,1 GB) y Q5_K_M (1,3 GB).
- Despliegue en edge y dispositivos con recursos limitados: con Q4_K_M (~1,1 GB) cabe en CPU y en GPUs de 6 GB de VRAM, lo que permite ejecutar razonamiento asistido en portatiles, mini-PC o entornos embebidos mediante llama.cpp u Ollama.
- Prototipado de pipelines de autocorreccion: la separacion explicita entre `<explore>` y `<examine>` permite inspeccionar y filtrar el razonamiento intermedio, util para construir verificadores o sistemas de doble pasada en investigacion.
- Educacion y tutoria de logica: el modelo puede mostrar su derivacion y su critica interna, lo que facilita generar explicaciones paso a paso para ejercicios de logica y matematicas.
- Experimentacion en destilacion de conocimiento: al ser un modelo pequeno con linaje documentado (Qwen3-1.7B → DistilQwen3 → Disctil → DualMind), sirve como banco de pruebas para estudiar tecnicas de destilacion y autocrítica.
- Asistentes de analisis offline: en entornos sin conectividad, la version GGUF permite ejecutar un asistente de razonamiento en local con Ollama o LM Studio, manteniendo los datos en el dispositivo.
- Evaluacion comparativa de tecnicas de razonamiento: util para investigadores que quieran contrastar el enfoque de doble cognicion frente a modelos de razonamiento estandar del mismo tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB (Q4_K_M), 1,3 GB (Q5_K_M), 1,8 GB (Q8_0) y 3,4 GB (F16) para los pesos; anadir overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB de VRAM para las cuantizaciones Q4_K_M y Q5_K_M; Q8_0 y F16 requieren mas margen (8 GB o mas recomendable). No se documentan requisitos para A100 o H100, innecesarios por el tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama (imagen publicada `reaperdoesntrun/DualMinded-1.7B`), LM Studio y cualquier runtime compatible con GGUF.
- Parametros de generacion recomendados por el autor: temperature 0.6, top_p 0.9, repeat_penalty 1.3 (importante para evitar bucles de enumeracion), num_predict 512–1024.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DualMind-GGUF | ~1,7B (2,03B reales) | no disponible | GGUF | Apache 2.0 | Razonamiento explore/examine/response; solo ingles |
| Qwen3-1.7B (modelo base de la cadena) | 1,7B | no disponible en esta ficha | SafeTensors, GGUF | Apache 2.0 | Modelo generalista multilingue de Alibaba |
| Qwen3-30B-A3B-Thinking (profesor de destilacion) | 30B totales (3B activos, MoE) | no disponible en esta ficha | SafeTensors | Apache 2.0 | Modelo profesor usado para TKD; mucho mayor |
| DualMinded-Qwen3-1.7B (variante del mismo autor) | 1,7B | no disponible | BF16, GGUF | Apache 2.0 | Entrenado con trazas de razonamiento de Opus 4.6 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cuantitativo con estas alternativas.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- No se han publicado benchmarks, por lo que el rendimiento real frente a modelos del mismo tamano no esta verificado de forma independiente.
- Riesgo de bucles de enumeracion: el propio autor recomienda un `repeat_penalty` de 1.3 para mitigarlos, lo que sugiere una tendencia conocida a repetir listas.
- Riesgo de alucinacion inherente a modelos de 1,7B, especialmente en tareas de conocimiento factual; el bucle de autocrítica no garantiza correccion.
- El modelo base se describe como derivado de una variante "uncensored" (DistilQwen3), lo que puede implicar menor alineacion de seguridad en determinados temas.
- La model card incluye afirmaciones teoricas (calculo de discrepancia, destilacion topologica) que no se acompanan de resultados empiricos en la informacion disponible.
- El numero de parametros declarado en la model card (1,7B) difiere del recuento real de safetensors (2,03B); conviene verificar el tamano efectivo antes de dimensionar el despliegue.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base (Qwen3) y de los datasets de entrenamiento.
- Contexto maximo no documentado: planificar el despliegue con un limite conservador hasta verificarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Modelo base (SafeTensors): https://huggingface.co/reaperdoesntknow/DualMind
- Variante Opus: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante thinking: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Version GGUF de la variante Opus: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Paper de metodologia: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Paper "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Paper "Discrepancy Calculus": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
