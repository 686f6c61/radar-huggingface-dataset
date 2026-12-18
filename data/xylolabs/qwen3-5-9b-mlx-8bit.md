# Xylolabs/Qwen3.5-9B-MLX-8bit

## Resumen

Qwen3.5-9B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion con `mlx-lm` sobre el framework MLX de Apple. El repositorio incluye exclusivamente los pesos de texto del modelo original: la torre de vision y la capa MTP (multi-token prediction) han sido eliminadas durante la conversion, por lo que se trata de un modelo unicamente de generacion de texto.

La relevancia de esta variante radica en la eficiencia de la cuantizacion: con un tamano de 9,51 GB, la version de 8 bits conserva una divergencia KL de 0,000573 frente a la referencia BF16 en WikiText-2 y un acuerdo top-1 del 99,05 %, valores muy proximos a la perdida por cuantizacion casi nula, lo que permite ejecutar un modelo de 9B en equipos Apple Silicon con memoria unificada sin renunciar practicamente a calidad respecto al modelo original.

El modelo hereda la licencia Apache 2.0 del modelo base y esta orientado a desarrolladores que trabajan en macOS con chips de la serie M, donde MLX ofrece un rendimiento nativo superior a las alternativas basadas en CPU o Metal genericas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), pesos de texto unicamente; torre de vision y capa MTP eliminadas |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx-lm`, version recomendada 0.32.2) |
| Tamano del repositorio | 9,5 GB |
| Modelo base | Qwen/Qwen3.5-9B |
| Modo de razonamiento | Activo por defecto (etiquetas think); desactivable con `enable_thinking: false` en la configuracion de plantilla de chat |

## Arquitectura y entrenamiento

La ficha corresponde a una conversion y cuantizacion, no a un entrenamiento nuevo. Los pesos de texto de Qwen/Qwen3.5-9B se han convertido al formato MLX y cuantizado a 8 bits mediante el pipeline de Xylolabs (referenciado en el repositorio `tensix-bfp-gptq`). Durante el proceso se han descartado la torre de vision y la capa MTP del modelo original, de modo que el resultado es un modelo de texto puro.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La model card tampoco documenta innovaciones tecnicas propias de la cuantizacion mas alla de la tabla de precision comparativa entre variantes de 3, 4, 6 y 8 bits frente a la referencia BF16.

## Capacidades

- Generacion de texto conversacional y de proposito general en el dominio de texto.
- Modo de razonamiento activado por defecto (etiquetas think), con posibilidad de responder directamente desactivando `enable_thinking`.
- No incluye capacidades de vision: la torre de vision fue eliminada en la conversion.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes o razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: no disponible.
- No se documenta soporte de audio ni otras modalidades.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mlx_lm.chat` sobre Apple Silicon, aprovechando la memoria unificada para mantener conversaciones multi-turno sin depender de la nube.
- Generacion de texto en aplicaciones de escritorio para Mac: integrable mediante la libreria `mlx-lm` en herramientas nativas, con un peso en disco de 9,51 GB que cabe en equipos con 16 GB o mas de memoria unificada.
- Prototipado rapido de prompts y evaluacion de calidad: la variante de 8 bits conserva un acuerdo top-1 del 99,05 % frente a BF16, por lo que sirve para validar comportamientos antes de desplegar el modelo completo.
- Razonamiento textual con modo think: adecuado para tareas que requieren cadenas de razonamiento internas, activables o desactivables segun la latencia deseada.
- Fine-tuning ligero o adaptacion con LoRA sobre MLX: al estar en formato MLX y con licencia Apache 2.0, permite ajustes posteriores en el ecosistema de Apple.
- Despliegue en entornos con restricciones de conectividad: al ser un modelo local sin dependencias de API, encaja en escenarios con requisitos de privacidad o sin acceso a internet.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,51 GB | 0,000573 | 99,05 % | 0,000806 | 99,16 % | 0,000343 | 98,65 % |
| Xylolabs MLX 6-bit | 7,276 GB | 0,003068 | 97,27 % | no disponible | no disponible | 0,002201 | 97,57 % |
| Xylolabs MLX 4-bit | 5,700 GB | 0,024386 | 92,22 % | 0,017237 | 92,84 % | 0,027930 | 92,30 % |
| Xylolabs MLX 3-bit | 4,690 GB | 0,062546 | 88,67 % | 0,047200 | 90,75 % | 0,082314 | 87,72 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 9,5 GB en disco; en inferencia se necesita aproximadamente ese espacio mas el overhead de contexto y KV cache, por lo que se recomienda un minimo de 16 GB de memoria unificada.
- GPU recomendadas: chips Apple Silicon (serie M1, M2, M3 y M4, en configuraciones Pro, Max o Ultra). El modelo esta pensado para MLX, por lo que no es la opcion natural en GPUs NVIDIA o AMD.
- Cabe en equipos consumer: si, en Mac con 16 GB o mas de memoria unificada; en configuraciones de 8 GB no es viable.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 recomendada) mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-8bit | No disponible | No disponible | MLX safetensors | Apache 2.0 | 9,51 GB; top-1 99,05 % frente a BF16 |
| Xylolabs/Qwen3.5-9B-MLX-6bit | No disponible | No disponible | MLX safetensors | Apache 2.0 | 7,276 GB; top-1 97,27 % |
| Xylolabs/Qwen3.5-9B-MLX-4bit | No disponible | No disponible | MLX safetensors | Apache 2.0 | 5,700 GB; top-1 92,22 % |
| Qwen/Qwen3.5-9B | No disponible | No disponible | Safetensors (original) | Apache 2.0 | Modelo base BF16, referencia de calidad |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de datos de modelos externos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no incluye vision: la torre de vision fue eliminada, por lo que no puede procesar imagenes.
- No incluye la capa MTP del modelo original, lo que puede afectar a tecnicas de decodificacion especulativa basadas en prediccion multi-token.
- El modo de razonamiento esta activo por defecto; si no se desactiva explicitamente mediante `enable_thinking: false`, las respuestas incluyen etiquetas think y consumen mas tokens.
- No se documentan idiomas soportados ni sesgos conocidos; al heredar del modelo base, los sesgos y riesgos de alucinacion de Qwen3.5-9B aplican igualmente.
- La cuantizacion a 8 bits introduce una divergencia KL minima (0,000573 en WikiText-2) frente a BF16, pero no es exactamente equivalente al modelo original.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo a partir de el.
- Dependencia estricta del ecosistema MLX y de `mlx-lm` 0.32.2; no se garantiza compatibilidad con otras herramientas de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
