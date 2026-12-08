# NovaeonStudio/Qwen3.8-27B-TURBO-Fable-Heretic-oQ8-fp16-mtp

## Resumen

Qwen3.8-27B-TURBO-Fable-Heretic-oQ8-fp16-mtp es una cuantizacion oQ8 (8 bits casi uniforme, con tensores sensibles en fp16) del modelo denso de 27B `DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU`, publicada por Novaeon.Studio en formato nativo de oMLX para Apple Silicon. El modelo combina una arquitectura hibrida densa de la familia `qwen3_5` (atencion lineal GatedDeltaNet intercalada con atencion completa) con un codificador de vision y una cabeza MTP (multi-token prediction) nativa que, segun el autor, sobrevive a la cuantizacion y mas que duplica la velocidad de decodificacion.

Su relevancia practica es doble: por un lado, es uno de los pocos repacks de 8 bits que conserva operativa la cabeza MTP (29 tensores `mtp.*` preservados, ~8,59 bits efectivos por peso, ~28,4 GB en disco), lo que permite decodificacion especulativa real sobre hardware de Apple. Por otro, mantiene intacto el torre de vision y una ventana de contexto nativa de 262.144 tokens, algo poco habitual en modelos densos de este tamano empaquetados para Mac.

El modelo hereda del base un ajuste fino/merge multi-etapa (Cold-Fusion + Fable-Fusion-711) con tres modos de razonamiento (xhigh por defecto, medium y low) y un tratamiento "TURBO" que reduce el gasto de tokens de razonamiento. Es importante senalar que el base es una variante "Heretic/Uncensored" con el comportamiento de seguridad por defecto reducido, y que la licencia declarada es Apache-2.0. El modelo esta pensado para investigacion y evaluacion privada, no como caballo de batalla de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido `qwen3_5`: GatedDeltaNet (atencion lineal) + atencion completa intercalada, con codificador de vision |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | oQ8 (8 bits casi uniforme, ~8,59 bpw efectivos) con router/tensores sensibles en fp16; el base dispone de variantes mxfp8 y mxfp4 |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato nativo oMLX (MLX), libreria `mlx` |
| Tamano del repositorio | 30,9 GB (~28,4 GB de pesos en disco) |
| Cabeza MTP | Nativa, `mtp_num_hidden_layers: 1`, 29 tensores `mtp.*` preservados |
| Modalidad | image-text-to-text (texto e imagen a texto) |
| Motor de inferencia | oMLX (Apple MLX), motor VLM |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso hibrido de la familia `qwen3_5` en el que capas de atencion lineal GatedDeltaNet se intercalan con capas de atencion completa, un diseno que reduce el coste computacional y de memoria del contexto largo frente a un transformer de atencion completa puro. El modelo incorpora ademas un codificador de vision que se conserva intacto en esta cuantizacion, y una cabeza MTP de una capa oculta que actua como mecanismo de decodificacion especulativa: el modelo predice varios tokens candidatos por paso y el verificador principal los acepta o rechaza. Segun el autor, la cabeza MTP conserva aceptacion real de borradores bajo oQ8, lo que se traduce en una mejora medida del +115 % en decodificacion (26,2 tok/s con `draft-6` frente a 12,2 tok/s con MTP desactivado).

El entrenamiento y ajuste provienen integramente del modelo base, un merge/fine-tune multi-etapa de DavidAU (Cold-Fusion + Fable-Fusion-711) sobre la familia Qwen3.8-27B. La model card del base reporta tres modos de razonamiento (xhigh por defecto, medium y low) y un tratamiento "TURBO" que reduce el gasto de tokens de razonamiento a entre 1/2 y 1/10 de un modelo de pensamiento estandar. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada. La cuantizacion oQ8 es una repack de Novaeon.Studio, no un reentrenamiento: los pesos derivan del base y la alineacion se hereda de el.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con tres modos de razonamiento seleccionables (xhigh, medium, low) heredados del base.
- Razonamiento "TURBO": reduccion del gasto de tokens de pensamiento, pensada para hacer viable un denso de 27B a ~26 tok/s en uso interactivo.
- Capacidades de vision: entrada de imagen y texto, salida de texto (pipeline image-text-to-text), con el codificador visual preservado.
- Decodificacion especulativa mediante cabeza MTP nativa, operativa bajo cuantizacion de 8 bits.
- Escritura creativa y roleplay, ambitos declarados como uso previsto por el autor.
- Capacidades multilingues limitadas: la model card solo declara ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada; el autor lo describe explicitamente como "companion model" y no como modelo por defecto para agentes.

