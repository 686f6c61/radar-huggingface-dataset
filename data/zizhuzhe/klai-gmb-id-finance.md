# zizhuzhe/KLAI-GMB-ID-FINANCE

## Resumen

KLAI GMB ID-Finance v9.0 es un ajuste fino (fine-tuning) del modelo Google Gemma 4 E4B-it, publicado por el usuario zizhuzhe bajo el paraguas de "Quantum Bhinneka Lingua Research Lab" / Zì Zhǔ Zhě. Se distribuye en formato GGUF y está orientado a la alfabetización y educación sobre regulación financiera de Indonesia, con una persona conversacional denominada "Koboi-Filsuf" (Cowboy-Philosopher).

El modelo se presenta como la "capa 2" de una arquitectura de tres capas: una capa de RAG externo con 4.724 fragmentos de 27 documentos regulatorios indonesios (UU, POJK, PADK), la capa de pesos ajustados que se incluye en el repositorio, y una capa de consulta web a fuentes oficiales como JDIH u OJK. Los pesos completos según los metadatos del Hub suman 7.518.069.290 parámetros, y la model card indica ~7,5 mil millones de parámetros y una ventana de contexto de hasta 131.072 tokens.

Su relevancia es acotada: no hay métricas de benchmarks publicadas, el repositorio tiene 478 descargas y 0 likes, y la model card incluye avisos explícitos de que las salidas no constituyen asesoramiento financiero, fiscal ni legal vinculante. Es un artefacto experimental de nicho, no un modelo validado para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Google Gemma 4 E4B-it (no disponible el detalle interno) |
| Parametros totales | 7.518.069.290 (metadatos del Hub); ~7,5 mil millones según la model card |
| Parametros activos | no disponible (la model card no indica que sea MoE) |
| Longitud de contexto | Hasta 131.072 tokens según la model card |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo principal, ~5,0 GB) |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Apache 2.0 (pesos GGUF y Modelfile); documentación, persona y "birth certificate" bajo CC BY-NC-ND 4.0 |
| Formato de pesos | GGUF, acompañado de un archivo Modelfile para Ollama |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base más allá de identificarlo como Google Gemma 4 E4B-it, ni detalla el proceso de ajuste fino: no se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF, DPO o SFT supervisado. Los metadatos del Hub confirman la relación `base_model:finetune:google/gemma-4-E4B-it` y la licencia Apache 2.0 heredada.

El elemento diferencial declarado es la persona "Koboi-Filsuf" bajo la etiqueta "Lingua Higienis", junto con una arquitectura de despliegue en tres capas (RAG externo, pesos ajustados, consulta web). La model card menciona capacidad de razonamiento ("Thinking") y entradas multimodales nativas de imagen y audio en Gemma 4 E4B, pero advierte de que en GGUF requieren un archivo proyector `mmproj` separado que no forma parte del repositorio. No se aporta información sobre innovaciones técnicas de decodificación, atención lineal ni entrenamiento específico.

## Capacidades

- Generación de texto conversacional en indonesio e inglés, con persona definida ("Koboi-Filsuf").
- Razonamiento con modo "thinking" declarado en la model card (etiquetas think).
- Alfabetización regulatoria financiera indonesia: la model card lo orienta a educación y exploración de normativa (UU, POJK, PADK), aunque el corpus RAG no está incluido en el repositorio.
- Capacidad multimodal declarada en el modelo base (imagen y audio), condicionada a disponer de un archivo `mmproj` externo no incluido.
- No se documenta soporte de tool calling, function calling, uso de agentes ni razonamiento multi-paso.
- No se documentan capacidades de código o matemáticas específicas.

## Casos de uso

