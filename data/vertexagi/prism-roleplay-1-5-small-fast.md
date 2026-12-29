# VertexAGI/prism-roleplay-1.5-small-fast

## Resumen
Prism Roleplay 1.5 Small Fast es un modelo de generacion de texto especializado en roleplay conversacional y personajes (character AI), desarrollado por VertexAGI. Se construye aplicando la receta de entrenamiento de Prism Roleplay 1.5 Small (datos, hiperparametros y prompt de sistema) sobre el modelo base `prism-ml/Bonsai-8B-mlx-1bit`, un build de Qwen3-8B cuantizado a 1 bit (g128). El resultado es un modelo autonomo (no un adaptador) que se carga directamente con `mlx-lm`.

El modelo resuelve el problema de ejecutar un modelo de rol de 8B en hardware Apple Silicon con un consumo de memoria muy reducido: ocupa unos 3,3 GB en disco y rinde a 27,9 tok/s con 3,61 GB de pico de memoria, aproximadamente 1,3 veces mas rapido y un 26 % menos de memoria que el modelo original en 4 bits. Segun la evaluacion del autor, supera a Qwen3-8B base en el 78 % de comparaciones ciegas por pares.

La relevancia actual reside en la tecnica de mezcla: al fusionar el LoRA directamente sobre un modelo 1-bit el ajuste se pierde por redondeo (perdida 3,415 frente a 3,405 del base sin ajustar), por lo que VertexAGI fusiona las 16 capas tocadas por el LoRA en fp16 y las almacena a 6 bits, manteniendo el resto (20 capas, embeddings y LM head) a 1 bit. El resultado obtiene una perdida de 2,341, identica al LoRA sin fusionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B) con cuantizacion mixta 1-bit / 6-bit |
| Parametros totales | 8B (mixto 1-bit / 6-bit), segun model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud de secuencia de entrenamiento: 2.048 tokens) |
| Tipos de cuantizacion | 1-bit (g128) en 20 capas, embeddings y LM head; 6-bit en las 16 capas ajustadas por LoRA |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (raiz, MLX) y `lora_adapter/` (adaptador MLX); sin GGUF |

## Arquitectura y entrenamiento
El modelo parte de `prism-ml/Bonsai-8B-mlx-1bit`, un build de Qwen3-8B cuantizado a 1 bit con grupos de 128 (g128). Sobre ese base se aplico un LoRA de rango 8, escala 20, en 16 capas, con tasa de aprendizaje 1e-5, tamano de lote 1, longitud de secuencia 2.048 y 2.500 iteraciones. El entrenamiento uso 7.570 ejemplos de roleplay para entrenamiento y 398 de validacion, procedentes de foros reales de roleplay mas dos generaciones de datos sinteticos de "craft", filtrados por calidad a un minimo de 230 palabras, 3 parrafos y presencia de dialogo.

La innovacion tecnica clave es la estrategia de fusion (merge) del LoRA en un modelo 1-bit. Una fusion convencional re-cuantiza todas las capas a 1 bit y el pequeno ajuste del LoRA desaparece en el redondeo (medido: perdida en held-out 3,415 frente a 3,405 del base sin ajustar). Para evitarlo, VertexAGI fusiona las 16 capas afectadas (todas sus proyecciones de atencion y MLP) en fp16 y las almacena a 6 bits; las otras 20 capas, los embeddings y el LM head permanecen a 1 bit. Se probaron tambien 4 bits (perdida 2,423) y 2 bits (3,147) para las capas fusionadas, descartados por perder parte del ajuste. Con 6 bits la perdida es 2,341, identica al LoRA sin fusionar, frente a 3,405 del base 1-bit sin ajustar.

## Capacidades
- Generacion de texto conversacional de rol, con foco en prosa narrativa, cambios de parrafo y dialogo entre personajes.
- Writing creativo y "character AI": mantiene el personaje, acciones, habla e interioridad del personaje.
- Seguimiento de instrucciones mediante prompt de sistema (el prompt de entrenamiento especifica el estilo esperado).
- Capacidad multilingue limitada al ingles unicamente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de modo thinking; el ejemplo de uso desactiva el thinking con `enable_thinking=False`.
- No se documenta vision, audio ni capacidades multimodales.

## Casos de uso
- Motor de chat de rol en aplicaciones de character AI: el modelo produce respuestas en prosa de 294 palabras y 5,2 parrafos de media, con dialogo en el 100 % de las salidas, lo que encaja en experiencias de ficcion interactiva.
- Ejecucion local en un Mac con Apple Silicon: al ocupar 3,61 GB de pico y 27,9 tok/s, puede servir roleplay en un portatil sin GPU dedicada.
- Prototipado rapido de demos de conversacion: el modelo se carga con `mlx-lm` sin infraestructura adicional y sin adaptador externo.
- Investigacion sobre cuantizacion de modelos: sirve como caso de referencia publicado de fusion de LoRA en modelos 1-bit con cuantizacion mixta por capas.
- Generacion de narrativa y ficcion asistida en ingles: la estructura en parrafos y el dialogo integrado son adecuados para borradores de escenas.
- Fine-tuning ligero posterior: el repositorio incluye el adaptador LoRA MLX (`lora_adapter/`, 39 MB), que permite reutilizar el ajuste sobre el base Bonsai 1-bit para experimentos o despliegues de menor huella.

