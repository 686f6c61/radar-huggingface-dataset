# wallawalla47/Qwen3.8-27B-Quasar-NinferV3

## Resumen

Qwen3.8-27B-Quasar-NinferV3 es un artefacto empaquetado en un único fichero (`.ninfer`) de formato NInfer V3, derivado de QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4. Lo publica el usuario wallawalla47 y está pensado para su motor de inferencia Infernix, aunque también funciona con NInfer y ninfer-custom. El modelo es un VLM multimodal de 27.000 millones de parámetros aproximadamente, con backbone híbrido de la familia Qwen3.5: 64 capas que alternan Gated Delta-Net (atención lineal) con atención completa cada cuarta capa, dimensión oculta 5120 y vocabulario de 248.320 tokens.

Su relevancia radica en que los pesos NVFP4 entrenados con QAT (cuantización consciente del entrenamiento) se importan bit a bit sin recuantizar, lo que permite ejecutar inferencia W4A4 sobre GPUs Blackwell (sm_120a) con una huella de VRAM de unos 20 GB. Además, el artefacto incluye componentes añadidos para decodificación especulativa: un modelo borrador DFlash2 de 5 capas, la cabeza MTP de Qwen3.5 y una cabeza de propuesta indexada de 131.072 filas para borradores por copia.

El repositorio ocupa 21,6 GB y se publica bajo licencia Apache 2.0. Su pipeline es `image-text-to-text`, con soporte de visión, razonamiento, contexto largo y flujos agénticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5: 64 capas, Gated Delta-Net (atención lineal) + atención completa cada 4.ª capa; torre de visión qwen3_5_vision (profundidad 27); capa MTP; borrador DFlash2 de 5 capas |
| Parametros totales | 27B (denominación del modelo; no se detalla desglose exacto) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 (W4A4, 256 objetos), BF16 (646), Q8 agrupado (6, escala 32, escalas FP16), FP32 (96), Q4 agrupado (1), INT32 (tabla índice) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (NInfer V3, fichero único); tensor de cabecera en `compressed-tensors` nvfp4-pack en el modelo base |
| Dimension oculta | 5120 |
| Vocabulario | 248.320 tokens |
| Tamano del repositorio | 21,6 GB |
| Libreria | ninfer |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El backbone sigue el diseño híbrido de la familia Qwen3.5: 64 capas donde la mayoría emplea Gated Delta-Net, un mecanismo de atención lineal con estado recurrente, y cada cuarta capa usa atención completa estándar. Esta combinación reduce el coste computacional y de memoria en secuencias largas manteniendo la capacidad de recuperación de la atención completa, lo que explica el contexto nativo de 262.144 tokens. Se añade una torre de visión de 27 capas para entrada de imagen y vídeo, y una capa MTP (multi-token prediction) para decodificación especulativa.

El entrenamiento del modelo base QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4 empleó cuantización consciente del entrenamiento (QAT) en formato NVFP4 (`nvfp4-pack` de compressed-tensors), de modo que los pesos FP4 empaquetados y sus escalas de bloque son los entrenados originalmente. Este artefacto los importa bit a bit sin recuantizar. Las únicas operaciones que modifican formato son: la recuantización BF16 → Q8 de la capa MTP y del `lm_head` compartido (requisito de la operación fusionada del motor, que exige Q8 con n=1024), y la conversión a BF16 de las proyecciones a/b de GDN, que en origen eran NVFP4 pero tienen 48 filas y no cumplen el requisito de tiles de 128 filas del layout NVFP4 v3; se trata de un upcast sin pérdida de los valores representados.

La decodificación especulativa combina tres mecanismos: la capa MTP nativa, el borrador DFlash2 (atención deslizante con ventana 2048, selector de rango 256 y top-16) y una cabeza de propuesta indexada de 131.072 filas extraída del `lm_head`, almacenada en Q4 agrupado (`q4_g64_fp16`, `grouped_absmax`) con tabla de identificadores en INT32, destinada a borradores en escenarios con mucha copia de tokens. No se detalla el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think).
- Comprensión de imagen y vídeo mediante la torre de visión qwen3_5_vision.
- Generación de código y matemáticas (capacidades esperables en la familia Qwen, aunque no se detallan resultados).
- Contexto largo nativo de 262.144 tokens, apto para documentos extensos y repositorios completos.
- Flujos agénticos y razonamiento multi-paso, según las etiquetas del repositorio.
- Decodificación especulativa mediante MTP, DFlash2 y cabeza de propuesta indexada (`--spec dflash2`, `--lm-head-draft`).
- Soporte multilingüe: no disponible (no se especifican idiomas).
- Tool calling / function calling: no se menciona explícitamente en la información disponible.

## Casos de uso

