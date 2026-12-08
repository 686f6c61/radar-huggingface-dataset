# wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact

## Resumen

Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact es un artefacto de pesos cuantizados del modelo multimodal Qwen3.8-27B de NVIDIA, empaquetado por el desarrollador independiente wallawalla47 para el motor de inferencia Infernix, escrito en C++/CUDA. El modelo base es una destilación con cuantización consciente (QAD, quantization-aware distillation) del Qwen3.8-27B original, y este artefacto preserva de forma bit-exacta los códigos NVFP4 y FP8, las escalas de bloque y las escalas FP32 por tensor tal y como las almacena el checkpoint de NVIDIA. El objetivo es ejecutar un modelo de 27 000 millones de parámetros con torre de visión en una única GPU de consumo RTX 5090 con 32 GB de VRAM.

La relevancia de este artefacto es doble. Por un lado, demuestra que es viable servir un modelo multimodal de ~27B con contexto nativo de 262 144 tokens en hardware consumer Blackwell, apoyándose en decodificación especulativa con múltiples drafters (MTP, DFlash2 y DSpine de Tencent) y en un cabezal de propuesta indexado de 131 072 filas. Por otro, la conversión no redondea escalas: mantiene la aritmética NVFP4 (W4A4) y FP8 (W8A8) con las escalas de entrada calibradas por NVIDIA en prefill, y activaciones de 16 bits en decodificación y verificación.

Se trata de un trabajo de hobby, con descargas muy bajas (144) y dos likes en el momento de la consulta, y el propio autor advierte que el artefacto, la receta de conversión y buena parte de la model card se generaron con asistencia de IA, por lo que no debe tratarse como una release de referencia. La licencia es la NVIDIA Open Model License, que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 64 capas: 48 capas de atención lineal (Gated Delta-Net) y 16 capas de atención completa; torre de visión; drafters MTP y DFlash2; cabezal de propuesta indexado |
| Parametros totales | ~27 000 millones (denominación del modelo base) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | 262 144 tokens (contexto nativo) |
| Tipos de cuantizacion | NVFP4 (W4A4, grupos de 16) en 205 proyecciones; FP8 E4M3 (W8A8) en 52 proyecciones; BF16/FP32 en embedding, norms, convoluciones, proyecciones a/b de GDN, dt_bias/a_log y torre de visión; Q8 agrupado en el drafter DFlash2; Q4 agrupado en el cabezal de propuesta |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | `.infernix` propietario del motor Infernix (22 205 138 944 bytes); incluye `config.json` para conteo de descargas |
| Dimension oculta | 5120 |
| Vocabulario | 248 320 tokens |
| Capas | 64 (48 GDN + 16 full attention) |
| Tamano del repo | 24,1 GB |
| Drafter DSpine | 1 647 599 104 bytes (Tencent, Apache-2.0) |
| Cabezal de propuesta | 131 072 filas, Q4 agrupado con tabla de tokens INT32 |
| Motor requerido | Infernix desde commit `3ad591aa` de `main` o release Windows posterior a `windows-2026.11.18` |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer híbrido de 64 capas con dimensión oculta 5120 y vocabulario de 248 320 tokens. La arquitectura combina 48 capas de atención lineal basadas en Gated Delta-Net (GDN) con 16 capas de atención completa, un patrón que busca reducir el coste de atención en contextos largos manteniendo capacidad de recuperación global. El checkpoint de NVIDIA es una destilación con cuantización consciente (QAD): el modelo se entrena o ajusta teniendo en cuenta la cuantización posterior, de modo que los pesos resultantes toleran mejor la precisión reducida. NVIDIA almacena las proyecciones GDN de 38 de sus 48 capas en NVFP4 (W4A4, grupos de 16), las proyecciones MLP en NVFP4 y las q/k/v/o de las 16 capas de atención completa en FP8. El artefacto de wallawalla47 reproduce exactamente esa distribución: 205 proyecciones NVFP4 (128 MLP, 76 GDN repartidas en 38 capas y el cabezal de salida) y 52 proyecciones FP8 (64 de atención más las GDN de las capas 0, 1, 2, 4, 5, 57, 58, 60, 61 y 62).

