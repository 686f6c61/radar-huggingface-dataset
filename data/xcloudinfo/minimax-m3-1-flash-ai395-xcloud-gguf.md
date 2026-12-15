# xCloudinfo/MiniMax-M3.1-Flash-AI395-xCloud-GGUF

## Resumen

MiniMax-M3.1-Flash-AI395-xCloud es una cuantización GGUF del modelo MiniMax-M3.1-Flash, un transformer de mezcla de expertos (MoE) de 428.000 millones de parámetros (348.717.575.328 parámetros en los metadatos del Hub) desarrollado originalmente por MiniMaxAI y adaptado por xCloudinfo (云碩科技). El problema que resuelve es de despliegue: los pesos oficiales ocupan 252 GB y no caben en una única máquina de memoria unificada. La versión de xCloudinfo poda cada capa MoE de 128 a 104 expertos y aplica cuantización de bajo ancho de bits guiada por una matriz de importancia calculada sobre conversaciones en chino tradicional y código, reduciendo el total a 87,96 GB.

El resultado permite cargar el modelo principal, el proyector de visión y la cabeza de borrador (draft head) simultáneamente en los 96 GiB que una AMD Ryzen AI Max+ 395 asigna a su GPU. Es relevante ahora porque demuestra inferencia multimodal de un modelo de escala 400B+ en hardware de consumo/estación de trabajo con memoria unificada (Ryzen AI Max+ 395, NVIDIA DGX Spark GB10), un escenario que hasta hace poco requería GPUs de centro de datos. El pipeline declarado es image-text-to-text, con soporte de chino (zh) y inglés (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); 57 capas de expertos, 3 primeras capas no expertas, 60 capas en total |
| Parametros totales | 348.717.575.328 (metadatos del Hub); el modelo base se describe como 428B |
| Parametros activos | no disponible |
| Longitud de contexto | 16K recomendado en AI 395; 32K en GB10; el modelo base admite más según la model card |
| Tipos de cuantizacion | GGUF IQ2_XXS (matrices down), IQ1_M (gate y up), Q5_K y Q6_K (atención y resto), F32 (routing e índices), BF16 (proyector de visión), Q8_0 (cabeza de borrador) |
| Idiomas soportados | zh (chino tradicional/simplificado), en (inglés) |
| Licencia | minimax-community-license (uso no comercial; comercial con atribución "Built with MiniMax M3.1-Flash" y notificación/permiso de MiniMax según ingresos anuales) |
| Formato de pesos | GGUF (llama.cpp), dividido en dos shards; archivos auxiliares mmproj, draft head e imatrix |

## Arquitectura y entrenamiento

El modelo base MiniMax-M3.1-Flash es un transformer MoE con 57 capas de expertos (128 expertos por capa en el original) y 3 capas iniciales densas. xCloudinfo no entrena el modelo: parte de los pesos oficiales y aplica un pipeline de compresión en cuatro pasos. Primero calcula una matriz de importancia (imatrix) midiendo la activación de cada experto sobre conversaciones multi-turno en chino tradicional y código, usando la plantilla de chat oficial. Después poda cada capa de expertos de 128 a 104, conservando los expertos que cubren el 97,8 % de la activación acumulada. Finalmente cuantiza con una mezcla de IQ2_XXS, IQ1_M, Q5_K y Q6_K, manteniendo routing e índices en F32, y selecciona la receta comparando perplejidad, divergencia KL y una batería propia de 240 preguntas en chino tradicional.

La innovación técnica destacable es la cuantización guiada por importancia combinada con poda de expertos, más el uso de decodificación especulativa mediante una cabeza de borrador (dspark) que se carga junto al modelo. La model card reporta que la cuantización a ~2 bits por peso y la poda de casi un 20 % de expertos introducen una degradación medible frente a los pesos oficiales: perplejidad en posiciones de respuesta del asistente de 77,2 frente a 46,5 del original, KL media de 1,584 y tasa de coincidencia del primer carácter del 51,0 %. También advierte que las etiquetas think del modelo provocan bucles de razonamiento a baja precisión, y recomienda desactivar el modo de pensamiento prefijando la etiqueta de cierre al inicio del turno del asistente.

## Capacidades

