# zienebo/gamesafe-models

## Resumen

GameSafe AI es una familia de modelos para detección binaria de toxicidad en chats de videojuegos (0 = no tóxico, 1 = tóxico), publicada por el usuario zienebo en el repositorio `zienebo/gamesafe-models`. El repositorio agrupa tres variantes: un clasificador de texto basado en DeBERTa-v3-base, un clasificador de imagen basado en ConvNeXt-Base y un modelo de fusión intermedia con cross-attention que combina ambas modalidades. El problema que aborda es la moderación automatizada de mensajes en chats de juegos en línea, un caso de uso donde la detección temprana de toxicidad permite priorizar revisiones humanas.

La variante de texto alcanza un macro-F1 de validación de 0.8294 y la de fusión de 0.8314, mientras que el modelo de imagen se queda en 0.4995, cerca del azar, por lo que la señal útil proviene casi exclusivamente del texto. Los modelos están entrenados sobre el dataset `Juchen/league-toxicity-chat`, con mensajes de *League of Legends* en inglés.

El interés actual del repositorio es limitado pero claro: es un punto de partida reproducible (pesos en safetensors, librería transformers, revisión `v1.0.0`) para quien quiera experimentar con moderación multimodal en entornos de gaming, aunque la falta de licencia declarada y el carácter sintético de las capturas de entrenamiento condicionan su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres modelos: DeBERTa-v3-base (texto, transformer encoder), ConvNeXt-Base (imagen, CNN moderno) y fusión intermedia con cross-attention |
| Parametros totales | No disponible de forma explícita; el modelo base de texto (DeBERTa-v3-base) ronda los 184 M y el de imagen (ConvNeXt-Base) ronda los 88 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens como máximo para la entrada de texto |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors sin cuantizaciones publicadas |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El repositorio contiene tres cabezas de clasificación binaria. La variante `deberta_v3/` parte de `microsoft/deberta-v3-base` y procesa texto con un límite de 64 tokens. La variante `convnext/` parte de `facebook/convnext-base-224` y procesa imágenes redimensionadas a cuadrado de 224 px con `crop_pct=1.0`. La variante `fusion_intermediate/` combina ambos flujos mediante cross-attention en una fusión intermedia, con semilla 42.

El entrenamiento se realizó sobre el dataset `Juchen/league-toxicity-chat` (mensajes de *League of Legends* en inglés), según la model card de uso exclusivamente investigador. Las capturas de imagen empleadas en el entrenamiento son sintéticas, lo que explica el bajo rendimiento del modelo de imagen. No se documentan detalles sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF o DPO; al tratarse de clasificadores supervisados, la model card no menciona tales etapas.

## Capacidades

- Clasificación binaria de toxicidad en texto: devuelve 0 (no tóxico) o 1 (tóxico) para mensajes de chat de videojuegos en inglés.
- Clasificación binaria de toxicidad a partir de imagen (capturas de chat), con rendimiento cercano al azar.
- Fusión multimodal texto-imagen mediante cross-attention, que mejora ligeramente el rendimiento del texto solo (0.8314 frente a 0.8294 de macro-F1).
- Procesamiento de entradas de texto cortas (hasta 64 tokens), adecuadas para mensajes individuales de chat.
- Integración con el ecosistema `transformers` y descarga por revisión etiquetada (`v1.0.0`) mediante `huggingface_hub`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, generación de texto ni otros idiomas distintos del inglés.

## Casos de uso

