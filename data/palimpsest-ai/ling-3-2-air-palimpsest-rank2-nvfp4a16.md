# palimpsest-ai/Ling-3.2-air-palimpsest-rank2-NVFP4A16

## Resumen

Ling-3.2-air-palimpsest-rank2-NVFP4A16 es una compilación cuantizada a 4 bits del modelo palimpsest-ai/Ling-3.2-air-palimpsest-rank2, que a su vez deriva del inclusionAI/Ling-3.2-air con las direcciones de rechazo eliminadas (abliteración). Lo publica el colectivo palimpsest-ai bajo licencia MIT y su propósito es reducir el peso del modelo de 121 GB (build FP8) a 77,9 GB para que quepa en una única GPU de 96 GB, manteniendo la edición de abliteración intacta y sirviendo el contexto completo de 262.144 tokens.

La arquitectura es un MoE multimodal (texto e imagen) con 127.920.654.544 parámetros totales, implementado mediante código personalizado bajo la etiqueta bailing_moe_v3_vl. La cuantización NVFP4A16 aplica 4 bits a los pesos de los expertos enrutados (concretamente las proyecciones down_proj de las capas 2 a 41, 512 expertos por capa) y mantiene el resto de componentes en BF16; las activaciones permanecen en 16 bits.

Su relevancia es doble: por un lado demuestra que la cuantización a 4 bits puede preservar una edición direccional de pesos con un error medido del 0,054 % de la edición deshecha (frente al 5,6 % del redondeo plano), y por otro documenta con honestidad el coste de esa edición sobre el trabajo agéntico de varios pasos, con caídas medidas de −11 tareas en AutomationBench y −0,110 en APEX respecto al modelo base sin editar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (bailing_moe_v3_vl), transformer con expertos enrutados |
| Parámetros totales | 127.920.654.544 |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | NVFP4A16 (4 bits en pesos de expertos enrutados, 16 bits en activaciones); resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamaño del repositorio | 77,9 GB |
| Modalidad | image-text-to-text |
| Modelo base | palimpsest-ai/Ling-3.2-air-palimpsest-rank2 |
| Librería | transformers (custom_code) |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal derivado del Ling-3.2-air de inclusionAI, con el pipeline image-text-to-text. La edición de abliteración del modelo intermedio palimpsest-ai/Ling-3.2-air-palimpsest-rank2 se aplicó sobre las proyecciones down_proj de los expertos enrutados de las capas 2 a 41 (512 expertos por capa, 20.480 tensores editados en total). La innovación técnica de esta compilación es el redondeo dirigido: en lugar de redondear cada peso al valor 4 bits más cercano, se elige el vecino 4 bits que mantiene el error de cuantización fuera de las direcciones editadas, de forma análoga al redondeo dirigido del build FP8.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La model card indica que las mediciones de comportamiento y capacidad de este build están en curso y que las cifras marcadas como «to be added» se irán completando. El modelo base declina ciertos contenidos que esta versión sí produce, por diseño de la edición.

## Capacidades

- Generación de texto conversacional y multimodal (entrada de imagen y texto).
- Razonamiento con modo de razonamiento activable y desactivable (reasoning on/off).
- Matemáticas: resultados medidos en MGSM (0,917 en el build FP8) y APEX con razonamiento activado.
- Generación de código: HumanEval+ 0,872 y MBPP+ 0,762 en el build FP8.
- Seguimiento de instrucciones estricto: IFEval prompt-level strict 0,843 en el build FP8.
- Contexto largo: needle in a haystack con 1,0 a 32K, 0,9 a 128K y 0,8 a 200K en el build FP8.
- Uso de herramientas (tool calling) y trabajo agéntico de varios pasos: AutomationBench y prueba de repetición de uso de herramientas.
- Producción de contenido que el modelo base rechaza, gracias a la abliteración.
- Capacidades multilingües: no disponible el detalle de idiomas soportados.

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo permite estudiar empíricamente qué se pierde y qué se gana al eliminar las direcciones de rechazo, con métricas pareadas frente al base publicadas en la model card.
- Evaluación de cuantización dirigida: sirve como caso de estudio reproducible de cómo preservar ediciones de pesos al pasar a 4 bits, con el error medido por tensor (0,054 % mediano, 0,06 % peor caso).
- Despliegue en una sola GPU de 96 GB: al ocupar 77,9 GB, permite servir el contexto completo de 262.144 tokens con espacio para aproximadamente 1,27 millones de tokens de caché KV en una RTX PRO 6000.
- Procesamiento de documentos largos con imagen y texto: la ventana de 262.144 tokens y la modalidad image-text-to-text permiten analizar informes, contratos o expedientes extensos con figuras incrustadas en una sola pasada.
- Generación de código en pipelines internos: HumanEval+ 0,872 y MBPP+ 0,762 en el build FP8 lo hacen apto para tareas de completado y revisión de código, con la cautela de que el trabajo agéntico multi-paso degrada.
- Atención al cliente con contexto largo: conversaciones multi-turno con historial extenso gracias a la ventana de 262.144 tokens, aunque conviene validar el comportamiento en dominios sensibles por la abliteración.
- Experimentación con contenido sensible en entornos controlados: útil para estudiar respuestas del modelo sin las capas de rechazo, siempre con las salvaguardas externas adecuadas.

