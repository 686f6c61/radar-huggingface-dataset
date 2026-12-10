# tanphongsudo/qwen35-2b-vlm-ocr-soup-exp3-0325-exp5-0500

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-soup-exp3-0325-exp5-0500` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3.5-2B` de Alibaba, especializado en extracción estructurada de documentos vietnamitas. Lo desarrolla el usuario independiente tanphongsudo y se distribuye como un "model soup" fusionado en precisión de 16 bits (`bfloat16`), resultado de combinar dos experimentos de ajuste fino mediante interpolación en el espacio de deltas de pesos (delta-space Model Soup). El modelo resuelve dos tareas concretas: la extracción de JSON guiada por esquema (Part 1, Schema-Guided JSON) y la inducción de esquemas a partir de documentos (Part 2, Schema Induction), ambas orientadas a OCR y extracción de información documental en vietnamita.

Se trata de un modelo de visión y lenguaje (VLM) de tipo image-text-to-text con 2.213.241.664 parámetros (aproximadamente 2,2 mil millones), lo que lo sitúa en la gama compacta y lo hace apto para despliegue en hardware modesto. Su relevancia actual radica en la escasez de modelos pequeños y abiertos especializados en OCR estructurado para vietnamita, un idioma con cobertura limitada en la mayoría de modelos multilingües. El repositorio ocupa 4,4 GB y la model card indica únicamente los idiomas vietnamita (vi) e inglés (en).

La información publicada por el autor es muy escasa: no se detalla la composición del dataset de entrenamiento, los hiperparámetros, los resultados de benchmarks ni la licencia de uso. La ficha siguiente refleja exclusivamente lo que consta en la información disponible y marca como "no disponible" todo aquello que el autor no ha documentado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de `Qwen/Qwen3.5-2B`; detalles internos no disponibles |
| Parámetros totales | 2.213.241.664 (≈2,2 mil millones) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos publicados en `bfloat16` (merged-16bit); no se documentan otras cuantizaciones |
| Idiomas soportados | vietnamita (vi) e inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, fijado en la revisión `15852e8c16360a2fea060d615a32b45270f8a8fc`, y se exporta como un checkpoint fusionado (`merged`) en `bfloat16`. La arquitectura subyacente es la del modelo base de Qwen, un transformer multimodal que procesa pares imagen-texto, aunque la model card no detalla la configuración de capas, cabezas de atención ni el mecanismo de codificación visual. El pipeline declarado es `image-text-to-text`, coherente con un uso de OCR y extracción documental.

El aspecto técnico más destacable es el método de combinación: un "Model Soup" en el espacio de deltas con precisión float32. Según la model card, los pesos finales resultan de la combinación `0.325*Exp3(opt 0.65) + 0.500*Exp5(opt 1.00)`, con un `alpha_sum` efectivo de 0,825 y un `S0` nativo de 16,78 MP. Esto indica que se entrenaron por separado dos experimentos de ajuste fino (Exp3 con optimizador 0,65 y Exp5 con optimizador 1,00) y se interpolaron sus deltas respecto al modelo base. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Extracción estructurada de documentos vietnamitas en formato JSON guiado por esquema (Part 1 Schema-Guided JSON).
- Inducción de esquemas: generación de un esquema a partir de un documento de entrada (Part 2 Schema Induction).
- OCR y comprensión de imágenes de documentos (pipeline image-text-to-text).
- Conversación multi-turno, según la etiqueta `conversational` del repositorio.
- Soporte de vietnamita e inglés como idiomas declarados.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia estándar.
- No consta soporte explícito de tool calling, function calling, agentes, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalización de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON ajustado a un esquema predefinido (Part 1), lo que permite poblar bases de datos contables sin post-procesado manual.
- Extracción de datos de formularios administrativos: con la inducción de esquemas (Part 2), puede generar la estructura de campos de un formulario no visto previamente y facilitar su posterior extracción.
- Procesamiento de documentos de identidad y contratos: al ser un VLM compacto de 2,2 mil millones de parámetros, puede ejecutarse en servidores con GPU modesta para lotes de digitalización a gran escala.
- Construcción de pipelines de OCR estructurado en producción: su compatibilidad con endpoints y el formato safetensors permiten integrarlo en servicios de inferencia estándar de transformers.
- Asistencia a la migración de archivos en papel a sistemas ERP: la salida JSON guiada por esquema reduce el trabajo de mapeo entre el documento físico y los campos del sistema.
- Investigación en OCR de bajo recurso: sirve como punto de partida para experimentar con ajuste fino y model soups en vietnamita, un idioma con pocos modelos abiertos especializados.
- Procesamiento bilingüe vi-en de documentación comercial: la cobertura declarada de ambos idiomas permite tratar documentos mixtos habituales en comercio internacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: en torno a 4,5-5 GB solo para pesos (2,2 mil millones de parámetros × 2 bytes), más el coste del codificador visual y de la caché KV; se recomienda prever al menos 8 GB.
- Cuantización a 8 bits: aproximadamente 2,5-3 GB de pesos; a 4 bits: en torno a 1,5 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3070 en adelante) en precisión de 16 bits.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con endpoints; vLLM, llama.cpp, Ollama o TGI no están confirmados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Especialización |
|---|---|---|---|---|---|
| qwen35-2b-vlm-ocr-soup (este modelo) | 2,2 B | no disponible | vi, en | no disponible | OCR y extracción documental vietnamita |
| Qwen/Qwen3.5-2B (base) | ≈2 B | no disponible | multilingüe | no disponible | VLM generalista |
| Alternativas OCR VLM de gama pequeña | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no permite establecer una comparativa cuantitativa con alternativas concretas; los datos de contexto, rendimiento y licencia del modelo base y de posibles competidores no constan en la documentación proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no puede confirmarse el uso comercial; es imprescindible contactar con el autor antes de un despliegue en producción.
- El modelo está especializado en vietnamita e inglés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Al ser un ajuste fino sobre un modelo de 2,2 mil millones de parámetros, es propenso a alucinaciones en campos no presentes en el documento; la salida JSON debe validarse contra el esquema.
- No se documentan sesgos conocidos, pero al derivar de un modelo base multilingüe puede heredar sesgos de sus datos de preentrenamiento.
- No se publican datos de entrenamiento, hiperparámetros ni evaluación, lo que impide reproducir el ajuste o estimar su robustez fuera del dominio de entrenamiento.
- El repositorio tiene cero descargas y cero "likes", y fue creado recientemente; no hay evidencia de uso en producción ni validación por terceros.
- La fusión mediante model soup puede producir degradaciones sutiles en tareas no cubiertas por los experimentos combinados; conviene evaluar en el dominio concreto antes de adoptarlo.
- El tamaño del repositorio (4,4 GB) y el formato `bfloat16` exigen hardware con soporte de esta precisión para un rendimiento óptimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-soup-exp3-0325-exp5-0500
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Configuración de la sumisión: `submission_config.json` dentro del repositorio del modelo
