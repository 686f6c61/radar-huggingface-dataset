# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16

## Resumen

OpenInline Go FIM 1.5B BF16 es un ajuste fino (finetune) del modelo Qwen/Qwen2.5-Coder-1.5B orientado a autocompletado de codigo Go mediante la tecnica fill-in-the-middle (FIM). Lo desarrolla OpenInline, autor tambien de una extension de VS Code para completado inline y de una coleccion de checkpoints derivados (LoRA, MLX-8bit, MLX-4bit y GGUF). El modelo predice una insercion corta de codigo Go a partir del texto que rodea al cursor, usando las etiquetas especiales de FIM del tokenizador de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`).

El checkpoint incluido es la version BF16 fusionada (v0.4.0), con 1.543.714.304 parametros y 3,09 GB de pesos en un unico `model.safetensors`. La relevancia practica radica en que permite completado de codigo local y sin suscripcion: el modelo se sirve en un endpoint compatible con `/v1/completions` y se conecta a la extension OpenInline de VS Code, de modo que las peticiones de autocompletado no salen de la maquina del desarrollador.

Al tratarse de un ajuste fino de un modelo de 1.5B con licencia Apache 2.0, es ligero, desplegable en hardware de consumo y reutilizable como fuente para conversion a otros formatos (MLX, GGUF). No obstante, el propio autor advierte de que la tasa de acierto exacto es limitada (226 de 507 inserciones exactas en su evaluacion) y de que las sugerencias deben revisarse antes de aceptarlas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2, clase `Qwen2ForCausalLM`), ajustado para FIM |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (este checkpoint); el autor publica ademas variantes MLX-8bit, MLX-4bit y GGUF |
| Idiomas soportados | no disponible (el ajuste esta orientado a codigo Go; el modelo base Qwen2.5-Coder es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico `model.safetensors` de 3,09 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B, un transformer causal de tipo Qwen2, y se ajusta como finetune para la tarea de fill-in-the-middle en Go. El prompt se construye con las etiquetas `fim_prefix`, `fim_suffix` y `fim_middle` del tokenizador, de modo que el modelo recibe el codigo anterior y posterior al cursor y genera la insercion intermedia. El checkpoint BF16 es la version fusionada que incorpora los pesos del adaptador Go y sirve como fuente para las conversiones a MLX y GGUF.

Los datasets citados en la model card son `OpenInline/OpenInline-FIM` y `sumpterc/go-fix-sft`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el autor evalua con decodificacion greedy y un limite de 128 tokens.

## Capacidades

- Generacion de codigo Go en modo fill-in-the-middle: predice una insercion corta a partir del prefijo y el sufijo que rodean al cursor.
- Autocompletado inline para editores: disenado para la extension OpenInline de VS Code, con aceptacion de sugerencias mediante la tecla Tab.
- Generacion de texto conversacional (tag `conversational` en los metadatos del Hub), aunque el uso principal es el completado de codigo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a inserciones cortas.
- Capacidades multilingues: no disponible; el ajuste esta especializado en Go.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Autocompletado de codigo Go en VS Code: el modelo se sirve en un servidor local compatible con `/v1/completions` (con el formateo de chat desactivado) y la extension OpenInline envia prompts FIM con el prefijo y el sufijo del cursor. Las peticiones permanecen en la maquina del desarrollador, sin servicio en la nube ni suscripcion.
- Relleno de expresiones y condiciones en funciones Go: por ejemplo, completar el operando que falta en una suma o una condicion en un `if`, como muestra el ejemplo de la model card (`return a +` con sufijo `}` produce la insercion `' b'`).
- Generacion de tests y esqueletos de funciones a partir del contexto del fichero: al recibir el codigo circundante, el modelo propone lineas coherentes con las firmas y nombres existentes.
- Integracion en pipelines internos de revision de codigo: como modelo local de bajo coste, puede generar candidatos de correccion o sugerencias que luego se filtran con el parser de Go y con revision humana.
- Prototipado de asistentes de codigo en entornos aislados o sin conectividad: al caber en hardware de consumo y no requerir API externa, es adecuado para entornos con restricciones de red o de confidencialidad.
- Base para conversiones y despliegue en Apple Silicon: el checkpoint BF16 es la fuente de las variantes MLX-8bit y MLX-4bit, lo que permite ejecutar el autocompletado en portatiles con chip Apple mediante oMLX.
- Generacion de codigo con llama.cpp/Ollama: a partir de la variante GGUF publicada por el mismo autor, puede integrarse en herramientas locales de completado fuera de VS Code.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre 600 prompts por build, con decodificacion greedy y limite de 128 tokens, comparando la version v0.3.0 con la v0.4.0 (la de este checkpoint). La comparacion se realizo con MLX en Apple Silicon:

| Check | v0.3.0 | v0.4.0 | Cambio |
|---|---:|---:|---:|
| Inserciones exactas | 219 / 507 | 226 / 507 | +7 |
| Identificadores | 71 / 96 | 74 / 96 | +3 |
| Hechos soportados | 21 / 144 | 25 / 144 | +4 |
| Errores de parseo (menor es mejor) | 2 / 244 | 2 / 244 | 0 |

Ademas, el autor menciona una comparativa de desarrollo con 2.096 casos Go puntuados usando la metrica OpenInline Quality Score v0.1 (OQS, de 0 a 100) y OQS-250 (solo cuenta como correcta una decision completada en menos de 250 ms), realizada sobre el modelo MLX 8-bit. Los valores numericos de esa tabla no estan disponibles en la informacion proporcionada.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en BF16 solo para los pesos; con overhead de activaciones y cache KV, se situa en torno a 4-6 GB segun la longitud de contexto y el batch.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16 (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090). En entornos de servidor, A100 o H100 son sobredimensionadas para este tamano, aunque validas.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en BF16; con las variantes GGUF o MLX-4bit el requisito baja a unos 1-2 GB, permitiendo ejecucion en portatiles y equipos con GPU integrada.
- Opciones de despliegue: Transformers (ejemplo oficial con `Qwen2ForCausalLM` y `torch.bfloat16`), servidor local compatible con el contrato de API de OpenInline (`/v1/completions`), text-generation-inference (tag `text-generation-inference` en el Hub), llama.cpp/Ollama mediante la variante GGUF, y oMLX en Apple Silicon mediante las variantes MLX.
- Latencia y throughput estimados: el autor usa un umbral de 250 ms (metrica OQS-250) para considerar util una sugerencia en el editor; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 1.5B BF16 | 1,5B | no disponible | FIM especializado en Go | Apache 2.0 | Hugging Face (BF16, LoRA, MLX-8bit, MLX-4bit, GGUF) |
| Qwen/Qwen2.5-Coder-1.5B | 1,5B | no disponible | Modelo base de codigo general | Apache 2.0 | Hugging Face |
| OpenInline Go FIM 7B | no disponible | no disponible | FIM en Go, version 7B (v0.3.0) | no disponible | Coleccion en Hugging Face |

El modelo base Qwen2.5-Coder-1.5B es la alternativa directa para tareas de codigo generales, mientras que este checkpoint esta especializado en inserciones FIM en Go. La linea de 7B del mismo autor ofrece mayor capacidad, pero se mantiene en la version v0.3.0, por detras de la v0.4.0 de la linea de 1.5B. No hay datos de benchmarks comparativos frente a otros modelos de autocompletado en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion e inserciones incorrectas: en la evaluacion del autor, el modelo MLX 8-bit de 1.5B ofrecio texto en los 432 casos en que faltaba informacion requerida, y puede repetir expresiones o insertar codigo en sentencias ya correctas. Las sugerencias deben revisarse antes de aceptarlas.
- Seguridad: en un prompt de OpenID Connect, tanto esta version como la anterior anadieron `SkipClientIDCheck: true` sin que se pidiera; conviene verificar configuraciones de seguridad y direcciones de servicio.
- Errores de parseo: se registraron 2 errores de parseo sobre 244 casos evaluables; una sugerencia que parsea no garantiza que sea correcta.
- Cobertura limitada: la tasa de inserciones exactas es de 226 sobre 507 casos soportados, y los hechos soportados solo alcanzan 25 sobre 144.
- Especializacion en Go: el ajuste esta orientado a codigo Go; su comportamiento en otros lenguajes no esta documentado.
- Longitud de contexto: no disponible en la informacion proporcionada; la evaluacion usa un limite de 128 tokens generados.
- Licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- Caveat de produccion: el checkpoint BF16 esta pensado como fuente de conversiones y para uso con Transformers; para el editor hay que desactivar el formateo de chat y servir prompts FIM sin procesar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16/blob/main/SHA256SUMS
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF
- Coleccion Go FIM 7B: https://huggingface.co/collections/OpenInline/openinline-go-fim-7b-6b1dde33d5c4f52b0228a924
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Documentacion de OpenInline: https://docs.openinline.dev/
- Contrato de API para servidores compatibles: https://docs.openinline.dev/providers/compatible/#api-contract
- Guia de conexion con VS Code: https://docs.openinline.dev/getting-started/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Documentacion de la metrica OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension en VS Code Marketplace: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