La innovación técnica principal de este empaquetado es la preservación bit-exacta de las escalas: `weight_scale_2` e `input_scale` se guardan como FP32 y se aplican como multiplicador (`nvfp4_mul`) en lugar de redondearse a un formato almacenado, algo que sí hacen otras conversiones como la variante NInferV3 del mismo autor. En prefill, las capas NVFP4 usan activaciones de 4 bits con las escalas de entrada calibradas por NVIDIA y las capas FP8 usan activaciones estáticas de 8 bits; en decodificación y verificación se emplean activaciones de 16 bits, con una ruta rápida que da a la MLP un residuo de dos términos de 4 bits. El artefacto incluye además tres mecanismos de decodificación especulativa: el drafter MTP del checkpoint (con `mtp.fc` y tres norms tomados de la revisión `482ca0f3` de nvidia/Qwen3.8-27B-NVFP4, ausentes en el checkpoint QAD), un drafter DFlash2 copiado byte a byte de una conversión anterior y el drafter DSpine de Tencent como opción para sesiones largas de agente y código. El autor no documenta el número de tokens de entrenamiento ni la composición del dataset, que corresponden a la model card de NVIDIA.

## Capacidades

- Generación de texto conversacional multi-turno con contexto nativo de 262 144 tokens.
- Razonamiento y matemáticas, heredados del modelo base Qwen3.8-27B (sin datos de benchmark en la información disponible).
- Generación de código, con soporte declarado para sesiones largas de agente y coding mediante el drafter DSpine.
- Procesamiento de imagen y texto (`image-text-to-text`): el artefacto incluye la torre de visión en BF16/FP32.
- Decodificación especulativa con tres drafters: MTP, DFlash2 y DSpine, más un cabezal de propuesta indexado de 131 072 filas para `--lm-head-draft`.
- Modos de precisión de activación configurables: por defecto, `--a16-activations` (16 bits en todo) y `--a8-activations` (8 bits en las capas NVFP4).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno sobre documentos extensos gracias a sus 262 144 tokens de ventana nativa, con la ventaja de que las 48 capas GDN reducen el coste de atención frente a un transformer denso equivalente.
- Agente de código en sesiones prolongadas: el drafter DSpine está pensado específicamente para sesiones largas de agente y coding; se activaría como opción en Infernix para acelerar la decodificación cuando el agente encadena muchas llamadas y ediciones de fichero.
- Análisis de imágenes con texto: la torre de visión incluida permite tareas image-text-to-text, como describir capturas de pantalla, extraer información de diagramas o responder preguntas sobre figuras en documentación técnica.
- Despliegue local en estación de trabajo con una RTX 5090: el artefacto está empaquetado para caber en 32 GB de VRAM en una sola GPU consumer Blackwell, lo que habilita prototipos y demos privadas sin depender de la nube.
- Evaluación de cuantización e investigación: al preservar códigos y escalas bit-exactos, sirve como referencia para medir el impacto de NVFP4 frente a FP8 en perplexity y velocidad dentro de Infernix, comparándolo con la variante NInferV3 del mismo autor.
- Procesamiento por lotes de documentos largos: con contexto de 262 144 tokens y prefill en W4A4/W8A8 con escalas calibradas, es adecuado para resumir o extraer información de contratos, informes o expedientes de gran longitud.
- Generación asistida en pipelines de CI/CD: no disponible en la información proporcionada; la model card no documenta integración con herramientas de desarrollo más allá del propio motor Infernix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente afirma de forma cualitativa que este artefacto exacto obtuvo una perplexity inferior a la de la variante NInferV3 y a una conversión NVIDIA anterior del mismo autor, y que decodifica más rápido, sin aportar cifras concretas de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 22 205 138 944 bytes (~20,7 GiB) y está diseñado para ejecutarse en una única RTX 5090 de 32 GB, dejando margen para el contexto KV y los drafters.
- GPU recomendadas: RTX 5090 (32 GB, Blackwell) es el objetivo declarado; el motor requiere soporte de las instrucciones NVFP4 de Blackwell, por lo que GPU anteriores (Ada, Ampere) no son compatibles según la información disponible.
- GPU consumer: sí, en RTX 5090. No hay datos sobre otras consumer.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA), desde el commit `3ad591aa` de `main` o una release de Windows posterior a `windows-2026.11.18`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras; la model card solo indica que este artefacto decodifica más rápido que las conversiones anteriores del autor.
- Almacenamiento: el repo completo ocupa 24,1 GB, incluyendo el drafter DSpine de 1,65 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact | ~27B | 262 144 | NVFP4 + FP8 bit-exacto, formato `.infernix` | NVIDIA Open Model License | Hugging Face, requiere Infernix |
| nvidia/Qwen3.8-27B-NVFP4-QAD (base) | ~27B | 262 144 | NVFP4 + FP8, formato original de NVIDIA | NVIDIA Open Model License | Hugging Face |
| wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3 | ~27B | 262 144 | NVFP4 con escalas redondeadas, cabezal Q8 y embedding FP8, formato NInfer/Infernix | NVIDIA Open Model License | Hugging Face |
| wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-NInferV3 | ~27B | 262 144 | NVFP4 con GDN en FP8, formato NInfer | NVIDIA Open Model License | Hugging Face |

