# Shiftedx/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal desarrollado por Alibaba Qwen, diseñado para tareas de imagen-a-texto y texto generativo. Su arquitectura es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones de parámetros activos por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. El repositorio que nos ocupa, Shiftedx/Qwen4-35B-A3B-MLX-4bit, es una cuantización de 4 bits realizada por el usuario Shiftedx para su uso con la librería MLX de Apple.

Esta versión cuantizada emplea cuantización afín de 4 bits con tamaño de grupo 64 para los pesos del lenguaje, tamaño de grupo 32 para las tablas n-gram PLE y 8 bits para los routers elegibles, manteniendo la torre de visión en precisión original. El paquete resultante ocupa 32,2 GB y está pensado para inferencia en hardware Apple Silicon mediante MLX-VLM, con soporte para servidor compatible con la API de OpenAI y tool calling en formato XML de Qwen.

La relevancia de esta ficha radica en que documenta una conversión específica para el ecosistema MLX, verificada contra el checkpoint oficial de Qwen mediante comparación de hashes de los 33 fragmentos fuente, lo que aporta trazabilidad sobre la integridad de los pesos. No obstante, el modelo base Qwen4-35B-A3B no dispone de información pública detallada en la documentación proporcionada, por lo que varios parámetros se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, segun tag `qwen4_moe`; detalles internos no disponibles |
| Parametros totales | 55.964.637.075 (55,96 mil millones, segun safetensors) |
| Parametros activos | Aproximadamente 3.000 millones (segun denominacion A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada; el servidor de ejemplo usa `--max-kv-size 16384` |
| Tipos de cuantizacion | 4 bits afin, grupo 64 (lenguaje); grupo 32 (tablas PLE n-gram); 8 bits afin (routers elegibles); torre de vision en precision original |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 32,2 GB en repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 55,96 mil millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la denominacion A3B. La model card del repositorio cuantizado menciona tablas PLE n-gram y routers, lo que sugiere un diseno MoE con enrutamiento aprendido y componentes especificos para el procesamiento de n-gramas, aunque no se detalla la composicion exacta de la arquitectura ni el numero de expertos. El pipeline es image-text-to-text, lo que confirma capacidades multimodales con una torre de vision integrada.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio cuantizado indica que la conversion se realizo a partir del espejo BF16 de Unsloth y que los 33 hashes de los fragmentos fuente coinciden con la release oficial de Qwen, lo que garantiza la fidelidad de los pesos de origen. Se menciona la existencia de pesos MTP (multi-token prediction) nativos en el checkpoint fuente, aunque el pack cuantizado es autorregresivo y no los incluye. La cuantizacion verifico 1.475 nombres y formas de parametros en tiempo de ejecucion.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen a texto (pipeline `image-text-to-text`), con torre de vision conservada en precision original.
- Soporte de tool calling en formato XML de Qwen, habilitado mediante el parche incluido para el servidor MLX-VLM.
- Compatibilidad con servidor OpenAI-compatible a traves de MLX-VLM, con reenvio de tokens de chat codificados por segmentos del procesador oficial de Qwen4.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente, aunque el soporte de tool calling las hace tecnicamente viables.

## Casos de uso

- Asistente multimodal local en macOS: el modelo puede procesar imagenes y texto en equipos Apple Silicon con suficiente memoria unificada, gracias a la cuantizacion de 4 bits que reduce el peso a 32,2 GB y a la integracion nativa con MLX.
- Servidor de inferencia compatible con OpenAI: mediante `mlx_vlm.server` con el parche incluido, se puede desplegar un endpoint que acepte peticiones en formato OpenAI y gestione tool calls en XML de Qwen, util para integrar en aplicaciones existentes sin reescribir clientes.
- Automatizacion de tareas con herramientas: el soporte de tool calling en formato XML permite construir agentes que invoquen APIs externas, consulten bases de datos o ejecuten acciones estructuradas desde un Mac con memoria unificada.
- Prototipado rapido de aplicaciones de vision-lenguaje: investigadores pueden validar pipelines de image-text-to-text en local antes de escalar a infraestructura con GPU, aprovechando la fidelidad de la torre de vision en precision original.
- Evaluacion de cuantizaciones en MLX: el repositorio sirve como referencia para comparar el impacto de la cuantizacion 4-bit afin (grupo 64) frente al checkpoint BF16 original en tareas multimodales.
- Desarrollo offline y privacidad de datos: al ejecutarse en hardware local con MLX, el modelo permite procesar imagenes y texto sin enviar datos a servicios en la nube, adecuado para entornos con requisitos de confidencialidad.
- Educacion e investigacion en eficiencia de modelos: la combinacion de MoE con 3.000 millones de parametros activos y cuantizacion agresiva permite estudiar el equilibrio entre calidad y coste computacional en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 32,2 GB en safetensors; se recomienda al menos 40-48 GB de memoria unificada para margen de trabajo con KV cache, aunque no se especifica oficialmente.
- Hardware objetivo: Apple Silicon con MLX (se probo con MLX 0.32.5, Transformers 5.26.0 y MLX-VLM revision bb22412). No se documenta soporte para GPU NVIDIA en esta version.
- Cabe en consumer hardware Apple: previsiblemente en Mac Studio con 64 GB o mas, y en MacBook Pro de gama alta con 48 GB o superior; no confirmado oficialmente.
- Opciones de despliegue: MLX-VLM (`python -m mlx_vlm.server`) con el parche `qwen4-native-processor.patch` para tool calling y tokens de chat; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Shiftedx/Qwen4-35B-A3B-MLX-4bit | 55,96 mil millones | ~3.000 millones | No disponible | Apache 2.0 | safetensors MLX 4-bit | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 55,96 mil millones | ~3.000 millones | No disponible | Apache 2.0 | safetensors BF16 | Hugging Face (oficial) |
| unsloth/Qwen4-35B-A3B | 55,96 mil millones | ~3.000 millones | No disponible | Apache 2.0 | safetensors BF16 (espejo) | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 4 bits puede degradar la calidad respecto al checkpoint BF16 original, especialmente en tareas de razonamiento complejo o vision; no se aportan metricas de degradacion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026, por lo que carece de validacion comunitaria.
- La model card advierte que es necesario aplicar un parche a la revision especifica de MLX-VLM para habilitar el procesador nativo de Qwen4 y el tool calling; sin el, el servidor puede no funcionar correctamente.
- Solo se documenta compatibilidad con MLX y Apple Silicon; no hay soporte declarado para CUDA, vLLM, llama.cpp u otros runtimes.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial, ya que la documentacion proporcionada no detalla restricciones adicionales.
- El pack es autorregenerativo y no incluye los pesos MTP nativos del checkpoint fuente, por lo que no se beneficia de decodificacion multi-token especulativa.
- La fecha de creacion (2026) y la falta de benchmarks publicados impiden validar afirmaciones de rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Espejo BF16 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B/tree/9b467e7598180d34a90bd4af55f7720b514627ab
- Release oficial de Qwen (revision referenciada): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Commit de MLX-VLM usado: https://github.com/Neywa-Labs/mlx-vlm/commit/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
