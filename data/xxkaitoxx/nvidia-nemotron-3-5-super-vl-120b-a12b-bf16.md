# XxKaitoxX/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 es un modelo vision-lenguaje de gran escala desarrollado por NVIDIA, publicado como pesos de referencia en precision completa (BF16) para tareas de razonamiento, generacion de codigo, uso de herramientas, comprension de documentos y comprension de video. Emplea una arquitectura hibrida que intercala capas Mamba-2, capas de mezcla de expertos (MoE) y capas de atencion, junto con un codificador visual C-RADIO y un conector vision-lenguaje. Cuenta con 120B parametros totales y 12B parametros activos, lo que reduce el coste computacional por token pese al tamano del modelo.

El modelo soporta ventanas de contexto de hasta 1M tokens e incorpora Multi-Token Prediction (MTP), que habilita decodificacion especulativa nativa. Incluye un modo de razonamiento configurable mediante la plantilla de chat (parametro `enable_thinking`), con niveles desactivado, activado (medio) y activado completo. Esta release en BF16 esta pensada para personalizacion, adaptacion de dominio y evaluacion en precision completa; para despliegue optimizado NVIDIA publica una variante NVFP4.

La relevancia de esta ficha radica en que combina capacidades multimodales (texto, imagen y video) con un contexto extremadamente largo y una arquitectura eficiente en activaciones, lo que lo situa en la categoria de modelos frontera abiertos para agentes especializados. La licencia OpenMDW-1.1 permite uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + Transformer MoE con codificador visual C-RADIO |
| Parametros totales | 124.453.395.976 (~120B) |
| Parametros activos | 12B (MoE) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | BF16 (esta release); NVFP4 disponible en release separada |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 (uso comercial y no comercial) |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura hibrida que intercala capas Mamba-2 (modelo de espacio de estados), capas de mezcla de expertos y capas de atencion. Esta combinacion busca equilibrar eficiencia en secuencias largas (ventaja de Mamba-2) con la capacidad de recuperacion precisa de la atencion, mientras que el componente MoE mantiene el coste por token acotado a 12B parametros activos sobre un total de 120B. El pipeline visual se compone de un codificador C-RADIO y un conector vision-lenguaje que proyecta las representaciones visuales al espacio del modelo de lenguaje.