Las tres alternativas comparten el mismo modelo base y contexto; las diferencias están en el tratamiento de escalas (bit-exacto frente a redondeado), la distribución de precisión en las capas GDN (NVFP4 en 38 capas frente a FP8 en todas) y el motor que las ejecuta. No hay datos de benchmark públicos que permitan comparar rendimiento entre ellas.

## Limitaciones y advertencias

- El autor declara explícitamente que el artefacto, la receta de conversión, el motor y buena parte de la model card se generaron con asistencia de IA (mayoritariamente Claude Opus 5.5) y que es trabajo de hobby, probablemente incompleto o no del todo exacto.
- El modelo solo se ejecuta en Infernix y solo desde builds recientes; versiones anteriores rechazan cargarlo porque no conocen los pesos `nvfp4_mul`. Esto limita la portabilidad y ata el artefacto a un motor mantenido por una sola persona.
- Requiere hardware Blackwell con soporte NVFP4; no hay información sobre compatibilidad con GPU no Blackwell ni con CPU.
- Licencia NVIDIA Open Model License: impone condiciones al uso comercial que deben revisarse antes de desplegar en producción; no es una licencia permisiva tipo Apache-2.0. El drafter DSpine tiene licencia Apache-2.0 independiente.
- Riesgo de alucinación: no cuantificado en la información disponible; es un modelo de lenguaje generativo y no se publican evaluaciones de fidelidad.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe más allá de lo que herede del modelo base.
- Sesgos conocidos: no documentados en la información proporcionada.
- El checkpoint QAD omite `mtp.fc` y tres norms del drafter MTP, que se toman de otra revisión de NVIDIA; aunque el autor verifica que la capa decodificadora MTP es byte-idéntica, es una dependencia cruzada entre revisiones que conviene auditar.
- El cabezal de propuesta está construido a partir de un corpus de frecuencias no especificado, lo que puede introducir sesgo en las propuestas de decodificación especulativa.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas.
- Descargas y adopción muy bajas (144 descargas, 2 likes), lo que reduce la probabilidad de que los fallos estén detectados por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD
- Variante NInferV3 del mismo checkpoint: https://huggingface.co/Wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3
- Conversión NVIDIA anterior: https://huggingface.co/Wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-NInferV3
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- README del drafter DSpine: https://huggingface.co/wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact/blob/main/drafter/README.md
- Paper o blog de Qwen3.8-27B: no disponible
- Demo: no disponible
