# santosboakye/rag-medical-manual-model

## Resumen

`santosboakye/rag-medical-manual-model` no es un modelo entrenado desde cero, sino un paquete de artefactos para desplegar un sistema de generación aumentada por recuperación (RAG) sobre un manual de diagnóstico médico. El repositorio combina tres piezas: el modelo `Mistral-7B-Instruct-v0.2` cuantizado en formato GGUF (concretamente el fichero Q6_K de TheBloke), el modelo de embeddings `thenlper/gte-large` de Sentence Transformers y una base de datos vectorial Chroma precompilada a partir de fragmentos del manual.

El interés práctico del repositorio está en que empaqueta el índice vectorial ya construido (`chroma_db_medical.zip`), lo que evita al usuario tener que trocear y vectorizar el corpus médico. Se trata, por tanto, de una plantilla reproducible de RAG con LangChain más que de un modelo con pesos propios: los 7.241.732.096 parámetros declarados en safetensors corresponden al Mistral 7B base.

Su relevancia es limitada y muy específica: sirve como ejemplo docente o como punto de partida para sistemas de preguntas y respuestas sobre documentación clínica, pero no debe confundirse con un modelo médico validado. La licencia no está declarada en el repositorio, los idiomas no se especifican y el número de descargas es de 9, lo que indica un uso experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 7B Instruct v0.2) con pipeline RAG externo en LangChain |
| Parámetros totales | 7.241.732.096 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Mistral v0.2 soporta 32.768 tokens, pero el autor no lo declara) |
| Tipos de cuantización | GGUF Q6_K para el LLM; embeddings en precisión nativa de `gte-large` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (LLM), safetensors (según metadatos del repo), Chroma DB comprimida en ZIP |

## Arquitectura y entrenamiento

El componente generativo es Mistral 7B Instruct v0.2, un transformer decoder-only denso de 7.000 millones de parámetros con atención de ventana deslizante, GQA (grouped-query attention) y RoPE. El autor no ha entrenado ni ajustado estos pesos: simplemente redistribuye la versión Q6_K publicada por TheBloke. No hay información sobre datos de entrenamiento propios, número de tokens, RLHF o DPO en el repositorio.

La capa RAG se implementa con LangChain: `thenlper/gte-large` (modelo de embeddings de 335 millones de parámetros, 1024 dimensiones) vectoriza los fragmentos del manual médico, que se almacenan en una colección Chroma. En tiempo de inferencia, la consulta del usuario se vectoriza con el mismo modelo, se recuperan los k fragmentos más similares y se inyectan en el prompt de Mistral junto con la pregunta. No se documentan estrategias de chunking, tamaño de los fragmentos, número de documentos recuperados ni umbrales de similitud, lo que dificulta reproducir exactamente el comportamiento del índice.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas en formato instruct, heredadas de Mistral 7B Instruct v0.2.
- Recuperación aumentada sobre un corpus médico concreto: responde citando o parafraseando fragmentos del manual indexado, no conocimiento médico general fiable.
- Razonamiento básico y matemáticas elementales, limitados por el tamaño de 7B.
- Generación de código y soporte parcial de tool calling, según las capacidades del modelo base (no verificadas en esta integración).
- Capacidades multilingües no declaradas por el autor; dependen del modelo base y del corpus indexado.
- No incluye visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistente de consulta sobre un manual de diagnóstico concreto: el usuario formula preguntas en lenguaje natural y el sistema recupera los apartados relevantes del manual antes de responder, reduciendo respuestas basadas en conocimiento paramétrico no verificado.
- Prototipo docente de pipeline RAG: sirve para demostrar en un curso la integración LangChain + Chroma + llama.cpp con un índice ya construido, sin tener que preparar el corpus.
- Búsqueda semántica interna en documentación clínica: usar únicamente el par `gte-large` + Chroma para localizar secciones del manual por similitud, sin generación.
- Base para un chatbot de formación de personal sanitario: con revisión humana de las respuestas y restricción del corpus a protocolos internos, el patrón es reutilizable sustituyendo el índice.
- Evaluación comparativa de estrategias de recuperación: al tener el índice empaquetado, se pueden probar distintos valores de k, rerankers o prompts manteniendo constante la base vectorial.
- Despliegue local en hardware modesto: el GGUF Q6_K permite ejecutar el LLM con llama.cpp en una estación de trabajo con GPU de consumo, útil para entornos sin conectividad o con requisitos de privacidad.
- Extracción de información estructurada de informes: con prompts adecuados sobre los fragmentos recuperados, puede resumir o tabular secciones del manual para revisión posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta métricas de recuperación (recall@k, MRR), de fidelidad (faithfulness) ni de calidad de respuesta sobre el corpus médico. Tampoco se ofrecen evaluaciones del modelo base en este repositorio.

