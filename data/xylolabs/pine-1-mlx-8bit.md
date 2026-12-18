# Xylolabs/Pine-1-MLX-8bit

## Resumen

Pine-1-MLX-8bit es una cuantizacion en formato MLX affine de 8 bits del modelo multimodal Pine-1-Preview, desarrollado por Xylolabs. Pine-1-Preview es un modelo Mixture-of-Experts de 35B parametros totales con 3B activos por token, obtenido mediante fine-tuning de Qwen/Qwen4-35B-A3B para razonamiento, programacion y uso de herramientas en coreano e ingles. La arquitectura combina capas Gated DeltaNet con atencion dispersa, un codificador de vision y un cabezal nativo de prediccion multi-token (MTP).

Esta variante MLX esta disenada especificamente para Apple Silicon y permite ejecutar el modelo en Macs con memoria unificada mediante cuantizacion de 8 bits con group_size=64 y optimizacion OBS. Incluye el codificador de vision en BF16 sin perdida, las tablas PLE de n-gramas y un drafter MTP entrenado, lo que habilita decodificacion especulativa nativa y vision multimodal en hardware de Apple.

La relevancia actual radica en que ofrece un modelo MoE de 35B con contexto de 1M tokens y capacidades multimodales en un formato optimizado para Mac, con una divergencia KL media de 0,021 frente al modelo BF16 original, lo que permite despliegues locales de calidad casi identica al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (Gated DeltaNet + atencion dispersa) + codificador de vision + MTP nativo |
| Parametros totales | 35B (+ 20B de embedding n-gram) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (max_position_embeddings) |
| Tipos de cuantizacion | 8-bit affine (group_size=64, OBS) |
| Idiomas soportados | Coreano e ingles (segun model card del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Pine-1-Preview se basa en Qwen/Qwen4-35B-A3B, con 40 capas organizadas en 10 bloques de 3 capas Gated DeltaNet mas 1 capa de atencion dispersa. La dimension oculta es 2048, con 32 cabezas V y 16 QK (dim 128) en las capas DeltaNet, y 16 cabezas Q y 2 KV (dim 256) en la atencion dispersa. El MoE tiene 256 expertos enrutados, con 8 enrutados y 1 compartido activos por token, de dimension 512. El vocabulario es de 248.320 tokens con lm_head sin atar. El modelo integra ademas un cabezal MTP nativo de 31 tensores con K=1..3, entrenado con pesos base congelados (deriva de logits base de 0,000000), con tasas de aceptacion de tokens del 82,0% para K=1, 74,1% para K=2 y 66,4% para K=3.

El post-entrenamiento incluye fine-tuning supervisado en coreano e ingles y aprendizaje por refuerzo verificable. Esta variante MLX-8bit cuantiza expertos enrutados, atencion densa, DeltaNet, expertos compartidos, tablas PLE de n-gramas, embeddings y lm_head a 8 bits affine (group_size=64) con OBS; las normas, routers, tensores de control y pesos de vision permanecen en BF16/FP32. El codificador de vision se incluye sin perdida (model-vision.safetensors, 893,2 MB, 333 tensores) y el drafter MTP en layout 8-bit affine oMLX (model-mtp.safetensors, 912,9 MB, 76 tensores).

## Capacidades

- Generacion de texto en coreano e ingles con razonamiento avanzado.
- Programacion y generacion de codigo.
- Capacidades matematicas y razonamiento verificable.
- Vision multimodal mediante codificador de vision integrado.
- Soporte de tool calling y function calling.
- Razonamiento multi-paso y uso en agentes.
- Decodificacion especulativa nativa mediante MTP (hasta K=3).
- Contexto largo de hasta 1.048.576 tokens.
- Capacidades multilingues limitadas a coreano e ingles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, manteniendo el historial completo de la interaccion sin truncamiento, lo que es adecuado para sesiones largas de soporte.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletado, revision de codigo y generacion de tests, con la ventaja de ejecutarse localmente en Apple Silicon.
- Analisis de documentos con vision: el codificador de vision integrado permite procesar imagenes y documentos escaneados junto con texto, adecuado para extraccion de informacion de facturas, formularios o capturas.
- Asistentes de razonamiento en coreano e ingles: el fine-tuning especifico en ambos idiomas y el RL verificable lo hacen adecuado para tareas de razonamiento matematico y logico en esos idiomas.
- Agentes autonomos multi-paso: el soporte de tool calling y el razonamiento multi-paso permiten construir agentes que planifican y ejecutan tareas con llamadas a herramientas externas.
- Despliegue local en Mac para desarrollo: al estar en formato MLX 8-bit, permite a desarrolladores probar un MoE de 35B en un Mac con memoria unificada suficiente, sin depender de la nube.
- Decodificacion especulativa para baja latencia: el drafter MTP nativo con tasas de aceptacion del 82% en K=1 acelera la generacion en escenarios interactivos.

## Benchmarks y rendimiento

La model card incluye datos de precision de la cuantizacion frente al modelo BF16 en mlx-lm:

| Metrica | Valor |
|---|---|
| Tamano | 61,15 GB |
| WikiText-2 KL | 0,021141 |
| WikiText-2 top-1 | 93,76% |
| Chat KL | 0,027666 |
| Held-out KL | 0,020919 |
| Held-out top-1 | 94,16% |
| 7-Q check | 7/7 |
| Notas | multimodal + PLE + MTP |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card referencia una imagen comparativa de benchmarks del modelo base, pero los valores numericos no estan presentes en el texto proporcionado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 61,2 GB en disco; en Apple Silicon se requiere memoria unificada suficiente para cargar el checkpoint, y la model card recomienda activar qwen4_ple_ssd_offload en Macs donde el checkpoint supere el 70% de la memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; no esta disenado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en consumer GPU: no aplica en el sentido tradicional; requiere un Mac con memoria unificada amplia (los 61,2 GB de checkpoint implican configuraciones de gama alta).
- Opciones de despliegue: mlx-lm (>= 0.32.3 con soporte Qwen4) para inferencia de texto; oMLX (>= 0.8.6rc1) para vision multimodal, offload PLE en SSD y decodificacion especulativa Lightning MTP.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa MTP con aceptacion del 82% en K=1 sugiere aceleracion significativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Pine-1-MLX-8bit | 35B (3B activos) | 1.048.576 | Apache-2.0 | MLX safetensors 8-bit | Hugging Face |
| Pine-1-Preview (BF16) | 35B (3B activos) | 1.048.576 | Apache-2.0 | safetensors BF16 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | no disponible | safetensors | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base y al modelo original de Qwen, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a coreano e ingles segun la model card del modelo base; el rendimiento en castellano no esta documentado.
- La cuantizacion introduce una divergencia KL media de 0,021 frente a BF16, con top-1 del 93,76% en WikiText-2; no es identica al modelo completo.
- El formato MLX restringe el despliegue a Apple Silicon; no es directamente ejecutable en GPU NVIDIA con vLLM o TGI.
- El checkpoint de 61,2 GB requiere Macs con memoria unificada amplia; en equipos con menos memoria es necesario el offload PLE a SSD, lo que puede afectar la latencia.
- La model card no documenta sesgos conocidos ni tasas de alucinacion; se recomienda evaluacion propia en produccion.
- El recuento de parametros no esta verificado por el autor segun la metadata de Hugging Face.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de atribucion en NOTICE.
- El modelo es una version "Preview" del autor, lo que implica que puede haber cambios en versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Homepage de Xylolabs: https://xylolabs.com/en/
- Organizacion en Hugging Face: https://huggingface.co/Xylolabs
- GitHub de Xylolabs: https://github.com/XylolabsInc
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
