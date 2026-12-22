# nerdmanai/agentic-workflow-router-v1

## Resumen

`agentic-workflow-router-v1` es un clasificador de texto en inglés desarrollado por NerdMan LLC (Milwaukee, Wisconsin, Estados Unidos) que, a partir de una petición empresarial redactada en lenguaje natural, predice cuál de cinco patrones de arquitectura de IA empresarial es el más adecuado: RAG sobre base de conocimiento, orquestación agéntica con uso de herramientas, automatización determinista de flujos, modelo especialista ajustado o flujo con aprobación humana.

El modelo es un ajuste fino de `distilbert/distilbert-base-uncased`, con 66.957.317 parámetros y una ventana de contexto máxima de 512 tokens (longitud de entrenamiento limitada a 128). Su valor diferencial es la latencia: al ser un transformer destilado de tipo encoder, la inferencia se ejecuta en CPU en milisegundos, lo que lo convierte en una etapa de triaje barata delante de sistemas agénticos más grandes y costosos.

Es relevante ahora porque el despliegue de arquitecturas de IA en empresas exige decidir rápidamente entre RAG, agentes, automatización clásica y modelos especializados; este router formaliza esa decisión como una tarea de clasificación supervisada con cinco etiquetas cerradas, entrenada sobre un conjunto sintético propio de 370 peticiones empresariales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT) |
| Parametros totales | 66.957.317 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrenamiento con max_length 128) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder transformer de 6 capas obtenido por destilación de conocimiento de BERT-base. Sobre esa base se ha realizado un ajuste fino supervisado para clasificación de texto de etiqueta única con cinco clases, con una cabeza de clasificación de 5 salidas sobre el token `[CLS]`.

El entrenamiento se realizó durante 6 épocas, con tamaño de lote 16, tasa de aprendizaje 3e-5, longitud máxima de secuencia 128 y ejecución en CPU. El punto de control se seleccionó por macro-F1 de validación (época 4 de 6). El conjunto de datos es un benchmark sintético propio de NerdMan LLC, `nerdmanai/enterprise-agentic-eval-suite`, con 370 peticiones empresariales distintas (74 por clase) repartidas en un 70 % de entrenamiento (259), 15 % de validación (55) y 15 % de test reservado (56), con semilla 42. El autor declara cero solapamiento exacto de texto entre particiones y una similitud coseno TF-IDF máxima de 0,41 entre cualesquiera dos ejemplos. No se menciona uso de RLHF, DPO ni datos de clientes reales.

## Capacidades

- Clasificación de texto de etiqueta única en cinco clases cerradas: `rag_knowledge_base`, `agentic_tool_use`, `workflow_automation`, `fine_tuned_specialist` y `human_in_the_loop`.
- Devuelve puntuaciones por clase (con `top_k=None` se obtienen las cinco probabilidades), lo que permite umbralizar y derivar a revisión humana las peticiones ambiguas.
- Inferencia en CPU con latencia de milisegundos, adecuada para triaje de alto volumen.
- Procesamiento de peticiones en inglés redactadas en lenguaje natural, incluidas descripciones de procesos de negocio, integraciones de API, flujos de datos y requisitos de cumplimiento.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, visión, audio ni modo de pensamiento: es exclusivamente un clasificador.
- No soporta etiquetas think ni cadenas de razonamiento explícitas.

## Casos de uso

- Triaje de preventa y descubrimiento: antes de un taller de arquitectura, el modelo agrupa las solicitudes entrantes de clientes en los cinco patrones y permite priorizar las que requieren diseño agéntico frente a las resolubles con automatización clásica.
- Enrutado previo en pipelines agénticos: se coloca como componente ligero delante de un sistema mayor y decide si la petición debe ir a un recuperador RAG, a un orquestador de herramientas, a un flujo determinista o a una cola con aprobación humana.
- Formularios de admisión de proyectos de IA: al recibir una descripción libre del caso de uso, el clasificador asigna una etiqueta y reduce el tiempo de cualificación manual del equipo de soluciones.
- Enrutado de solicitudes con requisitos regulatorios: las peticiones que mencionan aprobaciones, cumplimiento o decisiones de alto impacto se clasifican como `human_in_the_loop`, lo que permite activar flujos de firma antes de cualquier generación automática.
- Detección de casos que justifican un modelo especializado: peticiones de normalización o clasificación masiva (por ejemplo, normalizar 200.000 currículums) se dirigen a `fine_tuned_specialist` en lugar de a un LLM general, con el consiguiente ahorro de coste por token.
- Filtrado de peticiones de automatización determinista: tareas programadas de exportación, conversión y carga entre sistemas (Salesforce, CSV, SFTP) se enrutan a `workflow_automation`, evitando sobredimensionar la solución con un agente autónomo.
- Docencia y formación técnica: sirve como ejemplo didáctico de clasificación supervisada con DistilBERT para explicar las diferencias entre RAG, agentes, automatización, ajuste fino y revisión humana.
- Control de calidad de catálogos internos: se puede ejecutar sobre descripciones históricas de proyectos para auditar si la arquitectura finalmente implementada coincide con la que el router habría recomendado.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el test reservado de 56 ejemplos:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9821 (55/56) |
| Macro-F1 | 0,9826 |

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| `rag_knowledge_base` | 1,0000 | 0,9167 | 0,9565 | 12 |
| `agentic_tool_use` | 1,0000 | 1,0000 | 1,0000 | 11 |
| `workflow_automation` | 1,0000 | 1,0000 | 1,0000 | 11 |
| `fine_tuned_specialist` | 0,9167 | 1,0000 | 0,9565 | 11 |
| `human_in_the_loop` | 1,0000 | 1,0000 | 1,0000 | 11 |