## Casos de uso

- Investigacion de seguridad y evaluacion de alineacion: el base es una variante "Heretic/Uncensored" con la tasa de rechazo reducida (0/100 en la evaluacion de prompts de seguridad del autor, divergencia KL 0,0535), lo que lo hace util para estudiar comportamiento de modelos desalineados en entornos controlados.
- Analisis de imagenes en local: al conservar el codificador de vision y 262.144 tokens de contexto, permite procesar documentos escaneados, capturas o diagramas junto con instrucciones largas sin salir del Mac.
- Escritura creativa y roleplay de formato largo: el contexto nativo de 262k tokens permite mantener coherencia en novelas, guiones o partidas de rol extensas, y el modo TURBO reduce el coste por turno.
- Procesamiento de documentos extensos con componente visual: resumen y extraccion de informacion de PDFs con tablas o figuras, aprovechando la ventana de contexto y la entrada multimodal.
- Prototipado de asistentes privados en Apple Silicon: el formato oMLX y los ~28,4 GB de pesos permiten ejecutar el modelo en un M5 Max de 128 GB sin dependencia de la nube, adecuado para datos sensibles.
- Evaluacion comparativa de cuantizaciones: sirve como banco de pruebas para medir el impacto de oQ8 frente a mxfp8/mxfp4 en tareas de razonamiento (ARC-C 0,735 en mxfp8 frente a 0,719 en mxfp4) y en la aceptacion de borradores MTP.
- Generacion de codigo: no hay evidencia en la informacion disponible de un rendimiento especifico en codigo ni de soporte de tool calling, por lo que no se recomienda como caso de uso principal sin validacion previa.

## Benchmarks y rendimiento

Los datos de precision corresponden al modelo base, medidos por Nightmedia en mxfp8 y mxfp4, no a este repack oQ8. El autor lo indica explicitamente.

| Benchmark | mxfp8 | mxfp4 |
|---|---|---|
| ARC-Challenge | 0,735 | 0,719 |
| ARC-Easy | 0,882 | 0,887 |
| BoolQ | 0,917 | 0,916 |
| HellaSwag | 0,832 | 0,821 |
| OpenBookQA | 0,530 | 0,524 |
| PIQA | 0,837 | 0,831 |
| Winogrande | 0,785 | 0,786 |

Comparativa en clase de ARC-Challenge (mxfp8, modelo base):

| Modelo | ARC-C |
|---|---|
| Qwen3.8-27B-TURBO-Fable (base de este build) | 0,735 |
| Qwen3.6-27B | 0,647 |
| Qwen3.8-27B | 0,591 |
| Qwen3.6-35B-A3B | 0,581 |
| Qwen3.5-27B | 0,557 |

Rendimiento de decodificacion medido por el autor en Apple M5 Max de 128 GB con oMLX (generacion de 220 tokens, thinking desactivado):

| Configuracion | Decodificacion (tok/s) |
|---|---|
| MTP desactivado | 12,2 |
| MTP activado, `draft-8` | 17,9 |
| MTP activado, `draft-6` (optimo) | 26,2 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni suites agenticas o IFEval para este build; el autor declara no haberlas ejecutado.

## Requisitos de hardware

