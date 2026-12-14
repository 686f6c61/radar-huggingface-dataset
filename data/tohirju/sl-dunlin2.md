# Tohirju/sl-dunlin2

## Resumen

sl-dunlin2 es un modelo de lenguaje publicado por el usuario Tohirju en Hugging Face bajo un repositorio de acceso restringido (gated). Los metadatos del Hub indican un total de 26.895.998.464 parámetros en los pesos (aproximadamente 26,9 mil millones), lo que lo sitúa en la franja de modelos de tamaño medio-grande, y un repositorio de 99,0 GB, coherente con pesos en precisión de 16 bits junto con posibles ficheros adicionales.

El modelo se distribuye en formato GGUF y está etiquetado como compatible con endpoints y de tipo conversacional, lo que sugiere que está pensado para inferencia local o despliegue en servicios de chat. La ficha del Hub no proporciona información sobre la arquitectura interna, los datos de entrenamiento, los idiomas soportados ni los resultados de evaluación, por lo que buena parte de los detalles técnicos deben considerarse no disponibles.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: se trata de un modelo sin descargas ni interacciones registradas, con licencia "other" y acceso condicionado, lo que implica que su uso comercial y su reproducibilidad no están garantizados por la información pública disponible. Cualquier evaluación seria requiere descargar los pesos tras aceptar las condiciones y ejecutar pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.895.998.464 (según metadatos del Hub) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye ficheros en este formato; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | GGUF (según etiquetas del Hub) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en los metadatos disponibles. El recuento de parámetros (26,9 mil millones) es compatible con un transformer denso de escala media-grande, pero no se confirma ni el tipo de atención, ni si emplea mezcla de expertos, ni si incorpora componentes híbridos. Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del corpus, la existencia de fases de ajuste supervisado, RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal.

La única información estructural fiable es el formato de distribución: el repositorio contiene pesos GGUF, lo que indica que el autor ha preparado el modelo para inferencia con herramientas compatibles con este formato, como llama.cpp u Ollama. La etiqueta "conversational" sugiere un ajuste orientado a diálogo, pero no hay detalles sobre la plantilla de chat ni sobre el formato exacto de los turnos.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" del Hub indica que el modelo está orientado a mantener diálogos multi-turno, aunque no se especifica la calidad ni la longitud de contexto efectiva.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede servirse a través de infraestructuras de inferencia estándar, sin que se detallen los endpoints concretos soportados.
- Inferencia en formato GGUF: al distribuirse en este formato, es apto para motores de inferencia locales y para despliegues con cuantización.
- Capacidades de razonamiento, código, matemáticas, visión, audio o tool calling: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en local: al estar en formato GGUF, puede cargarse en llama.cpp u Ollama para probar un chatbot de diálogo sin depender de servicios en la nube, siempre que el hardware permita alojar un modelo de ~27 mil millones de parámetros cuantizado.
- Evaluación comparativa interna: un equipo puede descargar los pesos tras aceptar las condiciones y medir su rendimiento en tareas propias de generación de texto y diálogo frente a modelos de tamaño similar, dado que no existen benchmarks públicos.
- Despliegue en infraestructura propia con endpoints: la etiqueta de compatibilidad con endpoints permite integrarlo en un servicio de inferencia interno para experimentación controlada.
- Generación de texto en pipelines de procesamiento por lotes: con cuantización adecuada, puede emplearse para resumir o redactar contenido en entornos donde la licencia "other" haya sido revisada por el equipo legal.
- Investigación sobre modelos de escala media: sirve como objeto de estudio para analizar comportamiento conversacional y estabilidad de generación en un modelo de ~27B sin documentación pública.
- Pruebas de integración de motores GGUF: útil para validar que una herramienta de serving (llama.cpp, Ollama u otras) carga correctamente pesos de este tamaño y formato antes de adoptar modelos más documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26,9 mil millones de parámetros, en FP16 se requieren aproximadamente 54 GB solo para los pesos; en cuantización de 8 bits, unos 27 GB; en 4 bits, alrededor de 14-16 GB, sin contar caché KV ni overhead del runtime.
- GPU recomendadas: para FP16, A100 80 GB o H100; para cuantizaciones de 8 bits, A100 40 GB o dos RTX 4090; para 4 bits, una RTX 4090 (24 GB) o una RTX 3090 puede ser suficiente, dependiendo de la longitud de contexto.
- ¿Cabe en GPU de consumo? Sí, en cuantizaciones de 4 bits y con contexto moderado, en tarjetas con 24 GB de VRAM como RTX 3090 o RTX 4090; en 8 bits requiere configuraciones multi-GPU o GPUs profesionales.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; también cabría evaluar servidores compatibles con endpoints, aunque no se detallan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información suficiente sobre arquitectura, contexto, benchmarks ni licencia concreta como para establecer una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se conocen arquitectura, datos de entrenamiento, contexto máximo ni idiomas, lo que impide evaluar su idoneidad para producción.
- Licencia "other" con acceso restringido: es imprescindible revisar las condiciones del repositorio antes de cualquier uso comercial; no se garantiza permiso de uso comercial ni de redistribución.
- Riesgo de alucinación desconocido: sin benchmarks ni evaluaciones publicadas, no hay evidencia sobre la fiabilidad factual del modelo.
- Sesgos no evaluados: al no documentarse la composición del dataset, no es posible anticipar sesgos de género, idioma o dominio.
- Contexto e idiomas no confirmados: no se puede asumir soporte multilingüe ni una ventana de contexto concreta.
- Repositorio sin tracción: cero descargas y cero interacciones en el momento de la consulta, lo que reduce la probabilidad de validación por parte de la comunidad.
- Fecha de creación futura en los metadatos: el registro indica 2026-09-03, lo que conviene verificar antes de tratarlo como un artefacto estable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tohirju/sl-dunlin2
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