## Benchmarks y rendimiento
Evaluacion en 16 escenas variadas de roleplay, decodificacion greedy, limite de 900 tokens, con juicio ciego por pares realizado por `nvidia/nemotron-3-super-120b-a12b` en ambos ordenes A/B (unas 32 sentencias por comparacion).

| Comparativa | Resultado | Tasa de victoria |
|---|---|---|
| Fast vs Qwen3-8B base | 25W - 7L | 78 % |
| Prism Roleplay 1.5 Small vs Qwen3-8B base | 27W - 4L | 87 % |
| Fast vs Prism Roleplay 1.5 Small | 13W - 19L | 41 % |

| Sistema | Defectos de formato | Palabras medias | Parrafos medios | Dialogo presente |
|---|---|---|---|---|
| Qwen3-8B base | 1 | 210 | 4,2 | 100 % |
| Prism Roleplay 1.5 Small | 1 | 299 | 4,5 | 100 % |
| Prism Roleplay 1.5 Small Fast | 0 | 294 | 5,2 | 100 % |

| Velocidad y memoria (Apple Silicon) | Decodificacion | Memoria pico |
|---|---|---|
| Fast (este modelo) | 27,9 tok/s | 3,61 GB |
| Qwen3-8B 4-bit (clase de 1.5 Small) | 21,8 tok/s | 4,85 GB |
| Fast como base + LoRA sin fusionar (`lora_adapter/`) | 49,9 tok/s | 2,03 GB |

## Requisitos de hardware
- VRAM/huella estimada para inferencia: 3,61 GB de memoria pico segun el autor (modelo en disco de unos 3,3 GB; repo de 3,4 GB).
- Entorno objetivo: Apple Silicon con MLX. Requiere el fork de MLX de PrismML (`git+https://github.com/PrismML-Eng/mlx.git@prism`) porque el MLX estandar no ejecuta las capas de 1 bit.
- Cabe en Macs con memoria unificada de 8 GB o superior (3,61 GB de pico).
- No hay despliegue documentado para GPU NVIDIA ni CUDA por ausencia de GGUF y de kernels 1-bit fuera de MLX.
- Opciones de despliegue: `mlx-lm` (unica soportada oficialmente). No hay vLLM, llama.cpp, Ollama ni TGI validados.
- Throughput: 27,9 tok/s en decodificacion con Apple Silicon segun la medicion del autor. La variante base + LoRA sin fusionar alcanza 49,9 tok/s con 2,03 GB, a costa de menor calidad (72 % frente al base, 31 % frente a 1.5 Small).
- Latencia absoluta: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (comparativa ciega) | Licencia | Disponibilidad / formato |
|---|---|---|---|---|---|
| Prism Roleplay 1.5 Small Fast (este) | 8B mixto 1-bit/6-bit | No disponible | Gana a Qwen3-8B base en 78 %; pierde frente a 1.5 Small en 59 % de las comparativas | Apache 2.0 | MLX (safetensors) + LoRA |
| Prism Roleplay 1.5 Small | 8B (base 4-bit) | No disponible | Gana a Qwen3-8B base en 87 %; gana a Fast en 59 % | No disponible | MLX |
| Qwen3-8B base | 8B | No disponible | 22 % de victorias frente a Fast | No disponible | No disponible |
| Qwen3-8B 4-bit (clase de 1.5 Small) | 8B (4-bit) | No disponible | 21,8 tok/s y 4,85 GB pico (velocidad/memoria) | No disponible | No disponible |

## Limitaciones y advertencias
- Calidad de prosa inferior a Prism Roleplay 1.5 Small: el juez ciego sigue prefiriendo a 1.5 Small en el 59 % de las comparativas cara a cara.
- Solo ingles: no hay soporte multilingue documentado.
- Dependencia estricta de MLX de Apple Silicon y del fork de PrismML; el MLX estandar no ejecuta las capas de 1 bit. No hay GGUF ni soporte CUDA documentado.
- Muestra de evaluacion pequena: 16 escenas; el juez es un LLM (sesgo potencial) y la cifra de velocidad de 1.5 Small corresponde a su base en 4-bit.
- Riesgo de alucinacion y de romper el personaje si no se usa el prompt de sistema de entrenamiento; el autor recomienda usarlo para mejores resultados.
- La etiqueta `1-bit` es parcial: 16 capas estan en 6 bits, por lo que la huella real (unos 3,3 GB) supera a la del base Bonsai 1-bit (en torno a 1,3 GB).
- Licencia Apache 2.0: permite uso comercial, pero sin garantia ni soporte del autor; conviene validar calidad en un dominio propio antes de produccion.

## Enlaces
- Hugging Face: https://huggingface.co/VertexAGI/prism-roleplay-1.5-small-fast
- Modelo base: https://huggingface.co/prism-ml/Bonsai-8B-mlx-1bit
- Prism Roleplay 1.5 Small: https://huggingface.co/VertexAGI/prism-roleplay-1.5-small
- Fork de MLX de PrismML: https://github.com/PrismML-Eng/mlx.git (rama `prism`)
