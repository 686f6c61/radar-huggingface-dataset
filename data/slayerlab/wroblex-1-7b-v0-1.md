# SlayerLab/Wroblex-1.7B-v0.1

## Resumen

Wroblex-1.7B-v0.1 es un checkpoint experimental de ajuste fino supervisado (SFT) en polaco para el dominio legal, desarrollado por SlayerLab (Fabryka AI, Arkadiusz Słota) sobre el modelo base SlayerLab/Wrobel-1.7B-Preview, que a su vez deriva de LiquidAI/LFM3-1.7B-Base. Con 1.728.801.536 parámetros (1,73B), emplea la arquitectura LFM3 de tipo Liquid Foundation Model y está disponible en formato safetensors con código personalizado (custom_code) bajo transformers.

Su relevancia reside en el enfoque de evaluación: el autor mide el rendimiento en el examen oficial de acceso a las profesiones jurídicas de Polonia (Ministerio de Justicia, 26 de septiembre de 2026, 449 preguntas únicas en tres hojas: abogado/asesor legal, notario y alguacil), donde el modelo acierta el 57,5% frente al 50,1% de su base. Es un caso poco habitual de ficha que reporta ganancia estadísticamente significativa (+7,35 pp, IC 95% +2,2 a +12,5, McNemar exacto p = 0,006) en una tarea de opción múltiple, junto con una advertencia explícita de contaminación por incluir preguntas de exámenes de 2017-2025 en el entrenamiento.

El modelo está pensado para investigación y evaluación de SFT en dominio legal polaco, no como asesor jurídico. Su licencia LFM Open License v1.0 restringe el uso comercial a entidades con ingresos anuales inferiores a 10 millones de USD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (Liquid Foundation Model, misma que el base) |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo no documenta GGUF ni otras) |
| Idiomas soportados | pl (principal), en |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | safetensors (repo de 3,5 GB, custom_code) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura LFM3 heredada del base LiquidAI/LFM3-1.7B-Base, sin cambios en código ni en el tokenizador respecto al checkpoint del que parte. El entrenamiento consistió en un ajuste fino supervisado de parámetros completos (full-parameter SFT) sobre SlayerLab/Wrobel-1.7B-Preview, usando la plantilla de chat oficial de LFM3.

El conjunto de entrenamiento incluyó preguntas de los exámenes oficiales de acceso a las profesiones jurídicas de Polonia de 2017 a 2025, publicadas por el Ministerio de Justicia (gov.pl: zestawy pytań testowych). No se documenta el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF o DPO. La innovación destacable no es arquitectónica sino metodológica: la evaluación se realiza por log-verosimilitud de la letra de respuesta promediada sobre tres rotaciones cíclicas del orden de opciones, en fp32, con el mismo código y prompt para todos los modelos y sin recuperación.

## Capacidades

- Generación de texto conversacional en polaco (idioma principal) e inglés.
- Resolución de preguntas de opción múltiple en dominio legal polaco, con mejora medida frente al base en el examen de 2026.
- Razonamiento de sentido común y comprensión lectora evaluados en benchmarks generales (ARC, HellaSwag, PIQA, WinoGrande, WSC273, Social IQa).
- Conocimiento lingüístico del polaco (MultiBLiMP Polish 94,35 de precisión).
- Seguimiento de instrucciones básico mediante plantilla de chat LFM3 (IFEval prompt strict 59,89).
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multimodales (visión, audio): no disponible; el modelo es text-generation.
- Modo de razonamiento explícito (thinking mode): no disponible en la documentación.

## Casos de uso

