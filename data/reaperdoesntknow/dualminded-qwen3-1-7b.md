# reaperdoesntknow/DualMinded-Qwen3-1.7B

## Resumen

DualMinded-Qwen3-1.7B es un modelo de lenguaje de 1.700 millones de parámetros desarrollado por Convergent Intelligence LLC (Research Division) y publicado por el usuario reaperdoesntknow en Hugging Face. Se construye sobre Qwen3-1.7B mediante un pipeline de destilación de conocimiento en cuatro etapas a partir de Qwen3-30B-A3B (en sus variantes Instruct, Thinking y Coder) y un ajuste supervisado final sobre trazas de razonamiento de Opus 4.6. Su propuesta central es un bucle cognitivo en tres fases —explorar, examinar, responder— que separa la generación libre de razonamiento de una autocrítica adversarial y de la síntesis final de la respuesta, todo sobre los mismos pesos y sin enrutamiento adicional.

El modelo está pensado para entornos de borde (edge) y para tareas de razonamiento estructurado donde interesa inspeccionar el proceso intermedio. La arquitectura subyacente es la de Qwen3 (transformer decoder-only denso), con 2.031.739.904 parámetros reales según los pesos en safetensors. El contexto de entrenamiento declarado es de 2048 tokens, y el modelo se distribuye con licencia Apache 2.0, lo que facilita su uso comercial.

Es relevante ahora porque ejemplifica una línea de trabajo que prioriza la estructura del proceso de razonamiento sobre el escalado de parámetros: un modelo pequeño que intenta reproducir el comportamiento dialéctico de un ensemble de modelos mayores mediante destilación multi-profesor y un formato de tres etiquetas explícitas. La model card incluye además un marco matemático propio (Discrepancy Calculus) que conviene leer con cautela, ya que no está validado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base Qwen3) con formato de generacion en tres fases (explore / examine / response) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (longitud maxima de secuencia en el entrenamiento SFT; no se declara contexto nativo ampliado) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M (disponibles en el repo GGUF) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo principal); GGUF (repo cuantizado) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso heredado de Qwen3-1.7B, sin mezcla de expertos ni mecanismos de atención alternativa. La innovación no está en el bloque de cómputo sino en el formato de generación: el modelo produce secuencialmente tres bloques delimitados por etiquetas —exploracion libre, autocrítica adversarial y respuesta sintetizada— usando los mismos pesos para los tres modos. El autor lo describe como un "array de colisión multi-modelo colapsado en una sola arquitectura": la diversidad que aportarían varios modelos se recrea mediante generación condicionada por rol.

El entrenamiento consta de cuatro etapas. La primera es destilación multi-profesor desde Qwen3-30B-A3B (Instruct, Thinking y Coder) hacia Qwen3-1.7B, con ponderación por prueba y amplificación de pérdida de 2,25 veces sobre tokens de razonamiento. La segunda refina el estudiante mediante "Discrepancy Calculus" (DISC), preservando fronteras estructurales en la distribución del profesor. La tercera aplica destilación topológica (TKD) sobre Qwen3-30B-A3B-Thinking con ventanas guiadas por topología, descomposición en variación acotada (suave, saltos y deriva) y un currículo de cuatro fases. La cuarta es un SFT sobre el dataset Opus-4.6-Reasoning-3000x-filtered, donde la columna `thinking` se mapea directamente a la etiqueta explore y la columna `solution` se divide en examine y response. La configuración del SFT usa secuencia máxima de 2048, batch efectivo de 16, learning rate 5e-6 con coseno, 1024 pasos máximos y precisión BF16 sobre NVIDIA H100.

## Capacidades