- Generación de texto conversacional en chino e inglés con plantilla de chat obligatoria (`--jinja`).
- Razonamiento de múltiples pasos y agentes con llamadas a herramientas (tool calling), con límite de pasos recomendado.
- Capacidad multimodal de imagen a texto mediante el proyector de visión BF16 (1,74 GB); en las pruebas identificó texto y colores de formas en una imagen en 9 segundos.
- Escritura de código y auto-verificación: en el test interno de GB10 completó un CLI desde cero con 12 pruebas propias, todas en verde, en ~35 minutos y 20 llamadas a herramientas.
- Uso de API de plataforma con herramientas de solo lectura: 8/10 en consultas, 4/4 en tareas simuladas de gestión de trabajos de entrenamiento.
- Decodificación especulativa con cabeza de borrador (dspark, Q8_0) para acelerar la generación.
- Modo de pensamiento (etiquetas think) activado por defecto, desaconsejado en esta cuantización por bucles de razonamiento.

## Casos de uso

- Asistente local en chino tradicional sobre estación de trabajo AMD: el modelo cabe completo en 96 GiB de memoria unificada con contexto de 16K, lo que permite desplegar un asistente conversacional privado sin GPU de centro de datos; el rendimiento medido es de 13,6 a 16,1 tokens/s con cabeza de borrador.
- Atención al cliente en chino e inglés: la ventana de 16K y el soporte de conversaciones multi-turno permiten gestionar diálogos con historial extenso; la matriz de importancia se calculó precisamente sobre conversaciones en chino tradicional, lo que favorece este idioma.
- Agente de programación en local: con contexto de 32K en GB10 el modelo completa tareas de escritura de código con auto-test; es adecuado para flujos de agente con herramientas donde la privacidad de los datos es un requisito.
- Análisis de documentos con imágenes: el proyector de visión permite extraer texto y describir contenido visual (formas, colores) en 9 segundos por imagen, útil para digitalización de documentos y verificación visual básica.
- Automatización de tareas administrativas con API: el modelo resolvió 4/4 tareas simuladas de crear, detener y relanzar trabajos de entrenamiento sin ejecutar acciones reales, lo que lo hace apto para asistentes que operan sobre APIs internas con herramientas de solo lectura.
- Investigación y evaluación de cuantizaciones: la ficha incluye receta de cuantización, lista de expertos conservados y matriz de importancia, por lo que sirve como referencia reproducible para estudiar el impacto de la poda de expertos y la cuantización a ~2 bits.
- Prototipado de agentes con límite de pasos: el modelo tiende a repetir llamadas a herramientas cuando no encuentra un dato, por lo que encaja en entornos de prueba donde se puede imponer un límite de pasos y observar el comportamiento antes de pasar a producción.

## Benchmarks y rendimiento

| Prueba | Resultado | Entorno |
|---|---|---|
| Batería propia de 240 preguntas en chino tradicional (respuesta directa) | 177/240 | AI 395 y GB10 (229 de 240 respuestas idénticas entre ambas) |
| Perplejidad en posiciones de respuesta del asistente | 77,2 (oficial: 46,5) | GB10 |
| Divergencia KL media frente a pesos oficiales | 1,584 | GB10 |
| Coincidencia del primer carácter preferido | 51,0 % | GB10 |
| Velocidad de generación | 13,6–16,1 tokens/s (tasa de aceptación del borrador 26 % y 37 %) | AI 395, contexto 32K, con borrador |
| Velocidad de lectura de prompt | 54–73 tokens/s (prompts cortos) | AI 395 |
| Velocidad de generación | mediana 7,1 tokens/s (rango 6,2–8,4) | GB10, `-ngl 48`, contexto 32K |
| Velocidad de lectura de prompt | 97,5 tokens/s | GB10, `-ngl 48`, contexto 32K |
| Tiempo de carga | 61 s | AI 395 |
| Memoria tras carga | 91,6 GiB (contexto 32K, visión y borrador) | AI 395 |
| Test de agente de programación | superado (12 pruebas propias en verde, ~35 min, 20 llamadas) | GB10, contexto 32K |
| Test de consultas con API (10 preguntas, solo lectura) | 8/10 | GB10 |
| Test de gestión de trabajos (4 tareas simuladas) | 4/4 | GB10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son mediciones internas de xCloudinfo sobre su propia batería de 240 preguntas y sus pruebas de agente, no comparables directamente con benchmarks públicos.

## Requisitos de hardware