- Evaluación de SFT en dominio legal polaco: el modelo sirve como referencia reproducible para medir cuánto gana un ajuste fino supervisado sobre LFM3-1.7B-Base en preguntas de examen tipo test, gracias al protocolo de log-verosimilitud con rotaciones y al código idéntico entre modelos.
- Investigación sobre contaminación de benchmarks: al declarar explícitamente que el entrenamiento incluyó preguntas de 2017-2025, es útil para estudiar cómo se comporta la evaluación en conjuntos parcialmente solapados con el entrenamiento.
- Clasificación de preguntas legales de opción múltiple en prototipos de estudio: con 57,5% de acierto en 449 preguntas, puede emplearse como componente de práctica de exámenes en entornos de investigación, siempre que se advierta de que no alcanza el umbral de aprobado real (aproximadamente 66,7%).
- Generación de texto en polaco en entornos con presupuesto de cómputo reducido: con 1,73B de parámetros y pesos safetensors de 3,5 GB, es viable en GPU de consumo para tareas de generación y evaluación offline.
- Base para experimentos de ajuste fino posterior en dominio legal: al ser un checkpoint SFT documentado sobre Wrobel-1.7B-Preview, sirve como punto de partida para comparar estrategias de entrenamiento adicionales con la misma arquitectura LFM3.
- Evaluación de seguimiento de instrucciones en polaco e inglés: permite medir el compromiso entre especialización legal y capacidad general comparando IFEval (59,89) frente a Wrobel-1.7B-SFT (65,62) en el mismo entorno de lm-evaluation-harness.
- Estudio de sesgos de identidad en modelos pequeños: el autor documenta que, preguntado en polaco, el modelo puede afirmar ser GPT-4 o de OpenAI, lo que lo convierte en un caso de análisis de alucinación de identidad.

## Benchmarks y rendimiento

Examen de acceso a profesiones jurídicas de Polonia (26.09.2026), 449 preguntas, log-verosimilitud de la letra de respuesta promediada sobre tres rotaciones, fp32, mismo código y prompt, sin recuperación:

| Modelo | Precisión (449) |
|---|---:|
| Wroblex-1.7B-v0.1 | 57,5% |
| Wrobel-1.7B-Preview | 50,1% |
| Wrobel-1.7B-SFT | 49,2% |
| LFM3-1.7B-Base | 47,4% |

Diferencia frente al base: 258/449 frente a 225/449, +7,35 pp (IC 95% +2,2 a +12,5, McNemar exacto p = 0,006). Umbral de aprobado en el examen real: aproximadamente 66,7%; azar: 33,3%. En un segundo protocolo (completar la frase sin letras de opción) la ganancia no es significativa (+1,6 pp). El autor retiró la cifra de Bielik-11B-v2.3-Instruct por diferencias de tokenización en la letra de respuesta.

Benchmarks generales con lm-evaluation-harness 0.4.13 (0-shot, bf16, ajustes del Post-Training Arena); IFEval con 541 prompts, decodificación greedy y hasta 1024 tokens nuevos:

| Benchmark (métrica) | Wrobel-1.7B-SFT | Wroblex-1.7B-v0.1 |
|---|---:|---:|
| IFEval (prompt strict) | 65,62 | 59,89 |
| ARC-Easy (acc_norm) | 78,37 | 79,67 |
| ARC-Challenge (acc_norm) | 51,37 | 52,47 |
| HellaSwag (acc_norm) | 58,39 | 59,22 |
| PIQA (acc_norm) | 73,23 | 72,14 |
| MathQA (acc_norm) | 41,14 | 41,14 |
| MedMCQA (acc_norm) | 40,59 | 42,58 |
| WinoGrande (acc) | 60,46 | 59,83 |
| Social IQa (acc) | 44,52 | 44,98 |
| WSC273 (acc) | 74,73 | 72,89 |
| LAMBADA OpenAI (acc) | 53,44 | 50,65 |
| BLiMP (acc) | 81,69 | 81,54 |
| MultiBLiMP Polish (acc) | 95,26 | 94,35 |
| WikiText-2 bits-per-byte (menor es mejor) | 0,7141 | 0,7195 |
| WikiText-2 byte perplexity (menor es mejor) | 1,6404 | 1,6467 |

