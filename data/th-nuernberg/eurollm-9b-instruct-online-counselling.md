# th-nuernberg/eurollm-9b-instruct-online-counselling

## Resumen

El modelo `th-nuernberg/eurollm-9b-instruct-online-counselling` es un adaptador LoRA desarrollado por la Technische Hochschule Nürnberg Georg Simon Ohm sobre el checkpoint instruido `utter-project/EuroLLM-9B-Instruct`. Se trata de un artefacto de investigación concebido para medir el registro conversacional de modelos de lenguaje en el ámbito del asesoramiento psicológico por correo electrónico, en alemán e inglés. No es un modelo clínico ni un producto: su licencia restringe explícitamente el uso con personas que buscan ayuda.

El adaptador forma parte de la línea de modelos del artículo *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact). El trabajo compara cinco familias de modelos, cada una en cuatro versiones (base preentrenada, instruida, y ambas tras fine-tuning conservando la conversación), y libera los diez adaptadores resultantes. La innovación metodológica clave es el "conversation-preserving fine-tuning": los turnos del cliente permanecen visibles en el contexto, pero solo los turnos del consejero contribuyen a la función de pérdida, de modo que el modelo aprende el lado del consejero y no la transcripción completa.

El adaptador tiene un tamaño de 407 MB (r = 64, alpha = 128) y se aplica sobre un backbone de 9 mil millones de parámetros con arquitectura Llama. Su relevancia es fundamentalmente metodológica: proporciona un instrumento reproducible para estudiar cómo los modelos de lenguaje imitan (o se desvían de) la práctica profesional en contextos de salud mental, un área donde la evaluación rigurosa es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LlamaForCausalLM) con adaptador LoRA |
| Parametros totales | 9 mil millones (modelo base EuroLLM-9B-Instruct); adaptador LoRA de 407 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con secuencias de 2.048 tokens) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con doble cuantizacion (QLoRA); el adaptador se puede fusionar sobre el base en bfloat16 |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Research-only, no clinical use (adaptador); Apache 2.0 (modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es EuroLLM-9B-Instruct, un transformer decoder-only de la familia Llama con 9 mil millones de parámetros. Sobre él se aplica un adaptador LoRA con r = 64, alpha = 128 y dropout 0,05, dirigido a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizó con QLoRA: el backbone se mantuvo en 4-bit NF4 con doble cuantización, optimizador paged AdamW de 32 bits en bfloat16 y gradient checkpointing.

El fine-tuning es supervisado, con la pérdida calculada exclusivamente sobre los turnos del consejero. Se usaron 3 épocas, learning rate 3e-5 con schedule coseno y 3 % de warmup, batch efectivo de 8 (1 por dispositivo × 8 pasos de acumulación), longitud máxima de secuencia de 2.048 tokens, sin packing y con semilla 42. No se realizó búsqueda de hiperparámetros; la receta se comparte entre las cinco familias y la tasa de aprendizaje se ajusta según el tamaño del modelo (mayor para la versión base que para la instruida).

Los datos de entrenamiento combinan cuatro corpus en los que cada respuesta del consejero fue escrita por un profesional: GEMCo (asesoramiento online por correo, alemán), HOPE (sesiones transcritas, inglés), AnnoMI (demostraciones de entrevista motivacional, inglés) y CounselChat (plataforma de Q&A, inglés). Cada conversación entra en su idioma original y traducida al otro, generando 17.806 filas bilingües. La partición es 70/10/20 por identificador hasheado, y las traducciones heredan la partición de su fuente. El conjunto de referencia real-DE (correo real de asesoramiento alemán) nunca se usó para entrenamiento.

## Capacidades

- Generación de texto conversacional en el registro de consejero profesional, en alemán e inglés.
- Producción de turnos de consejero condicionados a un historial de conversación con turnos de cliente visibles.
- Manejo de conversaciones multi-turno en formato de texto plano con etiquetas `User:` y `Counsellor:`.
- Capacidades heredadas del modelo base EuroLLM-9B-Instruct: generación de texto, razonamiento y conocimiento multilingüe (el base cubre las 24 lenguas oficiales de la UE, aunque el adaptador se entrenó solo en de/en).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.
- No se documenta capacidad de seguir la plantilla de chat del modelo base: el entrenamiento usó un formato de texto plano propio.

## Casos de uso

- Investigación sobre registro en asesoramiento: el adaptador sirve como instrumento para comparar los turnos generados por el modelo con los de consejeros profesionales y medir desviaciones, tal como plantea el artículo asociado. Es su uso previsto y documentado.
- Evaluación de modelos en salud mental: permite estudiar sistemáticamente cómo un LLM de 9B reproduce (o no) convenciones de la práctica profesional en alemán e inglés, con una receta reproducible y datos de entrenamiento documentados.
- Análisis de sesgos de registro por idioma: al haberse entrenado con datos bilingües emparejados, permite comparar el comportamiento del modelo en alemán frente a inglés sobre el mismo contenido.
- Reproducibilidad de experimentos: el adaptador y la receta (QLoRA, hiperparámetros, partición de datos) están documentados, lo que facilita replicar los resultados del paper en otros backbones de la misma línea.
- Estudio de metodologías de fine-tuning selectivo: el esquema de pérdida solo sobre turnos del consejero es un caso de estudio para investigar cómo el enmascaramiento de la función de pérdida afecta al estilo generado.
- Formación de investigadores: como ejemplo didáctico de adaptadores PEFT aplicados a dominios sensibles, con licencia y limitaciones explícitas que ilustran buenas prácticas de publicación responsable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB para el modelo base de 9B, más el adaptador (407 MB). Con cuantización de 4 bits, en torno a 6-7 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX 3090/4090 o GPUs con 8-12 GB para cuantización 4-bit.
- Cabe en GPU de consumo: sí, en RTX 4090 con bfloat16 y en GPUs de 8-12 GB con cuantización 4-bit.
- Opciones de despliegue: transformers + PEFT (documentado en la model card), vLLM y TGI tras fusionar el adaptador con el base (`merge_and_unload`), llama.cpp/Ollama tras conversión a GGUF. El formato de prompt es texto plano, no la plantilla de chat del base, lo que requiere atención al integrarlo en servidores de inferencia.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisito de acceso: es necesario aceptar la licencia de `utter-project/EuroLLM-9B-Instruct` en Hugging Face para descargar el base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| th-nuernberg/eurollm-9b-instruct-online-counselling | 9B (LoRA sobre EuroLLM-9B-Instruct) | no disponible | de, en | Research-only, no clinical use | Adaptador de investigación para registro de asesoramiento |
| utter-project/EuroLLM-9B-Instruct | 9B | no disponible | 24 lenguas UE | Apache 2.0 | Modelo base instruido de propósito general |
| Adaptadores de la misma línea (otras familias del paper) | variable | no disponible | de, en | Research-only | Mismos datos y receta sobre otros backbones |

La comparación con alternativas comerciales o de propósito general no está disponible en la información proporcionada, ya que no se han publicado métricas de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia estrictamente de investigación: prohíbe cualquier uso frente a personas que buscan ayuda, uso clínico (asesoramiento, psicoterapia, intervención en crisis) y despliegue no supervisado de cualquier tipo.
- No es un modelo clínico: el adaptador no hace ninguna afirmación sobre la calidad o seguridad del consejo generado; está diseñado para medir desviaciones respecto a la práctica profesional, no para practicarla.
- Riesgo de alucinación: como todo LLM, puede generar contenido plausible pero incorrecto; en un dominio de salud mental esto es especialmente crítico.
- Sesgos de los datos: entrenado sobre cuatro corpus de asesoramiento (GEMCo, HOPE, AnnoMI, CounselChat) con sesgos propios de sus contextos, lenguas y poblaciones; las traducciones automáticas pueden introducir artefactos.
- Formato de prompt frágil: el entrenamiento usó texto plano con etiquetas `User:`/`Counsellor:` y una línea de sistema específica por corpus; usar la plantilla de chat del base degradará la calidad.
- Cobertura lingüística limitada a alemán e inglés, aunque el base soporte más lenguas.
- No se distribuyen datos de entrenamiento con el adaptador; la reproducibilidad completa depende de los corpus originales.
- Contexto de entrenamiento de 2.048 tokens: las conversaciones más largas pueden quedar truncadas o degradar la coherencia.
- Prohibición de identificar personas o reconstruir registros desidentificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/th-nuernberg/eurollm-9b-instruct-online-counselling
- Modelo base: https://huggingface.co/utter-project/EuroLLM-9B-Instruct
- Código del proyecto: https://github.com/th-nuernberg/advice-before-understanding
- Licencia del adaptador: https://huggingface.co/th-nuernberg/eurollm-9b-instruct-online-counselling/blob/main/LICENSE
- Licencia Apache 2.0 del base: https://www.apache.org/licenses/LICENSE-2.0
