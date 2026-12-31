# th-nuernberg/mistral-nemo-12b-instruct-2407-online-counselling

## Resumen
mistral-nemo-12b-instruct-2407-online-counselling es un adaptador LoRA (formato PEFT) sobre mistralai/Mistral-Nemo-Instruct-2407, el modelo instructivo de 12B perteneciente a la familia Mistral-Nemo de Mistral AI. Lo desarrolla Technische Hochschule Nürnberg Georg Simon Ohm y forma parte de la línea de modelos del artículo "Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice" (AAAI 2027, Special Track on AI for Social Impact).

El modelo se ha ajustado con fine-tuning supervisado que preserva la conversación: los turnos del cliente permanecen visibles en el contexto, pero solo los turnos del consejero contribuyen a la pérdida. De este modo el adaptador aprende el registro del lado consejero de una conversación, no la transcripción completa. El corpus de entrenamiento combina cuatro fuentes con respuestas escritas por profesionales (GEMCo, HOPE, AnnoMI y CounselChat), en alemán e inglés, con 17.806 filas bilingües.

Su relevancia es metodológica: no es un asistente de salud mental, sino un artefacto de investigación para medir dónde las respuestas generadas por modelos se apartan de las de consejeros profesionales. La licencia restringe explícitamente su uso clínico y cualquier despliegue frente a personas que buscan ayuda.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (MistralForCausalLM) + adaptador LoRA sobre el modelo base |
| Parámetros totales | ~12B (modelo base); adaptador LoRA: r=64, alpha=128, dropout 0.05, 456 MB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana del modelo base; el entrenamiento usó secuencias de 2.048 tokens |
| Tipos de cuantización | 4-bit NF4 con doble cuantización (QLoRA) durante el entrenamiento; en inferencia, compatibilidad según el modelo base (no especificada) |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | research-only-no-clinical-use; modelo base bajo Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), 0.5 GB de repositorio |

## Arquitectura y entrenamiento
El adaptador LoRA se aplica sobre Mistral-Nemo-Instruct-2407, un transformer causal auto-regresivo de ~12B parámetros. Las matrices objetivo son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, con rango 64, alpha 128 y dropout 0.05, lo que da un adaptador de 456 MB.

El entrenamiento se realizó con QLoRA: el backbone se cargó en 4-bit NF4 con doble cuantización, learning rate 3e-5 con schedule coseno y 3 % de warmup, 3 épocas, batch efectivo de 8 (1 por dispositivo × 8 pasos de acumulación), longitud máxima de 2.048 tokens, optimizador paged AdamW de 32 bits en bfloat16, gradient checkpointing activado, sin packing, semilla 42. No se realizó búsqueda de hiperparámetros; la receta se comparte entre las cinco familias del estudio, ajustando learning rate y longitud de secuencia al tamaño del modelo. El lado base se entrenó con un rate más alto que el lado instruction-tuned.

Los datos provienen de cuatro corpus profesionales: GEMCo (GEMCo-A y GEMCo-B, consejería online por correo electrónico, alemán), HOPE (sesiones transcritas, inglés), AnnoMI (demostraciones de entrevista motivacional, inglés) y CounselChat (plataforma de Q&A de consejería online, inglés). Cada conversación entra en su idioma original y traducida al otro, generando 17.806 filas bilingües. El split es 70/10/20 por identificador hasheado, y las traducciones heredan el split de su fuente. El conjunto de referencia alemán real (real-DE) se reservó solo como test y nunca se usó para entrenamiento. No se distribuye ningún dato de entrenamiento con el adaptador.

Una innovación metodológica destacable es el formato de prompt en texto plano, distinto del chat template del modelo base (el `chat_template.jinja` del repositorio no se usó en entrenamiento): una línea de sistema, dos líneas en blanco, la conversación con líneas `User:` y `Counsellor:`, y un `Counsellor:` final tras el cual el modelo genera el siguiente turno.

