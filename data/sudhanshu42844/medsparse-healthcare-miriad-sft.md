# sudhanshu42844/medsparse-healthcare-miriad-sft

## Resumen

MedSparse Healthcare — MIRIAD Full-Parameter SFT es un modelo de lenguaje de tipo Mixture-of-Experts disperso (sparse MoE) de 38.779.008 parámetros, desarrollado por el usuario sudhanshu42844 como parte del proyecto AI Lab — MedSparse Healthcare. No se trata de un checkpoint oficial de Mistral o Mixtral, sino de una arquitectura propia inspirada en Mixtral, entrenada desde cero sobre texto de dominio sanitario y posteriormente ajustada con supervisión completa (full-parameter SFT) sobre el conjunto de datos médico MIRIAD 5.8M.

El modelo se presenta como un ejercicio de investigación: demuestra que es posible preentrenar y ajustar un MoE disperso completo en una única GPU de consumo. Su linaje incluye un preentrenamiento desde inicialización aleatoria, un primer SFT médico sobre FreedomIntelligence/medical-o1-reasoning-SFT y este segundo SFT completo sobre MIRIAD, donde se actualizan todos los pesos con un optimizador AdamW nuevo.

Es relevante ahora por su carácter didáctico y reproducible, no por su calidad clínica: el propio autor lo etiqueta como "research only" y advierte que su corrección y seguridad médicas no están establecidas. Con 4 capas, tamaño oculto de 384 y ventana de 2.048 posiciones configuradas (entrenado a 192 tokens), es un modelo de juguete para estudiar arquitecturas MoE y pipelines de ajuste supervisado, no para producción sanitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts disperso (inspirado en Mixtral), no oficial de Mistral/Mixtral |
| Parametros totales | 38.779.008 |
| Parametros activos | 4 expertos por bloque con enrutamiento top-2 (no se especifica el recuento exacto de parámetros activos) |
| Longitud de contexto | 2.048 posiciones configuradas; entrenado a 192 tokens, entradas más largas no probadas |
| Tipos de cuantizacion | no disponible (pesos en safetensors, entrenamiento en FP32) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch; no es un checkpoint AutoModelForCausalLM de Transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE disperso con 4 capas, tamaño oculto de 384, 6 cabezas de consulta y 2 cabezas KV (grouped-query attention), 4 expertos por bloque con enrutamiento top-2, tamaño intermedio de experto de 768 y vocabulario de 30.001 tokens. No es compatible con la carga estándar de Transformers; requiere el código propio del repositorio (load_model.py).

El entrenamiento consta de tres etapas: preentrenamiento desde cero sobre texto sanitario, SFT médico sobre FreedomIntelligence/medical-o1-reasoning-SFT y este SFT de parámetros completos sobre MIRIAD 5.8M (5.821.948 pares pregunta-respuesta). Se usó pérdida de entropía cruzada solo sobre la respuesta (prompt enmascarado) más una pérdida de equilibrio de carga MoE, longitud de secuencia de 192 tokens, batch 1 con acumulación de gradiente 4, AdamW con lr 2e-05, weight decay 0.01 y 100 pasos de warmup, en precisión FP32. El checkpoint corresponde al de menor pérdida de validación (2,1897 de entropía cruzada sobre 64 ejemplos retenidos) tras 1.507.000 pasos de optimizador y 6.031.000 ejemplos procesados.

El autor advierte que la cobertura de datos no está verificada: el lector en streaming con skip() no se alineó con el flujo barajado, por lo que algunas filas se entrenaron más de una vez y otras podrían no haberse visto nunca. El filtro de retención a nivel de artículo (2,0 % de papers, semilla 42) sí se aplicó a todas las filas. El 6,6 % de las respuestas de entrenamiento (398.337) se truncaron para caber en 192 tokens.

## Capacidades

