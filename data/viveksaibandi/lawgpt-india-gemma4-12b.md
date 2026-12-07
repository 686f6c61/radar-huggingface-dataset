# viveksaibandi/lawgpt-india-gemma4-12b

## Resumen

LawGPT-India v2 es un adaptador LoRA de especialización legal construido sobre el modelo instructivo `google/gemma-4-12B-it`. Lo desarrolla un equipo de la Vardhaman College of Engineering (Hyderabad, India), liderado por Vivek Sai Bandi, y su objetivo es corregir un fallo concreto de los modelos generalistas: la tendencia a citar secciones obsoletas del Código Penal indio de 1860 (IPC), del Código Procesal Penal de 1973 (CrPC) y de la Ley de Pruebas de 1872 (IEA), en lugar de las normas que los sustituyeron el 1 de julio de 2024.

El adaptador cubre la llamada "trilogía penal de 2023": Bharatiya Nyaya Sanhita (BNS), Bharatiya Nagarik Suraksha Sanhita (BNSS) y Bharatiya Sakshya Adhiniyam (BSA). La propuesta metodológica, bautizada como "Scaling Down, Not Up", consiste en adaptar un modelo abierto de 12B mediante fine-tuning eficiente en parámetros (PEFT) en lugar de entrenar un modelo legal desde cero, reduciendo coste y requisitos de infraestructura.

