# reaperdoesntknow/DualMinded-Qwen3-1.7B

## Resumen

DualMinded-Qwen3-1.7B es un modelo de lenguaje de 1.700 millones de parámetros (2.031.739.904 pesos según los metadatos del Hub) desarrollado por reaperdoesntknow dentro de la división de investigación de Convergent Intelligence LLC. Se construye sobre Qwen3-1.7B y añade un bucle cognitivo de tres fases —explorar, examinar y responder— mediante generación condicionada por rol sobre los mismos pesos, sin parámetros extra ni enrutamiento. El modelo razona libremente, critica su propio razonamiento de forma adversarial y sintetiza después una respuesta limpia.

Su relevancia reside en la metodología de entrenamiento: una destilación en cuatro etapas desde Qwen3-30B-A3B (en variantes Instruct, Thinking y Coder) combinada con destilación de conocimiento topológica (TKD) y un ajuste supervisado final sobre trazas de razonamiento de Opus 4.6 (dataset Opus-4.6-Reasoning-3000x-filtered). Todo el proceso se ejecutó en una NVIDIA H100 con precisión BF16 y una longitud máxima de secuencia de 2048 tokens.

El modelo está orientado a entornos edge y a tareas de razonamiento extendido y derivación creativa, con licencia Apache 2.0 y soporte exclusivo de inglés. Existen versiones cuantizadas en GGUF (F16, Q8_0, Q5_K_M y Q4_K_M) y una entrada en Ollama, lo que facilita su despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con generacion condicionada por rol en tres fases |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max seq length de 2048) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y se entrena mediante un pipeline de cuatro etapas. La primera es una destilacion multi-profesor desde Qwen3-30B-A3B en tres variantes (Instruct, Thinking y Coder) mediante destilacion de conocimiento ponderada por pruebas, con una amplificacion de perdida de 2,25x sobre los tokens de razonamiento. La segunda aplica un refinamiento DISC (Discrepancy Calculus) para detectar y preservar fronteras estructurales en la distribucion del profesor. La tercera realiza destilacion topologica (TKD) con ventaneo guiado por topologia sobre Qwen3-30B-A3B-Thinking: descomposicion de variacion acotada en componente suave, saltos y deriva, con amplificacion de posiciones de salto a 3 sigma y un curriculum de cuatro fases de facil a dificil. La cuarta etapa es un SFT sobre Opus-4.6-Reasoning-3000x-filtered, donde la columna `thinking` se mapea directamente a la etiqueta explore y la columna `solution` se divide en las etiquetas examine y response.

La configuracion de entrenamiento de esa ultima etapa fue: checkpoint base TKD checkpoint-512, dataset Opus-4.6-Reasoning-3000x-filtered (50%), longitud maxima de secuencia 2048, batch efectivo de 16 (2 x 8 acumulacion), tasa de aprendizaje 5e-6 con decaimiento coseno, 32 pasos de calentamiento, 1024 pasos maximos, precision BF16 y hardware NVIDIA H100. El autor describe fenotipos emergentes atribuidos a la destilacion secuencial de varios profesores, que denomina "ghost imprinting", asi como una fundamentacion matematica en Discrepancy Calculus con el operador Df(x) y la identidad de descomposicion de variacion acotada.

## Capacidades

- Razonamiento extendido en tres fases: exploracion libre, autocritica adversarial y sintesis de respuesta limpia.
- Generacion de texto conversacional en ingles.
- Razonamiento matematico y demostraciones formales (la variante DualMind con datos de LogicInference refuerza logica y pruebas estructuradas; esta variante DualMinded prioriza derivacion extendida y creativa).
- Deteccion y correccion de errores propios mediante la fase de examen.
- Generacion condicionada por etiquetas de rol (explore, examine, response) sin cambios en los pesos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el bucle de autocritica es compatible con razonamiento iterativo.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: estudio de razonamiento autocritico con etiquetas think, sin vision ni audio.

## Casos de uso

