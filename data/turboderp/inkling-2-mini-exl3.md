# turboderp/Inkling-2-Mini-exl3

## Resumen

Inkling-2-Mini-exl3 es la versión cuantizada en formato EXL3 del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines y publicado bajo licencia Apache 2.0. La cuantización la firma turboderp, autor de la librería ExLlamaV3 y referencia habitual en cuantizaciones de alta eficiencia para GPUs de consumo. El pipeline declarado es image-text-to-text, lo que confirma que el modelo base acepta entradas de imagen y texto y genera texto.

El repositorio no incluye la model card del modelo original, por lo que los detalles de arquitectura, número de parámetros, ventana de contexto y datos de entrenamiento del modelo base no están disponibles en la información proporcionada. El tamaño total del repo es de 72,6 GB, coherente con un modelo multimodal de varios miles de millones de parámetros distribuido en múltiples niveles de cuantización.

La relevancia de esta ficha reside en el formato: EXL3 permite ejecutar un modelo multimodal en GPUs de consumo con una degradación de calidad controlada y medible, ofreciendo seis niveles de cuantización desde 2,10 hasta 5,10 bits por peso. Requiere ExLlamaV3 v1.6.8 o la rama `dev`, un dato crítico para cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 en 2.10, 2.60, 3.10, 3.60, 4.10 y 5.10 bits por peso (variantes SC) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3), con ramas por nivel de bpw |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Cuantizador | turboderp |
| Tamano del repo | 72,6 GB |
| Requisito de runtime | ExLlamaV3 v1.6.8 o rama `dev` |
| Descargas | 430 |
| Likes | 27 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, uso de atención lineal, mezcla de expertos, componentes de visión o estrategia de entrenamiento). La model card del repositorio cuantizado se limita a describir el proceso de cuantización y los enlaces a las distintas ramas por bits por peso.

Lo que sí se conoce es el método de cuantización: EXL3 (ExLlamaV3) con variantes etiquetadas como "SC", que aplican cuantización ponderada por sensibilidad de capas y optimización de la escala para minimizar la perplejidad y la divergencia KL respecto al modelo en precisión completa. El autor publica gráficas comparativas de KLD y perplejidad frente al uso de VRAM para cada nivel de bpw, lo que permite elegir el punto de equilibrio entre calidad y memoria. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto a partir de entradas multimodales (imagen y texto), según el pipeline `image-text-to-text` declarado.
- Comprensión de imágenes integrada en el mismo modelo, sin necesidad de un encoder externo separado en el pipeline de Hugging Face.
- Conversación multi-turno: el pipeline image-text-to-text implica soporte de chat, aunque no se detallan las plantillas ni el formato exacto.
- Tool calling y function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y modo agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas no está rellenado.
- Modo thinking explícito, audio u otras modalidades: no disponible.

## Casos de uso

- Análisis de documentos escaneados: el modelo puede recibir una imagen de un documento y generar texto descriptivo o extraído, aprovechando el pipeline image-text-to-text y el nivel de cuantización de 5,10 bpw para maximizar la fidelidad.
- Asistencia en entornos con VRAM limitada: las variantes de 2,10 y 2,60 bpw permiten desplegar un modelo multimodal en GPUs de consumo, algo inviable con los pesos originales.
- Prototipado rápido de aplicaciones visión-lenguaje: con ExLlamaV3 y una de las ramas de 4,10 bpw se obtiene un equilibrio razonable entre calidad y velocidad para validar ideas antes de invertir en infraestructura mayor.
- Descripción automática de imágenes en catálogos o inventarios: el modelo puede generar descripciones textuales de productos a partir de fotografías, integrándose en un pipeline por lotes.
- Evaluación comparativa de cuantizaciones: las gráficas de KLD y perplejidad permiten a un equipo medir el impacto real de cada nivel de bpw antes de fijar el que usarán en producción.
- Investigación sobre eficiencia de inferencia: útil para estudiar cómo degrada la cuantización EXL3 las capacidades multimodales de un modelo concreto, comparando salidas entre ramas.
- Despliegue en estaciones de trabajo con una sola GPU: al requerir ExLlamaV3 y ofrecer versiones de bajo bpw, encaja en entornos de desarrollo locales sin clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor incluye gráficas de divergencia KL y perplejidad frente a VRAM para cada nivel de cuantización, pero no se proporcionan los valores numéricos en el texto de la model card.

## Requisitos de hardware

- El repositorio completo ocupa 72,6 GB, pero cada rama de cuantización se descarga por separado; el espacio en disco necesario corresponde solo a la variante elegida.
- VRAM estimada: proporcional al bpw elegido. La variante de 2,10 bpw es la más ligera y la de 5,10 bpw la más exigente; las gráficas del autor relacionan cada nivel con su consumo de VRAM, aunque los valores concretos no se detallan en el texto.
- GPU recomendadas: no disponible de forma explícita. Por el rango de bpw y el soporte de ExLlamaV3, está pensado para GPUs NVIDIA con soporte de kernels optimizados.
- Compatibilidad con GPU de consumo: plausible en las variantes de 2,10 y 2,60 bpw, pero no confirmada con cifras en la información proporcionada.
- Opciones de despliegue: exclusivamente ExLlamaV3 v1.6.8 o rama `dev`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación rigurosa con alternativas multimodales de tamaño similar.

## Limitaciones y advertencias

- Dependencia estricta de ExLlamaV3 v1.6.8 o la rama `dev`: versiones anteriores no cargarán los pesos.
- La cuantización introduce degradación de calidad; el nivel de 2,10 bpw es el más agresivo y el de 5,10 bpw el más fiel, según las gráficas del autor.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento en idiomas distintos del inglés.
- La licencia Apache 2.0 del repositorio cuantizado permite uso comercial, pero conviene verificar la licencia del modelo base en su repositorio original antes de desplegar.
- No hay datos publicados de benchmarks que permitan estimar el rendimiento real en tareas concretas.
- El campo de idiomas no está cumplimentado, por lo que no se puede garantizar soporte multilingüe.
- El número de descargas (430) y likes (27) es bajo, lo que sugiere poca validación comunitaria hasta la fecha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turboderp/Inkling-2-Mini-exl3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Rama 2.10 bpw: https://huggingface.co/turboderp/Inkling-2-Mini-exl3/tree/sc_2.10bpw
- Rama 2.60 bpw: https://huggingface.co/turboderp/Inkling-2-Mini-exl3/tree/sc_2.60bpw
- Rama 3.10 bpw: https://huggingface.co/turboderp/Inkling-2-Mini-exl3/tree/sc_3.10bpw
- Rama 3.60 bpw: https://huggingface.co/turboderp/Inkling-2-Mini-exl3/tree/sc_3.60bpw
- Rama 4.10 bpw: https://huggingface.co/turboderp/Inkling-2-Mini-exl3/tree/sc_4.10bpw
- Rama 5.10 bpw: https://huggingface.co/turboderp/Inkling-2-Mini-exl3/tree/sc_5.10bpw