El adaptador pesa 501 MB, se distribuye en safetensors con la librería PEFT y está pensado para despliegues en infraestructura propia o dedicada donde la confidencialidad de los datos legales es un requisito. Su alcance es deliberadamente acotado: derecho penal indio, en inglés, con soporte de mapeo entre el articulado antiguo y el nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base `google/gemma-4-12B-it`) + adaptador LoRA PEFT |
| Parametros totales | 12B en el modelo base; adaptador LoRA de 501 MB (2,15 % de parámetros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | BF16 nativo; el autor menciona conversión a GGUF `Q4_K_M` y MLX para inferencia en el borde |
| Idiomas soportados | Inglés (terminología legal india: BNS, BNSS, BSA, IPC, CrPC, IEA) |
| Licencia | Gemma Terms of Use (heredada del modelo base) |
| Formato de pesos | Safetensors (adaptador LoRA); el modelo base en formato nativo de Transformers |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer causal denso de 12B parámetros en versión instructiva. La configuración LoRA emplea rango `r=64`, `alpha=128` y entrenamiento en bfloat16 nativo, lo que supone un 2,15 % de parámetros entrenables sobre el total. El adaptador resultante ocupa 501 MB.

El conjunto de entrenamiento consta de aproximadamente 15.000 pares de instrucción-respuesta con una longitud media de unas 288 tokens, centrados en el articulado de la trilogía penal de 2023 y en el mapeo desde las normas derogadas. La model card no detalla la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO posteriores al fine-tuning supervisado. Tampoco se especifica el número total de tokens de entrenamiento ni la ventana de contexto empleada durante el ajuste. La innovación principal no es arquitectónica sino metodológica: demostrar que un adaptador de bajo rango sobre un modelo abierto de 12B puede cubrir una transición normativa completa con un coste de entrenamiento reducido.

## Capacidades

- Navegación y búsqueda de articulado: identifica las secciones aplicables de BNS, BNSS y BSA a partir de consultas o narrativas fácticas.
- Mapeo de transición normativa: traduce referencias de IPC, CrPC e IEA a sus equivalentes en BNS, BNSS y BSA.
- Identificación de delitos de nueva codificación: por ejemplo, BNS 103(2) (linchamiento), BNS 106(2) (fuga tras accidente), BNS 111 (crimen organizado) y BNS 304 (arrebato de bienes).
- Triaje de FIR y resúmenes procedimentales: cubre figuras como el Zero FIR / e-FIR (BNSS 173) y la libertad bajo fianza anticipada (BNSS 482).
- Soporte educativo y de decisión: orientado a estudiantes de Derecho, paralegales, clínicas de asistencia jurídica e investigadores.
- Generación de texto conversacional multi-turno en inglés con terminología legal india.
- Integración con pipelines RAG sobre textos oficiales (Bare Acts de `legislative.gov.in`) y sentencias judiciales.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso en la información disponible.

## Casos de uso

- Triaje de denuncias en clínicas de asistencia jurídica: el adaptador recibe una narrativa fáctica y devuelve las secciones de BNS y BNSS potencialmente aplicables, lo que permite a un paralegal preparar la consulta con un abogado antes de la revisión formal.
- Migración de expedientes y bases de datos jurídicas: un despacho o una editorial legal puede procesar corpus históricos con referencias a IPC, CrPC e IEA y obtener la correspondencia con la normativa de 2023 para actualizar índices y sistemas de búsqueda.
- Formación de estudiantes de Derecho: el modelo sirve como tutor de articulado, respondiendo preguntas sobre qué sección regula una conducta y qué pena contempla, con la advertencia de verificación contra el texto oficial.
- Asistencia a la redacción de borradores internos: con un pipeline RAG sobre los Bare Acts oficiales, el adaptador puede generar borradores de memorandos o resúmenes procedimentales que después revisa un abogado colegiado.
- Investigación académica sobre transiciones normativas: el modelo facilita la comparación entre el articulado derogado y el vigente, útil para estudios de política criminal y análisis legislativo.
- Despliegue en infraestructura privada: al ser un adaptador de 501 MB sobre un modelo abierto, puede ejecutarse en servidores propios o en el borde (GGUF Q4_K_M, MLX) para organizaciones que no pueden enviar consultas legales a APIs externas.
- Verificación de cumplimiento en departamentos jurídicos internos: permite comprobar si una referencia normativa citada en un documento interno sigue vigente o ha sido sustituida por la trilogía de 2023.

## Benchmarks y rendimiento

La model card menciona una suite de estrés de 12 sondas adversariales, de las cuales el modelo superó 10 (10/12). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Prueba | Resultado | Contexto |
|---|---|---|
| Suite de sondas adversariales (12 casos) | 10/12 superadas | Incluye consultas sobre secciones inexistentes como BNS 999 |

## Requisitos de hardware

- VRAM para inferencia en BF16: 24 GB o más, según indica el autor en la model card.
- GPU recomendadas: A100, H100 o cualquier GPU con al menos 24 GB de VRAM para BF16. Una RTX 4090 (24 GB) es el mínimo práctico en el segmento consumer.
- Cuantización: el adaptador puede fusionarse con `merge_and_unload()` y convertirse a GGUF `Q4_K_M` o MLX, lo que reduce los requisitos y permite inferencia offline en el borde.
- Opciones de despliegue: Transformers + PEFT (flujo documentado), llama.cpp/Ollama vía GGUF, MLX en Apple Silicon. No se documenta soporte específico para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisito adicional: acceso aprobado al modelo base `google/gemma-4-12B-it` en Hugging Face.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LawGPT-India v2 (este) | 12B base + LoRA | No disponible | Derecho penal indio (BNS/BNSS/BSA) | Gemma Terms of Use | Hugging Face, 40 descargas |
| `google/gemma-4-12B-it` (base) | 12B | No disponible | Generalista instructivo | Gemma Terms of Use | Hugging Face |
| Modelos legales generalistas en inglés | No disponible | No disponible | Derecho genérico, sin foco en India | Variable | Variable |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Alucinación ante secciones inexistentes: en la suite de estrés, el modelo respondió a una consulta sobre BNS 999 (cuando el BNS tiene 358 secciones) en lugar de rechazarla, porque el dataset de entrenamiento contenía solo ejemplos positivos sin pares de rechazo.
- Tendencia a respuestas concisas: entrenado con pares de unas 288 tokens, tiende a priorizar el mapeo de secciones y omitir detalles secundarios como las marcas de fianza o de delito cognoscible, salvo que se soliciten explícitamente.
- Alcance restringido: solo derecho penal indio y solo en inglés; no cubre derecho civil, societario ni lenguas regionales de la India.
- No apto para asesoramiento jurídico autónomo ni para decisiones de imputación, sentencia u opiniones vinculantes sin revisión de un abogado cualificado.
- No debe desplegarse en flujos de alto riesgo sin verificación externa contra el texto oficial del Bare Act.
- Recomendación del autor: combinar el adaptador con una comprobación determinista de rangos de secciones (BNS 1-358, BNSS 1-531, BSA 1-170) o con un pipeline RAG sobre los textos oficiales.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a las condiciones de Google para la familia Gemma, que deben revisarse antes de un despliegue en producción.
- El modelo base requiere aprobación de acceso en Hugging Face, lo que condiciona la reproducibilidad del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viveksaibandi/lawgpt-india-gemma4-12b
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Textos oficiales de la legislación india: https://legislative.gov.in
- Artículo asociado: "Scaling Down, Not Up: Domain-Specialised Legal Reasoning for India's 2023 Criminal Law Transition Using Parameter-Efficient Fine-Tuning" (manuscrito de proyecto, Vardhaman College of Engineering; sin URL pública en la información disponible)