El único error del test fue una petición de tipo RAG sobre documentos de SLA que se predijo como `fine_tuned_specialist`. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 270 MB de pesos, más el estado de activaciones para secuencias de hasta 512 tokens; en la práctica menos de 1 GB.
- Cabe holgadamente en CPU y en cualquier GPU consumer, incluidas GTX 1060, RTX 3060, RTX 4090 y GPUs integradas; el autor indica que el modelo está pensado para ejecutarse en CPU.
- Tamaño del repositorio en el Hub: 0,3 GB.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (etiqueta `text-embeddings-inference` en el Hub) y endpoints compatibles; no se documentan recetas específicas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma numérica; el autor afirma latencia de milisegundos en CPU.
- Cuantización: no disponible; por el tamaño del modelo no es necesaria para la mayoría de despliegues.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nerdmanai/agentic-workflow-router-v1` | 66,96 M | 512 tokens | Clasificación en 5 clases de arquitectura de IA empresarial | Apache-2.0 | Hugging Face, 0 descargas |
| `distilbert/distilbert-base-uncased` (modelo base) | 66,96 M | 512 tokens | Modelo de lenguaje enmascarado, sin cabeza de clasificación específica | Apache-2.0 | Hugging Face, ampliamente usado |
| `facebook/bart-large-mnli` | ~407 M | 1024 tokens | Clasificación zero-shot por inferencia de entailment | MIT | Hugging Face |

La comparación con `bart-large-mnli` es cualitativa: el router es unas seis veces menor y está especializado en un dominio cerrado, mientras que el modelo de MNLI es genérico y permite etiquetas arbitrarias sin ajuste. No se dispone de resultados de benchmarks comparativos directos entre ambos en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de entrenamiento es sintético y propio del autor (370 ejemplos, 74 por clase), por lo que el modelo puede degradarse ante peticiones reales con jerga sectorial, errores ortográficos o mezcla de idiomas.
- El rendimiento reportado (0,9821 de accuracy) se ha medido sobre apenas 56 ejemplos de test, lo que implica intervalos de confianza amplios; no debe extrapolarse sin una validación propia.
- Solo admite inglés; las peticiones en castellano u otros idiomas no están cubiertas.
- La ventana de contexto efectiva es de 128 tokens durante el entrenamiento (máximo del modelo 512), de modo que peticiones muy largas pueden truncarse y perder señales relevantes.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en peticiones ambiguas que combinan varios patrones (por ejemplo, RAG con aprobación humana); el autor recomienda usar las puntuaciones por clase y umbrales, no solo la etiqueta ganadora.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia; no impone restricciones de uso adicionales.
- El modelo no ejecuta ninguna acción ni genera contenido: cualquier uso en producción debe acompañarse de lógica de enrutado y de validación humana en los flujos clasificados como `human_in_the_loop`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia comunitaria de uso en producción ni soporte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nerdmanai/agentic-workflow-router-v1
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Conjunto de datos: https://huggingface.co/datasets/nerdmanai/enterprise-agentic-eval-suite
- Web del autor: https://nerdmanai.com
- LinkedIn del autor: https://www.linkedin.com/in/anthony-horton-024689457/
- Contacto: hello@nerdmanai.com
- Archivo de resultados de evaluación citado en la model card: `eval_results.json` (en el repositorio del modelo)
- Directorio de datos citado en la model card: `data/` (en el repositorio del modelo)
