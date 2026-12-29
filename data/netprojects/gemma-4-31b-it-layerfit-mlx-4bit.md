# netprojects/gemma-4-31B-it-LayerFit-MLX-4bit

## Resumen

`netprojects/gemma-4-31B-it-LayerFit-MLX-4bit` es una cuantización en 4 bits del modelo multimodal `google/gemma-4-31B-it`, un transformer denso de 31.000 millones de parámetros de Google que acepta texto e imagen como entrada (pipeline `image-text-to-text`). La build está empaquetada en formato MLX y pensada para ejecutarse en Apple Silicon mediante la librería `mlx-vlm`, con un peso en disco de 18,4 GB, de los que unos 17,3 GB corresponden a los pesos del modelo de lenguaje.

Su rasgo diferencial es el método de cuantización LayerFit: en lugar de asignar el mismo número de bits a todas las capas, un procedimiento de búsqueda mide la degradación de cada bloque (atención, MLP, embeddings) a baja precisión y reparte el presupuesto de bits donde más reduce el error. El resultado es una build del mismo tamaño que las cuantizaciones 4-bit estándar, pero con mayor fidelidad frente al modelo bf16 original.

Es relevante ahora porque permite ejecutar localmente en un Mac un modelo de 31B con capacidad de visión en configuraciones de 24-32 GB de memoria unificada, un perfil hasta hace poco reservado a GPU dedicadas. El repositorio lleva unas 98 descargas y 14 likes, y se publicó el 29 de noviembre de 2026, con última actualización el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto e imagen); el repositorio conserva el tower de visión en bf16 |
| Parametros totales | 31.000 millones (según el modelo base, `gemma-4-31B-it`); recuento sin verificar |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | MLX 4-bit con precisión mixta por capa (LayerFit); el autor publica también builds 3-bit, 2.5-bit y variantes TCQ |
| Idiomas soportados | No disponibles en la tarjeta del repositorio |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del `google/gemma-4-31B-it`: un transformer denso de 31B parámetros con tower de visión que procesa imágenes junto con texto en una entrada conversacional. La tarjeta de este repositorio no detalla la composición del dataset de entrenamiento, el número de tokens, ni el uso de RLHF o DPO; indica remitirse a la tarjeta original de Google para el modo "thinking", los ajustes de muestreo y los benchmarks publicados del modelo base.

La innovación de esta build es la cuantización LayerFit. El autor describe una búsqueda por capa que evalúa cuánto sufre cada componente (atención, MLP, embeddings) al bajar precisión y reasigna los bits dentro del mismo presupuesto de tamaño, de modo que capas sensibles reciben más precisión y las robustas menos. La receta exacta se publica en `layerfit-recipe.json` dentro del repositorio. El tower de visión y los embeddings se mantienen en bf16, motivo por el cual la descarga completa (18,4 GB) es mayor que el peso del modelo de lenguaje (17,3 GB).

## Capacidades

- Generación de texto conversacional en plantilla de chat (pipeline `image-text-to-text`, etiqueta `conversational`).
- Entrada de imágenes junto a texto: el autor indica añadir `--image path/to/file.png` en `mlx_vlm.generate`.
- Razonamiento y resolución de problemas matemáticos: el autor evalúa el modelo con GSM8K y menciona un modo "thinking" del modelo base, aunque la evaluación GSM8K se realizó con "thinking" desactivado.
- Generación de código: el ejemplo de uso del autor es la creación de una función Python para comprobar palíndromos.
- Modo de pensamiento: la tarjeta remite a la tarjeta original de Google para cómo activarlo y sus ajustes.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Multilingüismo: no disponible en la información proporcionada.
- Audio: no disponible.

## Casos de uso

