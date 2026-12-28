# nokeepai/Qwen4-35B-A3B-Unbound-GGUF

## Resumen

Qwen4-35B-A3B-Unbound v2.0 (GGUF) es una conversión cuantizada en formato GGUF del modelo Qwen4-35B-A3B-Unbound v2.0, publicada por nokeepai (nokeep labs). Se trata de una variante MoE de la familia Qwen4 con 35B de parámetros nominales y 3B activos por token, afinada por nokeep como versión "uncensored" (sin rechazos de seguridad en capa) y con soporte multimodal de imagen y texto. El repositorio incluye 20 cuantizaciones verificadas (de `Q8_0` a `IQ2_M`), calibradas con una matriz de importancia v2.0 sobre 2.528 tensores, además de MTP, `mmproj` de visión y 6 engramas PLE intercambiables.

El modelo es relevante porque permite ejecutar un MoE de 35B con activación de 3B en hardware de consumo y estaciones de trabajo, usando kernels GGUF optimizados (llama.cpp), con cuantizaciones desde 23,77 GiB (`IQ2_M`) hasta 55,87 GiB (`Q8_0`). Al estar liberado bajo Apache 2.0 con cláusula NOTICE, es apto para despliegue comercial, aunque su política de "uncensored" obliga a incorporar moderación externa si se expone a usuarios finales.

