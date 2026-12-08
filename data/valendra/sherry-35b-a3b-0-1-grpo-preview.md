# valendra/sherry-35b-a3b-0.1-grpo-preview

## Resumen

Sherry 35B-A3B 0.1 Preview es un ajuste fino experimental del modelo Qwen3.6-35B-A3B, desarrollado por el usuario valendra, cuyo objetivo central es convertir el esfuerzo de razonamiento en un parámetro explícito de inferencia. En lugar de dejar que la longitud del razonamiento sea una consecuencia accidental de la generación, el modelo expone tres niveles de esfuerzo (low, medium y high) a través de tokens dedicados del tokenizador y de la plantilla de chat, de modo que la aplicación decide cuánto presupuesto de cómputo dedicar a cada petición.

El modelo parte de una arquitectura MoE de 35.106.198.896 parámetros totales con aproximadamente 3.000 millones de parámetros activos por token (la nomenclatura A3B del modelo base), lo que mantiene las características de despliegue de Qwen3.6-35B-A3B. Se entrenó con SFT seguido de GRPO, con recompensas que combinan corrección, estructura de salida y modulación de longitud según el esfuerzo, y se distribuye con pesos fusionados, sin necesidad de adaptadores PEFT en inferencia.

La relevancia actual del modelo reside en su enfoque de control de coste: los modelos de razonamiento tienden a gastar muchos tokens en problemas que no lo requieren, lo que encarece la inferencia y aumenta la latencia. Sherry propone que el llamador elija el presupuesto de razonamiento como parte de la petición, algo especialmente útil en sistemas de producción con mezcla de consultas triviales y complejas. Es un preview experimental, con pocas descargas (34) y sin likes, por lo que debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3.6, tag qwen3_5_moe) |
| Parametros totales | 35.106.198.896 |
| Parametros activos | Aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (evaluado en BF16; el repo solo publica safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados, sin adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) heredado de Qwen3.6-35B-A3B, con 35.106 millones de parámetros totales y unos 3.000 millones activos por token. El ajuste fino se realizó en dos fases: primero SFT y después GRPO (Group Relative Policy Optimization), con una recompensa compuesta que pondera corrección de la respuesta, cumplimiento de la estructura de salida y una modulación de longitud condicionada por el nivel de esfuerzo solicitado. El entrenamiento se apoyó en QLoRA y PEFT, pero los pesos publicados están completamente fusionados, de modo que la inferencia no requiere cargar adaptadores.

La innovación principal es la exposición del esfuerzo de razonamiento como control explícito mediante tokens específicos del tokenizador y la plantilla de chat, con tres niveles (low, medium, high). Según el autor, el objetivo no es que el modelo "piense más", sino que razone de forma más deliberada y controlable, reduciendo el consumo de tokens de finalización en tareas donde no se necesita profundidad. La evaluación se realizó con vLLM 0.29.0 en BF16, temperatura 0,0, top_p 1,0, semilla fija y una generación por problema, con presupuestos de finalización idénticos entre modelo base y ajustado. No se detallan el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento con control explícito de esfuerzo (low, medium, high) mediante tokens del tokenizador y la plantilla de chat.
- Razonamiento matemático, con resultados destacados en MATH-500 y AIME 2025 (este último preliminar).
- Razonamiento científico de nivel posgrado, evaluado en GPQA-Diamond.
- Generación de código, medida con una suite propia de 40 tareas básicas de Python.
- Modo de razonamiento controlable orientado a producción: el nivel de esfuerzo forma parte de la petición de inferencia en lugar de aproximarse con max_tokens o prompting.
- Compatibilidad con endpoints (tag endpoints_compatible) y con la ruta de servicio vLLM empleada en la evaluación.
- Capacidades multimodales declaradas por el pipeline image-text-to-text y el tag del modelo base, aunque la model card no detalla su uso.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento por dificultad en atención al cliente: las consultas simples se atienden con esfuerzo low para minimizar latencia y coste, mientras que las incidencias complejas se escalan a high; el modelo permite este cambio sin modificar el prompt ni el presupuesto de tokens.
- Asistentes de resolución matemática en producción: con un 97,1% de math_verify en MATH-500, puede emplearse en plataformas educativas o de cálculo asistido, reservando high para problemas de competición y low para aritmética básica.
- Evaluación científica automatizada: el 78,3% de exact match en GPQA-Diamond lo hace adecuado para herramientas de verificación de preguntas de nivel posgrado en física, química y biología, con esfuerzo medium como compromiso por defecto.
- Generación de código en pipelines de CI/CD: la suite de 40 tareas básicas de Python con 97,5% de pass@1 sugiere utilidad en tareas de autocompletado y corrección de fragmentos, aunque conviene validar con benchmarks estándar como HumanEval antes de producción.
- Control de coste en plataformas de agentes: al exponer el esfuerzo como parámetro, un orquestador puede asignar presupuesto de razonamiento según el paso del flujo, reduciendo el gasto en pasos triviales y concentrándolo en los críticos.
- Despliegue en infraestructura existente de Qwen3.6-35B-A3B: al conservar la arquitectura MoE 35B-A3B y publicar pesos fusionados, puede sustituir al modelo base en un servidor vLLM sin adaptadores adicionales ni cambios de hardware.
- Experimentación en investigación sobre razonamiento controlable: sirve como base para estudiar cómo afecta el presupuesto de razonamiento a la precisión y al coste, con una interfaz ya integrada en la plantilla de chat.

