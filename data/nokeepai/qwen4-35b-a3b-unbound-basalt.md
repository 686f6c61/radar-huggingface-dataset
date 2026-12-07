# nokeepai/Qwen4-35B-A3B-Unbound-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-Basalt es una distribución cuantizada del modelo Qwen4-35B-A3B-Unbound, desarrollado por nokeep labs. Se trata de un modelo de lenguaje multimodal (image-text-to-text) de arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, derivado de los pesos BF16 oficiales de Qwen4-35B-A3B-Unbound y empaquetado en un único fichero autocontenido de formato `.basalt` para GPU NVIDIA Blackwell (arquitectura `sm_120`).

La versión Basalt aplica cuantización NVFP4 a los expertos enrutados, mantiene las matrices de atención, GDN y expertos compartidos en Q6_K e int8, y conserva los routers e indexadores en BF16. Incluye además la torre de visión, el drafter MTP nativo de Qwen (versión `1207`) y el drafter DFlash 2 de RadixArk para decodificación especulativa. El modelo es una variante "abliterated" y "uncensored", es decir, sin la capa de rechazo del modelo original.

Su relevancia actual radica en que permite ejecutar un MoE de 35B con visión y contexto de hasta 1M de tokens en una sola GPU Blackwell de 32 GB (o 16 GB con desbordamiento a RAM del sistema), algo que con los pesos BF16 requeriría 96 GB o más de VRAM. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4), multimodal con torre de visión, MTP y GDN |
| Parametros totales | 35B (aproximado por el nombre del modelo) |
| Parametros activos | 3B (aproximado por el nombre del modelo, MoE) |
| Longitud de contexto | hasta 1M tokens (según model card); 65.536 tokens en el ejemplo de arranque |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q6_K + int8 (atención, GDN, expertos compartidos), BF16 (routers e indexadores); disponible también BF16 y GGUF en repos hermanos |
| Idiomas soportados | multilingüe (18 idiomas mencionados en el contexto del fix de Hanzi); lista exacta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero único autocontenido, 18 secciones); BF16 y GGUF en repos hermanos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y unos 3B activos, con atención, capas GDN (probablemente un mecanismo de atención lineal o híbrido) y una torre de visión para entrada image-text-to-text. Incluye un módulo MTP (multi-token prediction) nativo en su versión `1207`, que actúa como drafter para decodificación especulativa, y una tabla de n-gramas PLE/Engram.

La versión Basalt no reentrena el modelo: convierte los pesos BF16 verificados mediante `jesdga95/basalt` `tools/convert/convert.py`, aplicando NVFP4 a los expertos enrutados (redondeado desde BF16) y manteniendo precisión superior en las matrices sensibles. Incorpora además el drafter DFlash 2 de RadixArk (Apache-2.0), con bloques de 7 tokens y verificación sin pérdida contra el modelo objetivo. El modelo base Unbound incluye un fix multilingüe nativo que reduce en un 95,7 % la aparición de caracteres Hanzi espurios en 18 idiomas, y fue ajustado para rol (RP-Bench Tier A, primer puesto entre modelos Qwen) y para reducir "AI slop" en EQ-Bench (5,66, el más bajo de 108 modelos). No se dispone de detalles sobre el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento, con paridad declarada con el modelo original en contexto de 1M tokens.
- Generación de código y razonamiento matemático (paridad declarada con el original).
- Visión: entrada image-text-to-text mediante torre de visión integrada.
- Vídeo: la API nativa de Basalt soporta imágenes y vídeo.
- Tool calling / function calling nativo, con compatibilidad con las APIs de OpenAI y Anthropic.
- Razonamiento multi-paso y modo agente, con control de `reasoning_effort` (`high`, `low`, `off`).
- Decodificación especulativa mediante DFlash 2 (por defecto en una GPU) o MTP (multi-GPU).
- Capacidades multilingües con corrección de Hanzi espurios en 18 idiomas.
- Modo "uncensored": responde a instrucciones dañinas que el modelo original rechaza.

## Casos de uso