- Asistente local en Apple Silicon: con 18,4 GB de pesos, el modelo cabe en un Mac de 24 GB (justo) o 32 GB de memoria unificada, permitiendo un asistente conversacional privado sin conexión a servicios en la nube.
- Análisis de imágenes junto a texto: el tower de visión en bf16 y el pipeline `image-text-to-text` permiten describir capturas, extraer información de diagramas o responder preguntas sobre una imagen mediante `--image`.
- Generación de código en un portátil: el ejemplo oficial del autor genera funciones Python; la integración con un servidor compatible con OpenAI (`mlx_vlm.server`) permite usarlo como backend de herramientas de autocompletado o revisión local.
- Resolución de problemas matemáticos: las pruebas del autor sobre GSM8K (47/50 en el conjunto retenido) muestran que la cuantización mantiene la capacidad aritmética del modelo base, apto para tutores de matemáticas o checks automáticos de razonamiento.
- Servidor interno compatible con OpenAI: `python -m mlx_vlm.server --port 8080` expone el modelo como API local, útil para prototipos de chatbots en una red de oficina con hardware Mac.
- Experimentación en investigación sobre cuantización: el repositorio incluye la receta LayerFit y pesos en safetensors, lo que permite reproducir o comparar métodos de precisión mixta frente a cuantizaciones estándar 4-bit.
- Evaluación de fidelidad frente a bf16: el autor publica métricas top-1 y KL por token frente a su conversión bf16, útiles para decidir si la pérdida de precisión es aceptable en una tarea concreta antes de adoptarla en producción.

## Benchmarks y rendimiento

El autor publica dos tablas propias (conjunto de chat y GSM8K, top-1 frente a bf16 y divergencia KL sobre los tokens de la respuesta). El "peso de texto" son solo los pesos del modelo de lenguaje; la descarga total es mayor por incluir tower de visión y embeddings en bf16.

Conjunto interno del autor (respuestas de chat + GSM8K 20 ítems):

| Build | Peso de texto | Top-1 vs bf16 | KL | GSM8K |
|---|---|---|---|---|
| LayerFit 4-bit (esta build) | 17,3 GB | 94,5 % | 0,0588 | 20/20 |
| 4-bit estándar (mismo tamaño) | 17,3 GB | 93,3 % | 0,0803 | 20/20 |
| lmstudio-community/gemma-4-31B-it-MLX-4bit | 17,3 GB | 93,5 % | 0,0786 | 20/20 |
| mlx-community/gemma-4-31b-it-4bit | 17,3 GB | 93,3 % | 0,0803 | 20/20 |
| unsloth/gemma-4-31b-it-UD-MLX-4bit | 22,1 GB | 95,4 % | 0,0421 | 20/20 |
| mlx-community/gemma-4-31B-it-qat-OptiQ-4bit | 22,4 GB | 93,8 % | 0,0600 | 20/20 |

Conjunto retenido (chats nuevos de ultrachat test_sft + GSM8K 20-69, 50 ítems):

| Build | Peso de texto | Top-1 vs bf16 | KL | GSM8K |
|---|---|---|---|---|
| LayerFit 4-bit (esta build) | 17,3 GB | 94,3 % | 0,0312 | 47/50 |
| lmstudio-community/gemma-4-31B-it-MLX-4bit | 17,3 GB | 93,7 % | 0,0415 | 47/50 |
| mlx-community/gemma-4-31b-it-4bit | 17,3 GB | 93,6 % | 0,0416 | 47/50 |
| unsloth/gemma-4-31b-it-UD-MLX-4bit | 22,1 GB | 95,4 % | 0,0184 | 47/50 |
| mlx-community/gemma-4-31B-it-qat-OptiQ-4bit | 22,4 GB | 94,7 % | 0,0279 | 47/50 |
| bf16 original (referencia) | — | 100 % | 0 | 47/50 |

Notas del autor: el arnés evalúa los pesos del modelo de lenguaje frente a su conversión bf16 en MLX, con plantilla de chat, top-1 y KL sobre los tokens de respuesta, y GSM8K con "thinking" desactivado. Medición realizada en un MacBook Pro M5 Max el 29 de noviembre de 2026. No hay benchmarks publicados por el autor sobre MMLU, HumanEval u otras tareas estándar en esta tarjeta; remite a la tarjeta de Google para los resultados del modelo base.

## Requisitos de hardware

