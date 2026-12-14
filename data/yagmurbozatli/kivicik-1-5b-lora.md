# yagmurbozatli/Kivicik-1.5B-LoRA

## Resumen

Kivicik-1.5B-LoRA es un ajuste fino (LoRA) del modelo Qwen/Qwen2.5-1.5B-Instruct desarrollado por el usuario yagmurbozatli como proyecto de fin de curso del bootcamp de IA aplicada de Tech Istanbul. El modelo está diseñado para actuar como chatbot de atención al cliente de Kivi Elektronik A.Ş., una empresa ficticia de electrónica, respondiendo preguntas de clientes a partir de un manual corporativo mediante recuperación aumentada (RAG) y llamadas a herramientas.

La arquitectura subyacente es la del transformer decoder-only de Qwen2.5 con 1.500 millones de parámetros, sobre el que se aplica un adaptador LoRA. El flujo de trabajo combina un índice vectorial en Chroma construido con embeddings del modelo mpnet, cuatro herramientas específicas (búsqueda en manual, búsqueda en tabla, calculadora y consulta de precios) y un conjunto de datos de entrenamiento y evaluación generado específicamente para el dominio.

Se trata de un artefacto educativo de nicho, no de un modelo de propósito general: su relevancia es demostrativa de un pipeline completo de RAG más function calling sobre un modelo pequeño, y su utilidad práctica queda limitada al dominio de la empresa ficticia para la que fue entrenado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-1.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (la model card está en turco y el caso de uso es turco, pero no se declara oficialmente) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,2 GB, compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar, y se ajusta mediante LoRA. El pipeline descrito en la model card incluye: división del manual corporativo en fragmentos (chunking), indexación de esos fragmentos en Chroma con embeddings del modelo mpnet, exposición de una herramienta de búsqueda en el manual conectada a un agente, y construcción de conjuntos de datos de entrenamiento y evaluación con tokenización, construcción de etiquetas, truncado y eliminación de ejemplos completamente enmascarados.

Las herramientas expuestas al modelo son cuatro: `rehberde_ara(metin)`, que devuelve los tres fragmentos más cercanos del manual por similitud; `tablo_ara(deger)`, que devuelve las filas cuya columna clave contiene el valor; `hesapla(ifade)`, que evalúa expresiones aritméticas con las cuatro operaciones básicas; y `fiyat_goster(urun)`, que busca un producto en la columna clave y devuelve su precio. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO; el ajuste se presenta como supervisado sobre datos construidos para el dominio.

## Capacidades

- Generación de texto conversacional en turco orientada a atención al cliente.
- Llamada a funciones (function calling) con cuatro herramientas de dominio: búsqueda en manual, búsqueda en tabla, cálculo aritmético y consulta de precios.
- Razonamiento multi-paso dentro de un agente: el modelo decide cuándo invocar una herramienta y cómo encadenar la respuesta.
- Recuperación aumentada (RAG) sobre un índice Chroma construido con embeddings mpnet.
- Extracción de identidad: según las métricas, identifica el nombre del cliente (0,60 de acierto) y la marca (1,00).
- No se documentan capacidades de visión, audio, modo de razonamiento extendido ni soporte multilingüe declarado.

## Casos de uso

- Atención al cliente automatizada sobre un manual corporativo: el modelo responde consultas de clientes recuperando los tres fragmentos más relevantes del manual mediante `rehberde_ara`, lo que permite respuestas fundamentadas en documentación oficial en lugar de conocimiento paramétrico.
- Consulta de precios de producto: `fiyat_goster(urun)` permite al modelo devolver el precio exacto de un artículo a partir de una tabla estructurada, evitando que el modelo invente cifras.
- Cálculos de presupuesto en conversación: `hesapla(ifade)` resuelve operaciones aritméticas de cuatro operaciones, útil para totales de pedido o descuentos sin depender de la capacidad aritmética del modelo.
- Búsqueda estructurada en tablas de inventario: `tablo_ara(deger)` devuelve filas que contienen un valor en la columna clave, adecuado para consultas del tipo "¿qué referencias hay de esta categoría?".
- Prototipo educativo de agente con herramientas: sirve como ejemplo reproducible de un pipeline completo (chunking, embeddings, Chroma, agente, LoRA) para cursos y bootcamps de IA aplicada.
- Base para ajustes de dominio en pymes: el patrón (modelo de 1,5B más LoRA más herramientas) es replicable en empresas con manuales y catálogos propios, con coste de cómputo bajo.
- Enrutamiento de consultas internas: por su tamaño, puede desplegarse en una GPU de consumo para prefiltrar y clasificar consultas antes de derivarlas a un modelo mayor.

