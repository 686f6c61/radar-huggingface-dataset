# telvenes/qwen4-35b-a3b-bokmal-lora

## Resumen

qwen4-35b-a3b-bokmal-lora es un adaptador LoRA de rango 16 desarrollado por el usuario telvenes para mejorar el rendimiento del modelo base Qwen/Qwen4-35B-A3B en noruego bokmål. El adaptador aborda un problema concreto y documentado: el modelo base, pese a su tamaño, tiende a introducir palabras en inglés a mitad de frase, a generar pseudo-palabras inexistentes y a deslizarse hacia el nynorsk o el danés en textos largos. El adaptador corrige parcialmente estos defectos mediante un ajuste supervisado (SFT) con un término de preferencia SimPO.

El modelo base Qwen4-35B-A3B es una arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la convención de nomenclatura del autor. El adaptador se entrena sobre atención, atención lineal y capas de expertos compartidos, sin tocar `lm_head`, y se distribuye como pesos PEFT en safetensors con licencia Apache-2.0.

La relevancia del adaptador radica en su metodología: el autor documenta de forma explícita los errores de entrenamiento que degradaron versiones previas (entrenar sobre texto generado por el propio modelo, tareas de corrección sin errores reales, métricas automáticas engañosas) y presenta una evaluación ciega comparativa frente al modelo base. Es un ejemplo útil de cómo ajustar un modelo grande a un idioma de bajos recursos sin sacrificar capacidades de agente, JSON o matemáticas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre modelo base MoE Qwen4-35B-A3B; adaptador PEFT sobre atención, atención lineal y expertos compartidos |
| Parametros totales | No disponible (el adaptador LoRA rango 16; el modelo base declara 35B en su nombre) |
| Parametros activos | No disponible (el modelo base declara A3B, aproximadamente 3B activos, en su nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en BF16; evaluado con modelo base en W4A16 (INT4) y FP8 |
| Idiomas soportados | Noruego bokmål (nb), noruego (no) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre las capas de atención, atención lineal y expertos compartidos del modelo base Qwen4-35B-A3B. No modifica `lm_head`, lo que permite combinarlo con otros adaptadores que sí actúan sobre esa capa, como el Multilingual-Fix-LoRA de LPFchan (Apache-2.0), que elimina la aparición de caracteres chinos en respuestas noruegas (del 1,69 % al 0 %). El entrenamiento se realizó en BF16 sobre una única GPU H200 durante aproximadamente 85 minutos, combinando SFT con un término SimPO sobre pares de preferencia.

Los datos de entrenamiento provienen del dataset `telvenes/bokmal-sft` (tareas de corrección y redacción basadas en Wikipedia, revisadas fila a fila, preguntas y respuestas ancladas de NorQuAD y ejemplos de "no lo sé" derivados de hechos de Wikidata). A ello se añaden datos no publicados: textos de estudiantes corregidos de `ltg/ask-gec` (CC-BY-4.0), pares de preferencia contra errores léxicos sobre prompts de EuroMultiSynth (Apache-2.0) y unas 400 filas sintéticas de tareas estructuradas (extracción JSON, moderación, llamadas a herramientas) para evitar el olvido catastrófico de esas capacidades. La model card detalla lecciones metodológicas relevantes: no entrenar sobre texto generado por el propio modelo, descartar tareas de corrección sin errores reales, validar con comparación ciega frente al modelo base y aprender a responder "no estoy seguro" en lugar de inventar hechos.

## Capacidades

- Generación de texto en noruego bokmål con menos anglicismos y menos pseudo-palabras que el modelo base.
- Redacción de correos electrónicos, resúmenes, traducción y texto creativo en bokmål.
- Tareas de corrección de textos con errores reales (no copia pasiva del texto de entrada).
- Llamadas a herramientas (tool calling) y extracción de JSON estructurado, preservadas mediante datos sintéticos en la mezcla.
- Razonamiento matemático: el autor reporta GSM8K de 0,97 sin degradación respecto al modelo base.
- Comprensión de imágenes: sin degradación reportada respecto al modelo base.
- Moderación de contenido: capacidad preservada según la regresión del autor.
- Respuesta honesta ante incertidumbre ("no lo sé") en preguntas factuales, por diseño del entrenamiento.
- Capacidades multilingües limitadas al par bokmål/nynorsk; no se documenta soporte de otros idiomas.

## Casos de uso

- Atención al cliente en noruego bokmål: el adaptador reduce los anglicismos y las pseudo-palabras que el modelo base introduce en conversaciones multi-turno, lo que mejora la calidad percibida en respuestas de soporte redactadas íntegramente en noruego.
- Redacción corporativa y correos electrónicos: genera borradores de correo y comunicaciones internas en bokmål con menos deslizamiento hacia nynorsk o danés, adecuado para equipos que producen documentación en noruego.
- Corrección y revisión de textos: dado que el adaptador se entrenó con textos de estudiantes corregidos y tareas de corrección con errores reales, puede emplearse como asistente de revisión de borradores en bokmål.
- Extracción de datos estructurados: mantiene la capacidad de extraer JSON de recibos y facturas, documentada como parte de la regresión del autor, útil en pipelines de digitalización de documentos.
- Moderación de contenido en noruego: la capacidad de moderación se preserva explícitamente en el entrenamiento, lo que permite desplegarlo en sistemas de filtrado de contenido en bokmål.
- Agentes con llamadas a herramientas: el adaptador conserva el tool calling del modelo base, lo que permite integrarlo en flujos de agente que operen en noruego sin perder funcionalidad.
- Traducción y adaptación de contenidos: útil para localizar materiales al bokmål con menor contaminación de inglés, aunque el autor advierte que el conocimiento cultural y geográfico noruego no mejora.

## Benchmarks y rendimiento

Evaluación ciega de 40 tareas en bokmål (correo, traducción, resumen, texto creativo, cálculo) juzgadas por un modelo externo. Modelo base ejecutado en W4A16 (INT4):

| Metrica | Modelo base | Con adaptador |
|---|---|---|
| Nota media (1-5) | 2,38 | 3,40 |
| Respuestas buenas (4-5) | 15 % | 55 % |
| Colapso total (1) | 22,5 % | 7,5 % |
| Duelos ganados | 2 | 27 (11 empates) |

Misma evaluación con modelo base en FP8 (Qwen4-35B-A3B-FP8 + Multilingual-Fix), 40 tareas en bokmål más 4 en nynorsk, adaptador cargado en vLLM con `--enable-lora`:

| Metrica | Modelo base | Con adaptador |
|---|---|---|
| Nota media bokmål (1-5) | 3,25 | 3,88 |
| Nota media nynorsk (4 tareas) | 3,25 | 3,50 |
| Respuestas buenas (4-5), bokmål | 45 % | 68 % |
| Respuestas débiles (1-2), bokmål | 33 % | 13 % |
| Duelos ganados (44 totales) | 8 | 24 (12 empates) |

Defectos medidos sobre las mismas 40 tareas:

| Metrica | Modelo base | Con adaptador |
|---|---|---|
| Respuestas con palabras en inglés | 17 de 40 | 4 de 40 |
| Respuestas con pseudo-palabras | la mayoría de las débiles | raro |
| Errores de género (en/et) | ~9 de 40 | ~12 de 40 |
| Preguntas en bokmål respondidas en nynorsk (25 pruebas con system prompt) | 0 de 25 | 3 de 25 |

El autor reporta además GSM8K de 0,97 sin degradación y una caída de velocidad de aproximadamente el 20 % con un solo usuario al cargar el adaptador como LoRA en tiempo de ejecución (de ~145 a ~115 tok/s en 2× L40), compatible con MTP.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB en el repositorio; el requisito real lo marca el modelo base Qwen4-35B-A3B.
- El autor evaluó con el modelo base en W4A16 (INT4) y en FP8, y el adaptador en BF16.
- Entrenamiento: una única GPU H200, aproximadamente 85 minutos, LoRA rango 16 en BF16.
- Inferencia medida por el autor en 2× L40 con vLLM y `--enable-lora`, con ~115 tok/s para un usuario.
- Despliegue recomendado: vLLM con soporte LoRA en tiempo de ejecución; también es posible fusionar el adaptador con el modelo base (el autor anuncia una versión pre-fusionada como `telvenes/qwen4-35b-a3b-bokmal`).
- VRAM estimada: no disponible de forma explícita; depende de la cuantización del modelo base (INT4, FP8 o BF16) y de si se fusiona el adaptador.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; un modelo MoE de 35B con 3B activos podría caber en GPUs de consumo con cuantización agresiva, pero el autor no lo documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-bokmal-lora (este) | LoRA rango 16 sobre 35B/A3B | No disponible | Ajuste a bokmål | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Modelo generalista MoE | No disponible en la información | Hugging Face |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA (LPFchan) | LoRA sobre `lm_head` | No disponible | Elimina caracteres chinos en respuestas no chinas | Apache-2.0 | Hugging Face |
| NorQuAD / NorGLM (referencias noruegas) | No disponible | No disponible | Modelos específicos para noruego | No disponible | No disponible en la información |

La información proporcionada no incluye benchmarks comparativos con otros adaptadores o modelos noruegos, por lo que la comparación se limita a parámetros, enfoque y licencia.

## Limitaciones y advertencias

- Errores de género gramatical (en/et) no corregidos: el adaptador incluso introduce ligeramente más (~12 de 40 frente a ~9 de 40 del base).
- Persisten anglicismos ocasionales (4 de 40 respuestas) y pseudo-palabras en casos aislados.
- Mayor deslizamiento hacia nynorsk que el modelo base (3 de 25 con system prompt, frente a 0 de 25).
- El conocimiento cultural y geográfico noruego no mejora: ambos modelos inventan topónimos.
- El adaptador no toca `lm_head`; para eliminar los caracteres chinos en respuestas noruegas debe combinarse con Multilingual-Fix-LoRA.
- El system prompt es determinante: sin prompt explícito en bokmål, el modelo responde en nynorsk en casi la mitad de las preguntas.
- Proyecto de hobby con iteraciones pendientes; el autor advierte que versiones futuras corregirán los defectos restantes.
- Licencia Apache-2.0 permite uso comercial, pero la calidad en producción debe validarse con la misma configuración de prompt y cuantización usada en la evaluación.
- Riesgo de alucinación factual mitigado parcialmente por el entrenamiento con "no lo sé", pero no eliminado.
- No se documentan sesgos sociales ni de otro tipo; no disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/telvenes/qwen4-35b-a3b-bokmal-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Multilingual-Fix-LoRA (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/telvenes/bokmal-sft
- Dataset de textos corregidos: https://huggingface.co/datasets/ltg/ask-gec
- Versión pre-fusionada anunciada: https://huggingface.co/telvenes/qwen4-35b-a3b-bokmal (no disponible aún en la información)