El entrenamiento se apoya en los datasets publicados por NVIDIA (`nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`), aunque la model card no detalla el numero exacto de tokens ni la composicion pormenorizada del corpus. La innovacion tecnica destacable es Multi-Token Prediction (MTP), que permite decodificacion especulativa nativa con hasta 3 tokens especulativos por paso, tal como se configura en el ejemplo de vLLM. Tambien incorpora un modo de razonamiento con presupuesto configurable, que permite reducir tokens generados a costa de posible perdida de precision.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking configurable (desactivado, medio, completo).
- Generacion y comprension de codigo, con soporte de tool calling y function calling (parser `qwen3_coder` en vLLM).
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y extraccion de informacion.
- Comprension de video: procesamiento con control de fps y numero de frames, con pruning de video configurable.
- Comprension de documentos: analisis de documentos con contenido textual y visual combinado.
- Capacidades multilingues en ingles, espanol, frances, aleman, italiano y japones.
- Razonamiento agente multi-paso y uso de herramientas en pipelines automatizados.
- Decodificacion especulativa nativa mediante MTP para acelerar la inferencia.
- Soporte de contexto largo de hasta 1M tokens para tareas de recuperacion y analisis extenso.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con capturas de pantalla o imagenes adjuntas gracias a su ventana de hasta 1M tokens, manteniendo el historial completo de la interaccion sin truncar.
- Analisis de documentos extensos: procesamiento de contratos, informes o expedientes con contenido textual y tablas escaneadas, combinando el codificador visual con el contexto largo para responder preguntas sobre documentos de cientos de paginas.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD mediante tool calling y function calling, con el parser `qwen3_coder` de vLLM para invocar herramientas de build, test o despliegue de forma estructurada.
- Comprension de video para monitorizacion: analisis de grabaciones con control de fps y frames, util para resumen automatico de reuniones, inspeccion de calidad industrial o moderacion de contenido audiovisual.
- Agentes autonomos multi-paso: orquestacion de tareas que requieren razonamiento encadenado, uso de herramientas y verificacion de resultados, con el modo thinking activado para pasos criticos y desactivado para pasos rutinarios.
- Asistencia tecnica multilingue: atencion en seis idiomas (en, es, fr, de, it, ja) para soporte de producto o documentacion localizada, aprovechando el soporte nativo sin traduccion intermedia.
- Evaluacion e investigacion: uso de los pesos BF16 como referencia de precision completa para benchmarks, estudios de sesgo o adaptacion de dominio mediante fine-tuning.
- Extraccion de informacion de facturas y formularios: combinacion de vision y texto para digitalizar y estructurar datos de documentos administrativos con contexto largo para lotes extensos.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks que compara el modelo con Qwen3.5-122B-A10B, Qwen3.8-Flash-Next y DeepSeek-V4-Flas, pero el contenido de la tabla aparece truncado en la informacion disponible, por lo que no es posible presentar los valores numericos. No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 249 GB solo para pesos (248,9 GB de repo), mas overhead de activaciones y cache KV; se recomienda un minimo de 4 GPU con 80 GB cada una.
- GPU recomendadas: 4x H100 (configuracion oficial de despliegue) o 2x GB200 segun la model card.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en BF16; la variante NVFP4 esta pensada para despliegue eficiente en DGX Spark y GPU de centro de datos.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:v0.32.0` o nightly indicada), con `--tensor-parallel-size 4`, `--trust-remote-code`, `--speculative_config.method mtp` y `--speculative_config.num_speculative_tokens 3`. La model card menciona tambien ejemplos con SGLang.
- Latencia y throughput: no disponibles en la informacion proporcionada; el uso de MTP con 3 tokens especulativos y el MoE de 12B activos reducen el coste por token frente a un denso de 120B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

La model card menciona los siguientes modelos comparables en su tabla de benchmarks, aunque los valores numericos no estan disponibles en la informacion proporcionada:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron 3.5 Super VL 120B-A12B | 120B (12B activos) | 1M tokens | OpenMDW-1.1 | Pesos abiertos (BF16 y NVFP4) |
| Qwen3.5-122B-A10B | 122B (10B activos) | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |
| DeepSeek-V4-Flas | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con datasets web a gran escala es probable que herede sesgos sociales y culturales, aunque no se aporta evaluacion especifica.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo de gran escala, puede producir contenido plausible pero incorrecto, especialmente en tareas de comprension de documentos o video con contenido ambiguo.
- Limitaciones de contexto: aunque soporta hasta 1M tokens, el rendimiento real en ventanas extremas puede degradarse; la model card no aporta curvas de rendimiento por longitud.
- Limitaciones de idioma: solo se declaran seis idiomas (en, es, fr, de, it, ja); el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: OpenMDW-1.1 permite uso comercial, pero conviene revisar los terminos completos en el enlace oficial antes de desplegar en produccion.
- Caveat de produccion: el despliegue BF16 requiere 4x H100 o 2x GB200, lo que limita su uso a infraestructura de centro de datos; para entornos con menos recursos debe evaluarse la variante NVFP4.
- El modo thinking medio reduce tokens generados pero puede afectar a la precision, segun advierte la propia model card.
- El contenido de video se limita a 1 video y 1 imagen por prompt en la configuracion de ejemplo de vLLM, lo que restringe casos de uso con multiples entradas visuales simultaneas.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/XxKaitoxX/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Release NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Informe tecnico (PDF): https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Super-and-Lightning-Technical-Report.pdf
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Datasets de pre-entrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