- Generacion de demostraciones matematicas: el prompt de ejemplo de la model card pide la demostracion del teorema del valor medio y activa la etiqueta explore; el modelo separa derivacion y autocritica, lo que reduce errores algebraicos antes de emitir la respuesta final.
- Razonamiento de varios pasos con verificacion interna: adecuado para pipelines donde se requiere que el modelo detecte y corrija sus propios errores en la fase examine antes de responder.
- Prototipado en entornos edge: con cuantizacion Q4_K_M en GGUF y un tamano de 1.7B, puede ejecutarse en portatiles con GPU de consumo o incluso CPU, ideal para asistentes locales sin conexion.
- Sistemas conversacionales en ingles: el modelo esta entrenado para generar respuestas limpias a partir del dialogo interno, util en chatbots que necesitan coherencia y reduccion de alucinaciones en dominios tecnicos.
- Investigacion sobre destilacion y cognicion dual: sirve como caso de estudio reproducible del pipeline TKD y de la generacion condicionada por rol para experimentos academicos.
- Integracion en despliegues con Ollama: mediante `ollama run reaperdoesntrun/DualMinded-1.7B` se puede desplegar en una estacion de trabajo para tareas de generacion de texto y razonamiento en desarrollo local.
- Generacion de contenido tecnico derivado: el autor reporta comportamientos emergentes (contenido literario a partir de datos de fisica) atribuidos a los residuos de destilacion, util en tareas creativas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16 (2.031.739.904 parametros): aproximadamente 4 GB para pesos mas margen para KV cache; el repo ocupa 4,1 GB.
- Cuantizaciones GGUF: Q4_K_M alrededor de 1,2 GB, Q5_K_M alrededor de 1,4 GB, Q8_0 alrededor de 2,1 GB y F16 alrededor de 4 GB (estimaciones basadas en el numero de parametros).
- GPU recomendadas: NVIDIA H100 para entrenamiento; para inferencia, cualquier GPU con al menos 4 GB de VRAM en BF16, o 2 GB en Q4_K_M.
- Cabe en GPU de consumo: si, por ejemplo RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 24 GB sobradamente; en Q4_K_M incluso en GPUs integradas o CPU.
- Opciones de despliegue: transformers con `device_map="auto"`, llama.cpp, Ollama (`ollama run reaperdoesntrun/DualMinded-1.7B`), y en general motores compatibles con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMinded-Qwen3-1.7B | 1.7B | no disponible (entrenado a 2048) | sin benchmarks publicados | Apache 2.0 | Hugging Face, GGUF, Ollama |
| DualMind | no disponible (variante de la misma familia) | no disponible | sin benchmarks publicados | no disponible | Hugging Face |
| Qwen3-1.7B (base) | 1.7B | no disponible en la informacion | referencia de destilacion | no disponible | Hugging Face |
| Qwen3-30B-A3B (profesor) | 30B totales, 3B activos | no disponible | profesor de destilacion | no disponible | Hugging Face |

Nota: la comparacion con Qwen3-1.7B y Qwen3-30B-A3B es estructural, no de rendimiento, ya que no hay datos de benchmarks del modelo destilado.

## Limitaciones y advertencias

- Solo soporta ingles; cualquier uso en castellano u otros idiomas degradara la calidad.
- Riesgo de alucinacion inherente a modelos de 1.7B, incluso con la fase de autocritica; el propio modelo puede generar criticas erroneas en la fase examine.
- Longitud de contexto limitada durante el entrenamiento (2048 tokens); no se ha documentado extension de contexto por encima de ese valor.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre los datos de destilacion ni sobre los profesores utilizados.
- Los fenotipos emergentes descritos ("ghost imprinting") no cuentan con evaluacion formal publicada; deben tratarse con cautela en produccion.
- El modelo esta entrenado con datos derivados de Opus 4.6 y Qwen3; conviene revisar las condiciones de uso de esos modelos base antes de redistribuir.
- El prompt requiere la activacion explicita de las etiquetas de rol (explore, examine, response); sin ellas, el comportamiento de las tres fases no esta garantizado.
- El tamaño del repo (4,1 GB) y las cuantizaciones GGUF implican que versiones de baja precision pueden perder capacidad de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Version GGUF: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Variante DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- Metodologia: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper (DOI): https://doi.org/10.57967/hf/8184
- Paper "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
