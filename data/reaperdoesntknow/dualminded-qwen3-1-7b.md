# reaperdoesntknow/DualMinded-Qwen3-1.7B

## Resumen

DualMinded-Qwen3-1.7B es un modelo de lenguaje de 1.700 millones de parametros derivado de Qwen3-1.7B, desarrollado por reaperdoesntknow (Convergent Intelligence LLC: Research Division). Su propuesta principal es un bucle cognitivo de tres fases —explorar, examinar y responder— implementado mediante generacion condicionada por rol sobre los mismos pesos, sin parametros adicionales ni enrutamiento. El modelo produce primero un razonamiento libre, despues una autocritica adversarial y finalmente una sintesis limpia de la respuesta.

El entrenamiento combina destilacion de conocimiento multi-profesor desde Qwen3-30B-A3B (variantes Instruct, Thinking y Coder), refinamiento mediante "Discrepancy Calculus" y "Topological Knowledge Distillation", y un ajuste supervisado final (SFT) sobre trazas de razonamiento de Opus 4.6. El resultado es un modelo compacto orientado a despliegue en el borde (edge), con licencia Apache 2.0 y pesos en safetensors y GGUF.

Su relevancia actual radica en explorar si la estructura dialectica de razonamiento (exploracion + autocritica + sintesis) puede reproducirse en un modelo pequeno de 1,7B mediante datos de destilacion de alta calidad, en lugar de escalar parametros. La ficha se basa exclusivamente en la informacion publicada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con generacion condicionada por rol (explore / examine / response) |
| Parametros totales | 2.031.739.904 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la configuracion de entrenamiento usa secuencia maxima de 2048 tokens) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M (GGUF publicados por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,1 GB) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y anade una estructura de "doble cognicion" mediante etiquetas de rol en la generacion: una fase explore para razonamiento sin restricciones, una fase examine para autocritica adversarial y deteccion de errores, y una fase response para la sintesis final. Segun el autor, esto recrea la estructura dialectica de un "array de colision multi-modelo" colapsado en una sola arquitectura, sin parametros ni enrutadores extra.

El pipeline de entrenamiento tiene cuatro etapas: (1) destilacion multi-profesor desde Qwen3-30B-A3B (Instruct, Thinking y Coder) hacia Qwen3-1.7B con perdida ponderada por pruebas y amplificacion de 2,25x en tokens de razonamiento; (2) refinamiento DISC (Discrepancy Calculus) sobre el estudiante; (3) Topological Knowledge Distillation desde Qwen3-30B-A3B-Thinking, con ventanas guiadas por topologia, amplificacion de posiciones de salto a 3 sigma y curriculo de cuatro fases; y (4) SFT sobre el dataset Opus-4.6-Reasoning-3000x-filtered, donde la columna thinking se mapea a explore y la columna solution se divide en examine y response. La configuracion de SFT usa longitud maxima de 2048, batch efectivo de 16, learning rate 5e-6 con decaimiento coseno, 1024 pasos maximos, precision BF16 y hardware NVIDIA H100.

