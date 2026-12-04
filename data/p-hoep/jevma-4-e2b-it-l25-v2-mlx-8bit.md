# p-hoep/jevma-4-E2B-it-L25-v2-MLX-8bit

## Resumen

jevma-4-E2B-it-L25-v2-MLX-8bit es una cuantizacion de 8 bits en formato MLX, pensada para Apple Silicon (GPU Metal de M1/M2/M3/M4), del modelo p-hoep/jevma-4-E2B-it-L25-v2. Se trata de un modelo derivado de la familia Gemma (tag gemma4_text) con las torres de vision y audio eliminadas, es decir, un modelo solo de texto y podado, orientado a la toma de decisiones y al razonamiento probabilistico. El autor es p-hoep y se distribuye bajo licencia Apache 2.0.

A diferencia de un modelo generativo convencional, el pipeline declarado es text-classification: el modelo recibe un contexto y una lista de opciones y devuelve una decision, apoyandose en una cabeza de opciones permutacionalmente equivariante (EquivariantOptionHead) que se conserva en float32 completo. Segun la model card, esa cabeza maneja 6 tokens latentes de pausa y un numero ilimitado de opciones.

El interes actual del modelo esta en su caracter especializado y de baja latencia: no busca competir en generacion abierta, sino ofrecer un componente de decision rapido sobre hardware de consumo Apple. El repositorio ocupa 3,6 GB y declara 3.303.875.865 parametros en safetensors, aunque la etiqueta E2B del nombre sugiere una variante de tipo efectivo o experta cuyo desglose exacto no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma (tag gemma4_text), solo texto, con cabeza de opciones equivariante (EquivariantOptionHead) |
| Parametros totales | 3.303.875.865 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); la cabeza equivariante se mantiene en float32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo parte de p-hoep/jevma-4-E2B-it-L25-v2, una variante de la familia Gemma con las torres de vision y audio eliminadas, lo que lo convierte en un modelo solo de texto. Sobre esa base se anade y se preserva una cabeza de opciones permutacionalmente equivariante (EquivariantOptionHead, archivo equivariant_head.safetensors) que opera con 6 tokens latentes de pausa y admite un numero ilimitado de opciones. Esta cabeza se mantiene en float32 completo, mientras que el resto del modelo se cuantiza a 8 bits en formato MLX para ejecucion nativa en la GPU Metal de Apple Silicon.

Los datos de entrenamiento no se detallan en la informacion disponible; la model card referencia el dataset SargeDev/jev-distill-corpus-v3, lo que sugiere un proceso de destilacion, pero no se especifican numero de tokens, composicion del corpus ni si hubo RLHF o DPO. Tampoco se documentan innovaciones de atencion o decodificacion mas alla de la propia cabeza de decision y del etiquetado como modelo de baja latencia.

## Capacidades

- Toma de decisiones sobre un conjunto de opciones: recibe un contexto y una lista de alternativas y devuelve una decision, segun el ejemplo de la model card.
- Razonamiento probabilistico sobre opciones, apoyado en la cabeza equivariante.
- Manejo de un numero ilimitado de opciones gracias a la EquivariantOptionHead.
- Clasificacion de texto (pipeline text-classification).
- Inferencia de baja latencia en Apple Silicon mediante MLX.
- Procesamiento solo de texto: sin vision ni audio (torres eliminadas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata.

## Casos de uso

- Triaje de alertas en operaciones: el modelo puede recibir el estado de un sistema (por ejemplo, una replica de base de datos con la CPU al 100 %) y una lista de acciones posibles, y devolver la accion recomendada, como muestra el ejemplo de la model card.
- Enrutamiento de incidencias: dado un contexto de error y un conjunto de equipos o colas de destino, seleccionar el destino adecuado en un flujo de soporte.
- Clasificacion de tickets o mensajes: usar el pipeline text-classification para asignar categorias a texto entrante en ingles.
- Sistemas de recomendacion de accion en tiempo real: al ser un modelo de baja latencia en Apple Silicon, encaja en herramientas de escritorio o asistentes locales que deben responder con rapidez.
- Automatizacion de decisiones en pipelines internos: integrar la llamada decide en scripts de operaciones para elegir entre alternativas predefinidas ante condiciones detectadas.
- Prototipado local en Mac: desarrollar y validar logica de decision en un portatil con chip M-series sin depender de GPU dedicada, gracias a la cuantizacion MLX de 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 3,6 GB en 8 bits; en Apple Silicon la memoria unificada debe acomodar el modelo mas el overhead de MLX (orientativamente en torno a 4-5 GB, aunque no se confirma en la informacion disponible).
- GPU recomendadas: Apple Silicon M1/M2/M3/M4 con GPU Metal; no se documenta soporte para GPU NVIDIA.
- Cabe en hardware de consumo Apple: si, en equipos con memoria unificada suficiente; no se especifica el minimo exacto.
- Opciones de despliegue: MLX y mlx-lm (libreria declarada), junto con huggingface_hub para la descarga; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card lo etiqueta como low-latency pero sin cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se puede contrastar con el modelo base sin cuantizar del que deriva, aunque no se aportan metricas comparativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2-MLX-8bit | 3.303.875.865 | no disponible | Apache 2.0 | safetensors MLX 8-bit | Solo texto, cabeza equivariante en float32 |
| p-hoep/jevma-4-E2B-it-L25-v2 (base) | no disponible | no disponible | Apache 2.0 | no disponible | Modelo base sin cuantizar MLX |

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Modelo podado y solo texto: no dispone de capacidades de vision ni audio.
- Especializacion: esta disenado para decision sobre opciones y clasificacion, no para generacion abierta de texto.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de fiabilidad; al ser un modelo de decision, una eleccion incorrecta puede tener consecuencias operativas.
- Datos de entrenamiento y benchmarks no publicados, lo que dificulta evaluar su calidad de forma independiente.
- Dependencia de plataforma: la cuantizacion MLX esta orientada a Apple Silicon; no es portable directamente a otros backends sin conversion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset referenciado.
- Para produccion: al no haber metricas de latencia ni de contexto, es necesario validar el comportamiento en el entorno concreto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-8bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2
- Dataset referenciado: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
