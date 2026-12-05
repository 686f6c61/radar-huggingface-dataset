# nightmedia/Qwen3.5-9B-Brainwaves-X2-ViRA-oQ6e-mtp

## Resumen

Qwen3.5-9B-Brainwaves-X2-ViRA-oQ6e-mtp es un modelo experimental de la familia Qwen3.5, publicado por el laboratorio independiente Nightmedia (usuario nightmedia en Hugging Face). Se trata de un merge de tres modelos previos: nightmedia/Qwen3.5-9B-Brainwaves-X, nightmedia/Qwen3.5-9B-USS-Emergent y huaweilin/ViRA-9B, combinados mediante mergekit y distribuidos en una cuantizacion de 6 bits (oQ6e) con soporte de multi-token prediction (mtp) y decodificacion especulativa.

El modelo resuelve el problema de obtener un checkpoint de 9.653.104.368 parametros (aproximadamente 9,65 mil millones) que combine capacidades de razonamiento, generacion de codigo, matematicas, escritura creativa y roleplaying, manteniendo un consumo de memoria reducido (14,29 GB de pico segun la model card) y un throughput de unos 651 tokens por segundo. La model card lo etiqueta explicitamente como experimental, orientado a investigacion y a escritura de ficcion, con soporte multimodal de entrada image-text-to-text.

La relevancia actual radica en que es un ejemplo de merge comunitario sobre la arquitectura Qwen3.5, con licencia Apache 2.0, multilingue (ingles, chino, japones y espanol) y con tecnicas de decodificacion especulativa que reducen el coste de inferencia. No obstante, al ser un merge experimental sin publicacion de paper ni evaluacion estandarizada exhaustiva, debe tratarse con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 (tag qwen3_5), con soporte de multi-token prediction (mtp) y decodificacion especulativa |
| Parametros totales | 9.653.104.368 (aproximadamente 9,65 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible de forma explicita; las etiquetas mencionan 256k y 1M de contexto, pero no se confirma cual aplica al checkpoint final |
| Tipos de cuantizacion | oQ6e (6 bits), mxfp8, oQ8e-mtp, q6-hi, bf16 (en los componentes base) |
| Idiomas soportados | en, zh, ja, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers), repo de 8,7 GB |

## Arquitectura y entrenamiento

El modelo es un merge de tres checkpoints de la familia Qwen3.5 de 9B: Brainwaves-X, USS-Emergent y ViRA-9B. La arquitectura subyacente es un transformer denso de Qwen3.5 con atencion multi-cabeza estandar y capacidad de procesamiento image-text-to-text. El checkpoint final incorpora multi-token prediction (mtp), lo que habilita decodificacion especulativa: el modelo predice varios tokens por paso y los verifica, reduciendo el numero de pasos de decodificacion y aumentando el throughput efectivo.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO en los componentes base. La model card menciona etiquetas como distillation, coder-flash, claude, polaris y polaris-alpha, lo que sugiere que los modelos base pudieron emplear destilacion de modelos tipo Claude o tecnicas de alineacion basadas en preferencias, pero no se aporta detalle verificable. El proceso de merge se realizo con mergekit, y la cuantizacion oQ6e se aplico para reducir el peso a 8,7 GB manteniendo una perplejidad de 4,087 ± 0,026, practicamente identica a la del bf16 (4,090 ± 0,026) segun los datos del autor.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino, japones y espanol.
- Razonamiento con cadena de pensamiento larga (long-cot) y modo de razonamiento explicito (etiquetas think).
- Generacion de codigo y tareas de programacion, con soporte de tool calling segun las etiquetas del modelo.
- Matematicas y STEM: resolucion de problemas matematicos y analisis tecnico (la model card incluye un ejemplo de analisis QM/QFT).
- Vision: pipeline image-text-to-text, lo que permite entrada de imagenes junto con texto.
- Escritura creativa: generacion de ficcion, tramas, sub-tramas, continuacion de escenas, storytelling y roleplaying.
- Capacidades de agente y razonamiento multi-paso, apoyadas por el modo de razonamiento y el soporte de herramientas.
- Multilinguee limitado a los cuatro idiomas declarados (en, zh, ja, es).
- Decodificacion especulativa mediante multi-token prediction para acelerar la inferencia.

## Casos de uso

- Escritura de ficcion y narrativa: el modelo esta optimizado para generacion de tramas, sub-tramas y continuacion de escenas, por lo que puede usarse como asistente de escritura para novelas, guiones o relatos, manteniendo coherencia en textos largos si el contexto de 256k o 1M se confirma.
- Roleplaying y simulacion de personajes: la model card muestra ejemplos de personajes (Gul Dukat, Vlad Dracula) y etiquetas de roleplaying, lo que lo hace adecuado para motores de chat con personalidad y para prototipos de videojuegos narrativos.
- Asistencia en programacion: con soporte de tool calling y etiquetas de coding, puede integrarse en editores o pipelines de CI/CD para generar parches, explicar codigo o proponer tests, aunque su naturaleza experimental exige revision humana.
- Razonamiento matematico y STEM: util para tutoria tecnica, resolucion de problemas paso a paso y analisis conceptual, gracias a su modo de razonamiento long-cot.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o figuras y combinarla con texto en tareas de investigacion.
- Atencion al cliente multilingue: con contexto largo y cuatro idiomas, puede gestionar conversaciones multi-turno en ingles, chino, japones y espanol, aunque la calidad fuera de esos idiomas no esta garantizada.
- Despliegue local en laboratorio: con 14,29 GB de pico en oQ6e y 651 tokens/s, es viable en una GPU de 24 GB para experimentacion e investigacion.

