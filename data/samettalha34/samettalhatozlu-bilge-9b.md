# samettalha34/SametTalhaTozlu-Bilge-9B

## Resumen
SametTalhaTozlu-Bilge-9B es un modelo de lenguaje de 9.031.693.312 parámetros (aproximadamente 9.000 millones) afinado por Samet Talha Tozlu a partir de los pesos base de BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Se trata de un ajuste fino con LoRA orientado a conversación en turco, llamada a herramientas (tool calling/function calling), uso de agentes con MCP y tareas locales sobre ficheros, con soporte de turco (tr) e inglés (en).

El modelo se distribuye en formato MLX de 4 bits para Apple Silicon y en GGUF Q4_K_M para Ollama en Windows, macOS y Linux, y sus pesos completos ocupan 10,6 GB en el repositorio de Hugging Face. Su relevancia actual reside en que cubre un hueco poco poblado: un modelo abierto de ~9B con licencia comunitaria, entrenado específicamente para turco y con énfasis declarado en agentes y herramientas, ejecutable en local en equipos de consumo a 4 bits.

El autor declara explícitamente que es un proyecto independiente y que no cuenta con el respaldo de TÜBİTAK ni de TÜBİTAK BİLGEM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante ni detalles internos en la información disponible) |
| Parámetros totales | 9.031.693.312 (metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (contexto con el que fue probado según el autor) |
| Tipos de cuantización | 4 bits en MLX (carpeta mlx/) y GGUF Q4_K_M para Ollama; pesos base del repositorio en safetensors bfloat16 |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (license "other"), enlace en https://bilge.gov.tr/license |
| Formato de pesos | Safetensors, GGUF, MLX; biblioteca declarada: mlx |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base (tipo exacto de transformer, número de capas, dimensiones ocultas o mecanismos de atención). Lo que sí se indica es que parte de los pesos en bruto (raw weights) de BILGEM-AI/Bilge-9B-base en bfloat16 y que el ajuste se realizó mediante LoRA con rank y alpha 64 aplicado a todas las capas lineales, optimizador AdamW, tasa de aprendizaje máxima de 2e-4, decaimiento coseno, dos rondas y 1.880 pasos. El entrenamiento se llevó a cabo en Google Colab con una A100 de 80 GB.

El conjunto de datos de ajuste consta de 58.295 filas de entrenamiento y 1.929 de validación, con fuentes declaradas como zonay/turkish-instruct-50k, merterbak/Gokada-Instruct-TR, malhajar/gsm8k-tr, tau/commonsense_qa, atasoglu/turkish-tool-calling-10k y nvidia/Nemotron-Agentic-v1; parte del material se generó con Gemma 4 12B. El autor indica que la selección de checkpoints se hizo únicamente con la tasa de acierto sobre validación, con auditoría de fugas de test contra el conjunto de entrenamiento, y que no se usaron salidas de servicios comerciales cerrados como objetivo de entrenamiento. La pérdida de validación evolucionó de 1,7109 a 1,1592 en el paso 1.880. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades
- Generación de texto y conversación multi-turno en turco e inglés.
- Razonamiento aritmético y resolución de problemas (valorado en GSM8K traducido al turco) y sentido común (HellaSwag, PIQA, ARC).
- Llamada a herramientas y funciones: etiquetas específicas de tool calling y function calling, con pruebas propias de llamada a herramientas (KOR60, TR50, BFCL-TR).
- Soporte de flujos de agentes con MCP (Model Context Protocol) y tareas de varios pasos.
- Tareas locales sobre ficheros asistidas por la aplicación complementaria (crear, mover y manipular archivos con confirmación del usuario).
- Redacción y conversión de contenido en turco (correos, resúmenes, traducción de rango limitado).
- No dispone de capacidades de visión ni de audio según la información disponible.
- No se menciona modo de razonamiento explícito ni etiquetas think en la model card.

## Casos de uso
- Asistente conversacional local en turco: despliegue con Ollama (Q4_K_M) o MLX en un Mac para conversaciones de chat en escritorio, aprovechando el ajuste específico en turco y el contexto de 4.096 tokens.
- Automatización de herramientas para agentes: integración en clientes MCP para que el modelo decida qué herramienta invocar en tareas de varios pasos, respaldado por resultados propios del 81,2 en BFCL-TR y 94,0 en TR50.
- Gestión local de ficheros asistida: uso dentro de la aplicación "Türkçe Sohbet Asistanı", con pantalla de confirmación obligatoria antes de crear, mover o borrar archivos.
- Redacción empresarial en turco: generación de correos, avisos y resúmenes monolingües donde el inglés no es necesario y el modelo debe ajustarse al registro idiomático turco.
- Resolución de problemas matemáticos de primaria y secundaria traducidos al turco: el autor reporta un 72,7 en GSM8K-TR, útil para asistencia educativa con verificación humana.
- Investigación y evaluación de modelos abiertos en turco: el modelo sirve como base de referencia (75,8 de media en ARC/GSM8K/HellaSwag/PIQA) para estudios comparativos locales sin salida a la nube.
- Prototipos en Apple Silicon: la carpeta mlx/ (4 bits) permite experimentar en Mac sin GPU dedicada, empleando el chat_template.jinja del repositorio como formato de prompt obligado.

## Benchmarks y rendimiento
Resultados reportados por el autor en bfloat16 y con el mismo código y ajustes para todos los modelos evaluados:

| Modelo | ARC | GSM8K | HellaSwag | PIQA | Media | IFEval |
|---|---:|---:|---:|---:|---:|---:|
| SametTalhaTozlu-Bilge-9B | 75,7 | 72,7 | 77,3 | 77,4 | 75,8 | 52,9 |

El autor indica que la diferencia frente a nueve de los diez derivados de Bilge-9B medidos en las cuatro pruebas es estadísticamente significativa (McNemar exacto bilateral, p < 0,001), y que frente al más cercano (75,4) no lo es (p = 0,34). En IFEval, cuatro modelos obtuvieron puntuaciones superiores.

Pruebas de agente y tareas cotidianas, medidas sobre la versión MLX de 4 bits:

| Test | Este modelo | Qwen3.5-9B | Gemma 4 12B |
|---|---:|---:|---:|
| Fichero, herramienta, escritura, traducción (350 preguntas) | 91,1 | 88,0 | 92,3 |
| KOR60, llamada a herramientas | 93,3 | 85,0 | 88,3 |
| TR50, llamada a herramientas | 94,0 | 92,0 | 88,0 |
| BFCL-TR, llamada a herramientas (250 preguntas) | 81,2 | 77,2 | 78,0 |
| UYGULAMA40, tareas de aplicación | 92,5 | 82,5 | 92,5 |

El propio autor advierte que, salvo BFCL-TR, estas pruebas fueron diseñadas por el proyecto y no constituyen una evaluación independiente. En la prueba de 350 preguntas, la diferencia con Qwen3.5-9B (p = 0,18) y con Gemma 4 12B (p = 0,67) no es estadísticamente concluyente. En la versión GGUF Q4_K_M, el autor reporta unos 92 de acierto en 110 preguntas de herramientas frente al 94 de la versión MLX.

## Requisitos de hardware
- Modelo completo en bfloat16: ~18 GB de VRAM estimados (9.031.693.312 parámetros × 2 bytes, sin contar caché KV); el repositorio completo ocupa 10,6 GB, por lo que la distribución oficial se hace ya cuantizada.
- Cuantización de 4 bits (MLX/GGUF Q4_K_M): aproximadamente 5 a 6 GB de memoria, viable en Mac con Apple Silicon de 16 GB o superior y en GPU de consumo con 8 GB de VRAM o más (RTX 3060 12 GB, RTX 4070, RTX 4090).
- GPU recomendadas para ajuste fino: A100 de 80 GB, la usada por el autor en Colab con LoRA; para inferencia basta una RTX 4090 o una GPU de 12 GB.
- Opciones de despliegue: Ollama con GGUF Q4_K_M y Modelfile; oMLX en Apple Silicon con la carpeta mlx/; el autor no menciona vLLM ni TGI en la información disponible.
- Rendimiento y latencia: no se han publicado cifras de tokens por segundo en la información disponible. El autor advierte que la demo pública puede responder con retardo si los GPUs gratuitos están cargados.
- Compatible con endpoints del Hub (etiqueta endpoints_compatible).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| SametTalhaTozlu-Bilge-9B | ~9B | 4.096 tokens | bilge-community-1.0 | tr, en | Ajuste LoRA sobre Bilge-9B-base; 75,8 media en ARC/GSM8K/HellaSwag/PIQA; GGUF, MLX y safetensors |
| BILGEM-AI/Bilge-9B-base | ~9B | No disponible | Bilge (ver licencia del base) | No disponible | Modelo base oficial de TÜBİTAK BİLGEM sin ajuste de instrucciones |
| Qwen3.5-9B | ~9B | No disponible | No disponible | Multilingüe | Resultados del autor: 88,0 en tarea general, 85,0 KOR60, 77,2 BFCL-TR |
| Gemma 4 12B | ~12B | No disponible | No disponible | Multilingüe | Resultados del autor: 92,3 en tarea general, 88,3 KOR60, 78,0 BFCL-TR |

## Limitaciones y advertencias
- Riesgo elevado de alucinación en temas de religión, historia, política y personas: el autor señala haber observado respuestas memorizadas incorrectas. La aplicación de acompañamiento evita preguntar al modelo por estos temas y muestra citas de Wikipedia, pero el modelo suelto no tiene esa protección.
- Debilidad en traducción y en el seguimiento estricto de formato: 68 sobre 25 preguntas de traducción y 52,9 en IFEval.
- Ventana de contexto limitada a 4.096 tokens en las pruebas del autor; no hay evidencia de extensión a contextos mayores.
- Conocimiento desactualizado: es un modelo de 9B y se distribuye en 4 bits; no conoce eventos recientes.
- El formato de prompt definido en chat_template.jinja es obligatorio; emplear otro formato degrada la precisión.
- No ejecutar operaciones de fichero (escritura, movimiento) sin confirmación explícita del usuario.
- Licencia bilge-community-1.0: incluye obligaciones de atribución ("Built with Bilge"), reglas de denominación y usos prohibidos que el usuario debe leer antes de la descarga en https://bilge.gov.tr/license.
- Proyecto independiente: no es producto oficial de TÜBİTAK ni de TÜBİTAK BİLGEM, y las respuestas no representan la opinión de dichas entidades. Modelo entregado "tal cual", sin garantías, y no sustituye asesoramiento legal, sanitario ni financiero.
- Existe diferencia de precisión entre la versión GGUF Q4_K_M (~92 en 110 preguntas de herramientas) y la versión MLX (~94).
- Disponible solo en turco e inglés; el rendimiento en otros idiomas no está documentado.
- Determinados conjuntos de entrenamiento contienen material generado por Gemma 4 12B, lo que puede trasladar sesgos del modelo generador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/samettalha34/SametTalhaTozlu-Bilge-9B
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Demo en Spaces: https://huggingface.co/spaces/samettalha34/SametTalhaTozlu-Bilge-9B-Demo
- Repositorio de la aplicación y código fuente: https://github.com/samettalhatozlu/SametTalhaTozlu-Bilge-9B
- Sitio del autor: https://samettalhatozlu.github.io/
- Ficheros de atribución citados en la model card: NOTICE.md y TATOEBA_CREDITS.md (en el repositorio del modelo)