- VRAM/espacio de pesos: ~28,4 GB de pesos en oQ8 (~30,9 GB de repositorio). En Apple Silicon la memoria es unificada, por lo que se necesitan al menos 32 GB de RAM para cargar el modelo y margen adicional para el contexto KV; 64 GB es el minimo comodo y 128 GB el entorno de referencia del autor.
- GPU recomendadas: Apple M5 Max de 128 GB (hardware de referencia y benchmark). No hay datos de ejecucion en A100, H100 ni RTX 4090, ya que el formato es nativo de MLX.
- GPU de consumo: cabe en Macs con memoria unificada de 32 GB o superior; no es ejecutable en GPUs NVIDIA consumer sin conversion previa a otro formato, conversion no documentada en la informacion disponible.
- Opciones de despliegue: oMLX (motor VLM, formato nativo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: 26,2 tok/s en decodificacion con MTP `draft-6` y 12,2 tok/s sin MTP, medidos en M5 Max de 128 GB. El autor senala que el perfil optimo es MTP activado con ANE-prefill desactivado, porque con una MTP funcional el overhead de despacho de ANE-prefill no compensa.
- Nota de rendimiento: el propio autor lo describe como modelo denso mas lento que su alternativa A3B (~26 tok/s) y lo posiciona como modelo de vision seleccionable, no como agente por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ARC-C | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-TURBO-Fable oQ8 (este build) | ~27,8B denso | 262.144 | 0,735 (base, mxfp8) | Apache-2.0 | Hugging Face, formato MLX |
| Qwen3.8-27B | 27B denso | no disponible | 0,591 | no disponible | no disponible |
| Qwen3.6-27B | 27B denso | no disponible | 0,647 | no disponible | no disponible |
| Qwen3.6-35B-A3B | 35B totales, 3B activos (MoE) | no disponible | 0,581 | no disponible | no disponible |
| Qwen3.5-27B | 27B denso | no disponible | 0,557 | no disponible | no disponible |

La comparativa se limita a los datos de ARC-Challenge publicados en la model card del base. No hay informacion disponible sobre contexto, licencia ni disponibilidad de los modelos de referencia, ni sobre benchmarks adicionales que permitan una comparacion mas amplia.

## Limitaciones y advertencias

- Alineacion reducida: el base es una variante "Heretic/Uncensored" con el comportamiento de seguridad por defecto disminuido; el autor reporta 0/100 rechazos en su propia evaluacion de prompts de seguridad. Es imprescindible aplicar una capa de seguridad propia antes de cualquier uso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de calibracion; al ser un modelo de razonamiento con modo xhigh por defecto, puede generar cadenas de pensamiento largas y confiadas sin garantia de correccion.
- Sesgos conocidos: no hay informacion disponible sobre evaluaciones de sesgo o toxicidad para este build ni para su base.
- Limitacion idiomatica: solo se declara ingles; el rendimiento en castellano no esta documentado y no deberia asumirse.
- Cobertura de benchmarks incompleta: no hay datos de MMLU, HumanEval, GSM8K, IFEval ni suites agenticas, ni para el base ni para este repack. Los datos de ARC corresponden al base en mxfp8/mxfp4, no a los pesos oQ8.
- Cuantizacion: oQ8 no es sin perdida; el autor no publica una comparacion de precision entre oQ8 y el base en fp16.
- Ecosistema restringido: formato nativo oMLX, sin soporte documentado para vLLM, llama.cpp, Ollama o TGI; la portabilidad a otras plataformas no esta garantizada.
- Licencia: Apache-2.0 permite uso comercial, pero la reduccion de alineacion del base traslada al usuario la responsabilidad legal y etica del despliegue.
- Madurez: el repositorio tiene 325 descargas y 4 likes, y el autor no ha ejecutado suites completas de evaluacion; tratarlo como build experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovaeonStudio/Qwen3.8-27B-TURBO-Fable-Heretic-oQ8-fp16-mtp
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Motor oMLX: https://github.com/jundot/omlx
- Novaeon.Studio: https://novaeon.studio/