## Benchmarks y rendimiento

Datos publicados en la model card para el checkpoint final (oQ6e-mtp) y sus componentes:

| Modelo / cuantizacion | arc | arc/e | boolq | hswag | obkqa | piqa | wino |
|---|---|---|---|---|---|---|---|
| mxfp8 (final) | 0,697 | 0,875 | 0,906 | 0,774 | 0,522 | 0,804 | 0,728 |
| oQ8e-mtp (final) | 0,698 | 0,877 | 0,905 | 0,773 | 0,522 | 0,803 | 0,726 |
| oQ6e-mtp (final) | 0,701 | 0,877 | 0,905 | 0,772 | 0,520 | 0,802 | 0,723 |
| bf16 (Brainwaves-X) | 0,696 | 0,877 | 0,905 | 0,775 | 0,522 | 0,804 | 0,725 |
| bf16 (USS-Emergent) | 0,701 | 0,876 | 0,905 | 0,775 | 0,526 | 0,806 | 0,727 |

| Cuantizacion | Perplejidad | Memoria pico | Tokens/s |
|---|---|---|---|
| oQ6e-mtp (final) | 4,087 ± 0,026 | 14,29 GB | 651 |
| bf16 (Brainwaves-X) | 4,090 ± 0,026 | 24,69 GB | 833 |
| mxfp8 (Brainwaves-X) | 4,097 ± 0,026 | 16,02 GB | 670 |
| oQ6e-mtp (Brainwaves-X) | 4,090 ± 0,026 | 14,29 GB | 675 |
| bf16 (USS-Emergent) | 4,094 ± 0,026 | 24,69 GB | 795 |
| mxfp8 (USS-Emergent) | 4,100 ± 0,026 | 16,02 GB | 728 |
| q6-hi (USS-Emergent) | 4,097 ± 0,026 | 14,62 GB | 723 |

No se han publicado resultados de benchmarks estandarizados como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,29 GB de pico en cuantizacion oQ6e-mtp; aproximadamente 16 GB en mxfp8; alrededor de 24,69 GB en bf16.
- GPU recomendadas: para bf16, una A100 40 GB, H100 o RTX 4090 de 24 GB; para oQ6e, una RTX 4090, RTX 4080 Super o A6000 de 48 GB con margen.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con oQ6e o mxfp8; en RTX 4080 (16 GB) justo con oQ6e, aunque el contexto largo puede aumentar el consumo.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de usar vLLM o TGI si soportan la arquitectura qwen3_5; llama.cpp y Ollama no estan confirmados para este formato oQ6e.
- Latencia y throughput: 651 tokens/s en oQ6e-mtp, 670 tokens/s en mxfp8 y 833 tokens/s en bf16 segun el autor, medidos en su entorno de laboratorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Brainwaves-X2-ViRA-oQ6e-mtp | 9,65B | no confirmado (256k/1M en etiquetas) | Apache 2.0 | Hugging Face, 198 descargas | Merge experimental, oQ6e, mtp |
| nightmedia/Qwen3.5-9B-Brainwaves-X | no disponible | no disponible | Apache 2.0 | Hugging Face | Componente base del merge |
| nightmedia/Qwen3.5-9B-USS-Emergent | no disponible | no disponible | Apache 2.0 | Hugging Face | Componente base del merge |
| huaweilin/ViRA-9B | no disponible | no disponible | no disponible | Hugging Face | Componente base del merge |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria fuera de la familia de componentes del merge.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como experimental, sin paper ni evaluacion estandarizada completa; no se recomienda su uso en produccion sin validacion previa.
- Riesgo de alucinacion: al ser un merge de modelos de 9B sin datos de alineacion verificables, puede generar contenido facticamente incorrecto, especialmente en tareas de investigacion o matematicas.
- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de modelos entrenados con datos web y posible destilacion de Claude, puede heredar sesgos de esos corpora.
- Limitaciones de contexto: aunque las etiquetas mencionan 256k y 1M, no se confirma cual soporta el checkpoint final; el contexto efectivo puede ser menor y degradar la calidad en textos muy largos.
- Limitaciones de idioma: solo se declaran en, zh, ja y es; el rendimiento en otros idiomas no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero al ser un merge de modelos con posibles restricciones heredadas (no confirmadas), conviene revisar las licencias de los componentes base antes de explotacion comercial.
- Cuantizacion oQ6e: aunque la perplejidad es casi identica a bf16, la cuantizacion de 6 bits puede introducir degradaciones en tareas sensibles que no se reflejan en los benchmarks de la model card.
- Soporte de herramientas limitado: el tool calling se menciona en etiquetas, pero no se documenta su formato ni su fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X2-ViRA-oQ6e-mtp
- Modelo base Brainwaves-X: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X
- Modelo base USS-Emergent: https://huggingface.co/nightmedia/Qwen3.5-9B-USS-Emergent
- Modelo base ViRA-9B: https://huggingface.co/huaweilin/ViRA-9B
- Buy Me a Coffee del autor: https://buymeacoffee.com/nightmedia
