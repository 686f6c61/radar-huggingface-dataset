# reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking

## Resumen

Dualmind-Qwen-1.7B-Thinking es un ajuste fino por instrucciones (SFT) del modelo Qwen3-1.7B desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division). Su objetivo es transferir a un modelo pequeno de 1.7B los patrones de razonamiento extendido de un profesor de frontera (Claude Opus 4.6), mediante destilacion de conocimiento sobre trazas de razonamiento filtradas y sin rechazos. El resultado es un modelo de 2.031.739.904 parametros totales con 40.960 tokens de contexto maximo, orientado a generacion de texto y deliberacion multi-fase.

La relevancia del modelo radica en su enfoque metodologico: en lugar de entrenar con datos sinteticos de logica, absorbe cadenas de razonamiento reales donde el profesor retrocede, matiza y reconsidera hipotesis. El modelo hereda la arquitectura Qwen3ForCausalLM (28 capas, GQA con 16 cabezas de consulta y 8 de clave-valor, hidden size 2048) y parte de una cadena de destilacion previa (Disctil-Qwen3-1.7B) que le aporta una base estructural ya refinada. Se distribuye bajo licencia Apache 2.0 y esta pensado para despliegue en entornos con recursos limitados (edge).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, GQA) |
| Parametros totales | 2.031.739.904 (~2.03B; 1.7B efectivos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (max position); entrenado con max seq 4.096 |
| Tipos de cuantizacion | no disponible (pesos en BF16; compatible con cuantizacion estandar de transformers/GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos arquitectonicos adicionales: hidden size 2048, 28 capas, 16 cabezas de consulta y 8 de clave-valor (GQA), dimension de cabeza 128, capa intermedia 6144, vocabulario 151.936, activacion SiLU, precision BF16.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer causal decoder-only con atencion de consulta agrupada (GQA) que reduce el coste de memoria de la cache KV. Sobre esta base se aplico un ajuste fino supervisado (SFT) con TRL SFTTrainer en precision BF16 sobre NVIDIA H100, durante 512 pasos y aproximadamente 7.4 epocas, con una longitud maxima de secuencia de 4.096 tokens. El conjunto de datos principal es nohurry/Opus-4.6-Reasoning-3000x-filtered (unos 2.5M de tokens adicionales de trazas de razonamiento de Claude Opus 4.6 con rechazos eliminados); tambien aparece listado zai-org/LongWriter-6k en los metadatos del repositorio.

La dinamica de entrenamiento muestra convergencia limpia: la perdida de entrenamiento baja de 1.744 a 1.455, la perdida de evaluacion final es 1.406 (por debajo de la de entrenamiento, sin senales de sobreajuste) y la precision de token sube del 61.0% al 67.8%. La tesis del autor (metodologia DualMind) es que el bucle cognitivo explorar-examinar-responder no es un truco arquitectonico sino una senal de entrenamiento: al destilar trazas donde el profesor exhibe razonamiento multi-fase, el estudiante absorbe esa estructura mediante SFT estandar. El modelo base es reaperdoesntknow/DualMinded-Qwen3-1.7B, dentro de una cadena de destilacion que parte de Qwen3-1.7B.

## Capacidades

- Generacion de texto en ingles con cadenas de razonamiento extendidas y deliberacion multi-fase (explorar, reconsiderar, concluir).
- Razonamiento con autocorreccion y navegacion de incertidumbre, heredado de las trazas del profesor.
- Capacidad de generar respuestas largas (ventana de entrenamiento de 4.096 tokens, contexto maximo de 40.960).
- Razonamiento logico y deductivo estructurado (linaje DualMind).
- Conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- No disponible: soporte explicito de tool calling, function calling, agentes, vision, audio o modo thinking con etiquetas think (la model card no lo documenta; el tag "thinking" hace referencia al tipo de datos de entrenamiento).

## Casos de uso

- Asistente de razonamiento en edge: el modelo cabe en GPUs de consumo y puede desplegarse localmente para tareas de analisis y resolucion de problemas en ingles, aprovechando su contexto de 40.960 tokens para documentos largos.
- Generacion de explicaciones didacticas: su entrenamiento en trazas deliberativas lo hace adecuado para producir explicaciones paso a paso con matices y autocorreccion, por ejemplo en tutoria tecnica.
- Prototipado de pipelines de razonamiento multi-paso: util como banco de pruebas de bajo coste para evaluar tecnicas de cadena de pensamiento antes de escalar a modelos mayores.
- Analisis de documentos extensos: con 40.960 tokens de contexto puede procesar informes o articulos completos y sintetizar conclusiones con estructura deliberativa.
- Investigacion en destilacion de conocimiento: sirve como caso de estudio reproducible de transferencia de patrones de razonamiento de un profesor de frontera a un modelo de 1.7B.
- Generacion de texto conversacional en ingles: integrable via transformers o TGI en aplicaciones de chat con requisitos de latencia bajos y hardware modesto.
- Evaluacion comparativa de metodologias DualMind: permite contrastar el efecto del profesor (Opus frente a LogicInference) sobre el mismo estudiante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unicos datos de rendimiento reportados (metricas de entrenamiento, no benchmarks):

| Metrica | Inicio | Fin |
|---|---|---|
| Perdida de entrenamiento | 1.744 | 1.455 |
| Perdida de evaluacion | — | 1.406 |
| Precision de token | 61.0% | 67.8% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4-5 GB para pesos (2.03B parametros) mas cache KV; con cuantizacion a 8 bits o 4 bits el requisito baja a unos 2-3 GB y 1.5-2 GB respectivamente (estimacion basada en el tamano de parametros; no publicada por el autor).
- GPU recomendadas: entrenado en NVIDIA H100; para inferencia es adecuado cualquier GPU con 6-8 GB de VRAM o mas, incluidas RTX 3060, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en BF16 y en tarjetas de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag del Hub), endpoints compatibles; llama.cpp/Ollama/vLLM no estan documentados explicitamente en la informacion disponible.
- Latencia y throughput: no disponibles.
- Parametros de generacion recomendados por el autor: temperatura 0.6-0.8, top_p 0.9, repetition_penalty 1.1-1.2, max_new_tokens 1024-2048.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Senal de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dualmind-Qwen-1.7B-Thinking | ~2.03B | 40.960 | Opus 4.6 Reasoning (2.5M tokens, SFT) | apache-2.0 | Hugging Face |
| DualMind (mismo autor) | ~1.7B (base Qwen) | no disponible | LogicInference | no disponible | Hugging Face |
| TopologicalQwen (mismo autor) | no disponible | no disponible | 30B-Thinking (TKD) | no disponible | Hugging Face |
| Disctil-Qwen3-1.7B (modelo base) | ~1.7B | no disponible | DISC refinement | no disponible | Hugging Face |

La comparativa se limita a la familia del mismo autor, ya que la informacion disponible no incluye datos de benchmarks ni especificaciones de modelos externos comparables.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion inherente a un modelo de 1.7B, especialmente en tareas de conocimiento factual; el entrenamiento en trazas de razonamiento no elimina este riesgo.
- El contexto maximo es de 40.960 tokens, pero el entrenamiento se realizo con secuencias de 4.096; el rendimiento mas alla de esa longitud no esta validado.
- El modelo puede producir razonamiento multi-fase de forma natural; el autor lo presenta como comportamiento deseado, pero en produccion puede alargar las respuestas y aumentar la latencia.
- Sin datos publicados de benchmarks independientes; las unicas metricas son de entrenamiento.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en produccion.
- La model card menciona que los datos provienen de trazas de un modelo de terceros con rechazos eliminados; conviene revisar implicaciones de uso y politicas del proveedor original antes de un despliegue comercial, aunque la licencia del modelo sea Apache 2.0.
- Repositorio de 8.1 GB con pocas descargas (2045) y 1 like en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Modelo base: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Disctil-Qwen3-1.7B: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