La ficha se centra en la versión GGUF; la versión BF16 de referencia y sus benchmarks completos se publican en el repositorio base `nokeepai/Qwen4-35B-A3B-Unbound`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), decoder-only transformer con visión multimodal (pipeline `image-text-to-text`) y componentes PLE/MTP |
| Parametros totales | 35B nominales (56.376.690.560 parámetros según metadatos del Hub, probablemente incluyendo embeddings/vision/componentes auxiliares) |
| Parametros activos | 3B (indicado por "A3B" en el nombre) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF: `Q8_0`, `Q6_K`, `Q6_K-Paired`, `Q5_K_M`, `Q5_K_M-Paired`, `Q4_K_M`, `Q4_K_M-Paired`, `Q4_K_S`, `IQ4_XS`, `IQ3_M`, `IQ3_M-Paired`, `Q3_K_M`, `Q3_K_M-Paired`, `Q3_K_S`, `IQ3_XXS`, `IQ3_XXS-Paired`, `RCO-IQ3_S`, `RCO-IQ3_XXS`, `IQ2_M`, `IQ2_M-Paired` |
| Idiomas soportados | Inglés (`en`), chino (`zh`) y multilingüe (lista no detallada) |
| Licencia | Apache 2.0 (con NOTICE; licencia completa en https://www.apache.org/licenses/LICENSE-2.0) |
| Formato de pesos | GGUF (con `mmproj` para visión, MTP y engramas PLE intercambiables) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con mezcla de expertos (MoE) de 35B de parámetros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia por token equivalente a un modelo denso de ~3B pese a la capacidad representacional de 35B. La versión GGUF añade soporte multimodal con un módulo `mmproj` para visión y componentes MTP (multi-token prediction) destinados a decodificación especulativa. El autor menciona además "6 swappable PLE engrams" (componentes PLE intercambiables), sin detallar su función técnica en la información disponible.

Los pesos fueron convertidos directamente desde los BF16 verificados de `nokeepai/Qwen4-35B-A3B-Unbound` v2.0, y las cuantizaciones se calibraron con una matriz de importancia ("imatrix") v2.0 fresca sobre 2.528 tensores. Se ofrecen variantes `-Paired` que fusionan las precisiones de las proyecciones gate/up para kernels MoE fusionados. La model card señala que el modelo sigue instrucciones dañinas sin rechazos de seguridad en capas intermedias. No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO; en el repositorio BF16 de referencia se publican benchmarks completos y tablas de chat multilingüe, pero esos datos no se reproducen aquí.

## Capacidades

- Generación de texto conversacional en inglés, chino y otros idiomas (multilingüe, lista no detallada).
- Comprensión de imágenes junto a texto (pipeline `image-text-to-text`, módulo `mmproj` incluido).
- Razonamiento multi-paso y conversación multi-turno (etiqueta `conversational`).
- Presunta capacidad de uso como agente o tool calling, no confirmada explícitamente en la información disponible.
- Modo "uncensored": responde directamente a prompts sensibles o dañinos, sin rechazos en capa.
- Soporte MTP para decodificación especulativa.
- Componentes PLE intercambiables (6 engramas) sin función técnica descrita en la información disponible.
- Compatible con endpoints del Hub (`endpoints_compatible`).

## Casos de uso

- Evaluación de seguridad y red teaming: el modelo responde sin rechazos, lo que permite a investigadores en seguridad estudiar respuestas dañinas y construir conjuntos de defensas y clasificadores de moderación sobre datos adversarios reproducibles.
- Investigación de modelos MoE y cuantización: con 20 cuantizaciones desde `IQ2_M` (23,77 GiB) a `Q8_0` (55,87 GiB) y variantes `-Paired` frente a `Base`, se pueden estudiar curvas calidad-tamaño y el efecto de kernels fusionados gate/up en llama.cpp.
- Despliegue local en estaciones con 24 GB de VRAM más RAM del sistema: el autor recomienda `Q4_K_M` (34,75 GiB) como configuración diaria con GPU de 24 GB y PLE en CPU, útil para prototipos y desarrollo sin dependencia de la nube.
- Asistentes conversacionales multilingües en inglés y chino: el modelo cubre ambos idiomas de forma nativa y puede servir de base para chatbots con contexto amplio, siempre que se añada moderación externa.
- Análisis de documentos con imágenes: gracias al `mmproj` y al pipeline `image-text-to-text`, se pueden extraer descripciones o respuestas a partir de capturas, diagramas o documentos escaneados en un entorno local.
- Despliegue mediante API autoalojada: bajo Apache 2.0 con NOTICE, se puede ofrecer como servicio alojado (el propio autor comercializa una API equivalente), con la recombinación de mantener atribución y moderación propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al repositorio BF16 `nokeepai/Qwen4-35B-A3B-Unbound` para los 16 benchmarks emparejados, las tablas de chat en 10 idiomas y el desglose de `unboundBench v3`, pero ninguno de esos valores se reproduce en la información proporcionada.

## Requisitos de hardware

- Tamaños de ponderación por cuantización (según la tabla del autor): `Q8_0` 55,87 GiB; `Q6_K-Paired` 50,28 GiB; `Q6_K` 49,68 GiB; `Q5_K_M-Paired` 41,12 GiB; `Q5_K_M` 40,19 GiB; `Q4_K_M-Paired` 35,45 GiB; `Q4_K_M` 34,75 GiB (recomendado); `Q4_K_S` 33,34 GiB; `IQ3_M-Paired` 30,24 GiB; `IQ4_XS` 30,01 GiB; `IQ3_M` 29,30 GiB; `Q3_K_M-Paired` 28,07 GiB; `Q3_K_M` 27,67 GiB; `Q3_K_S` 26,65 GiB; `IQ3_XXS-Paired` 26,38 GiB; `RCO-IQ3_S` 26,20 GiB; `IQ3_XXS` 26,00 GiB; `RCO-IQ3_XXS` 25,20 GiB; `IQ2_M-Paired` 24,07 GiB; `IQ2_M` 23,77 GiB.
- Hardware sugerido por el autor: 64 GB+ VRAM/RAM para `Q8_0`; 56 GB+ para `Q6_K*`; 48 GB+ para `Q5_K_M*`; GPU de 24 GB más PLE en CPU y 48 GB de RAM para `Q4_K_M*`; GPU de 24 GB más PLE en CPU y 36–40 GB de RAM para `Q3`/`IQ3`/`IQ4_XS`; 16–24 GB de GPU más PLE en CPU para las variantes `IQ3_XXS`/`IQ2_M`.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones de 3 a 4 bits y PLE descargado a la CPU; el autor indica que las variantes `-Paired` están optimizadas para kernels MoE fusionados en GPU.
- Opciones de despliegue: llama.cpp / `llama-server` (verificación realizada por el autor con `llama-server`), y en general cualquier runtime compatible con GGUF (p. ej. Ollama o LM Studio si soportan MTP, visión y PLE).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor indica que todas las cuantizaciones Base (391 ok decode + PLE swap check) y las Paired (`llama-server` math + chat) superaron verificación en vivo, sin cifras de rendimiento.
- Tamaño total del repositorio: 2.437,7 GB (todas las cuantizaciones), con 50 archivos verificados de pesos y complementos que suman 764,46 GiB y comprobantes SHA-256 en `SHA256SUMS.txt`.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos de modelos comparables en la información recibida. Como referencias dentro del propio ecosistema del repositorio, la única alternativa descrita es la versión BF16 `nokeepai/Qwen4-35B-A3B-Unbound` (misma arquitectura y pesos sin cuantizar, mayor huella de memoria) frente a esta versión GGUF (20 cuantizaciones, ejecutable en hardware más modesto, con ligeras pérdidas no cuantificadas en la información disponible).

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones de factibilidad o benchmarks en la información disponible; el modelo pertenece a la clase MoE de ~3B activos y conviene validar respuestas factuales en producción.
- Política "uncensored": el propio autor advierte que el modelo sigue instrucciones dañinas sin rechazos en capa. Requiere moderación independiente, filtros de entrada/salida y controles de aprobación antes de exponerlo a usuarios o conectar herramientas y agentes.
- Sesgos: no se documentan análisis de sesgo en la información disponible; los idiomas soportados se limitan a inglés, chino y "multilingüe" sin lista y sin tablas de evaluación en esta ficha.
- Contexto: la longitud máxima de contexto no está documentada en la información proporcionada; no debe asumirse una ventana concreta.
- Licencia Apache 2.0 con NOTICE: el uso comercial está permitido, pero debe conservarse el archivo NOTICE per §4(d) e incluirse la atribución en servicios alojados (recomendada por el autor).
- Tamaño del repositorio (2.437,7 GB) y huella de cada cuantización (23,77–55,87 GiB): fuera de alcance para la mayoría de portátiles; las cuantizaciones de 2–3 bits degradan calidad de forma no cuantificada en la información disponible.
- Requiere runtime con soporte para MTP, `mmproj` y PLE; un runtime GGUF genérico sin dichas capacidades puede no aprovechar las frecuencias, la visión o la decodificación especulativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio del autor: https://nokeep.ai/
- API comercial mencionada: https://nokeep.ai/qwen4-35b-private-uncensored-api
- Perfil en Hugging Face: https://huggingface.co/nokeepai
- X (@nokeepai): https://x.com/nokeepai
- X (@nikshepsvn): https://x.com/nikshepsvn
- X (@mad3man0): https://x.com/mad3man0
- Discord: https://discord.gg/DPyCnbFE6b
- Comprobantes de integridad: `SHA256SUMS.txt` en el repositorio GGUF