- Generacion de texto conversacional y de razonamiento estructurado en ingles.
- Razonamiento en tres fases con etiquetas explicitas: exploracion, autocrítica y respuesta final.
- Autocrítica y deteccion de errores dentro del propio proceso de generacion (fase examine).
- Razonamiento matematico y demostraciones formales, heredado del entrenamiento en logica y del profesor Thinking.
- Generacion de codigo, por la destilacion desde la variante Coder de Qwen3-30B-A3B.
- Escritura extensa y estructurada, segun el dataset LongWriter-6k incluido en el entrenamiento.
- Capacidad multilingue limitada: solo se declara ingles.
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Demostraciones matematicas y pruebas formales: el modelo puede generar una derivacion en la fase explore, revisarla en examine y emitir una prueba limpia en response, lo que facilita la inspeccion del razonamiento intermedio.
- Generacion de codigo asistida con verificacion: la fase de autocrítica permite detectar errores en el codigo propuesto antes de entregarlo, util en pipelines de revision automatizada.
- Tutorizacion paso a paso: el formato de tres fases hace visible el proceso de resolucion, adecuado para entornos educativos donde interesa mostrar el razonamiento y no solo la respuesta.
- Prototipado en dispositivos de borde: con 1,7B parametros y cuantizaciones Q4_K_M, cabe en GPUs de consumo y en CPU, lo que permite desplegarlo en portatiles o equipos embebidos para tareas de razonamiento ligero.
- Generacion de documentacion tecnica extensa: el entrenamiento con LongWriter-6k y la fase de sintesis final favorecen respuestas largas y coherentes.
- Investigacion sobre destilacion y estructura de razonamiento: sirve como banco de pruebas para estudiar si el formato de tres fases mejora la calidad frente a la generacion directa en modelos pequenos.
- Filtrado y reescritura de contenido: la fase examine puede emplearse para criticar y refinar borradores generados por otros sistemas antes de su publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB en BF16/F16, unos 1,8 GB en Q8_0, alrededor de 1,2 GB en Q5_K_M y cerca de 1,0 GB en Q4_K_M (estimaciones a partir del numero de parametros; no confirmadas por el autor).
- GPU recomendadas: NVIDIA H100 fue el hardware de entrenamiento; para inferencia basta una RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4090 o cualquier GPU con 4 GB o mas de VRAM en cuantizacion.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de 4-8 GB, e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: transformers (BF16), llama.cpp y Ollama (via `ollama run reaperdoesntrun/DualMinded-1.7B`), vLLM y TGI (compatibles con la arquitectura Qwen3, aunque no confirmados por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DualMinded-Qwen3-1.7B | 2,03B | 2048 (entrenamiento) | Apache 2.0 | Formato de tres fases, destilado de Qwen3-30B-A3B y Opus 4.6 |
| Qwen3-1.7B | 1,7B | 32.768 nativo (ampliable) | Apache 2.0 | Modelo base; contexto mucho mayor y soporte multilingue amplio |
| Qwen3-4B | 4B | 32.768 nativo (ampliable) | Apache 2.0 | Mas capacidad y contexto, mayor coste de inferencia |
| DualMind (LogicInference) | 1,7B aprox. | no disponible | Apache 2.0 | Variante del mismo autor centrada en logica formal y pruebas estructuradas |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Contexto de entrenamiento de 2048 tokens: insuficiente para conversaciones largas o documentos extensos, y muy por debajo del contexto nativo de Qwen3.
- Riesgo de alucinacion inherente a un modelo de 1,7B; la fase de autocrítica no garantiza la correccion factual.
- El marco teorico "Discrepancy Calculus" y las afirmaciones sobre "ghost imprinting" no cuentan con validacion independiente; deben tratarse como hipotesis del autor.
- No se declara soporte verificado de tool calling ni de comportamiento agentico; no conviene asumirlo en produccion.
- El formato de tres fases exige prompts y plantillas especificas; un uso fuera de ese esquema puede degradar la calidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se apoya en Qwen3 y en datos derivados de Opus 4.6; conviene revisar las condiciones de los datasets y del modelo base antes de un despliegue comercial.
- Sin benchmarks publicados, no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Version GGUF: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Variante DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- Metodologia DualMind: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper de metodologia (DOI): https://doi.org/10.57967/hf/8184
- Paper "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
