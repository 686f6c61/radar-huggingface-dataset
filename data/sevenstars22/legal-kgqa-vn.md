# sevenstars22/legal-kgqa-vn

## Resumen
`sevenstars22/legal-kgqa-vn` es un paquete de inferencia para un sistema de preguntas y respuestas sobre legislación laboral vietnamita basado en grafos de conocimiento (KGQA), publicado por el usuario sevenstars22 en Hugging Face. No es un modelo único, sino un conjunto de cinco modelos empaquetados junto con una base de conocimiento de unas 4 MB y código de integración (SDK en Python, API REST con FastAPI y demo con Gradio), lo que da un repositorio de aproximadamente 3,1 GB.

El sistema cubre el flujo completo de KGQA en cuatro módulos: reconocimiento de entidades nombradas (PhoBERT-base-v2 con capa CRF), enlazado de entidades (PhoBERT bi-encoder contextual con fusión de alias y citas), razonamiento y reranking sobre el grafo (ComplEx, QHead y búsqueda por haces restringida por relación más un cross-encoder) y generación de la respuesta en lenguaje natural con VietAI/vit5-base, acompañada de validación de evidencias, filtrado temporal y citas legales.

Su interés práctico es que funciona de forma totalmente offline y está orientado a un dominio vertical regulado: devuelve respuestas con fundamento normativo explícito ("Căn cứ" y lista de citas), lo que lo hace auditable frente a un generador de texto genérico. La model card no documenta arquitectura, parámetros, contexto, licencia ni idiomas del repositorio como modelo único; los datos disponibles describen el empaquetado y el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de KGQA en cuatro módulos: PhoBERT-base-v2 + CRF (NER), PhoBERT bi-encoder contextual + fusión de alias (entity linking), ComplEx + QHead + búsqueda por haces restringida por relación y cross-encoder (razonamiento y reranking), VietAI/vit5-base (NLG) |
| Parametros totales | No disponible de forma agregada. Componentes en disco: ner ~516 MB, el ~522 MB, kg_ranker ~523 MB, cross_encoder ~516 MB, nlg ~867 MB |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors y los módulos de grafo en ficheros `.pt` (complex_E.pt, qhead.pt) y matrices `.npy` |
| Idiomas soportados | No disponible en los metadatos; el dominio y los componentes (PhoBERT, ViT5) son de vietnamita |
| Licencia | No disponible |
| Formato de pesos | safetensors (tag del repositorio), `.pt` y `.npy` para los módulos de grafo y embeddings, JSON para el grafo de conocimiento |

## Arquitectura y entrenamiento
El componente central es un pipeline de extracción y razonamiento sobre grafo de conocimiento. La entrada en lenguaje natural se procesa primero con PhoBERT-base-v2 más una capa CRF para extraer entidades legales; a continuación, un bi-encoder contextual basado en PhoBERT enlaza esas menciones con las entidades del grafo mediante fusión de alias y citas (la model card cita un conjunto de 2042 citas/alias). Sobre esa base, el módulo de razonamiento combina embeddings de tipo ComplEx, una cabeza QHead y búsqueda por haces restringida por relación, y refina los candidatos con un cross-encoder (`ce_mined`). La respuesta final la redacta VietAI/vit5-base y pasa por validación de evidencias, filtrado temporal y generación de citas.

El grafo de conocimiento se distribuye en cuatro ficheros (entities, triples, entity_types y entity_profiles, unos 4 MB en total). La model card no indica el número de triples, el número de tokens de entrenamiento, la composición del dataset, si hubo ajuste con RLHF o DPO, ni detalles del proceso de entrenamiento de cada módulo; únicamente menciona que el conjunto se empaqueta con los cinco checkpoints considerados mejores y que se descartan cerca de 6 GB de ficheros temporales (checkpoints intermedios, `ce_last.pt`, archivos `nlg_*.jsonl`).

## Capacidades
- Respuesta a preguntas en vietnamita sobre legislación laboral vietnamita (dominio del Bộ luật Lao động) mediante razonamiento sobre grafo de conocimiento.
- Extracción de entidades legales y enlazado con entidades y citas del grafo (por ejemplo, "Khoản 2 Điều 128, Bộ luật Lao động năm 2019").
- Trazabilidad: cada respuesta devuelve `citations`, `topic_entity_id`, `topic_entity_name` y `relation_path`.
- Validación de evidencias y filtrado temporal antes de la generación.
- Modo de abstención: el campo `source` distingue entre respuesta generada por el modelo (`model`), respuesta por plantilla (`template`) y abstención (`abstain`).
- Despliegue e integración: SDK de Python (`LegalKGQAPipeline.ask`), servidor REST con FastAPI (`POST /ask`, `GET /health`) e interfaz web con Gradio.
- Ejecución completamente offline, sin token de Hugging Face ni descargas en tiempo de inferencia.