No medidos: EWoK, PubMedQA, GPQA Diamond y el panel de agentes del arena. La columna Wrobel-1.7B-SFT es una remedición del autor en la misma ejecución y difiere ligeramente de los valores publicados en su ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia por tamaño (1,73B de parámetros), en bf16 los pesos ocupan aproximadamente 3,5 GB, por lo que la inferencia requiere del orden de 4-6 GB de VRAM sumando caché KV y overhead; en cuantizaciones de 8 o 4 bits bajaría a rangos aproximados de 2-3 GB y 1-2 GB, aunque el repo no publica pesos cuantizados.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, cabría en GPU de consumo tipo RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPU de datacenter como A100 o H100 sin problema de memoria.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más en bf16/fp16, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: transformers con custom_code (librería declarada); el modelo está marcado como endpoints_compatible. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La evaluación se ejecutó en fp32 con lm-evaluation-harness, sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión examen 2026 (449) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wroblex-1.7B-v0.1 | 1,73B | no disponible | 57,5% | LFM Open License v1.0 | Hugging Face (SlayerLab) |
| Wrobel-1.7B-Preview | 1,73B (base) | no disponible | 50,1% | LFM Open License v1.0 (derivada) | Hugging Face (SlayerLab) |
| Wrobel-1.7B-SFT | 1,73B | no disponible | 49,2% | LFM Open License v1.0 (derivada) | Hugging Face (SlayerLab) |
| LFM3-1.7B-Base | 1,73B | no disponible | 47,4% | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| Bielik-11B-v2.3-Instruct | 11B | no disponible | retirada (tokenización distinta) | no disponible en esta ficha | Hugging Face |

La comparativa directa solo es válida entre modelos LFM3 evaluados con el mismo protocolo; el autor advierte que las cifras no son comparables con números publicados bajo otros protocolos. Para benchmarks generales, la referencia más cercana es Wrobel-1.7B-SFT, con mejor IFEval (65,62 frente a 59,89) y mejor WikiText-2 bits-per-byte (0,7141 frente a 0,7195), mientras Wroblex gana en ARC-Easy, ARC-Challenge, HellaSwag y MedMCQA.

## Limitaciones y advertencias

- Contaminación: el ajuste fino supervisado incluyó preguntas de los exámenes del Ministerio de Justicia de 2017-2025; benchmarks construidos con esos años (por ejemplo, la parte de examen de PolishLawLLM) pueden solaparse con el entrenamiento y no deben usarse para medir el modelo.
- Checkpoint de investigación experimental; no es asesoramiento jurídico. Las leyes cambian, el modelo no tiene acceso a la legislación vigente y puede citar disposiciones obsoletas o incorrectas.
- La mejora solo está confirmada en respuesta de opción múltiple A/B/C; en el protocolo de completar la frase sin letras de opción la ganancia no es significativa (+1,6 pp).
- En textos de evaluación de Wikipedia polaca (117 artículos), bits-per-byte es un 1,92% superior al de un ajuste fino conversacional general del mismo base no publicado (menor es mejor).
- El seguimiento de instrucciones es inferior al de Wrobel-1.7B-SFT (IFEval 59,89 frente a 65,62) y la calidad conversacional no se ha medido.
- Identidad: preguntado en polaco por quién es, el modelo puede afirmar incorrectamente ser GPT-4 o estar hecho por OpenAI.
- Licencia: los pesos son una versión modificada de LiquidAI/LFM3-1.7B-Base (vía SlayerLab/Wrobel-1.7B-Preview) bajo LFM Open License v1.0; según la sección 5, el uso comercial está condicionado a que el usuario o su entidad jurídica no superen el umbral de 10 millones de USD de ingresos anuales, y por encima de ese umbral no está licenciado.
- Longitud de contexto, cuantizaciones disponibles y rendimiento en despliegue no están documentados en la información proporcionada.
- El modelo no ha superado el umbral de aprobado del examen real (57,5% frente a aproximadamente 66,7%) y solo supera al azar (33,3%) en 24,2 puntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Wroblex-1.7B-v0.1
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-1.7B-Preview
- Conjuntos de preguntas del Ministerio de Justicia de Polonia: https://www.gov.pl/web/sprawiedliwosc/zestawy-pytan-testowych
- Post-Training Arena (ajustes de evaluación): https://huggingface.co/spaces/SlayerLab/post-training-arena
- Licencia LFM Open License v1.0: archivo LICENSE en el repositorio del modelo
- Aviso de modificación: archivo MODIFIED.txt en el repositorio del modelo
