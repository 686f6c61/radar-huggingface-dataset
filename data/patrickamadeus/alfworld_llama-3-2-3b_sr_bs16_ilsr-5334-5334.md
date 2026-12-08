# patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16_ILSR.5334.5334

## Resumen

alfworld_Llama-3.2-3B_SR_bs16_ILSR.5334.5334 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus sobre el conjunto de datos osunlp/early-experience, en su variante ALFWorld. El objetivo no es un modelo de propósito general, sino un agente especializado en resolución de tareas domésticas de tipo TextWorld: el modelo recibe descripciones textuales de habitaciones y debe emitir comandos de acción válidos para completar objetivos del tipo "coloca el libro en la estantería". Es, por tanto, un artefacto de investigación reproducible más que un modelo listo para producción.

La relevancia de esta ficha es doble. Por un lado, documenta un punto de referencia concreto en la línea del trabajo "Early Experience" (auto-reflexión como datos de entrenamiento), con cifras publicadas de tasa de éxito en los splits valid_seen y valid_unseen de ALFWorld. Por otro, muestra un patrón de nomenclatura muy detallado (`benchmark_modelo_ARM_bs_batch_LABEL.step.steps`) que permite reconstruir exactamente el régimen de entrenamiento a partir del nombre del repositorio.

Arquitectura y tamaño heredados de Llama 3.2 3B Instruct: transformer decoder-only denso de 3.212.749.824 parámetros, contexto nativo de 128.000 tokens en la familia Llama 3.2 (el entrenamiento de este ajuste se hizo con longitud máxima de 4.096 tokens). Licencia Llama 3.2, pesos en safetensors y un tamaño de repositorio de 12,9 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parámetros totales | 3.212.749.824 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens nativos en Llama 3.2 3B Instruct; 4.096 tokens de longitud máxima durante el ajuste |
| Tipos de cuantización | no disponible en la model card (los pesos base Llama 3.2 admiten cuantización estándar: 8-bit, 4-bit, GGUF) |
| Idiomas soportados | no disponible (heredados del modelo base, predominantemente inglés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.212 millones de parámetros, y se somete a un ajuste fino completo (no LoRA, no QLoRA) con LlamaFactory en modalidad SFT. La configuración declarada es: learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El nombre del repositorio codifica el régimen de entrenamiento. El bloque `ILSR.5334.5334` indica que la etapa 1 combina filas de experto y filas de reflexión liberadas, mezcladas y barajadas: 21.335 filas de experto más 21.331 filas de reflexión, total 42.666 filas, con batch efectivo de 16 filas por paso. El paso 5.334 sobre 5.334 corresponde a 2,00 épocas sobre ese conjunto. El ARM `SR` significa self-reflection según la taxonomía del trabajo Early Experience. No hay etapas posteriores registradas en el nombre, por lo que los pesos publicados son el resultado final de esa única etapa. Los datos proceden de osunlp/early-experience (subdirectorio alfworld/) y se usan sin modificar.

## Capacidades

- Generación de texto y razonamiento de instrucciones heredados de Llama 3.2 3B Instruct.
- Ejecución de tareas de agente textual en entornos tipo ALFWorld: interpretar observaciones de habitación y emitir acciones válidas (ir a, coger, abrir, colocar, examinar, etc.).
- Razonamiento multi-paso dentro de un episodio: el modelo opera en horizontes de hasta 50 pasos según la configuración de evaluación reportada.
- Auto-reflexión como estrategia aprendida: el ajuste incorpora filas de reflexión, de modo que el modelo ha visto trayectorias con anotaciones de autorevisión.
- Seguimiento de instrucciones en formato de diálogo (chat) heredado del modelo base.
- Capacidades multilingües: no documentadas para este ajuste concreto; el modelo base tiene cobertura multilingüe limitada y predominantemente inglesa.
- Tool calling / function calling: no documentado en la model card; el modelo base lo soporta de forma parcial, pero este ajuste no lo declara.
- Visión y audio: no soportados (modelo puramente textual).

## Casos de uso

- Investigación en agentes textuales: reproducir el punto de referencia de Early Experience en ALFWorld con un checkpoint concreto y comparar tasas de éxito frente a la imitación pura y el world modeling implícito.
- Evaluación de estrategias de auto-reflexión: usar este checkpoint como brazo "SR" en un estudio controlado sobre si las filas de reflexión mejoran la generalización a juegos no vistos (valid_unseen).
- Generación de trayectorias sintéticas para entornos domésticos: el modelo puede producir secuencias de acciones plausibles que sirvan como datos de aumento para entrenar otros agentes o para poblar simuladores.
- Prototipado de asistentes de planificación de tareas en dominios cerrados: dado un objetivo y un estado textual, el modelo propone el siguiente comando, útil para validar pipelines de agente antes de invertir en modelos mayores.
- Docencia y demostraciones: un modelo de 3B parámetros que cabe en una GPU de consumo permite mostrar en clase cómo se comporta un agente entrenado por SFT frente a uno con reflexión.
- Análisis de robustez a la distribución: comparar el rendimiento en valid_seen (83,3 %) frente a valid_unseen (74,9 %) para estudiar la brecha de generalización inducida por el ajuste.
- Base para ajustes posteriores: al ser un fine-tune completo sobre Llama 3.2 3B Instruct, sirve como punto de partida para nuevas etapas de SFT o RL en dominios de agentes.

## Benchmarks y rendimiento

Tasa de éxito (%) en ALFWorld, 3 episodios por juego, temperatura 0,4, top_p 1,0, 50 pasos, media sobre juegos con intervalo de confianza del 95 %:

| Split | Media de 3 muestras | Primera muestra |
|---|---|---|
| valid_seen (140 juegos) | 83,3 (78,1-88,1) | 83,6 (77,1-89,3) |
| valid_unseen (134 juegos) | 74,9 (69,7-79,9) | 76,1 (68,7-82,8) |

Referencia del paper (Early Experience, tabla 4, Llama-3.2-3B, ALFWorld): imitación 78,1; world modeling implícito 83,6; self-reflection 85,9. El checkpoint publicado se sitúa en la media de 3 muestras en 83,3 en valid_seen, por debajo del 85,9 reportado para self-reflection en el paper, lo que sugiere variabilidad entre ejecuciones o diferencias en la configuración de evaluación.

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general para este ajuste concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 8-10 GB para secuencias cortas y bastante más con contexto largo.
- Cuantización 8-bit: alrededor de 3,5-4 GB de pesos; cuantización 4-bit: alrededor de 2-2,5 GB de pesos, lo que permite ejecución en GPUs de consumo con 6-8 GB.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación a gran escala con contexto largo; RTX 4090, RTX 3090, RTX 4080 para inferencia en bf16 con secuencias moderadas; RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantización 4/8-bit.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores con cuantización; en bf16 completo, a partir de 8 GB de VRAM para secuencias cortas.
- Opciones de despliegue: vLLM y TGI para serving en bf16; llama.cpp y Ollama para cuantización GGUF; Transformers con bitsandbytes para 4/8-bit.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia cualitativa, un modelo denso de 3B en una RTX 4090 en bf16 suele generar decenas de tokens por segundo, pero no hay medición publicada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ALFWorld (valid_seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SR (este) | 3,21 B | 128k nativo / 4k entrenamiento | 83,3 (media de 3) | llama3.2 | Hugging Face, 42 descargas |
| Llama-3.2-3B-Instruct (base, sin ajuste ALFWorld) | 3,21 B | 128k | no disponible para ALFWorld sin ajuste | llama3.2 | Hugging Face, ampliamente disponible |
| Referencia Early Experience, self-reflection (paper) | 3,21 B | 4k entrenamiento | 85,9 | según paper | pesos no necesariamente publicados |
| Referencia Early Experience, imitación (paper) | 3,21 B | 4k entrenamiento | 78,1 | según paper | pesos no necesariamente publicados |

La comparación más directa es contra las variantes del propio paper: este checkpoint se acerca al brazo de self-reflection (85,9) pero no lo iguala en la media de 3 muestras, y supera claramente al de imitación pura (78,1). No se dispone de comparación con otros modelos de agentes ALFWorld en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está entrenado exclusivamente en ALFWorld; su comportamiento fuera de ese dominio no está caracterizado y probablemente degrade las capacidades generales del modelo base.
- Sesgos: no documentados en la model card; hereda los sesgos de Llama 3.2 3B Instruct y de los datos de osunlp/early-experience, no auditados aquí.
- Riesgo de alucinación: en tareas de agente, el modelo puede emitir acciones no válidas para el entorno o inventar objetos y ubicaciones; la tasa de éxito reportada (74,9 % en valid_unseen) implica que aproximadamente uno de cada cuatro episodios falla.
- Brecha seen/unseen: la diferencia de 8,4 puntos entre valid_seen y valid_unseen indica menor robustez ante distribuciones no vistas.
- Limitación de contexto en entrenamiento: aunque el modelo base soporta 128k tokens, el ajuste se hizo con 4.096 tokens, por lo que el comportamiento con contextos muy largos no está garantizado.
- Idiomas: no hay evidencia de que las capacidades de agente se mantengan fuera del inglés; el conjunto ALFWorld es en inglés.
- Licencia: Llama 3.2 impone restricciones de uso comercial (política de uso aceptable, obligaciones de atribución y límite de 700 millones de usuarios mensuales para licenciatarios que no sean Meta); revisar antes de cualquier despliegue productivo.
- Madurez: 42 descargas y 0 likes; es un artefacto de investigación sin mantenimiento ni soporte documentado.
- Sin pipeline declarado ni idiomas declarados en los metadatos de Hugging Face, lo que complica la integración automática en herramientas que dependan de esos campos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16_ILSR.5334.5334
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper de referencia (Early Experience): no disponible como enlace directo en la información proporcionada
- Repositorio LlamaFactory: no disponible como enlace directo en la información proporcionada
- Benchmark ALFWorld: no disponible como enlace directo en la información proporcionada