## Casos de uso
- Asistente de consulta para trabajadores y sindicatos: el sistema responde preguntas concretas ("Thời hạn tạm đình chỉ công việc tối đa là bao lâu?") y acompaña la respuesta con la disposición aplicable; el modo `abstain` evita responder cuando no hay evidencia en el grafo.
- Soporte legal interno en empresas: consulta de plazos, condiciones y excepciones laborales desde una API REST (`POST /ask`) integrable en un portal de recursos humanos, con el campo `citations` como registro auditable.
- Integración en canales de mensajería (la model card menciona Zalo y Telegram): el servidor FastAPI expone una interfaz HTTP sin estado adecuada para webhooks de chatbots.
- Sistemas de búsqueda legal con justificación: el campo `relation_path` devuelve la relación del grafo recorrida, lo que permite construir interfaces que muestran el razonamiento intermedio en lugar de solo el texto final.
- Uso en entornos con conectividad restringida o requisitos de datos: el paquete se ejecuta 100 % offline, por lo que encaja en despliegues en intranet donde no se pueden descargar modelos desde la red.
- Evaluación e investigación en KGQA en idiomas de bajos recursos: la combinación PhoBERT + grafo + VietAI/vit5-base sirve como línea base reproducible para experimentos de extracción, enlazado y reranking sobre dominio legal vietnamita.
- Demostración y validación con usuarios: la aplicación Gradio (`app_gradio.py --root . --port 7860`, con `--share` en Colab) permite revisar respuestas y citas antes de un despliegue productivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- GPU: recomendada con al menos 6 GB de VRAM; los cinco modelos ocupan aproximadamente 3,5–4,0 GB de VRAM y responden en torno a 0,3–0,6 segundos por pregunta.
- CPU: opción válida con al menos 8 GB de RAM, con una latencia de 2–4 segundos por pregunta.
- GPUs concretas: no disponible en la model card (no se enumeran modelos como A100, H100 o RTX 4090; sí se confirma que cabe en GPU de consumo con 6 GB o más).
- Empaquetado: el proceso de construcción del paquete (`build_release_bundle.py`) está descrito para ejecutarse en Colab solo con CPU, sin GPU; el resultado es un directorio `legal_kgqa_release/` y un ZIP de unos 2,7 GB.
- Entorno: Python 3.10–3.12 (o 3.13) y dependencias fijadas en `requirements.txt`; se exige `transformers==4.49.0` por compatibilidad con ViT5.
- Despliegue: SDK de Python, servidor REST con Uvicorn/FastAPI (`uvicorn api:app --host 0.0.0.0 --port 8000`) y demo Gradio. No se mencionan motores como vLLM, llama.cpp, Ollama o TGI.
- Throughput: no disponible; solo se indica la latencia por pregunta en GPU y en CPU.

## Comparativa con modelos similares

| Aspecto | legal-kgqa-vn | Modelos de generación genéricos (Phi-3 / Llama 3, perfil similar de tamaño) | RAG con LLM sobre corpus legal |
|---|---|---|---|
| Enfoque | KGQA con grafo + 5 módulos especializados | Generación abierta a partir de pesos | Recuperación documental + generación |
| Conocimiento | Grafo estructurado de legislación laboral vietnamita (~4 MB) | Conocimiento paramétrico, no auditable | Fragmentos de texto recuperados |
| Trazabilidad de la respuesta | Alta: devuelve citas, entidad y ruta de relación | Baja: no aporta fuentes verificables | Media: cita fragmentos, no relaciones del grafo |
| Ejecución offline | Sí, explícita en la model card | Varía según despliegue | Depende del índice y del modelo |
| Requisitos | GPU de 6 GB o CPU con 8 GB de RAM | Variable según tamaño y cuantización | Mayores: modelo generador más índice |
| Licencia | No disponible | Según el modelo elegido | Según componentes |

Datos de parámetros, contexto y rendimiento de las alternativas: no disponibles en la información proporcionada, por lo que no se ofrece una comparación cuantitativa.

## Limitaciones y advertencias
- Dominio muy restringido: el grafo cubre legislación laboral vietnamita; las preguntas fuera de ese ámbito deben abstenerse (`source: abstain`), pero no se documenta la tasa de abstención ni de falsos positivos.
- Idiomas: los metadatos del repositorio no declaran idiomas; los componentes (PhoBERT, ViT5) son de vietnamita, por lo que no cabe esperar cobertura multilingüe.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; conviene contactar con el autor antes de un despliegue en producción.
- Entrenamiento no documentado: no se especifican dataset, número de tokens ni proceso de ajuste, lo que impide evaluar cobertura, sesgos o riesgo de sobreajuste.
- Riesgo de alucinación: aunque el pipeline aplica validación de evidencias y filtrado temporal, el módulo de NLG (ViT5) puede introducir formulaciones no respaldadas por el grafo; la model card no aporta métricas que lo cuantifiquen.
- Dependencia de versiones: la model card fija `transformers==4.49.0`; actualizaciones del entorno pueden romper la generación con ViT5.
- Repositorio sin tracción observada: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado, sin DOI ni publicación asociada; el código y los pesos no han sido avalados por terceros.
- Tamaño del repositorio (3,1 GB) y código distribuido como archivos Python junto al modelo (`pipeline.py`, `api.py`, `app_gradio.py`): debe revisarse el código antes de ejecutarlo en un entorno de producción.

## Enlaces
- Hugging Face: https://huggingface.co/sevenstars22/legal-kgqa-vn
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código o demos.
