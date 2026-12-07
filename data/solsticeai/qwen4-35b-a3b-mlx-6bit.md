# SolsticeAI/Qwen4-35B-A3B-MLX-6bit

## Resumen

Qwen4-35B-A3B-MLX-6bit es una cuantizacion en 6 bits del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo de Qwen y cuantizado por SolsticeAI para su uso con Apple MLX. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades de vision y texto, pensado para ejecutarse en hardware de Apple Silicon mediante la libreria mlx-vlm. El repositorio contiene los pesos en formato safetensors cuantizados de forma afina con tamano de grupo 64.

El modelo resuelve el problema de desplegar un modelo multimodal de gran tamano en equipos con memoria unificada limitada, reduciendo el peso de los pesos a 46,01 GB repartidos en 9 shards. Frente a los aproximadamente 112 GB que ocuparia la version BF16 (segun el dato real de 55.964.637.075 parametros totales), la cuantizacion a 6 bits permite ajustar el modelo a configuraciones de Apple Silicon de gama alta.

Es relevante porque combina una arquitectura MoE con vision y texto bajo licencia Apache-2.0, y porque el ecosistema MLX carece todavia de soporte amplio para arquitecturas MoE multimodales. La model card advierte explicitamente de que mlx-lm no soporta esta arquitectura y de que es necesario mlx-vlm con soporte para qwen4_moe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe), con torre de vision BF16 y tabla n-gram/engram |
| Parametros totales | 55.964.637.075 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero la model card no detalla los activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afina (affine), group size 64; routers y puertas de expertos compartidos en 8 bits; torre de vision en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, 46,01 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts (MoE) multimodal, segun los tags qwen4_moe, moe, multimodal y vision. La cuantizacion conserva los 3263 tensores del layout BF16 original, excluyendo los tensores MTP (multi-token prediction). La model card indica que esta cuantizacion no incluye drafter MTP y que nada en el repositorio habilita decodificacion especulativa.

En cuanto al proceso de cuantizacion, se aplico modo afina con group size 64 al modelo de lenguaje, incluida la tabla n-gram/engram, que se cuantizo con el mismo modo que el resto. Los routers y las puertas de expertos compartidos se mantuvieron en 8 bits por los valores por defecto de mlx-vlm, y la torre de vision permanece en BF16. La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text): entrada de imagenes junto con prompts de texto.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.
- Capacidades de codigo y matematicas: no confirmadas en la informacion disponible.
- Decodificacion especulativa: no disponible en esta cuantizacion (sin drafter MTP).

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar imagenes y texto en un equipo Apple Silicon con memoria unificada suficiente, usando mlx-vlm para generar respuestas sobre capturas, diagramas o fotos sin depender de la nube.
- Analisis de documentos con imagenes: al combinar vision y texto, permite extraer informacion de capturas de pantalla, tablas escaneadas o graficos y generar resumenes en ingles o chino.
- Prototipado de aplicaciones de vision-lenguaje: desarrolladores que quieran evaluar un MoE multimodal en local antes de escalar a infraestructura mayor pueden usar esta cuantizacion como banco de pruebas.
- Investigacion en cuantizacion: el repositorio incluye la carpeta reproduce con recetas, scripts, versiones de paquetes y logs, lo que facilita reproducir el proceso y estudiar el impacto de la cuantizacion 6-bit en un MoE.
- Despliegue en entornos con memoria unificada limitada: los 46,01 GB de pesos permiten cargar el modelo en configuraciones de Apple Silicon de gama alta donde la version BF16 no cabria.
- Chat conversacional bilingue (en/zh): util para equipos que necesiten un asistente local en ingles y chino con contexto de imagenes.
- Evaluacion comparativa de cuantizaciones: al existir tambien una version GGUF y un repositorio multi-quant, se puede comparar el rendimiento de MLX 6-bit frente a otras opciones en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de calidad de generacion para esta cuantizacion y que las comprobaciones realizadas se limitan a la completitud del repositorio (presencia de shards, 3263 tensores, config.json con el bloque de cuantizacion y coincidencia de sha256 y tamano con la build de origen).

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos ocupan 46,01 GB; hay que anadir la memoria para el contexto, la torre de vision en BF16 y las activaciones, por lo que se recomienda un minimo practico superior a 50 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con memoria unificada; la libreria es MLX, no CUDA.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta pensado para chips Apple (M-series) con memoria unificada suficiente. No se especifican modelos concretos en la informacion disponible.
- Cabe en consumer GPU: no es el objetivo; esta cuantizacion es para MLX en Apple Silicon, no para GPUs NVIDIA o AMD.
- Opciones de despliegue: mlx-vlm (obligatorio; mlx-lm no soporta la arquitectura qwen4_moe). Comandos de ejemplo en la model card con python -m mlx_vlm.generate.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SolsticeAI/Qwen4-35B-A3B-MLX-6bit | 55.964.637.075 | no disponible | apache-2.0 | safetensors MLX 6-bit | Cuantizacion MLX, vision BF16, sin MTP |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | apache-2.0 | safetensors BF16 | Modelo original sin cuantizar |
| SolsticeAI/Qwen4-35B-A3B-GGUF | no disponible | no disponible | apache-2.0 | GGUF | Cuantizacion para llama.cpp |
| SolsticeAI/Qwen4-35B-A3B-MLX (multi-quant) | no disponible | no disponible | apache-2.0 | safetensors MLX | Repositorio con todas las cuantizaciones MLX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No hay resultados de calidad de generacion publicados para esta cuantizacion; la model card solo confirma la integridad de los archivos.
- La cuantizacion a 6 bits puede degradar la calidad respecto al modelo BF16, especialmente en tareas de razonamiento o vision; no se han publicado evaluaciones al respecto.
- Requiere mlx-vlm con soporte para qwen4_moe; mlx-lm no es compatible. Esto limita las herramientas de despliegue disponibles.
- El tokenizer requiere trust remote code, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de usarlo en produccion.
- Idiomas soportados limitados a ingles y chino; no se garantiza un buen rendimiento en castellano.
- Sin drafter MTP, por lo que no se puede usar decodificacion especulativa con esta cuantizacion.
- Solo para hardware Apple Silicon; no es desplegable en GPUs NVIDIA con vLLM, TGI o llama.cpp (para eso existe la variante GGUF).
- Riesgo de sesgos y alucinaciones inherente al modelo base; no se documentan mitigaciones especificas.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio multi-quant MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Cuantizacion GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