## Benchmarks y rendimiento

La model card solo publica métricas internas de validación antes y después del ajuste, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se reproducen tal cual:

| Metrica | Antes | Despues |
|---|---|---|
| kimlik_ad (identidad, nombre) | 0,00 | 0,60 |
| kimlik_isaret (identidad, marca) | 0,00 | 1,00 |
| ajan_json (formato JSON del agente) | 0,78 | 0,96 |
| ajan_arac (selección de herramienta) | 0,00 | 0,91 |
| rag_hakem (evaluación RAG) | 0,38 | 0,38 |
| rag_isaret (marcado RAG) | 0,00 | 1,00 |
| sure_sn (duración en segundos) | 187,00 | 255,00 |

No se han publicado resultados de benchmarks estándar en la información disponible. Destaca que la métrica `rag_hakem` no mejora con el ajuste (0,38 en ambos casos) y que el tiempo de ejecución aumenta de 187 a 255 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en FP16 para los 1,5B parámetros del modelo base, más el adaptador LoRA (repo de 0,2 GB); en cuantización de 8 bits bajaría a unos 1,5-2 GB y en 4 bits a alrededor de 1 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 con margen; A100, H100 o L40S para despliegues concurrentes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servir el modelo base con el adaptador, llama.cpp u Ollama si se convierte a GGUF (no se proporciona esa conversión).
- Latencia y throughput: no disponibles; la única referencia temporal es la duración de la evaluación (255 segundos tras el ajuste frente a 187 antes), sin especificar el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kivicik-1.5B-LoRA | 1,5B + LoRA | no disponible | no disponible | Hugging Face (0 descargas) | Ajuste de dominio para Kivi Elektronik; solo métricas internas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (según documentación del base) | Apache 2.0 (según el base) | Hugging Face, ampliamente adoptado | Modelo base sin ajuste de dominio; propósito general |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens (según documentación del base) | Apache 2.0 (según el base) | Hugging Face | Mayor capacidad a costa de más VRAM |
| Llama 3.2 1B Instruct | 1B | 128.000 tokens (según documentación del base) | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con contexto mayor |

La comparación con el modelo base es la más relevante: Kivicik añade comportamiento de agente y herramientas de dominio, pero no documenta mejoras en benchmarks generales ni en la métrica de calidad RAG.

## Limitaciones y advertencias

- Modelo educativo: la propia model card indica que se desarrolló con fines de formación, no para producción.
- Dominio cerrado: entrenado para una empresa ficticia (Kivi Elektronik A.Ş.); fuera de ese manual y catálogo su comportamiento no está validado.
- Licencia no declarada: no se especifica licencia, lo que impide determinar si el uso comercial es posible; además, la licencia del modelo base Qwen2.5 debe respetarse.
- Métricas limitadas: solo se publican métricas internas de validación; no hay benchmarks estándar ni evaluación independiente.
- Calidad RAG estancada: la métrica `rag_hakem` no mejora tras el ajuste (0,38), lo que sugiere problemas de fundamentación en las respuestas recuperadas.
- Identificación de nombre incompleta: `kimlik_ad` alcanza solo 0,60, por lo que la captura del nombre del cliente falla en un 40 % de los casos evaluados.
- Riesgo de alucinación: al ser un modelo de 1,5B sin evaluación de fidelidad, puede inventar precios o políticas si las herramientas no devuelven resultados.
- Idiomas: no se declara soporte multilingüe; el caso de uso y los datos son en turco.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, sin señales de mantenimiento.
- Contexto no confirmado: aunque el base Qwen2.5-1.5B-Instruct soporta ventanas largas, la model card no confirma la longitud efectiva tras el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/yagmurbozatli/Kivicik-1.5B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo de embeddings mpnet: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Chroma (base de datos vectorial): https://www.trychroma.com/
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
