# reaperdoesntknow/DualMind-GGUF

## Resumen

DualMind-GGUF es la distribucion cuantizada en formato GGUF del modelo DualMind, un modelo de lenguaje de 1,7B parametros desarrollado por Convergent Intelligence LLC (Research Division) y publicado por el usuario reaperdoesntknow. El modelo implementa una arquitectura de "cognicion dual" en la que el propio modelo genera primero un razonamiento libre (etiqueta explore), despues una autocrítica adversarial (etiqueta examine) y finalmente una respuesta sintetizada (etiqueta response), todo dentro de los mismos pesos.

La relevancia de esta publicacion reside en que permite ejecutar el modelo en hardware de consumo y en el borde (edge), con cuantizaciones que van desde F16 (~3,4 GB) hasta Q4_K_M (~1,1 GB), compatible con llama.cpp, Ollama y LM Studio. La cadena de entrenamiento parte de Qwen3-1.7B y pasa por destilacion de conocimiento desde Qwen3-30B-A3B-Thinking, seguida de un SFT sobre el dataset LogicInference_OA.

El repositorio acumula 3.772 descargas y esta publicado bajo licencia Apache 2.0, con soporte exclusivo para ingles y un total de 2.031.739.904 parametros en los pesos completos segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-1.7B con esquema de razonamiento dual (explore/examine/response) |
| Parametros totales | 2.031.739.904 (~1,7B segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en SafeTensors/BF16) |

## Arquitectura y entrenamiento

DualMind se construye sobre la arquitectura transformer de Qwen3-1.7B y anade un esquema de razonamiento en tres fases dentro de una unica generacion: una fase de exploracion sin restricciones, una fase de autocrítica adversarial orientada a la deteccion de errores y una fase de sintesis final. La model card describe este enfoque como "dialectica multi-modelo colapsada en pesos compartidos", es decir, el modelo aprende a razonar, criticarse y responder sin necesidad de invocar modelos separados.

La linea de entrenamiento documentada es: Qwen3-1.7B, seguido de DistilQwen3 (sin censura), Disctil (refinado con DISC), destilacion de conocimiento desde Qwen3-30B-A3B-Thinking (TKD) y finalmente un SFT sobre el dataset LogicInference_OA. La documentacion menciona fundamentos matematicos propios (Calculo de Discrepancias y Destilacion Topologica de Conocimiento) que, segun el autor, quedan codificados en los pesos y se preservan tras la cuantizacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento estructurado mediante el bucle explore, examine y response, con autocrítica interna antes de responder.
- Razonamiento logico y matematico, orientado por el dataset LogicInference_OA empleado en el SFT.
- Resolucion de problemas multi-paso gracias a la fase de exploracion y a la revision posterior.
- Capacidad de seguir instrucciones con formato de prompt especifico (`##USER:` seguido de la etiqueta explore).
- Compatibilidad con runtimes GGUF (llama.cpp, Ollama, LM Studio) y endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, vision, audio ni agentes en la informacion disponible.

## Casos de uso

- Inferencia local en portatiles y equipos sin GPU dedicada: la cuantizacion Q4_K_M (~1,1 GB) permite ejecutar el modelo en CPU con llama.cpp, con parametros recomendados de temperatura 0,6, top_p 0,9 y repeat_penalty 1,3 para evitar bucles de enumeracion.
- Despliegue en el borde (edge) y dispositivos con 6 GB de VRAM o menos: la model card indica explicitamente compatibilidad con GPU de 6 GB, lo que habilita asistentes locales en mini-PC y estaciones de trabajo modestas.
- Razonamiento logico y demostraciones matematicas: el prompt de ejemplo de la model card plantea demostrar que toda sucesion convergente es de Cauchy, un escenario donde la fase explore y examine ayuda a estructurar la derivacion antes de la respuesta final.
- Integracion en Ollama para prototipado rapido: el modelo esta publicado como `reaperdoesntrun/DualMinded-1.7B` en Ollama, lo que permite desplegarlo con un solo comando para pruebas de concepto.
- Generacion de respuestas con autoverificacion en aplicaciones de bajo coste: el bucle interno de critica reduce errores evidentes en tareas de clasificacion, extraccion o resumen sin requerir un segundo modelo verificador.
- Investigacion sobre destilacion de conocimiento y arquitecturas de cognicion dual: el modelo sirve como caso de estudio reproducible de la cadena Qwen3-1.7B a DualMind, con papers y DOI asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,1 GB (Q4_K_M) y ~3,4 GB (F16), segun el archivo GGUF elegido.
- GPU recomendadas: la model card indica compatibilidad con GPU de 6 GB o menos; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB de VRAM o mas (por ejemplo, gama RTX xx60 en adelante) usando Q4_K_M o Q5_K_M; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y runtimes compatibles con GGUF; el modelo aparece marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind-GGUF | ~1,7B (2.031.739.904) | no disponible | Razonamiento dual con autocrítica | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen3-1.7B (base de la cadena) | ~1,7B | no disponible | Transformer estandar | Apache 2.0 (segun Qwen3) | Hugging Face, multiples runtimes |
| DualMinded-Qwen3-1.7B | ~1,7B | no disponible | Variante con trazas de razonamiento Opus 4.6 | Apache 2.0 | BF16 y GGUF en Hugging Face |
| Dualmind-Qwen-1.7B-Thinking | ~1,7B | no disponible | Variante con deliberacion extendida | Apache 2.0 | BF16 en Hugging Face |

La comparativa se limita a la propia familia DualMind y a su base Qwen3-1.7B, ya que la informacion disponible no incluye datos de rendimiento frente a otros modelos de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3-1.7B y de una variante "uncensored" de DistilQwen3, es previsible que herede sesgos del corpus de entrenamiento y una menor alineacion de seguridad.
- Riesgo de alucinacion: presente como en cualquier modelo de 1,7B; la fase de autocrítica mitiga pero no elimina errores, y la model card advierte de bucles de enumeracion que requieren repeat_penalty 1,3.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de la licencia del modelo base Qwen3-1.7B.
- Caveats para produccion: el modelo no declara soporte de tool calling ni de agentes; la cuantizacion GGUF puede degradar ligeramente la calidad respecto a BF16; el pipeline no esta declarado en el Hub y la documentacion metodologica depende de papers externos con DOI.
- El nombre del modelo en Ollama (`reaperdoesntrun/DualMinded-1.7B`) difiere del ID del repositorio, lo que puede generar confusion en despliegues automatizados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Modelo base (SafeTensors): https://huggingface.co/reaperdoesntknow/DualMind
- Variante Opus: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante thinking: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Variante GGUF Opus: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Metodologia (DOI 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper Structure Over Scale (DOI 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Paper Discrepancy Calculus (DOI 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
