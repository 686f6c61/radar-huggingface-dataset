# zooai/zen1

## Resumen

Zen 1 es un modelo de lenguage fundacional denso de 7.000 millones de parametros, primera generacion de la familia Zen, desarrollado por Hanzo AI y la Zoo Labs Foundation. Se distribuye como una cuantizacion affine de 4 bits para Apple Silicon mediante la libreria MLX, derivada del checkpoint canonico en BF16. Resuelve el problema de ejecutar un modelo de 7B con ventana de contexto de 32.768 tokens en hardware Apple (Mac con chip M) sin necesidad de GPUs dedicadas.

La arquitectura es un transformer denso con Grouped Query Attention (GQA) de 28 capas y dimension oculta de 3.584. El repo ocupa 5,9 GB repartidos en 4 shards de safetensors, con `group_size=64` en la cuantizacion. Su relevancia actual radica en que ofrece pesos abiertos bajo licencia Apache 2.0 con soporte multilingue (ingles, chino y otros idiomas), lo que facilita su uso comercial y su integracion en flujos de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA (Zen 1 Dense GQA Transformer) |
| Parametros totales | 7B |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MLX affine 4-bit (`group_size=64`) |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 5,85 GB) |

## Arquitectura y entrenamiento

Zen 1 emplea un transformer denso con Grouped Query Attention, 28 capas y un tamano de capa oculta de 3.584. La version publicada en este repositorio es una cuantizacion de 4 bits realizada con MLX (affine, `group_size=64`) a partir del checkpoint canonico en BF16 de 16 bits, y esta optimizada para ejecutarse en Apple Silicon mediante `mlx-lm`.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Soporte multilingue segun la model card (ingles, chino y multilingue).
- Ventana de contexto de 32.768 tokens para documentos extensos y conversaciones largas.
- Ejecucion local en Apple Silicon via MLX.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistencia de escritura en local para desarrolladores en Mac: el modelo puede generar y resumir texto tecnico con hasta 32.768 tokens de contexto, sin enviar datos a servicios externos.
- Resumen de documentacion extensa: la ventana de 32.768 tokens permite procesar articulos, informes o ficheros de codigo completos en una sola pasada.
- Chatbot multilingue ingles-chino: apropiado para aplicaciones que requieren atencion en ambos idiomas sin depender de la nube.
- Prototipado rapido de aplicaciones de texto en Apple Silicon: su formato MLX 4-bit permite arrancar con `mlx_lm.generate` en un Mac con chip M.
- Generacion y explicacion de codigo en entornos de desarrollo local: el modelo puede integrarse en herramientas de edicion para autocompletado y explicaciones de fragmentos.
- Clasificacion y extraccion de informacion de documentos: con contexto largo, se puede pasar un documento completo y pedir campos estructurados sin trocear el texto.
- Base para fine-tuning ligero: al estar bajo Apache 2.0 y en safetensors, sirve como punto de partida para adaptaciones LoRA en tareas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/peso en disco: el repo pesa 5,85 GB en 4 shards safetensors (cuantizacion MLX 4-bit).
- Ejecucion: disenado para Apple Silicon (MLX); no se especifican GPUs NVIDIA certificadas.
- Cabida en GPU de consumo: el peso de 5,85 GB es compatible con Mac con memoria unificada de 8 GB o superior; no hay datos para GPUs NVIDIA.
- Opciones de despliegue: `mlx-lm` y `hanzo-engine serve --model zenlm/zen1` son los comandos indicados en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Zen 1 (esta ficha) | 7B denso | 32.768 | Apache 2.0 | MLX 4-bit, safetensors | Orientado a Apple Silicon |
| Alternativas de 7B | no disponible | no disponible | no disponible | no disponible | No se han aportado datos comparativos en la informacion |

No se dispone en la informacion proporcionada de modelos comparables con metricas verificadas.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits: puede haber perdida de calidad frente al checkpoint BF16 original.
- El cuantizado esta pensado para MLX/Apple Silicon; no se garantiza compatibilidad directa con vLLM, llama.cpp u Ollama.
- No hay benchmarks publicados que permitan evaluar el rendimiento real.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 7B; no se han documentado mitigaciones.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de la licencia, sin restricciones adicionales conocidas.
- La cobertura de idiomas mas alla del ingles y el chino no esta detallada.
- El repo registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen1
- Licencia: https://huggingface.co/zenlm/zen1/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen1/raw/main/NOTICE
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zen LM: https://zenlm.io
- Zoo Network: https://zoo.network
