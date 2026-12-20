# Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK

## Resumen

Muse-Glimmer-1.5-30B-DERISKED-BRISK es un ajuste fino derivado de Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED, publicado por Zapdev-Labs bajo licencia Apache-2.0. Se trata de un modelo multimodal denso de 29,78 mil millones de parametros totales (29,6B de texto mas 1,8B de vision ViT-G/14) con arquitectura MuseGlimmerForConditionalGeneration de 52 capas, atencion hibrida 3:1 entre ventana deslizante de 2048 tokens y capas globales sin codificacion posicional (NoPE), y una ventana de contexto nativa de 1M tokens.

La propuesta del modelo es la eficiencia en el razonamiento: mediante una edicion quirurgica de pesos de rango 1 (DWM, *Direct Weight Modification*) sobre 70 matrices de las capas 13 a 47, busca reducir el numero de tokens de pensamiento sin degradar la precision de las respuestas. El autor reporta una reduccion del 13,0% en tokens de razonamiento (2.680 a 2.332) y una reduccion del tiempo de pared de 35,9 a 13,8 minutos en una prueba de humo de 4 prompts sobre una iGPU Radeon 680M, con la misma tasa de acierto (3/4).

Su relevancia actual reside en combinar tres factores poco frecuentes a la vez: multimodalidad con soporte de imagen y video, contexto de 1M tokens y una licencia permisiva Apache-2.0, todo con una edicion de pesos que no altera los tensores de vision, normalizacion, embeddings ni lm_head. No obstante, la model card esta marcada como trabajo en curso y la mayoria de metricas figuran como TBD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuseGlimmerForConditionalGeneration (transformer denso, 52 capas, H=6656, I=19968, 32 cabezas Q / 2 KV, atencion hibrida 3:1 SWA-2048 + Global-NoPE) |
| Parametros totales | 29.776.626.688 (29,6B texto + 1,8B vision ViT-G/14) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | BF16 maestro, GGUF (Q8_0, Q6_K, Q4_K_M, UD-IQ3_XXS, UD-IQ2_XS) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MuseGlimmerForConditionalGeneration de su base: un transformer denso de 52 capas con dimension oculta de 6656, dimension intermedia de 19968 y 32 cabezas de consulta frente a 2 de clave-valor (GQA). La atencion alterna en proporcion 3:1 entre capas de ventana deslizante de 2048 tokens y capas globales sin codificacion posicional (NoPE), un esquema que permite alcanzar 1M de tokens de contexto con un coste de atencion reducido. El componente visual es un ViT-G/14 de 1,8B de parametros, lo que habilita el pipeline image-text-to-text y, segun las etiquetas, tambien video.

Sobre esa base, Zapdev-Labs aplica una edicion de pesos denominada BRISK: 70 ediciones de rango 1 (35 sobre self_attn.o_proj y 35 sobre mlp.down_proj, capas 13 a 47) aplicadas como W ← W − α·q qᵀW, con el vector q ortogonalizado frente a las bases protegidas del modelo padre (max |qᵀQ_prot| = 7,73e-17). La direccion se extrae de un contraste de comportamiento del propio modelo (razonamiento largo y correcto frente a corto y correcto), no de una direccion de rechazo. El presupuesto de distorsion de Frobenius por matriz es del 7,0%, con un maximo observado del 1,89% y cero matrices saturadas. Los tensores de vision, normalizacion, embeddings y lm_head permanecen identicos byte a byte.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la base DERISKED; la model card no los detalla.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y video, salida de texto).
- Modo de razonamiento eficiente en tokens: el ajuste BRISK reduce los tokens de pensamiento manteniendo la precision segun la prueba de humo del autor.
- Razonamiento adaptativo (*adaptive reasoning*) y etiquetas think para separar el razonamiento interno de la respuesta final.
- Soporte de tool calling y function calling (etiqueta endpoints_compatible, compatible con endpoints de inferencia).
- Capacidades de agente y razonamiento multi-paso, favorecidas por el contexto de 1M tokens.
- Multilingue en 10 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino.
- Comprension de video (etiqueta video) ademas de imagen estatica.
- Despliegue en llama.cpp y GGUF, ademas de transformers.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana nativa de 1M tokens, sin necesidad de truncar ni resumir el contexto, y responder en cualquiera de los 10 idiomas soportados.
- Analisis de documentos largos con imagenes: informes financieros, contratos o articulos cientificos con figuras y tablas, donde el modelo combina lectura de imagen (ViT-G/14) con razonamiento sobre texto de hasta 1M tokens.
- Revision de codigo y generacion en pipelines de CI/CD: con soporte de tool calling y formato GGUF, puede integrarse en flujos automatizados de revision de pull requests o generacion de tests, ejecutandose en GPU de 16-24 GB con Q4_K_M.
- Asistentes sobre video: transcripcion y analisis de contenido audiovisual (etiqueta video), util para resumen de reuniones grabadas o moderacion de contenido, aprovechando el contexto largo para procesar clips extensos.
- Razonamiento matematico y cientifico con presupuesto de tokens controlado: el ajuste BRISK reduce el gasto de tokens de pensamiento, lo que abarata el coste por consulta en tareas de MATH-500 o GPQA-Diamond en produccion.
- Agentes autonomos multi-paso: la combinacion de tool calling, contexto de 1M y razonamiento adaptativo permite orquestar tareas con varias llamadas a herramientas y estado persistente largo.
- Despliegue en hardware de consumo: con cuantizaciones GGUF Q4_K_M (16,9 GB) o UD-IQ2_XS, el modelo cabe en GPUs de 12-24 GB y en iGPUs potentes, segun la prueba de humo del autor en una Radeon 680M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card marca como TBD todas las celdas de AIME-2024, MATH-500, GPQA-Diamond, HumanEval y MMLU-Pro, asi como la escalera de perplejidad WikiText-2. El unico dato empirico es la prueba de humo de 4 prompts: 2.680 a 2.332 tokens de pensamiento (13,0% menos), 3/4 correctos en ambos, y tiempo de pared de 35,9 a 13,8 minutos en una Radeon 680M.