- Moderación asistida de chats de juegos en inglés: el clasificador de texto puntúa mensajes individuales de hasta 64 tokens y permite priorizar la revisión humana de los mensajes marcados como tóxicos, sin aplicar sanciones automáticas.
- Filtrado previo en pipelines de registro de chat: integrar `deberta_v3/` como etapa de clasificación antes de almacenar o publicar mensajes de *League of Legends*, reduciendo el volumen que llega a moderadores.
- Investigación sobre detección de toxicidad en comunidades de gaming: el repositorio ofrece pesos reproducibles y una revisión fija (`v1.0.0`) para comparar experimentos de clasificación binaria.
- Experimentación con fusión multimodal: `fusion_intermediate/` sirve como referencia para estudiar si la información visual de capturas de chat aporta señal adicional al texto (los resultados sugieren que aporta poco).
- Evaluación de modelos base en dominios específicos: útil para comparar DeBERTa-v3-base y ConvNeXt-Base frente a otros encoders en la tarea concreta de toxicidad en chats de juego.
- Prototipado de herramientas de bienestar en comunidades: los scores pueden mostrarse a moderadores o administradores como indicador orientativo, nunca como decisión final.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los macro-F1 de validación de cada variante:

| Variante | Modelo base | Macro-F1 de validación |
|---|---|---:|
| `deberta_v3/` | DeBERTa-v3-base (texto) | 0.8294 |
| `convnext/` | ConvNeXt-Base (imagen) | 0.4995 |
| `fusion_intermediate/` | Fusión intermedia, cross-attention (semilla 42) | 0.8314 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 1.1 GB, correspondiente a los tres modelos en safetensors.
- VRAM estimada para el modelo de texto (DeBERTa-v3-base, ~184 M de parámetros): aproximadamente 1-2 GB en fp32 y menos de 1 GB en fp16.
- VRAM estimada para el modelo de imagen (ConvNeXt-Base, ~88 M de parámetros): aproximadamente 1-2 GB en fp32 según tamaño de lote.
- VRAM estimada para la fusión intermedia: suma aproximada de ambos componentes, en torno a 2-4 GB en fp32.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM puede ejecutar los modelos individuales; para cargar los tres en memoria simultáneamente se recomienda una GPU de 8 GB o superior (RTX 3060, RTX 4060, RTX 4090).
- Cabe en GPU consumer: sí, en tarjetas con al menos 4 GB de VRAM para cada variante por separado.
- Opciones de despliegue: `transformers` con PyTorch; no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; al tratarse de encoders pequeños y entradas de 64 tokens, cabe esperar latencias bajas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Modalidad | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GameSafe AI (zienebo) | Texto + imagen | No disponible (~184 M texto, ~88 M imagen) | 64 tokens | Macro-F1 0.8294 (texto), 0.8314 (fusión), 0.4995 (imagen) | No disponible | Hugging Face |
| DeBERTa-v3-base (microsoft) | Texto | ~184 M | 512 tokens | No disponible en la información proporcionada | MIT (según el modelo base; no confirmado en esta ficha) | Hugging Face |
| ConvNeXt-Base (facebook) | Imagen | ~88 M | No aplica | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con otros modelos de detección de toxicidad.

## Limitaciones y advertencias

- El modelo de imagen (`convnext/`) tiene un macro-F1 de 0.4995, cercano al azar; la decisión final depende casi exclusivamente del texto.
- Las capturas de imagen usadas en el entrenamiento son sintéticas, lo que limita su generalización a capturas reales.
- Los datos de entrenamiento corresponden a mensajes de *League of Legends* en inglés; el modelo no debe esperarse que funcione en otros juegos ni en otros idiomas.
- La model card indica que el dataset es de uso exclusivamente investigador, lo que restringe su aplicación comercial.
- No se declara licencia en el repositorio, lo que impide determinar los términos de uso en producción.
- Un score de toxicidad es una ayuda a la moderación y nunca debe usarse como sanción automática.
- Riesgo de sesgos y falsos positivos/negativos no evaluado en la información disponible.
- La longitud máxima de 64 tokens impide procesar mensajes largos o conversaciones multi-turno completas.
- No se documentan evaluaciones fuera del conjunto de validación, por lo que el rendimiento en producción puede diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zienebo/gamesafe-models
- Dataset de entrenamiento: https://huggingface.co/datasets/Juchen/league-toxicity-chat
- Modelo base de texto: https://huggingface.co/microsoft/deberta-v3-base
- Modelo base de imagen: https://huggingface.co/facebook/convnext-base-224
