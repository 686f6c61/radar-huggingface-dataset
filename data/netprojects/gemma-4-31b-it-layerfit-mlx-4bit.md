# netprojects/gemma-4-31B-it-LayerFit-MLX-4bit

## Resumen

`netprojects/gemma-4-31B-it-LayerFit-MLX-4bit` es una cuantizacion de 4 bits del modelo multimillonario denso `google/gemma-4-31B-it` de Google, preparada especificamente para Apple Silicon mediante la libreria MLX y la metodologia LayerFit de NetProjects. El modelo acepta entrada de texto e imagen y genera texto conversacional, con un peso total en disco de 18,4 GB que incluye la torre de vision y los embeddings en bf16.

LayerFit aplica una busqueda de precision mixta por capa: en lugar de asignar el mismo numero de bits a todas las capas, mide la sensibilidad de cada bloque (atencion, MLP, embeddings) y distribuye el presupuesto de bits donde mas reduce el error. El resultado, segun el autor, es un modelo de 17,3 GB de pesos de lenguaje que preserva el 94,3-94,5% de la coincidencia top-1 respecto al bf16 original, frente al 93,3-93,6% de las cuantizaciones 4-bit estandar de mlx-community y lmstudio-community.

Es relevante porque permite ejecutar un modelo de 31B con vision en Macs de 24-32 GB de memoria unificada, un umbral de hardware mucho mas accesible que el bf16 completo, y porque documenta de forma explicita la receta de cuantizacion (`layerfit-recipe.json`) y las metricas de fidelidad frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto e imagen), cuantizado con precision mixta por capa (LayerFit) |
| Parametros totales | 31B (heredados de google/gemma-4-31B-it) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits con precision mixta por capa; existen variantes 3-bit, 2.5-bit y TCQ 4/3/2.5-bit del mismo autor |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del transformer denso multimodal `google/gemma-4-31B-it`, que procesa texto e imagenes y produce texto conversacional. La conversion a MLX mantiene la torre de vision y los embeddings en bf16 y aplica cuantizacion de 4 bits con precision mixta al resto de pesos del lenguaje, con un total de 17,3 GB en pesos de lenguaje y 18,4 GB en disco.

LayerFit mide la degradacion de cada componente (atencion, MLP por capa y embeddings) al reducir la precision y asigna mas bits a los bloques mas sensibles dentro del mismo presupuesto de tamano. El autor publica la receta exacta en `layerfit-recipe.json`. Las metricas de fidelidad se calcularon comparando los pesos de lenguaje frente a una conversion bf16 propia en MLX, usando plantilla de chat, coincidencia top-1 y divergencia KL sobre los tokens de respuesta, con thinking desactivado y GSM8K. No se detalla en la informacion disponible el corpus de entrenamiento del modelo base, ni si hubo RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat.
- Entrada multimodal de imagen y texto (`image-text-to-text`, pipeline `image_text_to_text`).
- Razonamiento con modo thinking, segun remite el autor a la model card original de `google/gemma-4-31B-it`.
- Resolucion de problemas matematicos: se reportan 47/50 en GSM8K en el conjunto held-out, igual que el bf16 de referencia.
- Capacidades de codigo y generacion de funciones, con ejemplo oficial de prompt para escribir una funcion Python que compruebe palindromos.
- Servidor compatible con OpenAI mediante `mlx_vlm.server`.
- Generacion con imagenes mediante el flag `--image` de `mlx_vlm.generate`.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede servir como chatbot privado en un equipo Apple Silicon de 24-32 GB mediante `mlx_vlm.server`, con API compatible OpenAI y sin salida de datos a la nube.
- Analisis de imagenes en escritorio: permite describir, resumir o extraer informacion de capturas, documentos escaneados o fotos usando el flag `--image`, aprovechando la torre de vision en bf16.
- Generacion y revision de codigo: el modelo responde a prompts de programacion (por ejemplo, escribir una funcion Python) y puede integrarse en editores o scripts locales para asistencia de codigo sin coste de inferencia en la nube.
- Prototipado de aplicaciones multimodales en MLX: desarrolladores que construyen apps nativas de macOS pueden usar el modelo via `mlx-vlm` 0.7.11 y el servidor OpenAI-compatible para iterar rapidamente.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye `layerfit-recipe.json` y metricas top-1/KL frente a otras cuantizaciones 4-bit, util para investigadores que comparan metodos de compresion.
- Razonamiento matematico y problemas escolares: con 47/50 en GSM8K held-out, es adecuado para tutoria o resolucion de problemas aritmeticos de varios pasos en local.
- Despliegue en equipos con poca memoria: la variante 4-bit cabe en Macs de 24 GB (ajustado) o 32 GB, alternativa a las build de 22+ GB de unsloth u OptiQ que no entran en 24 GB.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test con conversaciones de chat y GSM8K (mismo harness, thinking desactivado):

| Build | Pesos de texto | Top-1 vs bf16 | Error KL | GSM8K |
|---|---|---|---|---|
| LayerFit 4-bit (este build) | 17,3 GB | 94,5% | 0,0588 | 20/20 |
| 4-bit estandar (mismos bits, mismo tamano) | 17,3 GB | 93,3% | 0,0803 | 20/20 |
| lmstudio-community/gemma-4-31B-it-MLX-4bit | 17,3 GB | 93,5% | 0,0786 | 20/20 |
| mlx-community/gemma-4-31b-it-4bit | 17,3 GB | 93,3% | 0,0803 | 20/20 |
| unsloth/gemma-4-31b-it-UD-MLX-4bit | 22,1 GB | 95,4% | 0,0421 | 20/20 |
| mlx-community/gemma-4-31B-it-qat-OptiQ-4bit | 22,4 GB | 93,8% | 0,0600 | 20/20 |