- Tamaño en disco: 18,4 GB (pesos del modelo de lenguaje: 17,3 GB; el resto corresponde al tower de visión y embeddings en bf16).
- Memoria unificada recomendada por el autor: 24 GB (justo) o 32 GB en Apple Silicon.
- GPU: orientado exclusivamente a Apple Silicon (MLX). No se proporcionan requisitos para GPU NVIDIA o AMD en esta tarjeta.
- Cabe en Mac de 24 GB con margen mínimo; el autor sugiere builds de 3-bit (14,6 GB), 2.5-bit (14,1 GB) o TCQ (11,1-16,6 GB) para quienes necesiten más holgura en 24 GB.
- Despliegue: `mlx-vlm` 0.7.11 probado en un MacBook Pro M5 Max; instalación con `pip install -U mlx-vlm`; generación con `python -m mlx_vlm.generate` y servidor compatible con OpenAI con `python -m mlx_vlm.server`.
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no mencionadas en la información disponible; los pesos en formato MLX no son directamente compatibles con esos motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Rendimiento (retenido: top-1 / KL / GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gemma-4-31B-it-LayerFit-MLX-4bit (este) | 31B denso | no disponible | MLX safetensors | 94,3 % / 0,0312 / 47-50 | Apache-2.0 | HF `netprojects` |
| lmstudio-community/gemma-4-31B-it-MLX-4bit | 31B denso | no disponible | MLX safetensors | 93,7 % / 0,0415 / 47-50 | Apache-2.0 | HF `lmstudio-community` |
| mlx-community/gemma-4-31b-it-4bit | 31B denso | no disponible | MLX safetensors | 93,6 % / 0,0416 / 47-50 | Apache-2.0 | HF `mlx-community` |
| unsloth/gemma-4-31b-it-UD-MLX-4bit | 31B denso | no disponible | MLX safetensors | 95,4 % / 0,0184 / 47-50 | Apache-2.0 | HF `unsloth` |
| mlx-community/gemma-4-31B-it-qat-OptiQ-4bit | 31B denso | no disponible | MLX safetensors | 94,7 % / 0,0279 / 47-50 | Apache-2.0 | HF `mlx-community` |

La build LayerFit ofrece mejor fidelidad que las cuantizaciones 4-bit estándar del mismo tamaño (17,3 GB) según las mediciones del autor. La variante de Unsloth obtiene mejores métricas, pero ocupa 22,1 GB de pesos de texto frente a 17,3 GB.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a modelos de 31B; la cuantización 4-bit introduce además una pérdida medible frente a bf16 (94,3 % de acuerdo top-1 en el conjunto retenido, con KL 0,0312).
- Sesgos: no se documentan en la tarjeta; deben asumirse los del modelo base de Google tal como los publique su tarjeta original.
- Idiomas soportados: no se especifican en el repositorio; conveniene consultar la tarjeta de `google/gemma-4-31B-it` antes de usarlo en idiomas distintos del inglés.
- Longitud de contexto: no disponible en la información proporcionada.
- Uso comercial: licencia Apache-2.0 (como el modelo base), por lo que no hay restricciones adicionales conocidas para uso comercial; el archivo `LICENSE` contiene el texto y `NOTICE` describe la conversión.
- Exclusivo de Apple Silicon: los pesos están en formato MLX y dependen de `mlx-vlm`; no son portables a GPU NVIDIA o a llama.cpp sin reconversión.
- Memoria justa en 24 GB: el propio autor indica que la build es "tight" en ese perfil y recomienda 32 GB o las builds de menor bit para evitar problemas de memoria.
- El proyecto no está afiliado a Google; LayerFit es una marca de NetProjects.
- Los benchmarks publicados son internos del autor, con su propio arnés, y no equivalen a evaluaciones independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Build 3-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-3bit
- Build 2.5-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Build TCQ 4-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-4bit
- Build TCQ 3-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-3bit
- Build TCQ 2.5-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit
- Colección LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Comparativa lmstudio-community: https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-4bit
- Comparativa mlx-community 4-bit: https://huggingface.co/mlx-community/gemma-4-31b-it-4bit
- Comparativa unsloth: https://huggingface.co/unsloth/gemma-4-31b-it-UD-MLX-4bit
- Comparativa qat-OptiQ: https://huggingface.co/mlx-community/gemma-4-31B-it-qat-OptiQ-4bit
- Sitio del autor: https://netprojects.com
