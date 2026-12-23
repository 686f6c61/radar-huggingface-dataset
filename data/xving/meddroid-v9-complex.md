# Xving/meddroid-v9-complex

## Resumen
MedDroid-v9 Complex es un ajuste fino por LoRA en dos etapas sobre Google MedGemma-4B-it, orientado a razonamiento clínico sobre casos médicos complejos y a la generación de una "segunda opinión" diferencial. Lo desarrolla el usuario Xving (Kaggle: xvguang) y se distribuye como un único fichero GGUF cuantizado en Q4_K_M, pensado para inferencia offline. El modelo base es MedGemma-4B-it, un transformer de 4.000 millones de parámetros derivado de Gemma 3 con especialización médica, bajo los términos Health AI Developer Foundations (HAI-DEF).

La relevancia de esta ficha es acotada: se trata de un experimento de ajuste fino de bajo coste (una época, aproximadamente 2.000 pares de razonamiento y unos 500 anclas JSON, entrenado en una GPU gratuita de Kaggle) con métricas muy limitadas (evaluación con n=20). No es un dispositivo clínico validado ni un modelo listo para producción sanitaria, sino una prueba de concepto reproducible de razonamiento médico estructurado en formato JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: google/medgemma-4b-it, familia Gemma 3) |
| Parametros totales | 4B (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible (el modelo base MedGemma esta orientado principalmente a ingles) |
| Licencia | other / hai-def (Health AI Developer Foundations), enlazada a la licencia de google/medgemma-4b-it |
| Formato de pesos | GGUF (fichero unico meddroid-v9-complex.Q4_K_M.gguf) |

## Arquitectura y entrenamiento
El modelo parte de google/medgemma-4b-it y se construye mediante un ajuste fino LoRA en dos fases: primero CryptoGod97/meddroid-v9-lora (un LoRA sobre MedGemma-4B-it) y después un segundo LoRA de continuación sobre el conjunto de entrenamiento de casos complejos de MedCaseReasoning, complementado con pares ancla en formato JSON para el diferencial de "segunda opinión". El entrenamiento se realizó durante 1 época con learning rate 3e-5 sobre aproximadamente 2.000 pares de razonamiento y unas 500 anclas JSON, en una GPU gratuita de Kaggle.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO. La innovación principal es de proceso más que de arquitectura: el uso de pares ancla JSON para forzar una salida estructurada en tareas de razonamiento diferencial, y la exportación a un GGUF Q4_K_M único para despliegue offline.

## Capacidades
- Generación de texto con razonamiento clínico sobre casos médicos complejos.
- Producción de un diferencial de "segunda opinión" en formato JSON estructurado (gracias a los pares ancla de entrenamiento).
- Razonamiento multi-paso orientado a casos (entrenado sobre el split de casos complejos de MedCaseReasoning).
- Capacidades heredadas del modelo base MedGemma-4B-it (orientación médica general), aunque no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el modelo base está orientado principalmente a inglés.
- Modo thinking con etiquetas think: no disponible en la información proporcionada.
- Visión y audio: no disponible en la información proporcionada (MedGemma-4B-it es un modelo de texto; las variantes multimodales de MedGemma son modelos distintos).

## Casos de uso
- Segunda opinión diferencial asistida: el modelo genera un diferencial estructurado en JSON a partir de la descripción de un caso, útil como borrador que un médico cualificado revisa y descarta o confirma.
- Formación médica y simulación de casos: servir como generador de razonamientos de referencia sobre casos complejos del estilo MedCaseReasoning para comparar con la respuesta de residentes.
- Evaluación de pipelines de razonamiento clínico: al emitir JSON, se puede integrar en un harness automático que puntúe la calidad del diferencial y la adherencia al formato.
- Prototipado offline en entornos sin conectividad: al ser un GGUF Q4_K_M único, se puede ejecutar en un portátil o en un equipo de hospital sin acceso a la nube para pruebas internas.
- Investigación reproducible de ajuste fino médico de bajo coste: sirve como referencia de receta (LoRA en dos etapas + anclas JSON) replicable en GPU gratuita.
- Generación de conjuntos sintéticos de casos: el modelo puede producir variantes de casos y diferenciales para aumentar datasets de entrenamiento o evaluación, siempre con revisión experta posterior.
- Filtrado previo de banderas rojas en triaje documental (solo como apoyo): con supervisión humana, puede señalar hipótesis a considerar antes de la consulta, nunca como decisión autónoma.

## Benchmarks y rendimiento
Los únicos datos publicados en la información disponible son de la evaluación inicial del autor (starter evaluate, n=20) sobre el modelo antes del ajuste complejo:

| Metrica | Valor (baseline, n=20) |
|---|---|
| Top-1 | 6/20 (30%) |
| Problemas de formato (format_problems) | 10 |

El resultado del modelo ajustado se indica como presente en el notebook de evaluación de Kaggle y en el writeup del autor, pero no se reproduce en la información disponible. No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks clínicos estandarizados en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: en torno a 3-4 GB con el GGUF Q4_K_M de un modelo de 4B (cifra estimada a partir del tamaño del modelo y la cuantización, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090); en servidor, A100/H100 sobran para este tamaño.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 y superiores con la cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 Complex (este) | 4B | No disponible | Top-1 30% en n=20 (baseline) | other / hai-def | GGUF Q4_K_M en HF |
| google/medgemma-4b-it | 4B | No disponible en la informacion | No disponible en la informacion | HAI-DEF | Pesos en HF |
| CryptoGod97/meddroid-v9-lora | 4B (LoRA) | No disponible | No disponible en la informacion | HAI-DEF (heredada) | LoRA en HF |
| Gemma 3 4B-it (modelo base generalista) | 4B | No disponible en la informacion | No disponible en la informacion | Gemma Terms | Pesos en HF |

La comparativa se limita a la familia de origen porque no se dispone de datos de rendimiento de alternativas médicas de 4B en la información proporcionada.

## Limitaciones y advertencias
- No es un dispositivo clínico validado: el propio autor indica que es soporte de decisión para un médico cualificado, no un diagnóstico.
- Evaluación muy limitada: n=20 en el baseline y sin cifras del modelo ajustado en la información disponible; no hay benchmarks clínicos estandarizados.
- Riesgo de alucinación relevante en un dominio médico: cualquier salida debe ser verificada por un profesional.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base MedGemma-4B-it.
- Idioma: no se documentan idiomas soportados; el modelo base está orientado a inglés, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: licencia HAI-DEF (Health AI Developer Foundations) con condiciones específicas de uso; es necesario revisar el enlace de licencia antes de cualquier uso comercial o clínico.
- Formato de salida JSON: en el baseline se registraron 10 problemas de formato sobre 20 casos, lo que indica fragilidad en la adherencia al esquema sin post-procesado.
- Reproducibilidad: entrenado en GPU gratuita de Kaggle con hiperparámetros mínimos; no hay garantía de estabilidad más allá del experimento.
- Sin señales de adopción: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xving/meddroid-v9-complex
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- LoRA previo citado: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Licencia HAI-DEF (enlace indicado por el autor): https://huggingface.co/google/medgemma-4b-it
- Perfil de Kaggle del autor: https://www.kaggle.com/xvguang
