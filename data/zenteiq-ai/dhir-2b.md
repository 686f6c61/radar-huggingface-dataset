# zenteiq-ai/Dhir-2B

## Resumen

Dhīr 2B es un modelo fundacional compacto desarrollado y preentrenado desde cero en India por ZenteiQ AiTech Innovations Pvt. Ltd. (Bengalúru), formando parte de su familia BrahmAI y apoyado por la IndiaAI Mission y MeitY. A diferencia de la mayoría de modelos multilingües "adaptados", Dhīr 2B se entrena con un tokenizador propio diseñado para lenguas indias, con el objetivo de ofrecer un buen rendimiento en inglés y diez lenguas indias en un tamaño reducido.

El modelo resuelve un problema concreto: la falta de modelos abiertos pequeños y eficientes para el ecosistema de lenguas indias. Con 2.03 mil millones de parámetros densos, 16.384 tokens de contexto y un peso en memoria de 3,8 GB en BF16 (1,1 GB a 4 bits), está pensado para ejecutarse en portátiles, estaciones de trabajo, dispositivos edge o dentro de entornos empresariales donde los datos no pueden salir de la infraestructura propia. Su fortaleza principal es la comprensión de documentos en lenguas indias (QA, resumen, sentimiento), junto con tool calling nativo y traducción Indic–inglés.

Es relevante ahora porque la India impulsa una iniciativa estatal de modelos fundacionales y Dhīr 2B es uno de los primeros resultados abiertos (Apache 2.0) de ese programa, con benchmarks internos que lo sitúan por delante de otros modelos abiertos de hasta 3.2B en tareas Indic. Existe además un modelo hermano, Dhīr 5B MoE, para cargas más complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, instruction-tuned (SFT + GRPO) |
| Parametros totales | 2.030.167.040 (~2,03B) |
| Parametros activos | no disponible (modelo denso, todos los parámetros activos) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | BF16 nativo; 4 bits mencionado en la model card (1,1 GB); no disponible lista completa |
| Idiomas soportados | Inglés, hindi, gujarati, bengalí, kannada, malayalam, marati, odia, punjabí, tamil, télugu (11) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face, convertido desde checkpoints Orbax) |

## Arquitectura y entrenamiento

Dhīr 2B es un Transformer decoder-only denso con 28 capas, dimensión oculta de 2048 y FFN con puerta (gated) de dimensión intermedia 8192. Usa Grouped-Query Attention con 16 cabezas de consulta y 8 cabezas clave/valor de 128 dimensiones, embeddings rotatorios de posición (RoPE), normalización RMSNorm y kernel de Flash Attention. El vocabulario es de 131.072 tokens, con un tokenizador propio construido para las lenguas indias, lo que mejora la eficiencia de codificación frente a tokenizadores genéricos.

El entrenamiento se realizó con la pila MaxText (JAX) sobre TPU v6e de Google; los checkpoints se entrenaron en formato Orbax y se convirtieron a formato Hugging Face para su publicación. El post-training incluye SFT y aprendizaje por refuerzo con GRPO. No se ha publicado información sobre el número de tokens de preentrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional en inglés y diez lenguas indias (hindi, gujarati, bengalí, kannada, malayalam, marati, odia, punjabí, tamil, télugu).
- Traducción bidireccional Indic ↔ inglés (24 direcciones evaluadas en IndicGenBench FLORES), pensada para redacción y comunicación cotidiana.
- QA sobre documentos aportados (lector RAG) en 11–13 lenguas: IndicQA, XQuAD-IN y XorQA-IN.
- Resumimiento cross-lingüe (13 lenguas), análisis de sentimiento, inferencia de lenguaje natural y comprensión lectora.
- Tool calling / function calling nativo (precisión 72,4 en BFCL v3), con formato de función propio.
- Asistencia básica en Python para funciones cortas y autocontenidas.
- Etiquetas think: no disponible información sobre modo de razonamiento explícito.
- Visión, audio: no disponibles; el modelo es de solo texto.
- Uso como modelo base para fine-tuning en tareas Indic.

## Casos de uso

- QA sobre documentos en lenguas indias (RAG): como lector de pasajes aportados por el usuario responde preguntas en inglés y lenguas indias; su F1 de 60,7 en IndicQA lo hace adecuado como componente de lectura en pipelines RAG sobre documentación india.
- Asistentes privados y on-premises: con 3,8 GB en BF16 o 1,1 GB a 4 bits se despliega dentro del perímetro empresarial, útil para sectores con restricciones de privacidad de datos (salud, legal, banca).
- Traducción asistida Indic ↔ inglés: generación de borradores de traducción en 24 direcciones de pares Indic–inglés; la model card recomienda revisión humana para contenido publicado o legal.
- Asistentes con tool calling: su formato nativo de funciones y 72,4 de precisión en BFCL v3 permiten construir agentes que consultan APIs y servicios, con el matiz de que el razonamiento multi-paso complejo queda mejor cubierto por Dhīr 5B MoE.
- Edge e IA offline en dispositivos locales: cabe en portátiles y dispositivos edge sin GPU de gama alta, adecuado para asistentes personales sin conexión.
- Análisis de texto en lenguas indias: sentimiento, resumen y comprensión lectora sobre contenido en hindi, tamil, bengalí, etc., útil para monitorización de medios y atención al cliente.
- Base para modelos Indic propios: organizaciones pueden hacer fine-tuning sobre Dhīr 2B con datos de dominio específico, aprovechando la licencia Apache 2.0 y el tokenizador Indic.
- Asistencia básica en Python: generación de funciones cortas y autocontenidas en flujos de desarrollo ligeros.

