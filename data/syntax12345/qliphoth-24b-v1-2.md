# Syntax12345/Qliphoth-24B-v1.2

## Resumen

Qliphoth-24B-v1.2 es un modelo de generacion de texto de 24.000 millones de parametros desarrollado por el usuario Syntax12345 y publicado en Hugging Face. Se trata de un merge (fusion) construido con mergekit a partir del modelo Naphula/Goetia-24B-v1.2, que a su vez es un ajuste fino de la familia Mistral. El autor lo describe como una version "abliterada" y sin censura de Goetia, orientada a generacion de narrativa y roleplay (RP) de tematica oscura.

La relevancia de este modelo es limitada y muy especifica: se publico el 31 de diciembre de 2026 con cero descargas y cero likes, y su model card dedica mas espacio a explicar el simbolismo esoterico del nombre (Qliphoth, el "Arbol de la Muerte" de la Cabala) que a documentar aspectos tecnicos de entrenamiento. Los metadatos del Hub indican 23.572.526.080 parametros totales, un repositorio de 47,2 GB, licencia Apache 2.0 e idioma unico: ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Mistral (inferida de los tags; detalles concretos no disponibles) |
| Parametros totales | 23.572.526.080 (23,57B) |
| Parametros activos | No disponible (no es MoE segun los metadatos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles en la model card (existe un dataset de imatrix asociado, OccultAI/illuminati_imatrix_v1, compatible con cuantizacion GGUF/llama.cpp) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un merge generado con mergekit (tag `merge`) sobre el modelo base Naphula/Goetia-24B-v1.2, de la familia Mistral. Takings de los tags de Hugging Face confirman el pipeline `text-generation` con libreria `transformers`. No se documentan en la informacion disponible la receta exacta del merge (metodo, pesos de las fuentes, capas fusionadas), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica declarada por el autor es la "abliteracion" del modelo: segun la model card, fue ablacionado con el metodo Magnitude-Preserving Orthogonalized Ablation de GrimJim, y el autor afirma que "no tiene rechazos" en el Compliance Leaderboard. Este tipo de tecnicas elimina direcciones de activacion asociadas al rechazo de peticiones, con el objetivo de suprimir las negativas del modelo. No se aportan mediciones propias, curvas de perplejidad ni evaluaciones reproducibles que respalden dicha afirmacion. El dataset referenciado en los metadatos, OccultAI/illuminati_imatrix_v1, sugiere el uso de una matriz de importancia (imatrix) para facilitar cuantizaciones GGUF de calidad.

## Capacidades

- Generacion de texto en ingles, orientada a narrativa y roleplay (RP) de tematica oscura, segun la propia model card.
- Aparentemente sin mecanismos de rechazo (modelo "abliterado" y "sin censura", segun el autor).
- Soporte para plantilla de chat de tipo Mistral Tekken (el autor recomienda usarla explicitamente).
- Compatible con endpoints y text-generation-inference (tags del Hub).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y uso como agente: no disponible.
- Vision, audio o modo "thinking": no disponible.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Generacion de narrativa de ficcion oscura: el modelo esta orientado explicitamente a relatos con contenido violento o grafico, por lo que encaja en proyectos de escritura creativa de genero terror o gore donde otros modelos aplican filtros. Requiere revisar el contenido generado.
- Roleplay conversacional en personajes de ficcion: el autor recomienda su uso con la plantilla de chat Mistral Tekken, lo que facilita conversaciones multi-turno con personajes de tono oscuro.
- Prototipado de videojuegos de texto o RPG: puede utilizarse para generar descripciones de escenarios, dialogos de NPC y ramas narrativas en juegos de rol de texto con ambientacion ocultista.
- Investigacion sobre alineacion y censura en LLM: al ser un modelo ablacionado, sirve como caso de estudio para comparar el comportamiento del modelo base con la version sin rechazos, por ejemplo midiendo tasas de cumplimiento en prompts sensibles.
- Data augmentation para datasets de contenido "adversarial": utiles para entrenar clasificadores de seguridad o moderacion que detecten contenido no apto.
- Experimentacion con merges con mergekit: investigadores interesados en tecnicas de fusion de modelos pueden analizar la receta (no publicada) comparando pesos con el modelo base Goetia-24B-v1.2.
- Evaluacion de cuantizaciones GGUF: el dataset imatrix asociado permite probar tecnicas de cuantizacion de baja precision en un modelo de ~24B en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo afirma, sin datos adjuntos, que el modelo no presenta rechazos en el Compliance Leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en FP16/BF16 (~47 GB) se necesita aproximadamente 48-50 GB de VRAM. Con cuantizacion GGUF Q4_K_M se estima un rango de 14-16 GB; con Q8, en torno a 26-28 GB (estimaciones basadas en el tamano de 23,57B de parametros, no publicadas por el autor).
- GPU recomendadas: A100 80GB o H100 para BF16 sin cuantizar; 2x RTX 4090 (24 GB cada una) o una RTX 6000 Ada para BF16 con tensor parallelism; una RTX 4090 o RTX 3090 individual para cuantizaciones Q4.
- Cabe en GPU de consumo: si, en cuantizaciones de 4-5 bits en tarjetas de 16-24 GB (RTX 4080, RTX 4090, RX 7900 XTX). En 8 bits (Q8) cabe en una RTX 4090 de 24 GB con margen ajustado de contexto.
- Opciones de despliegue: vLLM y TGI para safetensors en GPU; llama.cpp y Ollama para GGUF; tambien compatible con transformers. El tag `endpoints_compatible` indica soporte en Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qliphoth-24B-v1.2 | 23,57B | No disponible | Apache 2.0 | Merge abliterado de Goetia-24B-v1.2; publicado dic-2026, 0 descargas, 0 likes; documentacion tecnica minima |
| Naphula/Goetia-24B-v1.2 | ~24B (familia Mistral) | No disponible | No disponible | Modelo base del merge; version sin ablitar |
| Mistral Small 24B (familia) | ~24B | No disponible en esta busqueda | Apache 2.0 | Referencia general de la familia Mistral; Qliphoth hereda su arquitectura pero no hay datos de evaluacion comparables |
| Otros modelos abliterados 24B | Variable | Variable | Variable | Existen merges y abliteraciones populares en el ecosistema, pero no se dispone de datos verificados para comparar rendimiento |

La comparativa de rendimiento es no disponible: no existen benchmarks publicados del modelo que permitan situarlo frente a alternativas.

## Limitaciones y advertencias

- Riesgo alto de contenido no apto: la propia model card advierte de que el modelo puede generar narrativas y contenido erotico grafico y violento. No esta recomendado para aplicaciones de cara al publico sin moderacion externa.
- Abliteracion no verificada: la supresion de rechazos se afirma por el autor sin mediciones reproducibles; el comportamiento en prompts sensibles puede ser impredecible y requiere auditoria propia.
- Sesgos: sin evaluacion publicada de sesgos; un modelo sin alineacion de seguridad tiende a amplificar contenido danino presente en sus datos.
- Riesgo de alucinacion: presumiblemente similar o superior al de modelos no ablacionados, pero no disponible como dato empirico.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta documentado y probablemente sera inferior.
- Contexto: la longitud de contexto no esta documentada en la ficha; conviene verificarla antes de disenar aplicaciones con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido que genere el modelo puede infringir normativas (por ejemplo, la Ley de Servicios Digitales o la Ley de IA europea) si se despliega sin moderacion adecuada.
- Madurez: repositorio creado el mismo dia de la ficha, con 0 descargas y 0 likes; no hay comunidad que haya validado su comportamiento, y el README incluye advertencias de spoiler y contenido esoterico sin relevancia tecnica. No apto para produccion sin evaluacion exhaustiva.
- Plantilla de chat: el autor exige usar la plantilla Mistral Tekken; usarlo con otra plantilla puede degradar la coherencia de las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/Syntax12345/Qliphoth-24B-v1.2
- Modelo base: https://huggingface.co/Naphula/Goetia-24B-v1.2
- Dataset referenciado: https://huggingface.co/datasets/OccultAI/illuminati_imatrix_v1
- Referencia esoterica citada en la model card: https://www.occult.live/index.php/Qlippoth
- Imagen de portada: https://cdn-uploads.huggingface.co/production/uploads/68e840caa318194c44ec2a04/1CwYq2B0wVtWIkLsPsTua.png
- Audio de la model card: https://cdn-uploads.huggingface.co/production/uploads/68e840caa318194c44ec2a04/yOH_skB4shzFdYfhk21X4.mpga