- Educación financiera en indonesio: el modelo puede mantener conversaciones explicativas sobre conceptos regulatorios (POJK, PADK) con un tono didáctico, útil en materiales formativos para ciudadanía o estudiantes, siempre con verificación posterior en fuentes oficiales.
- Asistente local de consulta regulatoria con RAG propio: al ser un GGUF ejecutable en Ollama, puede desplegarse en una estación de trabajo con una base vectorial de normativa indonesia construida por el usuario, actuando como capa de generación sobre los fragmentos recuperados.
- Prototipado de chatbots de atención en finanzas personales para el mercado indonesio: sus 131.072 tokens de contexto permiten incluir historiales largos o documentos regulatorios extensos en el prompt, aunque sin garantía de precisión factual.
- Investigación sobre personas conversacionales: el ajuste incorpora una persona definida ("Koboi-Filsuf") que puede servir como caso de estudio en trabajos sobre estilo, tono y alineación de carácter en modelos pequeños.
- Despliegue soberano en hardware modesto: con cuantización Q4_K_M (~5 GB) cabe en GPUs de 6-8 GB o en CPU, lo que permite ejecutar el modelo en entornos con requisitos de soberanía de datos o sin conexión a internet.
- Generación de borradores de material divulgativo en indonesio: puede redactar explicaciones introductorias sobre productos financieros o marcos regulatorios que luego un especialista revisa y corrige (flujo HITL, coherente con la etiqueta `hitl-ai`).
- Evaluación comparativa de ajustes finos de Gemma 4 E4B: útil como referencia para investigadores que estudien el efecto de ajustes de nicho sobre modelos base pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,0 GB para el archivo Q4_K_M; la model card indica que funciona en GPU de 6-8 GB y en CPU.
- GPU recomendadas: no se especifican modelos concretos; por tamaño de pesos, cabría en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, así como en A100/H100 para despliegues de mayor concurrencia (estimación por tamaño, no confirmada por el autor).
- Cabe en GPU consumer: sí, según la model card, en el rango de 6-8 GB de VRAM con la cuantización Q4_K_M.
- Opciones de despliegue: Ollama (flujo documentado con `ollama create` y `Modelfile`); al ser GGUF, es compatible con llama.cpp y otros runtimes GGUF, aunque el autor solo documenta Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KLAI GMB ID-Finance v9.0 | ~7,5 B | 131.072 tokens | Sin benchmarks publicados | Apache 2.0 (pesos) / CC BY-NC-ND 4.0 (documentación) | GGUF en Hugging Face, 478 descargas |
| Google Gemma 4 E4B-it (modelo base) | ~7,5 B (E4B) | 131.072 tokens según la model card | Benchmarks del modelo base no disponibles en esta ficha | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Otros ajustes finos de Gemma 4 E4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos verificables de alternativas equivalentes en el nicho de finanzas indonesias. El modelo base es la referencia natural: mismo tamaño y contexto, pero sin la persona ni el enfoque regulatorio indonesio, y con un ecosistema de soporte mucho mayor.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia cuantitativa de calidad, razonamiento ni precisión factual.
- Riesgo de alucinación regulatoria: la model card advierte explícitamente de que las salidas no son asesoramiento financiero, fiscal ni legal vinculante y deben verificarse en JDIH, OJK o Bank Indonesia.
- El corpus RAG (4.724 fragmentos de 27 documentos) no se incluye en el repositorio; sin una capa RAG propia, el modelo no tiene acceso garantizado a normativa actualizada.
- Licencia mixta: los pesos son Apache 2.0, pero la documentación, la "birth certificate" y la persona están bajo CC BY-NC-ND 4.0, lo que restringe usos comerciales y obras derivadas sobre esos elementos.
- Idiomas limitados a indonesio e inglés; no hay soporte declarado de español ni de otros idiomas.
- Capacidades multimodales (imagen y audio) no operativas en GGUF sin un archivo `mmproj` externo no incluido.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integración en pipelines automatizados.
- Repositorio con señales de baja validación comunitaria (0 likes, 478 descargas) y autoría poco convencional; conviene tratarlo como artefacto experimental.
- La model card mezcla afirmaciones de marketing ("Quantum Bhinneka", "Superhero Café Inside") con especificaciones técnicas, lo que dificulta separar datos verificables de retórica.
- Fecha de creación indicada como 2026-12-13, posterior a la fecha habitual de consulta; los metadatos deben tomarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/zizhuzhe/KLAI-GMB-ID-FINANCE
- Organización en Hugging Face: https://huggingface.co/zizhuzhe
- Portal del autor: https://superherocafeinside.com
- "Birth certificate" (indonesio): https://gigimenyanyibot.org/08_Akta_Kelahiran_KLAI_GMB_ID-Finance_v9.0.html
- "Birth certificate" (inglés): https://gigimenyanyibot.org/08_Akta_Kelahiran_KLAI_GMB_ID-Finance_v9.0.html?lang=en
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: google/gemma-4-E4B-it (referenciado en los metadatos; enlace directo no disponible en la información proporcionada)