El autor describe ademas el fenomeno de "ghost imprinting": residuales en el espacio de pesos tras la destilacion secuencial de varios profesores que, segun afirma, producen capacidades emergentes ausentes en cualquiera de los profesores individuales. Esta afirmacion no cuenta con evaluacion cuantitativa publicada en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento extendido mediante el bucle explore / examine / response.
- Autocritica adversarial: la fase examine detecta errores y refina el razonamiento antes de responder.
- Razonamiento formal y derivaciones estructuradas (el modelo hermano DualMind esta especializado en logica formal; esta variante se orienta a razonamiento extendido y derivacion creativa).
- Generacion de codigo: uno de los profesores de destilacion es Qwen3-30B-A3B-Coder.
- Conversacion multi-turno (pipeline text-generation, tag conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada; el bucle interno de tres fases es el mecanismo de razonamiento multi-paso descrito.
- Capacidades multilingues: solo ingles documentado.
- Capacidades especiales: modo de razonamiento estructurado con etiquetas de fase (explore, examine, response); no se documentan vision ni audio.

## Casos de uso

- Razonamiento matematico y demostraciones: el modelo puede generar derivaciones en la fase explore y someterlas a autocritica en examine antes de emitir la respuesta final, lo que reduce errores en problemas de varios pasos. El ejemplo de la model card (demostracion del teorema del valor medio) ilustra este uso.
- Asistente de resolucion de problemas en el borde: con 1,7B de parametros y cuantizaciones Q4_K_M/Q5_K_M, puede ejecutarse en dispositivos con recursos limitados para tareas de razonamiento offline.
- Generacion y revision de codigo: al haber sido destilado desde la variante Coder de Qwen3-30B-A3B, es adecuado para tareas de generacion de codigo con una fase de revision integrada (examine) que detecta errores antes de la respuesta.
- Prototipado de investigacion sobre razonamiento dialectico: util para experimentar con generacion condicionada por rol y comparar su efecto frente a cadenas de pensamiento estandar.
- Generacion de texto creativo y redaccion: el autor reporta comportamientos emergentes de contenido literario atribuidos al "ghost imprinting"; la fase explore permite especulacion y derivacion creativa.
- Educacion y tutoria: el desglose en razonamiento, critica y respuesta produce explicaciones estructuradas que muestran el proceso de correccion de errores, util en entornos de aprendizaje.
- Evaluacion comparativa de destilacion: como checkpoint intermedio (TKD checkpoint-512) frente a DualMind, sirve para estudiar el efecto de distintos datos de SFT (Opus-4.6-Reasoning frente a LogicInference_OA).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4-4,1 GB en BF16/F16 (2.031.739.904 parametros); en torno a 1,1-1,3 GB en Q4_K_M y 1,3-1,5 GB en Q5_K_M (estimacion a partir del numero de parametros, no publicada por el autor).
- GPU recomendadas: el entrenamiento se realizo en NVIDIA H100; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en cuantizacion Q4_K_M/Q5_K_M (p. ej. RTX 3050 8 GB, RTX 4060, RTX 4090); en BF16 requiere al menos 5-6 GB de VRAM.
- Opciones de despliegue: transformers (ejemplo oficial en la model card con BF16 y device_map="auto"), llama.cpp y Ollama mediante los GGUF publicados (`ollama run reaperdoesntrun/DualMinded-1.7B`); vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMinded-Qwen3-1.7B | 2,03B | no disponible | Razonamiento en tres fases (explore/examine/response), SFT con Opus-4.6-Reasoning | Apache 2.0 | HF (safetensors + GGUF) |
| DualMind (mismo autor) | ~1,7B (base Qwen3-1.7B) | no disponible | Razonamiento en tres fases, SFT con LogicInference_OA, checkpoint TKD final | Apache 2.0 | HF |
| Qwen3-1.7B (base) | 1,7B | no disponible | LLM generalista con modo thinking | Apache 2.0 | HF |
| Qwen3-30B-A3B (profesor) | 30B totales (MoE) | no disponible | LLM generalista MoE, profesor de destilacion | Apache 2.0 | HF |

La comparativa se limita a los modelos referenciados en la informacion proporcionada; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al entrenarse solo con datos en ingles y trazas de un profesor concreto (Opus 4.6), es probable la herencia de sesgos de esos datos, aunque no hay evaluacion publicada.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; la fase examine es un mecanismo de mitigacion declarado por el autor, no verificado de forma independiente.
- Limitaciones de contexto e idioma: solo ingles documentado; la longitud de contexto no se especifica y el entrenamiento SFT uso 2048 tokens maximos, por lo que contextos mas largos no estan garantizados.
- Restricciones de licencia: Apache 2.0 permite uso comercial; sin embargo, debe verificarse la compatibilidad de las licencias de los datasets de destilacion (Opus-4.6-Reasoning-3000x-filtered y LongWriter-6k) y de las trazas de Opus 4.6, cuyo uso puede estar sujeto a terminos adicionales no detallados en la model card.
- Caveats para produccion: la model card contiene afirmaciones teoricas no verificadas (Discrepancy Calculus, "ghost imprinting", capacidades emergentes) sin evaluacion cuantitativa; la generacion depende de etiquetas de fase especificas (explore, examine, response) que el prompt debe incluir para activar el comportamiento esperado; el numero de descargas (1963) y likes (5) indica adopcion limitada y poca validacion comunitaria; el tamano de pesos en metadatos (2,03B) no coincide exactamente con el nombre del modelo (1.7B), por lo que conviene verificar la configuracion real.
- El modelo esta etiquetado como "edge" y es una variante de investigacion; no se recomienda su uso en produccion critica sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- GGUF: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Variante DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- Metodologia (paper): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- DOI metodologia: https://doi.org/10.57967/hf/8184
- Paper "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Dataset de SFT: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
