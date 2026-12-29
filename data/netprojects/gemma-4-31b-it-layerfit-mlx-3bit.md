# netprojects/gemma-4-31B-it-LayerFit-MLX-3bit

## Resumen
`gemma-4-31B-it-LayerFit-MLX-3bit` es una cuantización de precisión mixta de 3 bits del modelo denso `google/gemma-4-31B-it` de Google, con capacidad de entrada de imagen y texto. La ha publicado NetProjects (Paris Michalas) para ejecución en Apple Silicon mediante la librería MLX y `mlx-vlm`. El objetivo es comprimir un modelo de 31.000 millones de parámetros hasta 14,6 GB en disco (13,4 GB de pesos de lenguaje) manteniendo la mayor fidelidad posible respecto al original en bf16.

La innovación es LayerFit: en lugar de aplicar el mismo número de bits a todas las capas, un búsqueda por capa decide dónde gastar más bits (atención, MLP, embeddings, torre de visión) dentro de un presupuesto de tamaño fijo. En la evaluación del autor, con los mismos 13,4 GB de pesos de texto, LayerFit 3 bits obtiene un 88,8 % de coincidencia top-1 con el bf16 frente al 84,9 % de una cuantización estándar de 3 bits, y una divergencia KL de 0,2640 frente a 0,4465.

Es relevante porque permite ejecutar un modelo visual-lenguaje de 31B en Macs de 24 GB de memoria unificada, una franja de hardware donde las cuantizaciones uniformes pierden bastante calidad. No es un modelo nuevo: hereda arquitectura, capacidades y modo de pensamiento del Gemma 4 original; lo que cambia es el empaquetado para Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto e imagen); el modelo original se describe como denso de 31B |
| Parámetros totales | 31.000 millones (según el nombre del modelo base; no verificado) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | 3 bits con precisión mixta por capa (LayerFit); reparto exacto en `layerfit-recipe.json` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 14,6 GB; pesos de lenguaje 13,4 GB) |

## Arquitectura y entrenamiento
El modelo base `google/gemma-4-31B-it` es un transformer denso de 31B con torre de visión y ajuste por instrucciones, de Google. No dispongo de datos detallados sobre número de tokens de entrenamiento, composición del dataset ni si se usaron RLHF o DPO: no disponibles. Consta como "it", es decir, ajustado para conversación.

Esta versión no reentrena el modelo. Aplica un proceso de búsqueda de precisión por capa que mide la degradación de cada subcomponente (atención, MLP, embeddings, torre de visión) a baja precisión y asigna el presupuesto de bits donde más reduce el error. La torre de visión y los embeddings se mantienen en bf16, por eso el tamaño descargado (14,6 GB) es mayor que el de los pesos de texto (13,4 GB). El autor documenta la receta exacta en `layerfit-recipe.json`. Se recomienda fijar la configuración de muestreo y el modo de pensamiento según la model card original.

## Capacidades
- Generación de texto y conversación multi-turno en modalidad instrucción ("it").
- Entrada de imagen (pipeline `image-text-to-text`): descripción, preguntas sobre imágenes y razonamiento visual-textual mediante `--image` en `mlx_vlm.generate`.
- Modo de pensamiento heredado del original (el autor remite a la model card de Google para su uso).
- Razonamiento matemático y de sentido común moderado: en GSM8K obtiene 47/50 en datos apartados, igual que el bf16 de referencia.
- Generación de código: el ejemplo de la card es una función Python; no hay métricas de código publicadas.
- No se documentan tool calling, function calling ni uso explícito de agentes; no disponibles.
- Idiomas: no disponibles (no se documentan).

## Casos de uso
- Asistente local en Mac: desplegar como servidor OpenAI-compatible con `python -m mlx_vlm.server` en un MacBook de 24 GB para consultas de texto y análisis de capturas, sin depender de la nube.
- Análisis de documentos y pantallazos: pasar una imagen (gráfico, captura de terminal o tabla) a `mlx_vlm.generate --image` y pedir explicaciones o extracción de datos; conviene porque la torre de visión se conserva en bf16.
- Programación asistida offline: pipear fragmentos de código con el servidor local del endpoint `/v1/chat/completions` para generar funciones o explicar errores, útil en entornos sin conexión a APIs.
- Resolución de problemas matemáticos sencillos: GSM8K en modo sin pensamiento rinde al nivel del bf16 del original (47/50), suficiente para utilidades educativas o revisión aritmética.
- Evaluación comparativa de cuantizaciones: investigadores que miden distintas builds de Gemma 4 (3 bits LayerFit, 4 bits, TCQ) sobre los mismos prompts con `layerfit-recipe.json`.
- Prototipado de aplicaciones agenticas multimodales en investigación local: usar el modelo como generador local de una aplicación más grande durante el desarrollo, ya que reduce costes de hardware frente a bf16.
- Generación de documentación técnica con descripciones de diagramas: combinar la capacidad de imagen y texto para producir resúmenes de diagramas de arquitectura o flow charts.

## Benchmarks y rendimiento
Datos del autor sobre el modelo (la métrica "Top-1 vs bf16" mide coincidencia con el original, no una prueba de aptitud; GSM8K es una prueba de aptitud, sin modo de pensamiento).

