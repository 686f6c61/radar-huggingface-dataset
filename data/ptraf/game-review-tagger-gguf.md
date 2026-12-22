# ptraf/game-review-tagger-gguf

## Resumen
`ptraf/game-review-tagger-gguf` es un ajuste fino (LoRA) del modelo Qwen3-1.7B de Unsloth, convertido a formato GGUF para su uso con llama.cpp. Su tarea es etiquetar automaticamente resenas de videojuegos de Steam con un conjunto cerrado de 29 etiquetas de "insight" (por ejemplo, `great with friends`, `bugs & performance` o `worth the price`), devolviendo una lista JSON.

El proyecto es un ejercicio de aprendizaje creado por el usuario ptraf, entrenado sobre aproximadamente 660 resenas etiquetadas de 33 juegos indie de puzles, simulacion y cooperativo. Su principal atractivo es el tamano: al estar basado en un modelo de 1.7B parametros y distribuirse en GGUF, puede ejecutarse en el navegador mediante llama.cpp/wllama o en hardware muy modesto.

Es relevante como ejemplo de ajuste fino pequeno y especializado con Unsloth, y como caso practico de clasificacion multi-etiqueta de texto corto en produccion ligera. No obstante, sus metricas son modestas (F1 de 0.55 en el conjunto de validacion) y su dominio esta acotado a un subconjunto de generos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA fusionado |
| Parametros totales | 1.7B (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | GGUF (cuantizaciones especificas no indicadas en la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de `unsloth/Qwen3-1.7B`, un transformer decoder-only de la familia Qwen3, y se ha ajustado mediante LoRA usando la libreria Unsloth. Los pesos resultantes se han fusionado y convertido a GGUF para inferencia con llama.cpp.

El conjunto de entrenamiento consta de unas 660 resenas etiquetadas manualmente de 33 juegos indie de puzles, simulacion y cooperativo. No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card solo indica que el ajuste se hizo con Unsloth y que el modelo espera un prompt concreto con etiquetas think en el turno del asistente. La decodificacion recomendada es greedy (temperatura 0).

## Capacidades
- Clasificacion multi-etiqueta de resenas de Steam en 29 categorias predefinidas, devolviendo una lista JSON.
- Generacion de texto conversacional heredada del modelo base Qwen3-1.7B.
- Razonamiento basico y seguimiento de instrucciones mediante el formato de chat de Qwen (`<|im_start|>` / `<|im_end|>`).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta soporte multilingue especifico; el entrenamiento se realizo sobre resenas (presumiblemente en ingles, aunque no se confirma).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido mas alla de las etiquetas think del prompt.

## Casos de uso
- Moderacion y analisis de resenas de Steam: el modelo permite clasificar automaticamente resenas de juegos indie en etiquetas tematicas para alimentar paneles de analitica o sistemas de recomendacion.
- Etiquetado en el navegador: al ser un GGUF de 1.7B, puede ejecutarse con wllama o llama.cpp en el cliente, permitiendo clasificar resenas sin enviar datos a un servidor.
- Enriquecimiento de datasets: util para pre-etiquetar grandes volumenes de resenas antes de una revision humana, reduciendo el coste de anotacion.
- Filtrado de feedback para desarrolladores: agregar las etiquetas `bugs & performance`, `developer concerns` o `active developer support` para priorizar incidencias tecnicas y de soporte.
- Analisis de sentimiento por aspectos: las etiquetas cubren dimensiones como `great visuals`, `great soundtrack`, `weak story/writing` o `repetitive gameplay`, utiles para estudios de producto.
- Prototipado de pipelines de clasificacion de texto corto: sirve como ejemplo reproducible de ajuste fino con Unsloth y despliegue en GGUF para experimentos academicos o de aprendizaje.
- Clasificacion de resenas en entornos con recursos limitados: puede ejecutarse en CPU o en GPUs de gama baja, ideal para proyectos personales o demos.

## Benchmarks y rendimiento
La model card proporciona resultados sobre 101 resenas reservadas para validacion:

| Modelo | Precision | Recall | F1 |
|---|---|---|---|
| Qwen3-4B fine-tune (prompt largo) | 0.74 | 0.69 | 0.72 |
| Este modelo (antes de cuantizar) | 0.51 | 0.60 | 0.55 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco se indica el impacto de la cuantizacion GGUF en las metricas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 1.7B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 1-2 GB de memoria, pero el autor no lo confirma.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecutarse en el navegador (llama.cpp/wllama), lo que sugiere que funciona en CPU y GPUs integradas.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna e incluso en CPU, aunque no se aportan cifras concretas.
- Opciones de despliegue: llama.cpp y wllama (navegador); compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ptraf/game-review-tagger-gguf | 1.7B | no disponible | 0.55 | Apache 2.0 | GGUF en HF |
| Qwen3-4B fine-tune (prompt largo) | 4B | no disponible | 0.72 | Apache 2.0 (base) | no disponible |
| Qwen3-1.7B base (sin ajuste) | 1.7B | no disponible | no disponible | Apache 2.0 | HF |

La comparativa se limita a los datos aportados por la model card; no se dispone de informacion sobre otros modelos de etiquetado de resenas de Steam.

## Limitaciones y advertencias
- Rendimiento modesto: F1 de 0.55 en validacion, inferior al ajuste fino de Qwen3-4B (0.72).
- Dominio acotado: entrenado solo con 33 juegos indie de puzles, simulacion y cooperativo; otros generos estan menos probados.
- Dataset pequeno (~660 resenas), lo que aumenta el riesgo de sobreajuste y de baja generalizacion.
- Riesgo de alucinacion en la salida JSON: el modelo puede devolver etiquetas fuera del conjunto definido o formatos incorrectos, por lo que conviene validar la salida.
- Requiere un prompt exacto y decodificacion greedy (temperatura 0); desviarse del formato puede degradar los resultados.
- No se documentan sesgos conocidos ni comportamiento multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el adaptador deben cumplir sus respectivas condiciones.
- Es un proyecto de aprendizaje; no hay garantias de soporte ni mantenimiento.

## Enlaces
- Hugging Face: https://huggingface.co/ptraf/game-review-tagger-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
