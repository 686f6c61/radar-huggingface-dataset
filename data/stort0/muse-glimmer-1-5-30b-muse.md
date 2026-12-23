# stort0/Muse-Glimmer-1.5-30B-Muse

## Resumen

Muse-Glimmer-1.5-30B-Muse es un empaquetado de pesos cuantizados del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario stort0 bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una conversión optimizada para el motor de inferencia propio del autor, stort0/muse, con el objetivo declarado de ejecutarse en tarjetas NVIDIA RTX de 16 GB (5080, 5070 Ti y 5060 Ti) manteniendo una ventana de contexto de 262K tokens a plena velocidad.

El paquete incluye los pesos del modelo, un proyector multimodal (mmproj) y una cabeza DFlash, lo que indica capacidades de visión y decodificación especulativa. La cuantización se realizó a partir de los pesos oficiales BF16 y NVFP4 empleando la matriz de importancia (imatrix) de Unsloth, combinando formatos IQ3/IQ4 para las capas MLP y NVFP4 para atención, embeddings y cabeza de salida.

Su relevancia actual radica en que demuestra una estrategia de despliegue muy agresiva en memoria: un modelo de 30B con contexto de 262K en 16 GB de VRAM mediante cuantización mixta y decodificación especulativa. Sin embargo, al ser un repositorio sin descargas ni validación comunitaria, debe tratarse como material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de visión y cabeza DFlash (decodificación especulativa); detalles internos no disponibles |
| Parametros totales | 30B (según nombre del modelo base); desglose exacto no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262K tokens (según model card) |
| Tipos de cuantizacion | Mixta: IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, NVFP4, MXFP8, BF16 y F32 para normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos cuantizados propietarios del motor stort0/muse (incluye mmproj y cabeza DFlash); no se indica GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

El modelo deriva de meta-models/Muse-Glimmer-1.5-30B, un modelo multimodal de 30B parámetros con torre de visión. El empaquetado de stort0 no añade entrenamiento: aplica cuantización con imatrix de Unsloth sobre los pesos oficiales BF16 y NVFP4 del modelo base. La distribución de tensores es la siguiente: 156 tensores MLP en IQ3_XXS (71), IQ3_S (37), IQ4_XS (47) y Q4_K (1), unos 8.696 MiB; 106 tensores de atención, embeddings y cabeza en NVFP4, unos 3.819 MiB; 209 tensores de normas en F32, unos 2,6 MiB; 85 tensores del asistente DFlash (40 NVFP4, 13 BF16 sin procesar y 32 normas F32), unos 1.783 MiB; 659 tensores de la torre de visión (409 BF16, 150 MXFP8, 50 NVFP4 y 50 F32), unos 1.650 MiB; y 4 blobs de tokenizador, unos 9,9 MiB. El total del repositorio es de 16,7 GB.

La innovación técnica principal es la combinación de cuantización mixta por tipo de capa (agresiva en MLP, más conservadora en atención y visión) con una cabeza DFlash de decodificación especulativa, que permite acelerar la generación autoregresiva manteniendo el contexto largo dentro de 16 GB de VRAM. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base de 30B.
- Capacidades multimodales de visión: el paquete incluye torre de visión y proyector mmproj.
- Decodificación especulativa mediante cabeza DFlash, orientada a reducir latencia en generación.
- Ventana de contexto de 262K tokens, adecuada para documentos extensos y conversaciones multi-turno largas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 262K tokens de contexto, el modelo puede ingerir informes, contratos o expedientes completos y responder preguntas sobre ellos sin trocear el texto, algo útil en entornos legales o de auditoría.
- Procesamiento de imágenes con contexto textual largo: gracias a la torre de visión incluida, se pueden combinar capturas de pantalla, diagramas o páginas escaneadas con instrucciones extensas, por ejemplo para extraer datos estructurados de documentación técnica.
- Asistentes de código en estación de trabajo local: al caber en RTX de 16 GB, permite autocompletado y explicación de código en local sin enviar código propietario a la nube, con la ventaja de privacidad y coste cero por token.
- Prototipado de agentes con memoria larga: el contexto de 262K facilita mantener historiales de conversación y resultados de herramientas en una sola ventana, útil para pruebas de pipelines agénticos en local.
- Investigación sobre cuantización y decodificación especulativa: el repositorio sirve como caso de estudio reproducible de cuantización mixta con imatrix y cabeza DFlash sobre un modelo de 30B.
- Despliegue en hardware de consumo para demos: con una RTX 5080 o 5070 Ti de 16 GB se puede montar una demo interactiva multimodal sin infraestructura de servidor, usando el motor stort0/muse.
- Evaluación comparativa de cuantizaciones: los distintos formatos presentes (IQ3, IQ4, NVFP4, MXFP8) permiten medir el impacto de cada precisión en calidad y velocidad dentro de un mismo paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB, según la model card, para ejecutar con contexto de 262K tokens a plena velocidad. El repositorio ocupa 16,7 GB en disco.
- GPU objetivo declaradas: NVIDIA RTX 5080, RTX 5070 Ti y RTX 5060 Ti (16 GB).
- GPU de centros de datos (A100, H100): compatibles en principio por capacidad, pero el paquete está optimizado para el motor stort0/muse y GPUs consumer; no se documenta soporte en esas plataformas.
- Cabe en GPU consumer: sí, en las RTX de 16 GB indicadas por el autor.
- Opciones de despliegue: motor propio stort0/muse (https://github.com/stort0/muse). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el formato de pesos no es GGUF estándar.
- Latencia y throughput: no disponibles; el autor afirma "plena velocidad" a 262K de contexto sin cifras concretas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos comparables de la misma categoría (30B multimodales cuantizados).

## Limitaciones y advertencias

- Repositorio sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de calidad o estabilidad.
- Formato propietario: los pesos están empaquetados para el motor stort0/muse, lo que limita su uso fuera de ese ecosistema y complica la integración con herramientas estándar.
- Cuantización agresiva en MLP (IQ3_XXS e IQ3_S en 108 de los 156 tensores): es esperable cierta degradación de calidad frente al BF16 original, aunque no se aportan mediciones.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; no hay evaluación publicada que lo cuantifique.
- Idiomas soportados no declarados: no se puede asumir un buen rendimiento en castellano sin pruebas propias.
- Sin datos de entrenamiento ni de alineación (RLHF/DPO): se desconoce el comportamiento en temas sensibles y el nivel de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de un modelo base conviene verificar que la licencia del modelo original sea compatible; la model card solo declara apache-2.0.
- Fecha de creación del repositorio (diciembre de 2026) y ausencia de pipeline declarado: conviene tratar el paquete como experimental y verificar la integridad de los pesos antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/stort0/Muse-Glimmer-1.5-30B-Muse
- Motor de inferencia stort0/muse: https://github.com/stort0/muse
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en los metadatos; no se proporciona URL directa)
