# rariruluis/Qwen4-35B-A3B-NVFP4-Abliterated-JP

## Resumen

Qwen4-35B-A3B-NVFP4-Abliterated-JP es un checkpoint derivado del modelo Qwen4-35B-A3B de Alibaba Cloud, publicado por el usuario rariruluis en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una fusión de pesos que combina tres linajes: la cuantización NVFP4 de Integral Inference, la variante "abliterated" v2 de satellitedown y un LoRA de corrección multilingüe de LPFchan. El objetivo declarado es reducir la aparición de caracteres chinos simplificados no deseados en las respuestas en japonés.

El modelo mantiene la arquitectura MoE (mixture of experts) del Qwen4 original, con aproximadamente 39.860 millones de parámetros totales y 3.000 millones activos por token (designación A3B). El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada. La ventana de contexto no se especifica en la información disponible.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, orientado a un caso de uso muy específico (generación en japonés con pesos cuantizados a NVFP4 para hardware Blackwell). No debe confundirse con un modelo oficial de Qwen ni con una versión lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 39.858.509.680 (~39,86 B) |
| Parametros activos | ~3 B (designación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos), FP8 (pesos PLE/MTP), BF16 (lm_head) |
| Idiomas soportados | japonés (declarado); multilingüe heredado del base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards), 8-bit, modelopt |
| Libreria de inferencia | SGLang |
| Tamano del repo | 46,1 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B original: un transformer con mezcla de expertos donde solo una fracción de los ~39,86 B de parámetros se activa por token (aproximadamente 3 B). Los pesos de los expertos están cuantizados en NVFP4 mediante modelopt, mientras que los pesos PLE/MTP se mantienen en FP8 y el `lm_head` en BF16. Esta combinación busca maximizar el rendimiento en GPUs Blackwell (RTX PRO 6000) reduciendo el espacio de memoria frente a BF16.

No hay entrenamiento nuevo en este checkpoint. La modificación aplicada consiste en sumar, únicamente sobre `lm_head.weight`, el producto `B @ A` del LoRA de LPFchan (rank = alpha = 29, multiplicador 1) en FP32 y reconvertir el resultado a BF16. Los expertos NVFP4 no se recuantizan. El único archivo modificado es `model-00003-of-00003.safetensors` (SHA-256: `f7c8206cf57da8832f017d1a259254e698059aa22a27eccc5e16aabfabdd7019`); el resto de pesos, índices, tokenizador y procesador de imagen son idénticos a la revisión base de satellitedown. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento heredados del Qwen4-35B-A3B base.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Generación en japonés con menor contaminación de caracteres chinos simplificados, según el autor.
- Capacidades multilingües del modelo base, con corrección aplicada solo en la capa de salida.
- Soporte de decodificación especulativa mediante el drafter DFlash2 de Integral Inference (distribuido por separado).
- Tool calling y function calling: no confirmado explícitamente en la información disponible.
- Modo thinking: no disponible en la información proporcionada.
- Soporte de audio: no disponible.

## Casos de uso

- Generación de contenido en japonés: el ajuste del `lm_head` reduce la mezcla de caracteres simplificados, adecuado para redacción de artículos, correos o documentación en japonés donde la pureza del sistema de escritura importa.
- Despliegue en hardware Blackwell: al estar cuantizado en NVFP4, encaja en GPUs RTX PRO 6000 con SGLang, permitiendo servir un MoE de ~40 B en memoria reducida.
- Investigación sobre "abliteration": útil para estudiar el efecto de la eliminación de rechazos sobre las capacidades del modelo y su alineación.
- Evaluación de fusiones de LoRA sobre capas de salida: caso de estudio de cómo un adaptador de corrección multilingüe afecta a la distribución de tokens final.
- Traducción asistida japonés-castellano: con las cautelas propias de un modelo no verificado, puede servir como generador de borradores en pipelines de traducción.
- Prototipado multimodal: al aceptar imagen y texto, permite experimentar con tareas de descripción de imágenes o VQA en japonés.
- Inferencia de bajo coste con decodificación especulativa: combinado con el drafter DFlash2, se puede montar un servidor SGLang con mayor throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 46,1 GB en safetensors NVFP4; se requiere una GPU con al menos ~48 GB para cargar los pesos completos sin offload.
- GPU recomendadas: RTX PRO 6000 Blackwell (entorno de referencia del autor), NVIDIA B200/B100 por soporte nativo de NVFP4.
- GPUs consumer: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) sin cuantización adicional u offload a CPU.
- Despliegue: SGLang con `--model-path ./qwen4-jp --trust-remote-code`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Decodificación especulativa: requiere descargar por separado el drafter DFlash2 de Integral Inference.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| rariruluis/Qwen4-35B-A3B-NVFP4-Abliterated-JP | ~39,86 B (3 B activos) | no disponible | NVFP4 | Apache 2.0 | Fusion con LoRA JP, abliterated |
| Qwen/Qwen4-35B-A3B | ~39,86 B (3 B activos) | no disponible | BF16/FP8 | Apache 2.0 | Modelo oficial base |
| Integral-Inference/Qwen4-35B-A3B-NVFP4 | ~39,86 B (3 B activos) | no disponible | NVFP4 | Apache 2.0 | Cuantizacion NVFP4 sin abliteration |
| satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated | ~39,86 B (3 B activos) | no disponible | NVFP4 | Apache 2.0 | Abliterated v2, sin correccion JP |

## Limitaciones y advertencias

- No es un modelo entrenado en japonés; la corrección es un ajuste de la capa de salida y no garantiza la ausencia de otros sistemas de escritura.
- El proceso de "abliteration" elimina mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino o inapropiado sin filtros.
- Riesgo de alucinación inherente al modelo base, no mitigado por la fusión.
- Ventana de contexto no documentada; no se puede planificar su uso en tareas de contexto largo sin verificación previa.
- Requiere SGLang y hardware Blackwell para aprovechar NVFP4; el soporte en otros stacks no está confirmado.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria.
- La licencia Apache 2.0 se hereda de los pesos y adaptadores originales; conviene revisar los NOTICE de cada componente upstream.
- El autor advierte explícitamente que no se garantiza la pureza del japonés en todos los casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rariruluis/Qwen4-35B-A3B-NVFP4-Abliterated-JP
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Cuantizacion NVFP4: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Drafter DFlash2: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4/tree/763c554c71cddfb177471a2437292ce180ea009a/dflash2
- Variante abliterated v2: https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated/tree/8e30b0d5e81c7b9db0998ec020f922279ed16553
- LoRA de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/tree/2e357d56a904ee2d6783a4b8cd46f570ec66b23a
- Perfil del autor: https://huggingface.co/rariruluis
