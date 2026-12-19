# sayeed105236/CuttyMOA-1.0

## Resumen

CuttyMOA-1.0 Pro (24K) es un modelo de lenguaje de 14.770 millones de parámetros, de arquitectura densa Qwen2, desarrollado por sayeed105236 (Md Abu Sayeed) como parte de la plataforma CUTEADMOA. Se obtiene mediante ajuste fino supervisado de Qwen2.5-14B-Instruct con dos fases independientes de QLoRA de 4 bits (r=128, α=256): una primera fase de unas 4.000 iteraciones en HuggingFace Spaces y una segunda de unas 20.000 en RunPod, combinadas después mediante un merge TIES (Trim, Elect Sign, Merge) de los deltas de ambos adaptadores. El resultado es un modelo denso de 14B con 32.768 tokens de contexto.

El modelo está orientado a chat general, generación de código, ciberseguridad (17 intenciones de seguridad declaradas), uso de herramientas y conocimiento de dominio aumentado por RAG, con soporte para diez idiomas (inglés, bengalí, hindi, árabe, chino, japonés, coreano, francés, alemán y español). Se distribuye únicamente en formato GGUF cuantizado Q4_K_M (4,87 bits por peso, 8,99 GB), lo que permite inferencia en CPU o en GPU de consumo.

Su relevancia radica en ser un ejemplo de ajuste fino autoentrenado de bajo coste con fusión de adaptadores, publicado bajo licencia Apache 2.0 y acompañado de un artículo en una revista revisada por pares. No obstante, el autor advierte explícitamente de que el entrenamiento cubre aproximadamente 50 millones de tokens y que el modelo está pensado como motor especializado dentro de la flota Mixture-of-Agents CUTEADMOA, no como sustituto de modelos frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen2 (48 capas, dimensión oculta 5120) |
| Parametros totales | 14.770.033.664 (14,77B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | Q4_K_M (4,87 BPW); no se publican otras cuantizaciones |
| Idiomas soportados | en, bn, hi, ar, zh, ja, ko, fr, de, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `cuttymoa-1.0-pro-Q4_K_M.gguf` de 8,99 GB; también `cuttymoa-1.0-Q4_K_M.gguf` de la fase 1 de 4K, heredado) |

Datos adicionales: el repositorio ocupa 33,7 GB; el pipeline declarado es text-generation; el modelo base es Qwen2.5-14B-Instruct.

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia Qwen2, verificado por los metadatos del GGUF: 48 capas, tamaño oculto 5120 y ventana de contexto de 32.768 tokens. El ajuste se realizó con QLoRA en precisión 4 bits nf4, con rango r=128 y α=256, en dos fases independientes: la fase 1 (~4.000 pasos) sobre una GPU L40S de 48 GB en HuggingFace Spaces y la fase 2 (~20.000 pasos) sobre una A40 de 48 GB en RunPod. La segunda fase fue un entrenamiento desde cero, no una continuación de la primera, de modo que ambos adaptadores recorrieron trayectorias de aprendizaje independientes sobre la misma base.

