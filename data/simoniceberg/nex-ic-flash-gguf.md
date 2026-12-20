# simoniceberg/Nex-IC-Flash-GGUF

## Resumen

Nex-IC-Flash-GGUF es una conversión experimental a formato GGUF del modelo Nex-IC-Flash de Nex-AGI, realizada por el usuario simoniceberg. El modelo base adapta Qwen3.8 Flash Next para tareas de diseño analógico, diseño digital y diseño físico de circuitos integrados (RTL, verificación y diseño de circuitos). Esta conversión está pensada específicamente para ejecutarse con DwarfStar, un motor de inferencia local orientado a generación RTL.

La relevancia de esta ficha radica en que se trata de una cuantización de gran tamaño (146,61 GB en Q2 y 176,68 GB en Q4) que incluye 102,4 GB de tablas de búsqueda en BF16 leídas desde SSD, lo que condiciona fuertemente su despliegue. El modelo está etiquetado como versión experimental v0.1 y la propia model card indica que la subida de archivos estaba en curso en el momento de su publicación. No se dispone de datos sobre arquitectura, número de parámetros, longitud de contexto nativa ni idiomas soportados más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base deriva de Qwen3.8 Flash Next) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como spec nativa; la model card usa 16K en los ejemplos de ejecución |
| Tipos de cuantizacion | Q2_K (IQ2_XXS, con 32.768 tokens de calibración de material IC) y Q4_K-MXFP4 (conversión directa Q4) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en los tags) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base Nex-IC-Flash ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La model card indica únicamente que Nex-IC-Flash adapta Qwen3.8 Flash Next para tareas de diseño analógico, digital y físico, lo que sugiere un ajuste fino sobre el checkpoint de Qwen.

En cuanto a la conversión a GGUF, destaca un detalle técnico poco habitual: cada archivo incluye 102,4 GB de tablas de búsqueda en BF16 que se leen desde SSD durante la inferencia. La variante Q2 se calibró con 32.768 tokens de material de circuitos integrados, mientras que la Q4 es una conversión directa. La model card advierte que los cargadores GGUF genéricos no están verificados y que el modelo se probó exclusivamente con DwarfStar en una DGX Spark GB10.

## Capacidades

- Generación de RTL (lenguajes de descripción de hardware) para diseño digital.
- Verificación de circuitos y tareas de diseño físico.
- Diseño analógico de circuitos (evaluado con AnalogPortBench).
- Razonamiento con modo de pensamiento (thinking) configurable, aunque las pruebas publicadas se hicieron con thinking desactivado.
- Procesamiento de entrada de texto (la model card indica que se ha probado con entrada de texto).
- No hay información disponible sobre soporte de tool calling, function calling, agentes o capacidades multilingües.

## Casos de uso

- Generación de RTL en flujo local: el modelo puede producir descripciones de hardware a partir de especificaciones textuales, ejecutándose en local con DwarfStar sobre una DGX Spark GB10, lo que resulta adecuado para entornos con requisitos de confidencialidad sobre el diseño.
- Verificación de circuitos digitales: puede emplearse para generar bancos de pruebas o comprobaciones sobre módulos RTL existentes, aprovechando su ajuste específico a tareas de verificación.
- Diseño analógico asistido: con un presupuesto de salida amplio (la model card reporta hasta 98.304 tokens en pruebas de razonamiento máximo), puede abordar tareas de diseño analógico como amplificadores operacionales de transconductancia.
- Prototipado de circuitos en investigación: útil en laboratorios que necesitan explorar variantes de diseño sin depender de servicios en la nube, aunque con la advertencia de verificar independientemente los diseños generados.
- Evaluación de cuantizaciones para EDA: la propia conversión sirve como caso de estudio para medir el impacto de Q2 frente a Q4 en tareas de generación RTL y analógica.
- Integración en pipelines de diseño con servidor HTTP local: el servidor DwarfStar expone una API compatible con `/v1/models`, lo que permite conectarlo a herramientas propias de flujo de diseño.

## Benchmarks y rendimiento

La model card proporciona resultados de pruebas propias sobre estas cuantizaciones, no del checkpoint original:

| Variante | CVDP easy | AnalogPortBench | Límite de salida alcanzado (analógico) |
|---|---|---|---|
| Q2 IC32k | 24/40 | 2/54 | 21 |
| Q4 | 24/40 | 0/54 | 4 |

Estas pruebas se realizaron con un único intento a temperatura cero y thinking desactivado, con límites de 2.048 y 4.096 tokens generados respectivamente. La model card advierte que los protocolos difieren de los de Nex-AGI, por lo que la diferencia de puntuación no mide la pérdida por cuantización.

Como referencia, Nex-AGI reporta para el checkpoint original 85,4 % en CVDP Verified (con agent harness) y 35,2 % en AnalogPortBench con el máximo esfuerzo de razonamiento y un presupuesto de salida de 96K.

## Requisitos de hardware

- VRAM estimada: 49,61 GiB para la variante Q2 a 16K de contexto y 77,62 GiB para la variante Q4 a 16K de contexto, según la model card.
- Almacenamiento: los archivos pesan 146,61 GB (Q2) y 176,68 GB (Q4), e incluyen 102,4 GB de tablas de búsqueda en BF16 que se leen desde SSD, por lo que se requiere almacenamiento SSD de alta velocidad.
- GPU probada: DGX Spark GB10.
- No cabe en GPU de consumo convencional: los requisitos de memoria y almacenamiento superan ampliamente lo disponible en tarjetas como RTX 4090.
- Opciones de despliegue: DwarfStar en la revisión probada (commit dd23541a2df726dae82fbba1cbb4fb233a6e5f02). Los cargadores GGUF genéricos no están verificados.
- Comando de ejemplo: `./ds4-server --model Nex-IC-Flash-IQ2_XXS-Q2_K.gguf --host 127.0.0.1 --port 8000 --ctx 16384`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (generación RTL y diseño de circuitos) en la información proporcionada. La única referencia disponible es el propio checkpoint original Nex-IC-Flash de Nex-AGI, frente al cual esta conversión presenta las diferencias de cuantización descritas en la sección de benchmarks.

## Limitaciones y advertencias

- Conversión experimental v0.1: la model card indica que la subida de archivos estaba en curso y que el aviso se retiraría tras verificar la lista completa de archivos y tamaños.
- Cargadores GGUF genéricos no verificados: solo se probó con DwarfStar en una revisión concreta.
- Dependencia de SSD: cada archivo incluye 102,4 GB de tablas de búsqueda en BF16 leídas desde SSD, lo que condiciona el rendimiento y el hardware necesario.
- Resultados de benchmarks limitados: las pruebas son de un único intento a temperatura cero y con thinking desactivado; en AnalogPortBench la variante Q4 obtuvo 0/54 y tres respuestas contuvieron UTF-8 mal formado.
- En una prueba de razonamiento máximo, Q2 alcanzó 98.304 tokens sin devolver un netlist en un OTA de cinco transistores.
- Licencia Qwen Community License 1.0: es necesario revisar las condiciones de uso comercial antes de desplegar el modelo en producción.
- Verificación obligatoria: la model card recomienda verificar independientemente los diseños generados antes de usarlos.
- Idiomas soportados no disponibles; solo se ha probado con entrada de texto.
- Sesgos conocidos y riesgo de alucinación: no disponibles de forma explícita, aunque los fallos observados en tareas analógicas (respuestas inválidas, límites de salida alcanzados) apuntan a una fiabilidad limitada en ese dominio.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/simoniceberg/Nex-IC-Flash-GGUF
- Modelo base Nex-IC-Flash: https://huggingface.co/nex-agi/Nex-IC-Flash
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/nex-agi/Nex-IC-Flash/tree/70ebbec752ece1b3c94b2e25b5fdde2acc588051
- Repositorio DwarfStar (revisión probada): https://github.com/antirez/ds4/tree/dd23541a2df726dae82fbba1cbb4fb233a6e5f02
- Licencia y citación del modelo original: https://huggingface.co/nex-agi/Nex-IC-Flash#license--citation
- Documentación de calibración y benchmarks (referenciada en la model card): BENCHMARKS.md y measurements.json dentro del repositorio de la conversión.