- Generación de texto en inglés con formato de prompt específico (### System / ### User / ### Assistant).
- Respuestas a preguntas médicas de carácter educativo, con estilo conversacional y cierta tendencia a reconocer incertidumbre.
- Razonamiento básico de dominio sanitario, limitado por el tamaño del modelo y la ventana de 192 tokens de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión ni audio.
- No es un checkpoint AutoModelForCausalLM; requiere el script de carga propio del proyecto.

## Casos de uso

- Investigación sobre arquitecturas MoE dispersas: sirve para estudiar enrutamiento top-2, pérdida de equilibrio de carga y comportamiento de expertos en un modelo pequeño y reproducible en una sola GPU de consumo.
- Reproducción de pipelines de SFT completo: el repositorio y el script de entrenamiento permiten replicar el flujo preentrenamiento → SFT médico → SFT sobre MIRIAD con fines docentes.
- Experimentos de ajuste con datos médicos: útil para comparar estrategias de enmascarado de prompt, truncado a 192 tokens y filtrado por artículo en conjuntos como MIRIAD.
- Generación de borradores educativos de baja fidelidad: puede producir respuestas fluidas sobre conceptos médicos básicos, siempre sujetas a revisión humana y nunca para decisiones clínicas.
- Pruebas de evaluación de alucinación: su tasa de error documentada (7 de 15 respuestas incorrectas en la muestra informal) lo convierte en un caso de estudio para medir fluidez frente a corrección factual.
- Docencia sobre limitaciones de modelos pequeños: ilustra por qué un modelo de 38,8M de parámetros no es apto para triaje, dosificación ni diagnóstico, y sirve para formar criterio sobre cuándo escalar a modelos mayores.
- Base para experimentos de destilación o comparación: puede usarse como línea base de bajo coste frente a modelos médicos de mayor tamaño en tareas de solapamiento léxico.

## Benchmarks y rendimiento

| Modelo | Perplejidad sobre respuestas de referencia (menor es mejor) | F1 de solapamiento de palabras (mayor es mejor) |
|---|---|---|
| MedSparse (MIRIAD SFT) | 9,50 | 0,346 |
| Antes de MIRIAD (etapa 2) | 383,49 | 0,185 |

Evaluación sobre 15 preguntas de 15 artículos retenidos distintos, decodificación greedy con penalización de repetición 1,2. La perplejidad se mide sobre las respuestas de referencia de MIRIAD y el solapamiento de palabras es una métrica léxica aproximada, no una medida de corrección médica. Son comprobaciones de desarrollo, no un benchmark clínico. En la lectura informal de las 15 respuestas, aproximadamente 3 fueron correctas o mayoritariamente correctas, 5 fueron pertinentes pero vagas o incompletas y 7 fueron erróneas (confusión de "stroke rate" con ictus, invención de tratamientos cardíacos para metilnicotinato, descripción errónea de isoxsuprina, ubicación de Irán en el Magreb, repetición de una palabra en lugar de una lista).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 38,8M de parámetros en FP32 los pesos ocupan aproximadamente 155 MB, y en FP16 unos 78 MB, más el estado del tokenizador y activaciones.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) es suficiente; también cabe en CPU.
- Cabe en GPU de consumo: sí, holgadamente, en cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa, ya que no es un checkpoint AutoModelForCausalLM; requiere el script load_model.py del repositorio y PyTorch más safetensors y tokenizers.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MedSparse Healthcare — MIRIAD SFT | 38,8M | 2.048 configurados (192 entrenados) | Apache 2.0 | Hugging Face (118 descargas) | MoE disperso propio, solo inglés, no compatible con Transformers estándar |
| Modelos médicos de mayor tamaño (p. ej. Meditron, BioMistral) | Miles de millones | Miles de tokens | Varía (a menudo restrictiva) | Hugging Face | No comparables en escala ni en evaluación; requieren hardware muy superior |
| Modelos base pequeños tipo GPT-2 small | 124M | 1.024 | MIT / Apache | Hugging Face | Arquitectura densa estándar, compatible con Transformers, no especializado en medicina |

No se dispone de comparaciones directas publicadas con alternativas de la misma categoría (MoE médico de ~40M de parámetros); la comparativa anterior es orientativa y basada en características generales, no en resultados de benchmarks comunes.

## Limitaciones y advertencias

- Modelo muy pequeño (38,8M de parámetros): se esperan errores factuales, omisiones y alucinaciones confiadas.
- Entrenado con ventanas de 192 tokens y respuestas truncadas, por lo que las salidas tienden a ser cortas.
- Las respuestas de MIRIAD fueron generadas por modelos de lenguaje a partir de artículos de investigación y pueden contener errores propios.
- No se ha realizado ninguna evaluación de seguridad clínica, equidad, robustez, privacidad ni seguridad de medicación.
- Uso exclusivamente de investigación: no apto para diagnóstico, tratamiento, triaje, dosificación ni ninguna decisión sobre una persona real.
- Solo inglés; sin capacidades multilingües documentadas.
- La cobertura completa de MIRIAD no está verificada y algunas filas podrían no haberse entrenado nunca.
- No es un checkpoint AutoModelForCausalLM: las herramientas estándar de Transformers, vLLM o llama.cpp no lo cargan directamente.
- Licencia Apache 2.0 para pesos y código, pero los datos de entrenamiento (MIRIAD) tienen sus propias condiciones de atribución que deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sudhanshu42844/medsparse-healthcare-miriad-sft
- Modelo base (etapa 2): https://huggingface.co/sudhanshu42844/medsparse-healthcare-medical-sft
- Dataset MIRIAD: https://huggingface.co/datasets/miriad/miriad-5.8M
- Paper de MIRIAD: https://arxiv.org/abs/2506.06091
- Proyecto AI Lab — MedSparse Healthcare: https://su394611-del.github.io/MedSparse-Healthcare-LLM-From-Scratch/
- Código fuente: https://github.com/su394611-del/MedSparse-Healthcare-LLM-From-Scratch