## Benchmarks y rendimiento

Datos de la suite interna de ZenteiQ (2 de noviembre de 2026). Los rangos comparan contra modelos abiertos de hasta 3.2B parámetros (11 modelos instruct para tareas generativas, 12 para log-likelihood); se excluye el otro modelo Dhīr. Ventajas menores a 1 punto se reportan como primer puesto conjunto.

| Capacidad | Benchmark | Dhīr 2B | Siguiente mejor | Puesto |
|---|---|---|---|---|
| Traducción, 24 direcciones Indic ↔ inglés (chrF) | IndicGenBench FLORES | 50,8 | 33,4 | #1 de 11 |
| Resumen cross-lingüe, 13 lenguas | IndicGenBench CrossSum | 19,0 | 15,2 | #1 de 11 |
| QA de documentos, 11 lenguas (token F1) | IndicQA | 60,7 | 37,6 | #1 de 11 |
| QA de documentos, 13 lenguas (token F1) | IndicGenBench XQuAD-IN | 60,3 | 41,8 | #1 de 11 |
| Tool calling | BFCL v3 | 72,4 (precisión) | no disponible | no disponible |

La información disponible se trunca en la tabla de evaluación de la model card; no se han publicado resultados en benchmarks estándar como MMLU, GSM8K o HumanEval, ni comparativas directas con Gemma, Qwen o Llama.

## Requisitos de hardware

- VRAM estimada: ~3,8 GB en BF16 para el modelo solo; ~1,1 GB a 4 bits según la model card. Con contexto de 16k tokens y overhead de runtime, se recomienda al menos 6–8 GB de memoria disponible en BF16.
- Cabe con holgura en GPUs de consumo: RTX 3060, RTX 4060 o superiores; también ejecutable en CPU (portátiles, estaciones de trabajo, dispositivos edge) dada su escala, aunque sin datos de latencia publicados.
- GPUs de datacenter (A100, H100) no son necesarias para inferencia; serían relevantes solo para fine-tuning.
- Despliegue: Transformers (con `trust_remote_code=True` obligatorio, ya que la arquitectura viaja como código custom `modeling_dhir.py`), vLLM (con `--trust-remote-code`). No hay información sobre soporte oficial en llama.cpp, Ollama o TGI; el formato safetensors y la ausencia de GGUF indican que no hay versión para llama.cpp publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dhīr 2B (ZenteiQ) | 2,03B denso | 16.384 | Apache 2.0 | Tokenizador Indic propio; líder en benchmarks Indic de su clase; tool calling nativo |
| Dhīr 5B MoE (ZenteiQ) | 5B totales / ~1,8B activos | no disponible | Apache 2.0 | Modelo hermano; más capacidad en razonamiento, código y agentes |
| Gemma 2 2B (Google) | 2,6B denso | 8.192 | Gemma license (restricciones de uso) | Fuerte en inglés y multilingüe general; sin optimización Indic específica publicada |
| Qwen2.5-1.5B-Instruct | 1,54B denso | 32.768 | Apache 2.0 | Amplia cobertura multilingüe y tool calling, pero sin cobertura Indic declarada comparable |

Nota: la model card de Dhīr 2B afirma el primer puesto frente a modelos abiertos de hasta 3.2B en tareas Indic, pero no publica números de los modelos competidores, por lo que la comparativa cuantitativa detallada no está disponible.

## Limitaciones y advertencias

- Código custom obligatorio: cargar el modelo exige `trust_remote_code=True` (o `--trust-remote-code` en vLLM), lo que implica ejecutar código del repositorio; revisarlo antes de usar en producción.
- Traducción: la model card recomienda revisión humana para contenido publicado o legal; los resultados son borradores.
- Código y razonamiento: la asistencia en Python es básica (funciones cortas y autocontenidas); para razonamiento complejo, código y agentes multi-paso, la propia ZenteiQ remite a Dhīr 5B MoE.
- Sesgos: no disponible información específica sobre sesgos evaluados; como modelo entrenado con datos en lenguas indias, puede reflejar sesgos de sus corpus.
- Alucinaciones: no disponible tasa publicada; en tareas de QA sobre documentos aportados el riesgo es menor que en generación abierta, pero conviene validar respuestas en RAG.
- Contexto de 16k tokens es moderado; para documentos muy largos puede requerir fragmentación.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes más allá de la atribución y el aviso de patente estándar.
- Benchmarks internos: las cifras provienen de la suite propia de ZenteiQ con harness propio; no hay verificación independiente publicada.
- Cuantización: solo se menciona BF16 y 4 bits; no hay GGUF oficial, lo que limita el ecosistema de herramientas locales compatibles.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/zenteiq-ai/Dhir-2B
- Web de ZenteiQ: https://www.zenteiq.ai
- Ficha en AIKosh (IndiaAI): https://aikosh.indiaai.gov.in/home/models/details/dhir_2b.html