La combinación se hizo con TIES merge (resolución de signos y combinación de magnitudes de los deltas), que en los casos en que ambos adaptadores modificaron un peso en direcciones opuestas conserva el delta de mayor magnitud para evitar interferencia destructiva. El autor indica que el conjunto de datos de entrenamiento comprende 204 conjuntos verificados en 24 categorías (núcleo LLM, código, seguridad, Q&A, multilingüe, razonamiento y matemáticas, agentes y herramientas, finanzas, medicina, legal, RAG, empresa, imagen, vídeo, audio, presentaciones, ciencia, sentimiento, diálogo, documentos y PDF, noticias, SQL, sistemas de diálogo y traducción), con un corpus RAG de 857.000 pares de dominio capturados del uso de la plataforma CUTEADMOA y 2.323 sesiones históricas registradas. El inventario completo de datos (77,7 GB) no es descargable públicamente. El volumen efectivo de entrenamiento se cifra en unos 50 millones de tokens. No se mencionan RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto y seguimiento de instrucciones en conversación general.
- Generación de código en Python, JavaScript, SQL y shell.
- Ciberseguridad: análisis de vulnerabilidades, auditoría de código y threat intelligence, con 17 intenciones de seguridad declaradas.
- Multilingüismo en diez idiomas: inglés, bengalí, hindi, árabe, chino, japonés, coreano, francés, alemán y español.
- Uso de herramientas y comportamiento agéntico (el autor lo declara como capacidad, sin detallar el formato de tool calling).
- Conocimiento de dominio aumentado por RAG, derivado de un corpus propio de 857.000 pares.
- Integración como motor especializado dentro de una flota Mixture-of-Agents (CUTEADMOA-5.6, identificador `cuttymoa_pro`).
- No se declaran capacidades de visión, audio, modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Auditoría de código en pipelines de CI/CD: el modelo puede recibir fragmentos de código y señalar vulnerabilidades o malas prácticas, aprovechando su entrenamiento en las 17 intenciones de seguridad y su ventana de 32K tokens para analizar archivos completos o varios módulos en una sola pasada.
- Asistente de ciberseguridad para analistas SOC: generación de resúmenes de alertas, explicación de hallazgos de escaneo y redacción de recomendaciones de mitigación, tarea para la que el modelo está específicamente ajustado y que puede desplegarse en local con llama-server sin enviar datos sensibles a terceros.
- Generación y revisión de SQL: el conjunto de entrenamiento incluye una categoría dedicada a SQL, por lo que el modelo puede traducir preguntas en lenguaje natural a consultas y revisar esquemas dentro del contexto de 32K.
- Atención al cliente multilingüe: al cubrir diez idiomas con un único modelo cuantizado de 8,99 GB, resulta viable atender conversaciones en bengalí, hindi, árabe o español desde una única instancia en CPU o GPU de consumo.
- Motor de una arquitectura Mixture-of-Agents: el autor lo diseña como pieza especializada de la flota CUTEADMOA, donde responde con el identificador `cuttymoa_pro` junto a otros modelos y aporta su conocimiento de dominio y seguridad a la respuesta agregada.
- Preguntas y respuestas sobre documentación interna con RAG: su corpus de 857.000 pares de dominio y las categorías de documentos/PDF y empresa lo hacen adecuado para asistencia documental en entornos con recuperación aumentada.
- Prototipado en entornos sin GPU: la cuantización Q4_K_M permite ejecutar el modelo en un VPS de 12 núcleos con unos 30-50 tokens por segundo, suficiente para pruebas de concepto y despliegues de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento declarado es la velocidad de inferencia en el despliegue del autor: aproximadamente 30-50 tokens por segundo en CPU sobre un VPS de 12 núcleos, con llama-server en el puerto 5401 y contexto de 32K.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 8,99 GB; con la caché KV para 32.768 tokens hay que prever margen adicional, por lo que se recomienda un mínimo de 12 GB de VRAM para contexto completo y alrededor de 10 GB para contextos más cortos.
- GPU recomendadas: L40S (48 GB) y A40 (48 GB) fueron las usadas en el entrenamiento; para inferencia son suficientes tarjetas de 12-16 GB como RTX 3060 12 GB, RTX 4070 Ti, RTX 4080 o RTX 4090 (24 GB, con margen amplio para lotes y contexto máximo).
- Cabe en GPU de consumo: sí, en cualquier GPU con 12 GB o más de VRAM con la cuantización Q4_K_M; también puede ejecutarse en CPU (el autor reporta 30-50 tokens/s en un VPS de 12 núcleos).
- Opciones de despliegue: llama.cpp y llama-server (despliegue de referencia del autor), Ollama y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). No se distribuyen pesos en safetensors, por lo que vLLM o TGI requerirían reconvertir o disponer del modelo base más los adaptadores, que no están publicados.
- Latencia y throughput: 30-50 tokens/s en CPU de 12 núcleos según el autor; no se publican cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| CuttyMOA-1.0 Pro (24K) | 14,77B denso | 32.768 | GGUF Q4_K_M (8,99 GB) | Apache 2.0 | Ajuste QLoRA en dos fases con merge TIES; ~50M tokens de entrenamiento; sin benchmarks publicados |
| Qwen2.5-14B-Instruct (modelo base) | 14,77B denso | 32.768 | safetensors, GGUF, AWQ, GPTQ | Apache 2.0 | Modelo oficial de Alibaba con informes de benchmarks públicos; base sobre la que se entrena CuttyMOA |
| Qwen2.5-7B-Instruct | 7,6B denso | 32.768 | safetensors, GGUF | Apache 2.0 | Alternativa más ligera de la misma familia, con menor huella de VRAM |
| CuttyMOA-1.2 | 35B totales / 3B activos (MoE) | No disponible | No disponible en esta ficha | No disponible | Configuración posterior descrita en la sección 4.5 del artículo; no son los archivos de este repositorio |

La comparación de rendimiento con alternativas no es posible con los datos disponibles: el autor no publica resultados de MMLU, HumanEval, GSM8K ni de ningún otro benchmark para CuttyMOA-1.0.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo está entrenado con unos 50 millones de tokens, muy por debajo de los billones de tokens de los modelos comerciales, por lo que su conocimiento general es limitado.
- Es un modelo de 14B especializado en dominio, no de escala frontera; el propio autor recomienda usarlo como motor especializado dentro de la flota Mixture-of-Agents CUTEADMOA.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; el ajuste sobre datos propios de dominio aumenta el riesgo de respuestas confiadas pero incorrectas fuera de ese dominio.
- Los datos de entrenamiento (204 conjuntos, 77,7 GB) no son públicos, lo que impide auditar su composición y sus posibles sesgos; no se documentan sesgos conocidos.
- La model card no detalla el formato de tool calling ni el comportamiento agéntico, por lo que su integración en pipelines de agentes requiere validación previa.
- Solo se distribuye una cuantización Q4_K_M; no hay versiones en mayor precisión (BF16/FP16) ni en safetensors, lo que limita el ajuste posterior y la evaluación de la pérdida de calidad por cuantización.
- La model card incluye una nota de versión que aclara que los archivos de este repositorio son Qwen2 de 14B denso y que la configuración MoE de 35B/3B activos descrita en la sección 4.5 del artículo corresponde a CuttyMOA-1.2, no a este modelo; conviene no confundir ambos.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen2.5-14B-Instruct conviene revisar también las condiciones de la licencia del modelo base.
- El repositorio tiene 65 descargas y 1 like en el momento de la consulta, por lo que no existe una comunidad amplia que haya validado el modelo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sayeed105236/CuttyMOA-1.0
- Página del artículo: https://www.scirp.org/journal/paperinformation?paperid=154162
- PDF del artículo: https://www.scirp.net/pdf/airr_2970152.pdf
- DOI: https://doi.org/10.4236/airr.2026.23011
