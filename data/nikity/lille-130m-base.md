# Nikity/lille-130m-base

## Resumen

Lille 130M Base es un modelo de lenguaje de 130 millones de parametros desarrollado por Nikity como pieza central de un stack de aprendizaje profundo completamente abierto. Se trata de un transformer decoder moderno con Grouped-Query Attention (GQA), RoPE y RMSNorm, entrenado desde cero con un tokenizador propio sobre 4.270 millones de tokens del dataset FineWeb-Edu, tras un paso de post-procesado para retener solo contenido de mayor calidad. El recuento real de parametros es de 127,17 millones, aunque el nombre comercial redondea a 130M.

Su relevancia radica en que no es solo un modelo: el tokenizador, el dataset curado y el optimizador eficiente en memoria estan publicados, lo que lo convierte en una referencia util para quienes quieren reproducir o estudiar el entrenamiento completo de un LLM pequeno. Existe tambien una variante instruction-tuned (`Nikity/lille-130m-instruct`) afinada sobre el Kyoto-Corpus, mientras que esta version base esta orientada a completado de texto y conocimiento general.

El modelo se distribuye en safetensors y ONNX bajo licencia Apache 2.0, con un tamano de repositorio de 2,3 GB y un soporte linguistico limitado al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con Grouped-Query Attention (GQA), RoPE y RMSNorm |
| Parametros totales | 127.236.768 (denominado 130M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en safetensors y ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Lille 130M Base es un transformer decoder denso con atencion de consultas agrupadas (GQA), codificacion posicional rotatoria (RoPE) y normalizacion RMSNorm. Esta combinacion reduce el coste de memoria de la cache KV frente a la atencion multi-cabeza clasica y es habitual en modelos de su escala para mejorar la eficiencia de inferencia.

El preentrenamiento se realizo sobre 4.270 millones de tokens procedentes de FineWeb-Edu, con un paso adicional de post-procesado destinado a conservar unicamente el contenido de mayor calidad. El autor indica que el modelo se entreno solo con FineWeb-Edu y no se ha comprobado si existe solapamiento con los conjuntos de evaluacion industrial utilizados. El tokenizador es propio y esta publicado. No se dispone en la informacion proporcionada de datos sobre RLHF, DPO ni otras fases de alineacion para esta version base.

## Capacidades

- Generacion de texto y completado de texto en ingles.
- Conocimiento general derivado del corpus FineWeb-Edu.
- Finalizacion de prompts abiertos, adecuada para tareas de continuacion de texto.
- Capacidad conversacional basica segun la etiqueta del Hub, aunque la version base no esta afinada para seguir instrucciones.
- Soporte de tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion en backend Hugging Face Transformers y ONNX mediante `simpleai-sdk`.

## Casos de uso

- Continuacion de texto y autocompletado en aplicaciones de escritura: el modelo puede completar prompts abiertos con conocimiento general, aunque sin ventana de contexto documentada que garantice sesiones largas.
- Filtrado y pre-clasificacion de documentos en ingles: por su tamano puede desplegarse en CPU o GPU modesta para puntuar probabilidad de texto y descartar contenido de baja calidad antes de etapas mas costosas.
- Generacion de datos sinteticos para experimentos de destilacion: al ser un modelo pequeno y Apache 2.0, puede emplearse para producir grandes volumenes de texto candidato en pipelines de investigacion.
- Educacion e investigacion sobre entrenamiento de LLM: el tokenizador, el dataset y el optimizador publicados permiten usar el modelo como caso de estudio reproducible a escala manejable.
- Pruebas de infraestructura de inferencia: su huella reducida lo hace util para validar integraciones de vLLM, ONNX Runtime o Transformers en entornos de CI/CD antes de pasar a modelos mayores.
- Prototipado de asistentes conversacionales en ingles: la version instruct derivada del mismo linaje permite iterar rapidamente en demos y pruebas de concepto donde el coste por consulta debe ser minimo.
- Evaluacion comparativa de frameworks de cuantizacion: al publicarse en safetensors y ONNX, sirve de banco de pruebas para medir latencia y precision en distintos backends.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks generales de la version base. Los unicos datos cuantitativos disponibles corresponden a diagnosticos industriales en ingles, evaluados con lm-eval 0.4.13 en modo zero-shot y seleccionando la letra de respuesta con mayor log-probabilidad:

| Benchmark | Preguntas | Accuracy | Nivel de azar |
|---|---|---|---|
| FailureSensorIQ (una respuesta correcta) | 2.667 | 27,9 % | 27,5 % |
| DiagnosticIQ | 6.690 | 26,8 % | 26,9 % |

Puntuando el texto completo de la respuesta en FailureSensorIQ se obtiene un 27,2 % (28,8 % normalizado por longitud). En DiagnosticIQ, promediado por tipo de activo, el resultado es del 29,1 %, frente a un 26,7 % de azar. El autor senala que el modelo escogio la opcion "A" en mas del 90 % de los casos en ambos benchmarks, lo que indica un sesgo marcado hacia la primera opcion. Ambas cifras estan al nivel de adivinar, por lo que el propio autor advierte de no usarlo para decisiones de mantenimiento.

Para la version instruct existen evaluaciones con `simple-eval` presentadas como imagen en la model card, sin cifras tabuladas disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (FP32) los 127,2 millones de parametros equivalen a unos 509 MB solo en pesos; en BF16/FP16, en torno a 255 MB; en cuantizacion de 8 bits, aproximadamente 127 MB; en 4 bits, unos 64 MB. A ello hay que sumar la cache KV, cuyo tamano depende de la longitud de contexto, no documentada.
- GPU recomendadas: cualquier GPU con 1-2 GB de VRAM libre resulta suficiente; funcionan modelos como NVIDIA RTX 3060, RTX 4090, T4, A100 o H100, aunque las GPU de centro de datos son innecesarias por la escala del modelo.
- Cabida en GPU de consumo: si, cabe holgadamente en cualquier GPU consumer de los ultimos anos e incluso en CPU.
- Opciones de despliegue: `simpleai-sdk` (backend Hugging Face y ONNX), Hugging Face Transformers con registro manual de `LilleConfig` y `LilleForCausalLM`, y ONNX Runtime. La informacion disponible no confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Lille 130M Base | 127,24 M | No disponible | Apache 2.0 | Ingles | Hub de Hugging Face, formato safetensors y ONNX |
| SmolLM2 (referencia citada en evaluaciones) | No detallado en la info | No detallado | No detallado | No detallado | Hub de Hugging Face |
| Modelos ~130M tipo GPT-2 Small | ~124 M | 1.024 tokens (referencia general) | MIT (original) | Ingles | Ampliamente disponible |

La model card menciona SmolLM2 como punto de comparacion en las evaluaciones de ARC-C y ARC-E, pero los resultados no estan disponibles en forma tabulada en la informacion proporcionada, por lo que no es posible comparar cifras concretas. No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma escala.

## Limitaciones y advertencias

- Sesgo de respuesta marcado: el modelo selecciona la opcion "A" en mas del 90 % de las preguntas de opcion multiple evaluadas, lo que invalida su uso en tareas de clasificacion sin ajuste previo.
- Rendimiento al nivel de azar en los dos benchmarks industriales publicados (FailureSensorIQ y DiagnosticIQ); el autor desaconseja explicitamente su uso para decisiones de mantenimiento.
- Riesgo de alucinacion alto por la escala del modelo (127 millones de parametros) y porque no se ha realizado alineacion conocida en la version base.
- Limitacion linguistica: solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Posible solapamiento entre FineWeb-Edu y los benchmarks industriales no verificado por el autor.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset FineWeb-Edu para usos derivados.
- Al ser un modelo base, no sigue instrucciones de forma fiable; para tareas conversacionales debe emplearse la variante `Nikity/lille-130m-instruct`.

## Enlaces

- Modelo base en Hugging Face: https://huggingface.co/Nikity/lille-130m-base
- Modelo instruct: https://huggingface.co/Nikity/lille-130m-instruct
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Kyoto-Corpus: https://huggingface.co/datasets/Nikity/Kyoto-Corpus
- Repositorio del proyecto: https://github.com/Nikityyy/lille
- Framework de evaluacion simple-eval: https://github.com/Nikityyy/simple-eval
- Evaluacion industrial del modelo: https://github.com/Nikityyy/lille/tree/main/eval/industrial
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Open LLM Leaderboard: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard
- Benchmark FailureSensorIQ: https://huggingface.co/datasets/ibm-research/FailureSensorIQ
- Benchmark DiagnosticIQ: https://www.kaggle.com/datasets/devindesilva1710/diagnosticiq-paper-rules