## Benchmarks y rendimiento

Resultados declarados por el autor, no verificados de forma independiente. Comparación contra Qwen3.6-35B-A3B bajo el mismo arnés (vLLM 0.29.0, BF16, temperatura 0,0, top_p 1,0, semilla fija, una generación por problema, prompts y presupuestos idénticos). Sherry evaluado con reasoning_effort=high.

| Benchmark | Metrica | Qwen3.6-35B-A3B | Sherry | Delta pareado (IC 95%) |
|---|---|---:|---:|---:|
| MATH-500 (500) | math_verify | 88,3% | 97,1% | +9,4 (+4,7 a +14,7) |
| MATH-500 (500) | exact_match | 25,2% | 56,2% | +31,0 (+26,2 a +35,8) |
| GPQA-Diamond (198) | exact_match | 57,1% | 78,3% | +21,2 (+14,1 a +28,3) |
| Suite Python básica (40) | pass@1 | 75,0% | 97,5% | +22,5 (+10,0 a +35,0) |
| AIME 2025 (30) | exact_match | 63,3% | 50,0% | -13,3 (-33,3 a +6,7) |
| AIME 2025 (30) | math_verify (problemas compartidos) | 100% (n=19) | 51,7% (n=29) | -36,8 (-57,9 a -15,8) |

El autor advierte que los resultados de AIME 2025 son preliminares y que la ejecución se repetirá antes de considerarlos representativos. También se registra una recompensa de entrenamiento de 2,2144 en el checkpoint-200 sobre datos internos de matemáticas con esfuerzo variable; se trata de una métrica de entrenamiento, no de una evaluación independiente. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 35.106 millones de parámetros, en BF16 se requieren aproximadamente 70 GB solo para pesos, más caché KV y overhead; en cuantización de 8 bits, unos 35-40 GB; en 4 bits, unos 18-22 GB, estimaciones orientativas no confirmadas por el autor.
- GPU recomendadas: para BF16, A100 80 GB, H100 80 GB o dos GPU de 48 GB en tensor parallel; para cuantizaciones de 8 bits, una A100 40 GB o L40S 48 GB podría ser suficiente.
- Cabe en GPU de consumo: en 4 bits, potencialmente en RTX 4090 (24 GB) o RTX 5090, aunque la caché KV con contextos largos puede exceder la memoria; no confirmado.
- Opciones de despliegue: vLLM 0.29.0 es la ruta validada por el autor; llama.cpp, Ollama y TGI no están confirmados en la información disponible, y la ausencia de GGUF en el repo limita el uso directo en llama.cpp sin conversión.
- Latencia y throughput: no disponible. El autor afirma que el consumo de tokens de finalización en GPQA-Diamond es sustancialmente menor que el del modelo base, lo que debería traducirse en menor latencia y mayor throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sherry 35B-A3B 0.1 Preview | 35,1B totales / ~3B activos | no disponible | MATH-500 97,1% (math_verify); GPQA-Diamond 78,3% | Apache 2.0 | Hugging Face (34 descargas) |
| Qwen3.6-35B-A3B (base) | 35,1B totales / ~3B activos | no disponible | MATH-500 88,3%; GPQA-Diamond 57,1% | Apache 2.0 | Hugging Face, ampliamente disponible |
| Alternativas de razonamiento de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el modelo base, del que Sherry hereda arquitectura y licencia. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo en estado preview experimental, con 34 descargas y 0 likes; no ha pasado validación independiente.
- Los benchmarks son declarados por el autor y no están verificados; los resultados de AIME 2025 son explícitamente preliminares y muestran un retroceso frente al modelo base (-13,3 puntos en exact_match).
- El propio autor reconoce inconsistencias en la ejecución de AIME 2025 que obligan a repetir la evaluación.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de veracidad ni de calibración.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se confirma el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Longitud de contexto: no disponible; conviene verificar la del modelo base antes de desplegar con contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero al ser un ajuste fino de Qwen3.6-35B-A3B conviene revisar también las condiciones del modelo base.
- La interfaz de esfuerzo depende de tokens específicos del tokenizador y de la plantilla de chat; un uso incorrecto de la plantilla puede anular el control de esfuerzo.
- No se publican pesos en GGUF ni cuantizaciones listas para usar, lo que limita el despliegue en entornos de consumo sin conversión previa.
- El rendimiento en código solo se ha medido en una suite propia de 40 tareas básicas, no en benchmarks estándar como HumanEval.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/valendra/sherry-35b-a3b-0.1-grpo-preview
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de entrenamiento del autor: https://qdiv0.com/en/blog/sherry-reasoning-effort
- Imagen del proyecto: https://huggingface.co/valendra/sherry-35b-a3b-0.1-preview/resolve/main/image.png