- VRAM/memoria unificada: ~92 GB para el modelo, proyector de visión y cabeza de borrador con contexto de 32K; 87,96 GB de pesos totales (44,61 GB + 43,34 GB en dos shards) más 1,74 GB de proyector y 2,09 GB de borrador.
- AMD Ryzen AI Max+ 395 (gfx1151): configuración de referencia con 128 GB de memoria unificada y 96 GiB asignados a la GPU; ROCm 7.1.1 y llama.cpp `a96a04da` compilado con HIP. Requiere `GGML_CUDA_CUBLAS_COMPUTE_TYPE=bf16` (el modo por defecto pierde precisión en esta plataforma) y `-lm none` para evitar bloqueos de mapeo SVM.
- NVIDIA DGX Spark (GB10): configuración de referencia con `-ngl 48` y `-lm mmap`; el modelo se reparte entre GPU y memoria del sistema.
- GPU de consumo: no cabe en GPUs de consumo estándar (RTX 4090 con 24 GB, etc.). Solo es viable en plataformas de memoria unificada de gran capacidad como las citadas.
- Despliegue: llama.cpp / llama-server (única ruta documentada, con soporte GGUF, `--jinja`, proyector multimodal `--mmproj` y decodificación especulativa `--spec-type draft-dspark`). No se documentan vLLM, Ollama ni TGI para esta cuantización.
- Latencia y throughput: 13,6–16,1 tokens/s de generación y 54–73 tokens/s de lectura de prompt en AI 395; 7,1 tokens/s de generación y 97,5 tokens/s de lectura en GB10 con `-ngl 48`.
- Límites de contexto por hardware: en AI 395 el contexto de 32K con visión y borrador provoca reinicio de GPU alrededor de 18.400 tokens de prompt; sin borrador y con visión, alrededor de 22.500 tokens. Se recomienda fijar 16K en AI 395 y reservar 32K para GB10 en tareas de agente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M3.1-Flash-AI395-xCloud (esta versión, 104 expertos) | 348,7B (428B base) | 16K en AI 395; 32K en GB10 | 177/240 en batería propia; perplejidad 77,2; 13,6–16,1 tokens/s en AI 395 | minimax-community-license (no comercial; comercial con atribución y notificación) | Hugging Face, GGUF, 92,7 GB |
| MiniMax-M3.1-Flash-xCloud, versión 112 expertos | no disponible (93,95 GB en disco) | no disponible | 178/240 en batería propia; resto de métricas similares | minimax-community-license | no disponible (mencionada en la model card) |
| MiniMax-M3.1-Flash-xCloud, versión 64 GB (72 expertos) | no disponible (69,3 GiB tras carga) | no disponible | 162/240 en batería propia; 14,9–17,3 tokens/s; falla en el test de agente de programación | minimax-community-license | no disponible (mencionada en la model card) |
| MiniMax-M3.1-Flash oficial (BF16) | 428B | no disponible | Perplejidad 46,5 en posiciones de respuesta del asistente; pesos de 252 GB | minimax-community-license | Hugging Face (MiniMaxAI/MiniMax-M3.1-Flash) |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Degradación de calidad: ~2 bits por peso y poda de casi un 20 % de expertos producen una brecha clara frente a los pesos oficiales (perplejidad 77,2 frente a 46,5; KL 1,584; coincidencia del primer carácter 51,0 %).
- Modo de pensamiento problemático: el modelo razona por defecto y a baja precisión entra en bucles; se recomienda desactivarlo prefijando la etiqueta de cierre al inicio del turno del asistente. En la prueba de 100 preguntas, la respuesta directa acertó 81 frente a 60 con pensamiento activado (26 de ellas agotaron el límite de 2.048 tokens sin responder).
- Formato de chat obligatorio: sin plantilla de chat (`--jinja`) el modelo produce texto incoherente incluso en la versión oficial.
- Contexto limitado en AI 395: 16K recomendado; con 32K y ambos complementos (visión y borrador) la GPU se reinicia alrededor de 18.400 tokens de prompt; sin borrador, alrededor de 22.500. Las tareas de agente multi-paso requieren 32K y solo están verificadas en GB10.
- Gestión de errores en herramientas: cuando una herramienta no encuentra un dato, el modelo tiende a repetir llamadas hasta agotar el límite de pasos; es imprescindible fijar un límite de pasos en producción.
- Sesgos e idioma: la matriz de importancia se calculó sobre chino tradicional y código, por lo que el rendimiento en otros idiomas o dominios no está verificado; los idiomas declarados son solo zh y en.
- Licencia: uso no comercial por defecto; el uso comercial exige atribución visible "Built with MiniMax M3.1-Flash" y notificación o autorización de MiniMax según ingresos anuales. Prohibidos usos ilegales, militares, daño a menores, desinformación intencionada y contenido discriminatorio.
- Responsabilidad: xCloudinfo declina responsabilidad sobre las salidas del modelo y su uso posterior.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación; la degradación de perplejidad y KL sugieren mayor riesgo que en los pesos oficiales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xCloudinfo/MiniMax-M3.1-Flash-AI395-xCloud-GGUF
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Perfil del autor: https://hf.co/xCloudinfo
- Licencia (en el repositorio): https://huggingface.co/xCloudinfo/MiniMax-M3.1-Flash-AI395-xCloud-GGUF/blob/main/LICENSE
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