- Asistente de programación en local: con contexto de hasta 1M tokens y soporte de tool calling, puede mantener repositorios completos en contexto y ejecutar tareas de refactorización o generación de tests en una sola GPU Blackwell.
- Análisis de documentos e imágenes: la torre de visión permite extraer información de capturas, diagramas o PDFs escaneados junto con texto en una misma conversación.
- Atención al cliente sin filtros: útil para prototipos donde se necesita que el modelo no rechace consultas legítimas pero sensibles (por ejemplo, seguridad, medicina divulgativa), siempre con salvaguardas propias.
- Generación de rol y narrativa: el modelo base lidera RP-Bench Tier A y minimiza "AI slop", adecuado para motores de personajes o videojuegos narrativos.
- Procesamiento de vídeo e imagen en pipelines de moderación o catalogación: la API nativa acepta vídeo e imágenes, lo que permite clasificar o describir contenido multimedia.
- Despliegue en estación de trabajo con una RTX 5090 o similar (Blackwell, 32 GB): permite servir el modelo con contexto de 64K y KV en int8 sin infraestructura de centro de datos.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve como referencia para estudiar el comportamiento sin capa de rechazo frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card cita posiciones relativas (primer puesto en RP-Bench Tier A entre modelos Qwen, 5,66 en EQ-Bench AI slop, reducción del 95,7 % de Hanzi espurios en 18 idiomas) pero no incluye tablas con MMLU, HumanEval, GSM8K ni métricas comparables.

## Requisitos de hardware

- VRAM estimada: el fichero `.basalt` ocupa 45,94 GB (42,78 GiB); en una GPU de 32 GB caben todos los expertos en GPU, y en tarjetas de 16 GB los expertos que desbordan se mantienen en RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell `sm_120` (RTX 5090 de 32 GB, RTX 5080/5070 Ti de 16 GB, B200, GB200). No es compatible con arquitecturas anteriores (Ada, Ampere) según la model card.
- Cabe en GPU de consumo: sí, en Blackwell de 16 GB o 32 GB, con desbordamiento a RAM en el caso de 16 GB.
- Opciones de despliegue: `basalt serve` (runtime propio, versión 0.7.0 o superior); para otras opciones existen los repos hermanos BF16 (vLLM, SGLang, Transformers) y GGUF (llama.cpp, LM Studio, Ollama, Unsloth Desktop).
- Latencia y throughput: no disponibles de forma numérica; la model card indica que el throughput sigue el del upstream Basalt 0.7.0+ con `--drafter dflash2` por defecto en una tarjeta y `--drafter mtp` en multi-GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Basalt (este) | 35B totales / 3B activos | hasta 1M | `.basalt` NVFP4, Apache-2.0 | Hugging Face, runtime Basalt |
| Qwen4-35B-A3B-Unbound (BF16) | 35B / 3B | hasta 1M | safetensors BF16, Apache-2.0 | Hugging Face, vLLM/SGLang/Transformers (96 GB+ VRAM) |
| Qwen4-35B-A3B-Unbound-GGUF | 35B / 3B | hasta 1M | GGUF, Apache-2.0 | Hugging Face, llama.cpp/Ollama/LM Studio |
| Qwen4-35B-A3B (original) | 35B / 3B | no disponible | safetensors, Apache-2.0 | Hugging Face, con capa de rechazo |

No se dispone de datos de rendimiento comparativo numérico entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": sigue instrucciones dañinas y no incluye capa de seguridad; no debe desplegarse a usuarios finales sin salvaguardas propias.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad para esta variante.
- Compatibilidad restringida a GPU NVIDIA Blackwell (`sm_120`); no funciona en Ada, Ampere ni en hardware no NVIDIA con el runtime Basalt.
- El contexto de 1M tokens requiere memoria KV considerable; el ejemplo de arranque limita a 65.536 tokens con KV en int8.
- La lista exacta de idiomas soportados no está disponible; solo se mencionan 18 idiomas en el contexto del fix de Hanzi.
- Licencia Apache-2.0 permite uso comercial, pero la sección 4(d) obliga a conservar el fichero `NOTICE` con la atribución a Qwen4-35B-A3B-Unbound de nokeep.
- El modelo es una cuantización: puede haber degradación sutil frente a los pesos BF16 en tareas sensibles a precisión numérica, aunque la decodificación especulativa se verifica sin pérdida contra el modelo objetivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de comunidad ni validación independiente.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Repo GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Repo LoRA / kit de reproducción: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Guía de evaluación y uso (METHODOLOGY): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/main/docs/METHODOLOGY.md
- Página del proyecto en nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- Runtime Basalt: https://github.com/jesdga95/basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
