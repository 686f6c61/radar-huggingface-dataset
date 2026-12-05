# szero-io/vagalumi-4b

## Resumen

Vagalumi-4B es un checkpoint experimental de post-entrenamiento sobre la familia Lumi-4B, desarrollado por el usuario szero-io. Se trata de un ajuste fino del modelo T6-Lumi, que a su vez deriva de Lumi-4B v0.2 de CEIA/UFG. El modelo es híbrido en el sentido de que ofrece dos modos de operación: con razonamiento activado (por defecto) genera trazas de pensamiento paso a paso en portugués antes de responder; con razonamiento desactivado se comporta como un seguidor de instrucciones rápido. La arquitectura subyacente es `nemotron_h`, soportada nativamente por transformers recientes.

El modelo tiene 3.973.556.832 parámetros totales (aproximadamente 4B) y un tamaño de repositorio de 8,0 GB. Está especializado en portugués e inglés, con un enfoque claro en el razonamiento en portugués (97-100% de las trazas de razonamiento en portugués) y en el seguimiento de instrucciones. Se distribuye bajo la licencia NVIDIA Nemotron Open Model License.

Es relevante ahora porque demuestra que es posible combinar en un solo checkpoint un modo de razonamiento fuerte en portugués y un modo de instrucción rápida sin sacrificar rendimiento, algo que los modelos anteriores de la familia no lograban. El autor lo etiqueta explícitamente como "research preview" y advierte que no es una release oficial de CEIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (transformer híbrido, soportado nativamente por transformers) |
| Parametros totales | 3.973.556.832 (~4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugués (pt), inglés (en) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es `nemotron_h`, un transformer híbrido que transformers soporta de forma nativa (probado con la versión 5.20.2) sin necesidad de código remoto. Para acelerar la inferencia se recomienda instalar `mamba_ssm` y `causal_conv1d`, o servir con vLLM (probado con 0.33). El modelo base es T6-Lumi, que a su vez es Lumi-4B v0.2 entrenado por sus autores sobre trazas de razonamiento en portugués y posteriormente con Antidoom/FTPO.

El post-entrenamiento de Vagalumi-4B aplicó la receta de Vagalumi-4B-it en dos etapas LoRA, cada una fusionada en los pesos. La etapa 1 consistió en SFT de identidad mediante destilación por contexto en ambos modos: se introducía una tarjeta de hechos breve en el system prompt, en el idioma de la pregunta, cubriendo nombre (Lumi, femenino), desarrollador (CEIA/UFG) y el hecho de ser "el primer modelo público ajustado por CEIA". La información proporcionada no detalla la etapa 2 ni el volumen de tokens de entrenamiento, la composición del dataset o si hubo RLHF/DPO más allá de las referencias a GRPO y RLVR en las etiquetas del modelo.

## Capacidades

- Generación de texto y razonamiento paso a paso en portugués con modo thinking activado (por defecto).
- Modo de respuesta directa sin razonamiento mediante `enable_thinking=False`, optimizado para seguimiento de instrucciones.
- Seguimiento de instrucciones en inglés (IFEval-EN 0,821) y en portugués (familias vistas 0,904; familias no vistas 0,761).
- Razonamiento matemático y de opción múltiple en portugués (GSM8K-PT, MMLU-ProX PT, ENEM, BLUEX, OAB).
- Identidad consistente: se identifica como Lumi, desarrollado por CEIA/UFG (95% de acierto con thinking off, 80% con thinking on).
- Personas de operador: 100% de acierto con thinking off y 97% con thinking on.
- Fidelidad lingüística al portugués elevada (0,973).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático en portugués: el modelo resuelve problemas de GSM8K-PT con 0,908 de acierto en modo thinking, adecuado para tutores automáticos o asistentes educativos que necesiten explicar el paso a paso en portugués.
- Preparación de exámenes brasileños: con 0,432 en OAB y 0,829 en ENEM, puede usarse para generar preguntas de práctica y explicaciones razonadas para estudiantes que preparan el examen de la abogacía o el bachillerato.
- Asistente conversacional en portugués con modo rápido: con `enable_thinking=False` ofrece respuestas directas con un IFEval-EN de 0,821, adecuado para atención al cliente o chatbots donde la latencia importa más que el razonamiento profundo.
- Seguimiento estricto de instrucciones en producción: las puntuaciones en familias de restricciones vistas (0,904) y no vistas (0,761) lo hacen apto para pipelines que exigen formatos de salida controlados, como extracción de datos o generación de informes estructurados.
- Razonamiento de opción múltiple en portugués: con 0,549 en MMLU-ProX PT, puede emplearse en sistemas de evaluación automática o generación de cuestionarios de conocimiento general en portugués.
- Investigación sobre razonamiento híbrido: al permitir alternar entre thinking on y off en un mismo checkpoint, sirve como banco de pruebas para estudiar el impacto del razonamiento explícito en latencia y calidad sin cambiar de modelo.
- Destilación de identidad y personas: el entrenamiento por destilación de contexto permite usarlo como base para experimentos de personalidad controlada en asistentes conversacionales.

## Benchmarks y rendimiento

| Benchmark | Lumi-4B v0.2 | T6-Lumi | Vagalumi-4B-it | Vagalumi-4B |
|---|---|---|---|---|
| IFEval-EN, prompt strict | 0,758 | — | 0,815 | 0,821 |
| PT instruction following, seen families | 0,684 | — | 0,902 | 0,904 |
| PT instruction following, held-out families | 0,565 | — | 0,738 | 0,761 |
| PT language fidelity | 0,910 | — | 0,966 | 0,973 |
| Global-MMLU-PT (400 preguntas) | 0,648 | — | 0,638 | 0,615 |
| Identity correct, thinking off (169 preguntas) | 0,314 | — | 0,964 | 0,947 |
| Identity correct, thinking on | 0,296 | 0,331 | 0,787 | 0,805 |
| PT reasoning score, thinking on | 0,621 | 0,694 | 0,662 | 0,698 |
| PT reasoning score, thinking off | 0,648 | 0,637 | — | 0,656 |
| Reasoning traces en portugués | ~3% | ~99% | ~3% | ~99% |

Desglose de PT reasoning con thinking on (protocolo de T6-Lumi: sin system prompt, greedy decoding, hasta 4.096 tokens nuevos, solo se evalúa el texto tras la etiqueta think de cierre, formatos estrictos `Resposta: X` y `#### N`):

| | GSM8K-PT | MMLU-ProX PT | ENEM | BLUEX | OAB | score |
|---|---|---|---|---|---|---|
| Lumi-4B v0.2 | 0,894 | 0,521 | 0,793 | 0,708 | 0,189 | 0,621 |
| T6-Lumi | 0,909 | 0,540 | 0,842 | 0,752 | 0,426 | 0,694 |
| Vagalumi-4B-it | 0,886 | 0,531 | 0,837 | 0,780 | 0,275 | 0,662 |
| Vagalumi-4B | 0,908 | 0,549 | 0,829 | 0,771 | 0,432 | 0,698 |

MMLU-ProX PT es un subconjunto fijo de 1.000 preguntas (semilla 0) y OAB un subconjunto de 800. ENEM, BLUEX (solo preguntas de texto) y GSM8K-PT son los conjuntos de test completos. El harness del autor reproduce las puntuaciones publicadas de T6-Lumi con un margen de aproximadamente un punto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de ~4B parámetros en bfloat16 requiere del orden de 8 GB de VRAM solo para los pesos, más memoria para el contexto y las activaciones.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU consumer? No disponible en la información proporcionada.
- Opciones de despliegue: transformers (probado con 5.20.2, sin código remoto), vLLM (probado con 0.33). Para acelerar la inferencia se recomienda instalar `mamba_ssm` y `causal_conv1d`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PT reasoning (thinking on) | IFEval-EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vagalumi-4B | ~4B | no disponible | 0,698 | 0,821 | NVIDIA Nemotron Open Model License | Hugging Face (szero-io) |
| T6-Lumi | ~4B | no disponible | 0,694 | — | no disponible | Hugging Face (gustavobarrosss) |
| Lumi-4B v0.2 | ~4B | no disponible | 0,621 | 0,758 | no disponible | Hugging Face (ceia-br) |
| Vagalumi-4B-it | ~4B | no disponible | 0,662 | 0,815 | no disponible | Hugging Face (szero-io) |

## Limitaciones y advertencias

- Checkpoint experimental de investigación: el propio autor advierte que no es una release oficial de CEIA y que la identidad "Lumi, desarrollado por CEIA/UFG" es la que se le entrenó a usar, no un aval de CEIA sobre este checkpoint.
- El modelo se autoidentifica como "el primer modelo público ajustado por CEIA", lo que puede generar confusión sobre su procedencia oficial.
- Con thinking activado, aproximadamente el 15% de las respuestas a MMLU-ProX PT se truncaron a 4.096 tokens; las preguntas largas de opción múltiple pueden agotar el presupuesto de generación.
- El razonamiento con thinking on se realiza en portugués, lo que limita su utilidad para usuarios que esperen trazas en inglés u otros idiomas.
- El seguimiento de instrucciones solo se midió con thinking off; el rendimiento en ese modo con thinking on no está documentado.
- Global-MMLU-PT baja respecto a Lumi-4B v0.2 (0,615 frente a 0,648), lo que indica una posible regresión en conocimiento general multilingüe.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: la NVIDIA Nemotron Open Model License puede imponer condiciones para uso comercial; conviene revisar el enlace de licencia antes de desplegar en producción.
- Idiomas limitados a portugués e inglés; no hay soporte declarado para otras lenguas.
- Solo 13 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/szero-io/vagalumi-4b
- Modelo base: https://huggingface.co/gustavobarrosss/t6-lumi-4b
- Familia Lumi-4B (CEIA): https://huggingface.co/ceia-br/lumi-4b
- Variante instruct: https://huggingface.co/szero-io/vagalumi-4b-it
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