## Capacidades
- Generación de texto conversacional en modo multi-turno con rol de consejero (líneas `Counsellor:`).
- Producción de respuestas en el registro propio de consejeros profesionales en alemán e inglés.
- Comprensión de contexto conversacional completo del cliente mientras se genera el turno del consejero.
- Capacidades heredadas del modelo base (Mistral-Nemo-Instruct-2407) por lo que respecta a generación de texto, razonamiento y código, aunque el adaptador está ajustado específicamente a este dominio.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso
- Investigación sobre registro de consejería: comparar las respuestas generadas por el modelo con las de consejeros profesionales para localizar desviaciones de estilo, estructura y práctica, tal como hace el artículo asociado.
- Evaluación de sesgos y desalineación en modelos orientados a salud mental: usar este adaptador y los otros nueve del estudio para medir sistemáticamente dónde fallan los modelos frente a profesionales reales.
- Benchmark de generación condicionada a turno de rol: evaluar métodos de evaluación de calidad de respuesta cuando solo un lado de la conversación contribuye a la pérdida.
- Estudio de transferencia entre idiomas: analizar el comportamiento alemán-inglés del adaptador sobre conversaciones traducidas, con split controlado por identificador hasheado.
- Reproducibilidad académica del artículo AAAI 2027: replicar las comparaciones base vs. instruction-tuned y con vs. sin fine-tuning sobre las cinco familias.
- Desarrollo de metodologías de seguridad en asistentes conversacionales: el modelo sirve como objeto de estudio para comparar respuestas generadas con guiones profesionales reales y detectar patrones antes de construir sistemas de atención.
- Análisis offline de corpus de correo de consejería: clasificación o comparación de respuestas generadas frente a respuestas humanas en un entorno de investigación controlado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Memoria para inferencia: el modelo base de ~12B requiere en la práctica ~24 GB en bfloat16, ~12-14 GB en 4-bit NF4/GGUF Q4, y el adaptador LoRA añade ~456 MB.
- GPU recomendadas: A100 40/80 GB, H100, o tarjetas consumer de alta gama (RTX 4090 con 24 GB permite bfloat16 ajustado o cuantización 4-bit con holgura).
- Consumer GPU: cabe en RTX 4090 (24 GB) y RTX 3090 en bfloat16 ajustado o en cuantización 4-bit; en GPUs de 8-16 GB habría que usar cuantización 8-bit o 4-bit y aceptar contextos más cortos.
- Opciones de despliegue: transformers + peft (código oficial de la model card), vLLM o TGI fusionando el adaptador con el base; llama.cpp/Ollama si se convierte a GGUF (procedimiento no documentado en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mistral-nemo-12b-instruct-2407-online-counselling | ~12B (base) + LoRA | ventana del base; entrenamiento con 2.048 tokens | Consejería (de/en) | research-only, sin uso clínico | Hugging Face (este repo) |
| mistralai/Mistral-Nemo-Instruct-2407 | ~12B | no disponible en la información | General instructivo | Apache 2.0 | Hugging Face |
| Otros adaptadores del mismo estudio (otras familias) | variable según familia | no disponible | Consejería (de/en) | research-only, sin uso clínico | Github del proyecto / HF |
| Modelos de chat generales de ~12B | ~12B | no disponible | General | variable (a menudo Apache 2.0 o similar) | HF |

La comparativa detallada de rendimiento con modelos similares no está disponible en la información proporcionada.

## Limitaciones y advertencias
- El adaptador no realiza ninguna afirmación sobre calidad de consejería, seguridad, manejo de crisis ni exactitud factual.
- No apto para uso frente a personas que buscan ayuda, supervisado o no; no apto para uso clínico (consejería, psicoterapia, intervención en crisis) ni para despliegue no supervisado de ningún tipo.
- No se permite su uso para identificar personas ni reconstruir registros desidentificados.
- Licencia research-only-no-clinical-use: restringe explícitamente el uso comercial y clínico; el base está bajo Apache 2.0, pero el adaptador añade condiciones propias.
- El prompt de entrenamiento NO es el chat template del modelo base; usar el template estándar puede degradar el comportamiento del adaptador.
- Solo alemán e inglés; el resto de idiomas no se han evaluado.
- Riesgo de alucinación: el adaptador no lo mitiga; el modelo hereda los riesgos del base en cuanto a hechos inexactos.
- El ajuste se hizo sin búsqueda de hiperparámetros (receta fija, semilla 42, 3 épocas), por lo que no hay garantía de optimalidad.
- La longitud de contexto efectiva durante el entrenamiento fue 2.048 tokens, muy por debajo de la ventana nominal del modelo base; el comportamiento más allá de esa longitud no está documentado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/th-nuernberg/mistral-nemo-12b-instruct-2407-online-counselling
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Código del proyecto: https://github.com/th-nuernberg/aiu
- Licencia Apache 2.0 del base: https://www.apache.org/licenses/LICENSE-2.0
- Artículo asociado: "Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice" (AAAI 2027, Special Track on AI for Social Impact)
- Corpus citados: GEMCo, HOPE, AnnoMI, CounselChat (referencias no enlazadas en la información proporcionada)