- Asistente de programación agéntico: el modelo puede operar sobre repositorios completos gracias a los 262.144 tokens de contexto y a la decodificación especulativa, que reduce la latencia en tareas de edición repetitiva donde la cabeza de propuesta indexada ofrece borradores baratos.
- Atención al cliente con documentos largos: la ventana de contexto permite cargar manuales, contratos o historiales completos sin truncar, y la torre de visión admite capturas o documentos escaneados como entrada.
- Análisis de imagen y vídeo: el pipeline `image-text-to-text` permite describir, clasificar o extraer información de contenido visual, por ejemplo en inspección de calidad o catalogación de material audiovisual.
- Razonamiento con modo de pensamiento en entornos de investigación: útil para tareas de matemáticas y análisis que requieren cadenas de razonamiento explícitas antes de la respuesta final.
- Inferencia local en estación de trabajo con RTX 5090: el artefacto cabe en unos 20 GB de VRAM, de modo que un único equipo con GPU Blackwell puede servir el modelo sin infraestructura de clúster.
- Prototipado de agentes multi-paso: la combinación de contexto largo, MTP y borrador DFlash2 permite iterar rápidamente en bucles de planificación y ejecución de herramientas.
- Evaluación comparativa de cuantización: al conservar los pesos NVFP4 bit a bit, sirve para medir el impacto real de W4A4 frente a BF16/Q8 en un modelo de 27B con QAT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta mediciones del motor Infernix frente a NInfer sobre el artefacto oficial de 27B: en una reproducción de programación agéntica, Infernix sirvió el 90 % de los tokens de prompt desde su caché de prefijo y alcanzó el primer token en aproximadamente la mitad del tiempo medio de NInfer, con un prefill de prompts largos entre 1,3 y 1,5 veces más rápido y la misma calidad. No se ofrecen cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: unos 20 GB para los pesos, según la model card; el repositorio completo ocupa 21,6 GB.
- GPU recomendadas: NVIDIA RTX 50-series (Blackwell, sm_120a); construido y ajustado sobre una RTX 5090.
- Compatibilidad con GPU consumer: sí, en RTX 5090; no se indica soporte para generaciones anteriores (Ampere, Ada) ni para GPUs no NVIDIA, ya que los kernels NVFP4 W4A4 son específicos de Blackwell.
- Opciones de despliegue: Infernix (recomendado, con ejecutables precompilados para Windows en su página de releases), NInfer y ninfer-custom. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; solo la comparativa relativa de Infernix frente a NInfer descrita en el apartado de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Quasar-NinferV3 | 27B | 262.144 | NVFP4 W4A4 + Q8/BF16/FP32 mixto | Apache 2.0 | Hugging Face, formato `.ninfer` |
| QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4 (modelo base) | 27B | 262.144 | NVFP4 (`nvfp4-pack`) | No disponible | Hugging Face |
| Artefacto oficial NInfer de 27B (`qwen3_8_27b_nvfp4-official.ninfer`) | 27B | no disponible | NVFP4 | No disponible | Repositorio de NInfer |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de la misma categoría. Las diferencias documentadas entre este artefacto y el oficial de NInfer son la inclusión de la cabeza de propuesta indexada y el injerto del borrador DFlash2 sobre el backbone QUASAR.

## Limitaciones y advertencias

- Requiere GPU NVIDIA Blackwell (sm_120a); no funciona en GPUs anteriores ni en hardware no NVIDIA con estos kernels.
- Dependencia de motores concretos (Infernix, NInfer, ninfer-custom); no hay soporte documentado para stacks estándar como vLLM, llama.cpp u Ollama.
- La cuantización W4A4 puede degradar la precisión en tareas sensibles frente al modelo en BF16; aunque el QAT mitiga el efecto, no se publican evaluaciones que lo cuantifiquen.
- La capa MTP y el `lm_head` compartido se recuantizaron de BF16 a Q8 por requisito del motor, lo que introduce una pequeña pérdida no medida.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene verificar las condiciones del modelo base QUASAR-QAT, cuya licencia no figura en la información disponible.
- El artefacto es una conversión de terceros (wallawalla47), no una publicación oficial de Qwen; la reproducibilidad depende de los scripts de conversión enlazados.
- Las cifras de rendimiento de Infernix proceden del propio autor del motor, sin evaluación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-27B-Quasar-NinferV3
- Modelo base: https://huggingface.co/QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Motor NInfer: https://github.com/Neroued/ninfer
- Fork ninfer-custom: https://github.com/Wallawalla47/ninfer-custom
- Script de conversión: https://github.com/Wallawalla47/ninfer-custom/blob/master/tools/convert/quasar_nvfp4.py
- Benchmarks Infernix vs NInfer: https://github.com/Wallawalla47/Infernix#qwen38-27b-infernix-vs-ninfer
- Paper referenciado en las etiquetas: arxiv:2608.13966