| Suite | Parent tokens | BRISK tokens | Reduccion | Parent acc | BRISK acc |
|---|---:|---:|---:|---:|---:|
| AIME-2024 | TBD | TBD | TBD | TBD | TBD |
| MATH-500 | TBD | TBD | TBD | TBD | TBD |
| GPQA-Diamond | TBD | TBD | TBD | TBD | TBD |
| HumanEval | TBD | TBD | TBD | TBD | TBD |
| MMLU-Pro | TBD | TBD | TBD | TBD | TBD |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 60 GB de pesos (29,78B × 2 bytes), por lo que requiere GPU de 80 GB o descarga en CPU/RAM.
- VRAM estimada en Q8_0: alrededor de 32 GB de GPU.
- VRAM estimada en Q6_K: alrededor de 24 GB de GPU.
- VRAM estimada en Q4_K_M: 16,9 GB de archivo, apto para GPU de 16-24 GB.
- VRAM estimada en UD-IQ3_XXS: alrededor de 16 GB de GPU.
- VRAM estimada en UD-IQ2_XS: alrededor de 12 GB de GPU.
- GPU recomendadas: A100 80GB o H100 para BF16; RTX 4090 (24 GB) para Q6_K o Q4_K_M; RTX 4080/4070 Ti o similar para Q4_K_M; GPUs de 12-16 GB para UD-IQ2_XS y UD-IQ3_XXS.
- Cabe en GPU de consumo: si, en RTX 4090 con Q6_K/Q4_K_M y en GPUs de 12-16 GB con cuantizaciones IQ; el autor probo incluso una iGPU Radeon 680M.
- Opciones de despliegue: transformers (safetensors), llama.cpp y GGUF, endpoints compatibles con API; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles de forma sistematica; la prueba de humo reporta 35,9 minutos para el padre y 13,8 minutos para BRISK en 4 prompts sobre una Radeon 680M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DERISKED-BRISK | 29,78B (denso) | 1M | texto + imagen + video | Apache-2.0 | Hugging Face (pesos safetensors y GGUF) |
| Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED (padre) | 29,78B (denso) | 1M | texto + imagen + video | Apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (base original) | 29,78B (denso) | 1M | texto + imagen + video | no disponible | no disponible en la informacion proporcionada |

La diferencia entre BRISK y su padre DERISKED es exclusivamente la edicion de pesos de rango 1 sobre 70 matrices, orientada a reducir tokens de pensamiento; el resto de la arquitectura, contexto, modalidades y licencia son identicos. No se dispone de datos de benchmarks para establecer comparaciones cuantitativas con modelos de otras familias.

## Limitaciones y advertencias

- Model card en estado de trabajo en curso: la mayoria de metricas (perplejidad, precision en suites, tamanos de cuantizacion) figuran como TBD y no estan verificadas en archivos de evidencia.
- La reduccion de tokens de pensamiento se ha medido solo en una prueba de humo de 4 prompts sobre una iGPU; no hay evidencia publicada de que la precision se mantenga en benchmarks estandar.
- La edicion de pesos podria introducir sesgos o regresiones no detectadas en tareas fuera del conjunto de contraste usado para extraer la direccion.
- Riesgo de alucinacion inherente a modelos de razonamiento de este tamano; no se han publicado evaluaciones de fidelidad.
- Aunque la ventana nativa es de 1M tokens, el rendimiento efectivo en contextos muy largos no esta medido en la informacion disponible.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar las condiciones de la base original Muse-Glimmer-1.5-30B, cuyo licenciamiento no se detalla en la informacion proporcionada.
- El modelo depende de la libreria transformers con arquitectura personalizada (muse_glimmer), lo que puede requerir versiones especificas y complicar el soporte en herramientas de terceros.
- El repo ocupa 76,5 GB y las cuantizaciones GGUF se alojan en un repositorio separado; algunas rutas de descarga figuran como placeholders.
- No se dispone de informacion sobre datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad del modelo base.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK
- Hugging Face (GGUF): https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK-GGUF
- Modelo base DERISKED: https://huggingface.co/Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED
- Demo en video: https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-BRISK/resolve/main/ASSETS/brisk-demo.mp4
