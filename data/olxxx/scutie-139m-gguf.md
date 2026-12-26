# olxxx/Scutie-139M-GGUF

## Resumen

Scutie-139M es un modelo de lenguaje monolítico de tipo decoder-only transformer de 139 millones de parámetros, implementado y entrenado desde cero en PyTorch nativo por el autor olxxx. Se distribuye en este repositorio en formato GGUF (cuantizaciones F16, Q8_0 y Q4_K_M) listo para inferencia directa con llama.cpp, y está orientado a generación de texto conversacional en chino e inglés con una longitud de contexto nativa de 1024 tokens.

El modelo cubre un nicho de LLMs compactos y entrenables en hardware de consumidor: con 151,9 millones de parámetros de pesos en el Hub y ficheros de entre 95 MB (Q4_K_M) y 290 MB (F16), es un candidato para experimentación local, prototipado rápido y despliegue en dispositivos con memoria muy limitada. Su relevancia radica en la combinación de licencia Apache 2.0, portabilidad nativa a llama.cpp y documentación de proyecto (GitHub y ModelScope) que incluye el pipeline completo de entrenamiento y los datasets.

Este repositorio es únicamente una conversión a GGUF del modelo original; el autor no publica información específica sobre datos de entrenamiento, benchmarks ni hiperparámetros en la model card, por lo que esos apartados se documentan con los datos disponibles y "no disponible" cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (según implementación PyTorch del proyecto Scutie; detalles de atención y normalización no disponibles) |
| Parametros totales | 151.879.680 según metadatos del Hub (etiquetado por el autor como 139M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (contexto nativo) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Scutie-139M es un transformer decoder-only implementado y entrenado desde cero en PyTorch nativo, sin depender de frameworks de alto nivel, según indica la model card. La longitud de contexto nativa es de 1024 tokens, un valor reducido que condiciona los casos de uso y obliga a segmentar conversaciones largas o recurrir a técnicas de truncado/resumen.

No se dispone en la información proporcionada de datos detallados sobre número de tokens de entrenamiento, composición del corpus, uso de RLHF/DPO ni innovaciones técnicas como decoding especulativo o atención linear. El autor remite guía de código y pipeline de entrenamiento al repositorio de GitHub y a ModelScope, donde se publican además los datasets originales. La distribución GGUF es una conversión de los pesos originales y no incorpora cambios arquitectónicos; la cuantización Q8_0 se marca como recomendada por el autor y Q4_K_M como la de menor tamaño.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento básico y continuaciones de contexto (limitado por los 1024 tokens de ventana).
- Soporte de chat multi-turno mediante plantilla de conversación, según el tag `conversational` del Hub.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- Ejecución local en llama.cpp con ficheros GGUF.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento extendido (etiquetas think no mencionadas en la model card).

## Casos de uso

- Prototipado de asistentes conversacionales en local: permite montar un chatbot bilingüe chino-inglés con llama.cpp en portátiles o máquinas sin GPU dedicada, usando la cuantización Q4_K_M (95,5 MB) para iterar rápido.
- Educación e investigación sobre entrenamiento desde cero: el proyecto Scutie incluye código y pipeline en PyTorch, por lo que este checkpoint sirve como referencia reproducible para estudiar el entrenamiento de LLMs de escala reducida.
- Aplicaciones embebidas o edge con memoria muy restringida: el fichero Q4_K_M de ~95 MB cabe en dispositivos con 1 GB de RAM o VRAM, útil para demos offline en móviles, Raspberry Pi o similar vía llama.cpp.
- Clasificación y etiquetado ligero de textos cortos: con 1024 tokens de contexto, es adecuado para tareas de zero/few-shot sobre fragmentos breves (títulos, reseñas, tickets) donde no se requieren razonamientos largos.
- Generación de texto creativo de longitud corta en chino e inglés: poemas, descripciones de producto o respuestas FAQs con prompts cortos, aprovechando la naturaleza conversacional del tag del Hub.
- Pruebas de integración en pipelines con endpoints compatibles: el tag `endpoints_compatible` facilita conectar el modelo a clientes HTTP estilo OpenAI para validar flujos de deployment antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~0,6 GB con F16 (290 MB de pesos más contexto y caché KV), ~0,4 GB con Q8_0 y ~0,2 GB con Q4_K_M para una ventana de 1024 tokens.
- GPU recomendadas: cualquier GPU consumer con ≥1 GB de VRAM es suficiente (GTX 1050, RTX 3050, RTX 4060, RTX 4090 sobran ampliamente). En datacenter, A100/H100 no son necesarias y resultarían desproporcionadas.
- Cabe en GPU consumer y también en CPU (incluso ARM y Raspberry Pi) mediante llama.cpp.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF), Ollama (importando el GGUF), y servidores compatibles con endpoints OpenAI mediante llama.cpp server. vLLM y TGI no soportan GGUF de forma nativa para este formato y no están documentados para este modelo.
- Latencia y throughput: no disponibles; con 139M de parámetros en CPU moderna el throughput típico de modelos de esta escala en llama.cpp es del orden de decenas de tokens por segundo en Q4_K_M, pero el dato no está publicado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Scutie-139M-GGUF | 151,9M (etiquetado 139M) | 1024 | Apache 2.0 | GGUF (F16/Q8_0/Q4_K_M) | Hugging Face, ModelScope, GitHub |
| Modelos comparables de tamano ~100-200M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada modelos comparables concretos del mismo tamaño ni del mismo autor; no disponibles.

## Limitaciones y advertencias

- Sesgos y calidad limitada: al tratarse de un modelo de 139M parámetros entrenado desde cero, el riesgo de alucinación y de respuestas incoherentes en dominios especializados es alto.
- Ventana de contexto muy corta (1024 tokens): no apta para documentos largos, historiales extensos ni tareas multi-step complejas.
- Solo chino e inglés: sin cobertura multilingüe adicional, y con calidad previsiblemente desigual entre ambos idiomas.
- Sin capacidades documentadas de tool calling, agentes, visión o razonamiento extendido; no usar en pipelines que requieran function calling.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento que sostenga decisiones en producción.
- Licencia Apache 2.0: permite uso comercial del modelo y del código del proyecto, pero los datos de entrenamiento conservan las licencias originales de los corpus upstream, por lo que conviene revisar las condiciones del dataset antes de usos comerciales sensibles.
- Conversión GGUF: es un repositorio de formato, no el checkpoint original; para el entrenamiento o fine-tuning debe usarse el modelo base de ModelScope/GitHub.
- Repositorio recién creado (26-12-2026) con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/olxxx/Scutie-139M-GGUF
- GitHub del proyecto (código, entrenamiento y documentación): https://github.com/olxxx/Scutie
- ModelScope (pesos originales y datasets): https://www.modelscope.cn/models/olxxxx/Scutie