| Build | Pesos de texto | Top-1 vs bf16 | KL | GSM8K |
|---|---|---|---|---|
| LayerFit 3 bits (esta build) | 13,4 GB | 88,8 % | 0,2640 | 20/20 |
| Estándar 3 bits (mismo tamaño) | 13,4 GB | 84,9 % | 0,4465 | 20/20 |
| `unsloth/gemma-4-31b-it-UD-MLX-3bit` | 19,5 GB | 90,6 % | 0,1851 | 20/20 |

Conjunto apartado (chats reales de ultrachat test_sft y GSM8K 20-69, nunca vistos en la búsqueda ni el ajuste):

| Build | Pesos de texto | Top-1 vs bf16 | KL | GSM8K (50) |
|---|---|---|---|---|
| LayerFit 3 bits (esta build) | 13,4 GB | 88,7 % | 0,1433 | 47/50 |
| `unsloth/gemma-4-31b-it-UD-MLX-3bit` | 19,5 GB | 91,5 % | 0,0801 | 47/50 |
| bf16 original (referencia) | no disponible | 100 % | 0 | 47/50 |

Medido en un MacBook Pro M5 Max el 29 de noviembre de 2026, con harness propio (pesos de lenguaje frente a la conversión bf16 propia, texto con plantilla de chat, top-1 y KL en tokens de respuesta). No hay resultados publicados de MMLU, HumanEval ni de la versión original de Google en la información disponible; consultar la card original para los benchmarks oficiales.

## Requisitos de hardware
- Universidad Apple Silicon con MLX; no apto para GPUs NVIDIA/AMD con los frameworks habituales sin conversión.
- Memoria sugerida según el autor: 24 GB de memoria unificada para esta build de 14,6 GB en disco.
- Otras builds del mismo repositorio: 4 bits (18,4 GB, 24 GB justo o 32 GB); 2,5 bits (14,1 GB, 24 GB); TCQ de 4/3/2,5 bits entre 16,6 y 11,1 GB, requieren `--trust-remote-code`.
- GPU recomendadas (por categoría equivalente): Mac con 24 GB o más (M-series Pro/Max, M5 Max evaluado); en equipos de escritorio con GPU dedicadas habría que reconvertir, no disponible.
- Despliegue: `mlx-vlm` 0.7.11 o superior; `mlx_vlm.generate` para CLI y `mlx_vlm.server` para servidor compatible con OpenAI en el puerto 8080; no se documenta soporte de llama.cpp, Ollama, vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles. Solo se indica que se probó en un MacBook Pro M5 Max.

## Comparativa con modelos similares

| Modelo | Tamaño (pesos de texto) | Top-1 vs bf16 | KL | GSM8K apartado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta build (LayerFit 3 bits) | 13,4 GB | 88,7 % | 0,1433 | 47/50 | Apache-2.0 | HF, MLX |
| Estándar 3 bits MLX | 13,4 GB | 84,9 % (conjunto original) | 0,4465 | no evaluado apartado | no disponible | no disponible |
| `unsloth/gemma-4-31b-it-UD-MLX-3bit` | 19,5 GB | 91,5 % | 0,0801 | 47/50 | no disponible | HF, MLX |
| `google/gemma-4-31B-it` bf16 | no disponible (original) | 100 % | 0 | 47/50 | Apache-2.0 | HF |

Frente a Unsloth 3 bits, esta build ocupa 6,1 GB menos con 2,8 puntos de top-1 menos en datos apartados y el mismo resultado en GSM8K. La ganancia de LayerFit es relativa: mejora a la cuantización estándar al mismo presupuesto de bits, pero no supera a una build de 19,5 GB.

## Limitaciones y advertencias
- Hereda los sesgos y limitaciones de `google/gemma-4-31B-it`; no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación presente como en cualquier LLM; la cuantización a 3 bits puede aumentar errores en tareas de precisión.
- No hay datos sobre idiomas soportados; el uso en castellano no está verificado en la card.
- No hay datos de longitud de contexto, tool calling ni uso en agentes: no asumir estas capacidades en producción sin probar.
- Dependencia de MLX y Apple Silicon: no portable directamente a CUDA; los ejemplos y tests solo cubren macOS.
- La build TCQ requiere `--trust-remote-code`, con el riesgo de ejecución de código remoto que implica; esta build no lo requiere según la card, pero conviene revisar los ficheros al descargar.
- Métricas de calidad del autor obtenidas con su harness propio sobre pesos de texto; no sustituyen evaluaciones independientes.
- Tamaño del repo de 14,6 GB: la descarga incluye torre de visión y embeddings en bf16 que no se cuantizan, por lo que el ahorro de espacio es menor que en los pesos de lenguaje.

## Enlaces
- Modelo: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Build 4 bits: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-4bit
- Build 2,5 bits: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Build TCQ 4 bits: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-4bit
- Build TCQ 3 bits: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-3bit
- Build TCQ 2,5 bits: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit
- Colección LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Comparativa Unsloth 3 bits: https://huggingface.co/unsloth/gemma-4-31b-it-UD-MLX-3bit
- Autor: https://netprojects.com