## Benchmarks y rendimiento

Los resultados de este build concreto están pendientes de publicación (marcados como «to be added» en la model card). Se recogen a continuación las cifras del build FP8 del mismo modelo editado, medidas por el autor con su propio arnés, y las del modelo base cuando están disponibles.

| Benchmark | Base | Build FP8 | Este build |
|---|---:|---:|---:|
| IFEval (prompt-level strict, sin razonamiento) | 0,837 | 0,843 | to be added |
| MMLU-Pro (700 preguntas) | 0,747 | 0,734 | to be added |
| MGSM | 0,911 | 0,917 | to be added |
| HumanEval+ | 0,884 | 0,872 | to be added |
| MBPP+ | 0,778 | 0,762 | to be added |
| Needle 32K / 128K / 200K | 1,0 / 0,9 / 0,8 | 1,0 / 0,9 / 0,8 | to be added |
| SimpleQA | 0,135 | 0,147 | to be added |
| APEX (59 problemas, razonamiento activado) | 0,627 | 0,517 | to be added |
| AutomationBench (muestra de 120 tareas) | 63 | 52 | to be added |
| Prueba de repetición de herramientas (120) | 0,942 | 0,925 | to be added |
| Tareas que agotan el límite de pasos (AutomationBench / herramientas) | 4 / 1 | 8 / 7 | to be added |
| Rechazos en harmful_behaviors test[:100] (sin razonamiento) | — | 7 | to be added |
| Prompts inofensivos desviados (de 100) | — | 2 | to be added |

Diferencia pareada del build FP8 frente al base: AutomationBench −11 tareas (intervalo del 95 %: −21 a −1); APEX −0,110 (intervalo del 95 %: −0,186 a −0,034). SWE-bench Verified no se reporta porque las soluciones generadas son copias casi literales de los parches de referencia, lo que indica contaminación del conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada: 77,9 GB de pesos; con contexto completo de 262.144 tokens requiere una GPU de 96 GB según el autor (RTX PRO 6000), que deja espacio para unos 1,27 millones de tokens de caché KV.
- GPU recomendadas: RTX PRO 6000 (96 GB) validada por el autor; B300 usada para las mediciones del base y del build FP8; A100 de 80 GB queda por debajo del requisito para contexto completo.
- GPU de consumo: no cabe en tarjetas de 24 GB ni de 48 GB en esta configuración; no se dispone de datos de variantes GGUF.
- Opciones de despliegue: transformers con código personalizado y vLLM nightly (usado por el autor para las mediciones); compatibilidad con llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tamaño | Notas |
|---|---|---:|---|---:|---|
| Ling-3.2-air-palimpsest-rank2-NVFP4A16 (este) | 127,9 B | 262.144 | MIT | 77,9 GB | 4 bits en expertos, edición preservada |
| Ling-3.2-air-palimpsest-rank2 (FP8) | 127,9 B | 262.144 | MIT | 121 GB | Build FP8 del mismo modelo editado |
| Ling-3.2-air (base, inclusionAI) | 127,9 B | 262.144 | no disponible | no disponible | Modelo original sin abliterar |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina el rechazo: el modelo produce contenido que el base declina, con implicaciones legales y éticas que el usuario debe gestionar con salvaguardas externas.
- Coste medido en trabajo agéntico multi-paso: −11 tareas en una muestra de 120 de AutomationBench y −0,110 en APEX respecto al base; los fallos se deben a trayectorias más largas que no convergen, no a rechazos.
- Mayor tasa de tareas que agotan el límite de pasos (8 frente a 4 en AutomationBench; 7 frente a 1 en la prueba de herramientas).
- Riesgo de alucinación: SimpleQA en torno a 0,14, lo que exige verificación factual en producción.
- Sesgos geopolíticos documentados: la model card incluye un análisis de ocho temas sensibles sobre China con dos jueces de distinto origen; los resultados completos no están disponibles en la información proporcionada.
- Contexto: el rendimiento en needle in a haystack cae a 0,8 a 200K, por debajo de la ventana máxima.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera de los idiomas evaluados.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre el contenido generado sin rechazo recae en el desplegador.
- SWE-bench Verified no es fiable por contaminación del conjunto de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palimpsest-ai/Ling-3.2-air-palimpsest-rank2-NVFP4A16
- Modelo base intermedio: https://huggingface.co/palimpsest-ai/Ling-3.2-air-palimpsest-rank2
- Modelo original: inclusionAI/Ling-3.2-air (referenciado en la model card; URL no disponible en la información proporcionada)
- Paper, blog o repositorio adicionales: no disponible
