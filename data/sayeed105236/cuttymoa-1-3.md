# sayeed105236/CuttyMOA-1.3

## Resumen

CuttyMOA-1.3 es un ajuste fino por LoRA del modelo Qwen3.8-27B, desarrollado por MD ABU SAYEED dentro del ecosistema CUTEADMOA y publicado bajo la marca DOTPROGRAMMERS. Se presenta como el núcleo de razonamiento de una plataforma que combina un enrutador multi-motor, un playground, una API compatible con OpenAI y herramientas de scraping con extracción mediante IA. El modelo hereda del base una arquitectura densa de 27.356 millones de parámetros con atención híbrida (lineal y completa) y una ventana de contexto nativa de 262.144 tokens.

El ajuste se centra en tres frentes: conversación y razonamiento multi-paso, generación y revisión de código (incluido SQL) y datos de inteligencia de seguridad con clasificación de severidad. A ello se suma el entrenamiento en corpus de tool calling (BFCL, xLAM, Glaive, Hermes) y en pares extraídos de sesiones reales de agentes en producción. La torre de visión del modelo base se conserva, por lo que mantiene capacidad image-text-to-text, aunque el entrenamiento se orientó al texto.

Es relevante ahora por dos motivos. Primero, porque ejemplifica una tendencia habitual en el ecosistema open source: adaptaciones LoRA de un modelo denso grande con contexto muy largo, publicadas junto a una plataforma de servicio propietaria. Segundo, porque su model card documenta de forma inusualmente detallada el procedimiento de entrenamiento (600 pasos, pérdida de 5,33 a 0,73, 2 h 18 m en una RTX PRO 6000 Blackwell), lo que permite evaluar su reproducibilidad con bastante precisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida lineal/completa (base Qwen3.8-27B) |
| Parámetros totales | 27.356.728.560 (~27,36 B) |
| Parámetros activos | No aplica (modelo denso, no MoE pese a la etiqueta de la model card) |
| Longitud de contexto | 262.144 tokens nativos |
| Salida máxima | 8.192 tokens |
| Tipos de cuantización | bf16 (pesos publicados); GGUF Q4_K_M usado en la demo pública; otras cuantizaciones no documentadas |
| Idiomas soportados | Inglés y bengalí declarados; la model card menciona rutas multilingües EN/BN/HI/AR/ZH/JA/KO/FR/DE/ES |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Método de ajuste | LoRA r=64, α=128, dropout 0,05, fusionado en bf16 |
| Módulos objetivo | Atención (q/k/v/o), DeltaNet de atención lineal (in_proj_qkv, in_proj_z, out_proj) y MLP (gate/up/down) |
| Tamaño del repositorio | 56,0 GB |
| Precisión de entrenamiento | bf16 con gradient checkpointing y kernels Triton flash-linear-attention |
| Descargas / likes | 17 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27 B con un esquema de atención híbrido que combina capas de atención lineal basadas en DeltaNet con capas de atención completa. Esa combinación es la que permite sostener una ventana de 262.144 tokens sin el coste cuadrático de una atención completa en todas las capas. El ajuste se aplicó sobre atención, proyecciones DeltaNet y bloques MLP mediante LoRA de rango 64, con α=128 y dropout 0,05, y los adaptadores se fusionaron en pesos bf16 para la publicación.

El entrenamiento consistió en una única época de SFT con 600 pasos de optimizador, tasa de aprendizaje 1,5e-4 con decaimiento coseno y 200 pasos de warmup, batch efectivo de 16 filas (batch 2 × acumulación 8), grad-norm 1,0 y empaquetado de secuencias a 1.024 tokens. Se ejecutó en una NVIDIA RTX PRO 6000 Blackwell de 96 GB en vast.ai durante 2 h 18 m (13,5 s por paso), con pérdida registrada de 5,33 a 0,73. El corpus combina 204 datasets verificados (4,49 M de pares en total, de los que se muestrearon 40.652 filas estratificadas) con 2.337 pares extraídos de sesiones reales de agentes, sobremuestreados ×4 hasta representar cerca del 19 % del corpus. Cada fila incluye una inyección de identidad del sistema para que el modelo se autodenomine correctamente. No se documenta fase de RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso de horizonte largo, con seguimiento de instrucciones y resumen.
- Generación, revisión y depuración de código, incluida consulta SQL; el código es la mayor categoría del corpus.
- Tool calling y function calling, entrenado sobre BFCL, xLAM, Glaive y Hermes.
- Razonamiento agéntico con modos de operación diferenciados en el playground (fast, auto, medium, thinking).
- Comprensión de imagen y vídeo heredada del base Qwen3.8, con torre de visión conservada aunque no sea el foco del ajuste.
- Clasificación de 17 intenciones de ciberseguridad con asignación de severidad, orientada a generación de informes HTML/DOCX.
- Cobertura multilingüe declarada para inglés, bengalí y otras rutas (hindi, árabe, chino, japonés, coreano, francés, alemán, español).
- Extracción de datos y diseño de esquemas JSON/CSV para tareas de scraping.
- Contexto largo para procesar bases de código, contratos o libros completos en un solo prompt.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para proponer parches y revisar diffs, apoyándose en el entrenamiento específico en código y SQL y en su capacidad de tool calling para consultar el estado del repositorio.
- Asistente de atención al cliente multi-turno: con 262.144 tokens de contexto puede mantener el historial completo de una conversación larga y consultar documentación extensa sin truncar, algo útil en soporte técnico especializado.
- Triaje de incidentes de seguridad: clasifica eventos en 17 intenciones con severidad y redacta informes estructurados, lo que encaja en un SOC que necesite primeras valoraciones automatizadas antes de la revisión humana.
- Análisis de contratos y documentación legal: la ventana larga permite cargar un contrato completo o un conjunto de anexos y extraer cláusulas, obligaciones y riesgos en una sola pasada.
- Agente de automatización con herramientas: al haber sido entrenado en corpus de function calling, puede orquestar llamadas a APIs y encadenar pasos en flujos de operaciones o back-office.
- Extracción estructurada para scraping: dado un HTML o un texto extraído, el modelo puede diseñar el esquema JSON o CSV de salida y planificar la extracción, integrándose en motores tipo Selenium.
- Asistencia multilingüe para mercados del sur de Asia: con soporte declarado de inglés y bengalí, resulta adecuado para productos dirigidos a Bangladés y regiones con esas lenguas.
- Procesamiento de bases de código completas: la ventana de 262K permite cargar un repositorio de tamaño medio para responder preguntas de arquitectura o localizar la causa de un fallo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye mediciones de velocidad:

| Despliegue | Tokens/s |
|---|---|
| Demo pública (CPU de laboratorio, llama.cpp Q4_K_M) | 1,8–2,0 |
| Servidor en GPU (bf16, gama RTX) | 25–45 (medido bajo carga cercana al entrenamiento) |
| Hermano pequeño de 4B (estimación local en M4) | 25–55 |

No se aportan cifras de MMLU, HumanEval, GSM8K ni BFCL para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 55 GB solo para pesos, más caché KV; se recomienda un acelerador de 80 GB o superior para contexto largo.
- Cuantización Q4_K_M: los pesos bajan a aproximadamente 15–17 GB, lo que permite ejecución en GPU de consumo de 24 GB, aunque con contexto reducido.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX PRO 6000 Blackwell 96 GB para bf16 con contexto amplio; RTX 4090 o 5090 (24–32 GB) solo con cuantización agresiva y ventanas moderadas.
- Despliegue: transformers con kernels flash-linear-attention para el modo bf16; llama.cpp y Ollama para GGUF; vLLM y TGI no están confirmados para esta arquitectura híbrida en la información disponible.
- Throughput medido: 25–45 tokens/s en GPU bf16 y 1,8–2,0 tokens/s en CPU con Q4_K_M. No se documenta latencia de primer token.
- El contexto completo de 262K exige planificación de memoria: la caché KV crece de forma lineal con la longitud, y las capas de atención completa son las que más presión ejercen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CuttyMOA-1.3 | 27,36 B denso | 262.144 | Apache 2.0 | Hugging Face + API propia | Ajuste LoRA de Qwen3.8-27B, sin benchmarks publicados |
| Qwen3.8-27B (base) | 27 B denso | 262.144 | según el base (no disponible en la información) | Hugging Face | Modelo original; el ajuste hereda su arquitectura y visión |
| CuttyMOA-1.3-Small | ~4 B | no disponible | Apache 2.0 | Hugging Face (incluye GGUF) | Hermano pequeño sobre Qwen3-4B, mismo corpus e identidad |
| CuttyMOA-1.2 | 35 B totales (MoE, A3B) | no disponible | Apache 2.0 | Hugging Face | Versión anterior sobre Qwen3.6-35B-A3B |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No hay benchmarks publicados: no es posible verificar empíricamente la mejora frente al modelo base ni comparar con alternativas.
- La etiqueta "mixture-of-experts" de la model card es incorrecta: el modelo es denso, y la versión MoE corresponde a CuttyMOA-1.2.
- El ajuste LoRA se entrenó solo 600 pasos y una época sobre 40.652 filas; el riesgo de sobreajuste al corpus y a la identidad inyectada es real, y el modelo puede repetir la autopresentación de marca en contextos donde no procede.
- La inyección de identidad en todas las filas de entrenamiento puede sesgar las respuestas hacia la promoción de la plataforma CUTEADMOA.
- Riesgo de alucinación no cuantificado; en dominios regulados (legal, médico, financiero) el corpus incluye datos de esas áreas pero no se documenta su verificación.
- Cobertura multilingüe declarada pero no evaluada: solo inglés y bengalí figuran como idiomas oficiales del modelo; el resto de rutas son menciones de la plataforma.
- Aunque conserva la torre de visión, el entrenamiento se centró en texto, por lo que el rendimiento visual puede haberse degradado respecto al base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.8-27B, no indicada en la información disponible.
- El ecosistema que lo rodea (enrutador, API, playground, aplicaciones) es propietario y externo al repositorio; la ficha solo cubre los pesos.
- El repositorio tiene 17 descargas y 0 likes, sin validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sayeed105236/CuttyMOA-1.3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Hermano pequeño: https://huggingface.co/sayeed105236/CuttyMOA-1.3-Small
- Versión GGUF del hermano: https://huggingface.co/sayeed105236/CuttyMOA-1.3-Small-GGUF
- Plataforma y playground: https://cuteadmoa.site
- Playground directo: https://cuteadmoa.site/#playground
- Perfil del autor: https://www.linkedin.com/in/abu-sayed-6296a1b9
