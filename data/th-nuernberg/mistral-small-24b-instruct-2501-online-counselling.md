# th-nuernberg/mistral-small-24b-instruct-2501-online-counselling

## Resumen

`mistral-small-24b-instruct-2501-online-counselling` es un adaptador LoRA de 1,48 GB desarrollado por la Technische Hochschule Nürnberg Georg Simon Ohm sobre el modelo base `mistralai/Mistral-Small-24B-Instruct-2501`. El adaptador se ha entrenado con fine-tuning supervisado (QLoRA en 4 bits NF4) sobre conversaciones de orientación psicológica profesional en aleman e ingles, con la particularidad de que la funcion de perdida se aplica unicamente a los turnos del orientador mientras los turnos del cliente permanecen visibles en el contexto ("conversation-preserving fine-tuning").

El modelo forma parte de la linea de cinco familias descrita en el articulo *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact). Su proposito no es asistir a personas que buscan ayuda, sino servir como artefacto de investigacion para medir en que puntos las respuestas generadas por modelos se alejan del registro y la practica de orientadores profesionales.

Es relevante ahora porque ofrece un caso poco frecuente de adaptador publico orientado a evaluacion de registro conversacional (register) en un dominio sensible, con una licencia deliberadamente restrictiva que prohibe cualquier uso clinico o de cara al usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (MistralForCausalLM) con adaptador LoRA (r=64, alpha=128, dropout 0.05) sobre modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Parametros totales | Base: no disponible en la informacion proporcionada (el identificador indica 24B); adaptador: 1,48 GB de pesos LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con doble cuantizacion (QLoRA); pesos del adaptador en safetensors (precision exacta no disponible) |
| Idiomas soportados | Aleman, ingles |
| Licencia | `research-only-no-clinical-use` (investigacion, sin uso clinico); modelo base bajo Apache 2.0 |
| Formato de pesos | safetensors (repositorio PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Mistral-Small-24B-Instruct-2501`, un transformer causal de la familia Mistral. El entrenamiento emplea LoRA con rango 64, alpha 128 y dropout 0.05 sobre las siete matrices de proyeccion de atencion y MLP, con el backbone congelado en 4-bit NF4 y doble cuantizacion. Los hiperparametros son learning rate 5e-5 con schedule coseno y 3 % de warmup, 3 epocas, batch efectivo de 8 (1 por dispositivo con 8 pasos de acumulacion), longitud maxima de secuencia de 4.096 tokens, optimizador paged AdamW de 32 bits en bfloat16 con gradient checkpointing, sin packing y semilla 42. La receta es comun a las cinco familias del estudio, con learning rate mas alto para el lado base que para el lado instruction-tuned; no se ejecuto busqueda de hiperparametros.

La innovacion metodologica es el "conversation-preserving fine-tuning": los turnos del cliente se mantienen en el contexto pero no contribuyen a la perdida, de modo que el modelo aprende el lado del orientador y no la transcripcion completa. Los datos combinan cuatro corpus con respuestas profesionales: GEMCo-A y GEMCo-B (orientacion por correo electronico, aleman original), HOPE (sesiones transcritas, ingles), AnnoMI (demostraciones de entrevista motivacional, ingles) y CounselChat (plataforma de Q&A, ingles). Cada conversacion entra en su idioma original y traducida al otro, generando 17.806 filas bilingues de entrenamiento, con split 70/10/20 por identificador hasheado. La referencia de correo real alemán (real-DE) nunca se uso en entrenamiento.

## Capacidades

- Generacion de texto conversacional en formato de correo electronico de orientacion, con turnos alternos `User:` y `Counsellor:`.
- Aprendizaje del registro del lado orientador (sin escribir relleno tipo "transcripcion").
- Conversaciones multi-turno dentro de la ventana de 4.096 tokens.
- Bilingue aleman-ingles, con datos de entrenamiento en ambos idiomas y sus traducciones.
- Inferencia determinista con `do_sample=False` en los ejemplos de la model card (decodificacion por defecto no documentada).
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada (el adaptador esta orientado a generacion de texto).
- No dispone de modo de razonamiento explicito ni de etiquetas think en el prompt de entrenamiento.

## Casos de uso

- **Evaluacion academica de registro conversacional**: medir sistematicamente las diferencias entre turnos generados y turnos de profesionales reales, tal y como propone el articulo asociado. Es el unico uso previsto por los autores.
- **Estudios comparativos de fine-tuning**: contrastar el efecto de conversation-preserving fine-tuning frente a instruction tuning estandar en un dominio sensible, usando el adaptador como referencia dentro de una matriz de cinco familias.
- **Investigacion sobre sesgos en respuesta empatica**: analizar con corpus etiquetados el grado de empatia, consejo prematuro o desviaciones de practica profesional generadas por el modelo en comparacion con orientadores humanos.
- **Evaluacion de transferencia entre idiomas**: explotar las filas bilingues (aleman-ingles) para estudiar si el registro de orientacion se transfiere consistentemente entre ambos idiomas.
- **Benchmarking de guardarrailes**: utilizar el modelo como caso de prueba para validar pipelines de moderacion y filtros de contenido que deban bloquear respuestas de modelo en contextos de salud mental.
- **Estudio de sesgos de generacion en modelos 24B**: analizar distribuciones de respuestas (longitud, tipo de consejo, uso de preguntas) frente a las de profesionales.

Nota: todos estos casos son de investigacion. Cualquier uso de cara a personas que buscan ayuda, o cualquier uso clinico, queda expresamente fuera de alcance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas cuantitativas de MMLU, HumanEval, GSM8K u otros; el articulo asociado mide desviaciones respecto a orientadores profesionales, pero los resultados numericos no se incluyen en la informacion proporcionada.

| Benchmark | Resultado | Comparativa |
|---|---|---|
| MMLU | no disponible | no disponible |
| HumanEval | no disponible | no disponible |
| GSM8K | no disponible | no disponible |
| Evaluacion de registro (articulo AAAI) | no disponible | no disponible |

## Requisitos de hardware

- **VRAM estimada para inferencia**: con el modelo base en bfloat16, alrededor de 48-50 GB de VRAM solo para pesos, mas overhead de KV-cache (contexto 4.096, 24B). Con cuantizacion 4-bit, aproximadamente 13-15 GB de VRAM mas cache, pero los autores no documentan configuracion de inferencia cuantizada del checkpoint adaptado.
- **GPU recomendadas**: A100 80 GB, H100 80 GB, o multi-GPU consumer (p. ej. 2x RTX 4090 24 GB) para bfloat16. Una sola RTX 4090 24 GB puede servir en 4-bit si se cuantiza el backbone.
- **Cabe en consumer GPU**: si, en 4-bit (p. ej. RTX 4090 24 GB o RTX 3090 24 GB), dependiendo de la cuantizacion aplicada al modelo base.
- **Opciones de despliegue**: `transformers` + `peft` (patron documentado en la model card: `PeftModel.from_pretrained`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI con este adaptador.
- **Latencia y throughput**: no disponibles en la informacion proporcionada. El adaptador anade 1,48 GB de pesos, con el overhead de una pasada LoRA por capa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| mistral-small-24b-instruct-2501-online-counselling | 24B (base) + LoRA r=64 | 4.096 tokens en entrenamiento | de, en | research-only-no-clinical-use | Adaptador de investigacion, sin benchmarks publicados |
| mistralai/Mistral-Small-24B-Instruct-2501 | ~24B | no disponible en la informacion proporcionada | multilingue segun base | Apache 2.0 | Base utilizada; instruction-tuned, sin fine-tuning de orientacion |
| Otras familias del articulo (AAAI 2027) | 5 familias, 4 versiones cada una | dependiente del base | de, en | no disponible | Los diez adaptadores fine-tuned se publican; los otros checkpoints sin modificar no tienen datos publicos en esta informacion |
| Modelos de orientacion especializados publicos | no disponible | no disponible | no disponible | no disponible | No se identifica comparativa directa en la informacion proporcionada |

## Limitaciones y advertencias

- **Uso prohibido**: licencia `research-only-no-clinical-use`; el propio autor indica "for measuring counselling register. Not for use with help-seekers and not for clinical use". No debe desplegarse de cara a personas que buscan ayuda bajo ninguna modalidad, ni supervisada ni no supervisada.
- **Sin garantias de calidad clinica**: la model card aclara que el adaptador no reclama calidad de orientacion, seguridad, manejo de crisis ni precision factual.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de factualidad ni de manejo de crisis; usar en produccion con usuarios finales entrañaria riesgos graves de recomendaciones inadecuadas.
- **Caveat sobre prompt**: la model card advierte explicitamente que el chat template Jinja del repositorio pertenece al modelo base y no se ha usado en entrenamiento; hay que seguir el formato de texto plano `User:` / `Counsellor:` con el system line del corpus.
- **Sesgos**: los datos de entrenamiento provienen de corpus especificos (GEMCo, HOPE, AnnoMI, CounselChat) en aleman e ingles; pueden existir sesgos culturales, de genero y de practica profesional derivados de esas fuentes.
- **Idiomas**: solo aleman e ingles; otros idiomas no estan soportados por entrenamiento.
- **Contexto**: la longitud maxima de entrenamiento es 4.096 tokens, pese a que el modelo base pueda admitir contextos mayores; superar ese limite no esta validado.
- **Sin busqueda de hiperparametros**: la receta es fija, lo que limita la optimizacion del adaptador.
- **Repositorio pequeno**: 28 descargas y 0 likes en el momento de redaccion; no hay evidencia comunitaria de estabilidad.
- **Datos no distribuidos**: no se incluyen los datos de entrenamiento en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/th-nuernberg/mistral-small-24b-instruct-2501-online-counselling
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Codigo: https://github.com/th-nuernberg/aiu
- Licencia: archivo LICENSE en el repositorio del adaptador (https://huggingface.co/th-nuernberg/mistral-small-24b-instruct-2501-online-counselling/blob/main/LICENSE)
- Licencia del modelo base: https://www.apache.org/licenses/LICENSE-2.0
- Articulo asociado: *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact); enlace publico no disponible en la informacion proporcionada.
- Corpus: GEMCo, HOPE, AnnoMI, CounselChat; enlaces no disponibles en la informacion proporcionada.