Comprobacion held-out (chats nuevos de ultrachat test_sft y elementos 20-69 de GSM8K):

| Build | Pesos de texto | Top-1 vs bf16 | Error KL | GSM8K |
|---|---|---|---|---|
| LayerFit 4-bit (este build) | 17,3 GB | 94,3% | 0,0312 | 47/50 |
| lmstudio-community/gemma-4-31B-it-MLX-4bit | 17,3 GB | 93,7% | 0,0415 | 47/50 |
| mlx-community/gemma-4-31b-it-4bit | 17,3 GB | 93,6% | 0,0416 | 47/50 |
| unsloth/gemma-4-31b-it-UD-MLX-4bit | 22,1 GB | 95,4% | 0,0184 | 47/50 |
| mlx-community/gemma-4-31B-it-qat-OptiQ-4bit | 22,4 GB | 94,7% | 0,0279 | 47/50 |
| bf16 original (referencia) | - | 100% | 0 | 47/50 |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks estandar en la informacion disponible; el autor remite a la model card original de `google/gemma-4-31B-it` para las puntuaciones oficiales.

## Requisitos de hardware

- Memoria unificada recomendada: 24 GB (ajustado) o 32 GB en Apple Silicon, segun el autor; medido en un MacBook Pro M5 Max.
- Tamano en disco: 18,4 GB (incluye torre de vision y embeddings en bf16 y pesos de lenguaje de 17,3 GB).
- GPU recomendadas: Apple Silicon con memoria unificada de 24-32 GB (M5 Max probado con mlx-vlm 0.7.11). No es compatible con CUDA ni con GPU NVIDIA al estar en formato MLX.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada; en 24 GB puede ir ajustado con contexto largo.
- Opciones de despliegue: `mlx-vlm` 0.7.11 (`python -m mlx_vlm.generate` y `python -m mlx_vlm.server`). No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser formato GGUF ni CUDA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Variantes mas ligeras del mismo autor: 3-bit (14,6 GB), 2.5-bit (14,1 GB), y variantes TCQ 4-bit (16,6 GB), 3-bit (13,0 GB) y 2.5-bit (11,1 GB), estas ultimas requieren `--trust-remote-code`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 held-out vs bf16 | KL held-out | GSM8K held-out | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| netprojects/gemma-4-31B-it-LayerFit-MLX-4bit | 31B denso | No disponible | 94,3% | 0,0312 | 47/50 | Apache-2.0 | MLX safetensors |
| lmstudio-community/gemma-4-31B-it-MLX-4bit | 31B denso | No disponible | 93,7% | 0,0415 | 47/50 | No disponible | MLX safetensors |
| mlx-community/gemma-4-31b-it-4bit | 31B denso | No disponible | 93,6% | 0,0416 | 47/50 | No disponible | MLX safetensors |
| unsloth/gemma-4-31b-it-UD-MLX-4bit | 31B denso | No disponible | 95,4% | 0,0184 | 47/50 | No disponible | MLX safetensors |
| mlx-community/gemma-4-31B-it-qat-OptiQ-4bit | 31B denso | No disponible | 94,7% | 0,0279 | 47/50 | No disponible | MLX safetensors |

Todas las alternativas son cuantizaciones del mismo modelo base; no se dispone en la informacion proporcionada de comparativas frente a modelos de otros proveedores.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits: introduce degradacion frente al bf16 original (94,3-94,5% de coincidencia top-1, no 100%), lo que puede afectar a tareas sensibles a precision.
- El repositorio excluye del ambito medido la torre de vision y los embeddings (en bf16); las metricas publicadas solo cubren pesos de lenguaje, no la calidad multimodal.
- Los benchmarks presentados son propietarios del autor (harness propio sobre ultrachat test_sft y GSM8K), no estandarizados; no hay datos de MMLU, HumanEval u otros.
- Requiere Apple Silicon y la libreria `mlx-vlm`; no funciona en CUDA, ROCm ni CPU convencional.
- En Macs de 24 GB de memoria unificada el despliegue puede ir ajustado; el propio autor lo califica de "tight" y recomienda 32 GB.
- Idiomas soportados no disponibles: no se documenta cobertura multilingue en la informacion proporcionada.
- Licencia Apache-2.0 heredada de `google/gemma-4-31B-it`; el aviso `NOTICE` describe la conversion. El autor declara no estar afiliado a Google.
- Posible riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones adicionales ni datos de sesgo.
- Las variantes TCQ requieren `--trust-remote-code`, lo que implica ejecutar codigo remoto; este build 4-bit estandar no lo necesita segun la documentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Variante LayerFit MLX 3-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-3bit
- Variante LayerFit MLX 2.5-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Variante LayerFit TCQ MLX 4-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-4bit
- Variante LayerFit TCQ MLX 3-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-3bit
- Variante LayerFit TCQ MLX 2.5-bit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit
- Comparativa lmstudio-community: https://huggingface.co/lmstudio-community/gemma-4-31B-it-MLX-4bit
- Comparativa mlx-community: https://huggingface.co/mlx-community/gemma-4-31b-it-4bit
- Comparativa unsloth: https://huggingface.co/unsloth/gemma-4-31b-it-UD-MLX-4bit
- Comparativa OptiQ QAT: https://huggingface.co/mlx-community/gemma-4-31B-it-qat-OptiQ-4bit
- NetProjects: https://netprojects.com