## Requisitos de hardware

- VRAM estimada para el LLM en Q6_K: en torno a 6 GB solo para los pesos; con overhead de contexto (KV cache) conviene contar 8-10 GB para ventanas moderadas.
- El modelo de embeddings `gte-large` añade aproximadamente 1,3 GB en fp32 o unos 0,7 GB en fp16.
- La base Chroma ocupa espacio en disco y RAM proporcional al número de vectores (1024 dimensiones por fragmento); no se indica el tamaño del índice.
- GPU recomendadas: RTX 3090, RTX 4090, A10G, L4 o superiores para una ejecución cómoda; una RTX 3060 de 12 GB puede ser suficiente con contexto reducido.
- Cabe en GPU de consumo: sí, con cuantización Q6_K o inferior (Q4_K_M reduciría los pesos a unos 4,4 GB).
- Opciones de despliegue: `llama-cpp-python` (el autor usa `llama_cpp.Llama`), llama.cpp, Ollama y servidores compatibles con la API de OpenAI mediante `llama-server`. vLLM y TGI no aplican directamente al GGUF sin conversión.
- Latencia y throughput: no disponibles; dependen del hardware y del número de fragmentos recuperados por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| santosboakye/rag-medical-manual-model | 7,24 B (Mistral 7B Q6_K) | no declarado | RAG empaquetado con Chroma | no disponible | Hugging Face, 9 descargas |
| Mistral 7B Instruct v0.2 (original) | 7,24 B | 32.768 tokens | LLM instruct generalista | Apache 2.0 | Ampliamente disponible |
| Meditron-7B | 7 B | 4.096 tokens | LLM ajustado con corpus médico | Llama 2 (uso restringido) | Hugging Face |
| BioMistral-7B | 7 B | 8.192 tokens | LLM ajustado con literatura biomédica | Apache 2.0 | Hugging Face |

La comparación justa es frente a Mistral 7B Instruct v0.2, del que este repositorio es una redistribución cuantizada más un índice. Frente a Meditron o BioMistral, la diferencia clave es que aquí el conocimiento médico no está en los pesos, sino en el corpus recuperado, lo que facilita la actualización pero exige que el índice sea correcto y esté bien troceado.

## Limitaciones y advertencias

- No es un dispositivo médico ni un sistema validado clínicamente; no debe usarse para diagnóstico, triaje ni decisiones terapéuticas sin supervisión profesional.
- Riesgo alto de alucinación cuando la recuperación falla o devuelve fragmentos irrelevantes: el modelo completará con conocimiento paramétrico no verificado.
- Licencia no declarada: no hay autorización explícita para uso comercial, y la licencia del modelo base (Apache 2.0) no cubre automáticamente el índice ni los artefactos del autor.
- Idiomas no especificados: el comportamiento en castellano depende de Mistral 7B y del idioma del manual indexado, que no se indica.
- No se documentan parámetros de chunking, tamaño del índice, k de recuperación ni prompts, lo que impide reproducir y auditar el sistema.
- El índice puede contener datos sensibles o con derechos de autor si el manual no es de dominio público; el autor no aclara su procedencia.
- El repositorio tiene 9 descargas y ninguna validación de la comunidad; trátese como material experimental.
- El tamaño del repo (7,4 GB) incluye pesos y base vectorial, lo que complica su uso en entornos con almacenamiento limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/santosboakye/rag-medical-manual-model
- Modelo base cuantizado: https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.2-GGUF
- Modelo de embeddings: https://huggingface.co/thenlper/gte-large
- Mistral 7B Instruct v0.2 original: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- LangChain: https://github.com/langchain-ai/langchain
- Chroma: https://github.com/chroma-core/chroma
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
