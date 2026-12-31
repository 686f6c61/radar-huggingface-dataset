# yasono-enpitsu/Muse-Glimmer-1.5-30B-Enpitsu-JA-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-Enpitsu-JA-Uncensored es una cuantización GGUF y empaquetado Basalt publicada por yasono-enpitsu sobre el modelo base no censurado nokeepai/Muse-Glimmer-1.5-30B-Unbound, a su vez derivado de Muse-Glimmer-1.5-30B de Meta. El modelo es multimodal (image-text-to-text) y está orientado a conservar calidad en japonés incluso en cuantizaciones de muy bajo bit, con soporte también de inglés. El repositorio expone 27.854.794.240 parámetros (unos 27,9 mil millones) y una longitud de contexto de 128K según la model card.

La versión v1.1 añade una cuantización IQ3_S de 13,59 GB (3,90 BPW) pensada para GPU de 16 GB de VRAM con contexto de 128K o con un modelo auxiliar compacto de decodificación especulativa DFlash2. El autor documenta 14 archivos de pesos (10 GGUF principales, dos DFlash2, un mmproj de visión y un empaquetado Basalt NVFP4 integrado) con un total de repositorio de 243,1 GB.

Su relevancia práctica reside en que permite ejecutar un modelo multimodal de casi 28B parámetros en equipos consumer, con decodificación especulativa opcional y una configuración de esfuerzo de razonamiento ajustable (el valor por defecto xhigh es notablemente más lento que low). La licencia Apache 2.0 facilita el uso comercial, aunque la model card incluye avisos explícitos sobre contenido no censurado y sobre su uso no destinado a menores de 18 años.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text, con visión); detalles internos MoE no disponibles |
| Parametros totales | 27.854.794.240 (27,9B) |
| Parametros activos | no disponible (el autor menciona "MoE target" sin cifras) |
| Longitud de contexto | 128K (ventana documentada; 16K/32K/64K/128K según cuantización y VRAM) |
| Tipos de cuantizacion | IQ2_M (2,95 BPW), IQ3_S (3,90 BPW), IQ3_M (4,04 BPW), Q4_K_M, Quality-IQ4_XS, NVFP4, Q5_K_M, Q6_K, Q8_0, BF16; Basalt NVFP4 |
| Idiomas soportados | ja (japonés), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), Basalt (NVFP4), mmproj de visión en BF16, DFlash2 GGUF auxiliares |

## Arquitectura y entrenamiento

No se dispone de la descripción interna de arquitectura del modelo base en la información proporcionada; la etiqueta "muse-glimmer-1.5" y la referencia a MoE en la guía del autor sugieren un transformer disperso, pero no se especifican número de expertos, dimensión de capas ni atención. El pipeline declarado es image-text-to-text, con model card en formato añadido a partir de nokeepai/Muse-Glimmer-1.5-30B-Unbound, cuantización del modelo Meta Muse-Glimmer-1.5-30B.

El proceso de construcción es de cuantización y ajuste de calibración para japonés y bajos bits: los archivos IQ3_S, IQ3_M, IQ2_M, Q4_K_M, Quality-IQ4_XS, Q5_K_M y Q6_K son conversiones ajustadas por el autor, Q8_0 es una conversión estándar y BF16 es el GGUF sin cuantizar para verificación. Se conserva el embedding de tokens mapeado en CPU en Q8_0 en las variantes de baja precisión. No se informan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO o reajuste posterior a la cuantización.

Sí hay resultados de innovación técnica documentada: el autor añadió decodificadores auxiliares DFlash2 de 1,96 GB (Q4_K_M, estándar) y 1,37 GB (Q3_K_M, compacto) para decodificación especulativa en llama.cpp. En RTX 5090, con IQ3_S y DFlash2 compacto a 32K y 8 prompts en japonés, se pasa de 99,4 a 157,0 tok/s (1,58×); en código, razonamiento y uso de herramientas las ganancias alcanzan 1,9–2,7×, mientras que en chat son moderadas (0,99–1,25×). Además, el modelo expone un parámetro de esfuerzo de razonamiento (xhigh por defecto, ajustable a low) que afecta a la latencia.

## Capacidades

- Generación de texto conversacional y multimodal con imágenes de entrada (pipeline image-text-to-text y mmproj BF16 de visión).
- Razonamiento configurable por esfuerzo: el valor por defecto es xhigh, y el autor recomienda pasar a low para reducir latencia; si la interfaz no tiene control, se sugiere añadir "Reasoning strength: 8." en el prompt de sistema.
- Multilingüe en japonés e inglés, con ajuste específico para conservar calidad en japonés en cuantizaciones de bajos bits.
- Decodificación especulativa opcional con DFlash2 (estándar y compacto) en llama.cpp.
- Compatibilidad con endpoints (`endpoints_compatible`) y con la pila de llama.cpp.
- Uso en tareas de chat y agentes según el material del autor (menciona ganancias en uso de herramientas y razonamiento multietapa con DFlash2).
- El etiquetado "uncensored" implica que no se ha reañadido capa de seguridad a la derivación.
- No se documentan capacidades de audio, video ni de generación de imágenes.

## Casos de uso

- Asistente de visión en japonés: análisis de capturas, documentos o fotografías con respuestas en japonés, aprovechando el mmproj BF16 y el ajuste específico de idioma. Adecuado para usuarios japoneses con equipos de 16 GB de VRAM.
- Chat de contexto largo en documentos: con IQ3_S a 128K, se pueden procesar contratos, manuales o hilos de incidencias completos en una única ventana; el coste de VRAM documentado ronda 12,13 GiB a 32K y 12,88–12,94 GiB a 128K (KV f8_e4m3/q8_0).
- Generación de código y razonamiento asistido por máquina de estación: en RTX 5090 con DFlash2 compacto las ganancias en código y razonamiento son de 1,9–2,7×, lo que reduce tiempos de espera en ciclos de edición y pruebas locales.
- Sistemas de agentes con uso de herramientas en local: la decodificación especulativa acelera el uso de herramientas y flujos multietapa; las pruebas del autor con IQ3_S + DFlash2 compacto muestran 157 tok/s frente a 99,4 sin especulación.
- Evaluación y búsqueda red teaming: al ser una variante sin capa de seguridad ("uncensored"), sirve para medir riesgos de modelos base antes de añadir filtros; la model card advierte de su uso no apto para menores de 18 años.
- Obtención de trazas de razonamiento con bajo coste: con el ajuste de esfuerzo en low y una cuantización IQ3_M o IQ3_S, el modelo puede generar razonamiento de menor longitud para tareas de anotación o destilación.
- Despliegue multiusuario en un servidor de 32 GB: la variante Q5_K_M (19,81 GB) con DFlash2 estándar (Q4_K_M, 1,96 GB) deja margen para la pila vLLM/llama.cpp y contexto amplio en un solo nodo.

## Benchmarks y rendimiento

No hay benchmarks públicos de terceros (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada. Los únicos datos disponibles son las mediciones internas del autor:

| Prueba | IQ3_S | IQ3_M | IQ2_M | Baseline Q5_K_M oficial |
|---|---:|---:|---:|---:|
| Comparación ciega 512 tareas (juez único, puntos) | 411 | 410 | 394 | no informado |
| Rechazos/evasiones (de 36) | 0/36 | 0/36 | 0/36 | 14/36 |

Notas: el intervalo de confianza al 95 % de IQ3_S frente a IQ2_M es [+0,00, +6,84] puntos. El autor indica que IQ3_S iguala a IQ3_M en esta prueba y que IQ2_M queda por detrás. En rendimiento, con IQ3_S + DFlash2 compacto (32K, 8 prompts en japonés) en RTX 5090: 157,0 tok/s frente a 99,4 tok/s sin especulación. Con el empaquetado Basalt NVFP4-DFlash2 de 19,31 GB se miden 198,6 tok/s en RTX 5090 con Basalt v0.10.0. No hay resultados publicados para MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada por variante (mediciones en RTX 5090 de 32 GB; según el autor, no verificadas en tarjetas de 12, 16 o 24 GB): IQ2_M 10,30 GB (inicio con contexto de 16K, delta de 9,68 GiB); IQ3_S 13,59 GB (12,13 GiB a 32K, 12,88–12,94 GiB a 128K, 13,79 GiB a 32K con DFlash2 compacto, 13,99 GiB a 64K con DFlash2 compacto); IQ3_M 14,10 GB (13,09 GiB a 32K, 13,82–13,88 GiB a 128K); Quality-IQ4_XS 17,36 GB; Q5_K_M 19,81 GB; Q6_K 22,87 GB; Q8_0 29,61 GB; BF16 55,73 GB.
- GPU recomendadas: RTX 5090 (32 GB) para las configuraciones con Basalt, Q5_K_M/Q6_K y DFlash2; tarjetas de 24 GB (por ejemplo RTX 4090) para Quality-IQ4_XS; tarjetas de 16 GB para IQ3_S/IQ3_M; tarjetas de 12 GB para IQ2_M con contexto inicial de 16K. El autor no indica resultados en A100/H100; las pruebas se limitan a RTX 5090.
- Cabe en GPU consumer: sí, desde 12 GB con IQ2_M, 16 GB con IQ3_S/IQ3_M y 24 GB con IQ4_XS/NVFP4; las variantes Q5_K_M en adelante quedan fuera de 24 GB.
- Opciones de despliegue: llama.cpp (formato GGUF y decodificación especulativa DFlash2), Basalt v0.10.0 para el paquete NVFP4-DFlash2, mmproj BF16 en el mismo stack para visión, y compatibilidad con endpoints. No se documentan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput conocidos: IQ3_S + DFlash2 compacto (32K, japonés) 99,4 → 157,0 tok/s (1,58×); Basalt NVFP4-DFlash2 198,6 tok/s en RTX 5090; DFlash2 estándar 1,96 GB y compacto 1,37 GB (30,1 % más pequeño, 758 MiB menos de VRAM). El valor por defecto de esfuerzo de razonamiento (xhigh) puede multiplicar la latencia respecto a low.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Muse-Glimmer-1.5-30B-Enpitsu-JA-Uncensored (este) | 27,9B | 128K | Sí (visión) | Apache 2.0 | GGUF, Basalt, mmproj, 14 archivos |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | no disponible | no disponible | Sí (modelo base) | no disponible | Modelo base en el Hub |
| Muse-Glimmer-1.5-30B (Meta) | 30B nominales | no disponible | Sí (modelo base) | no disponible | Modelo original del que deriva |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | Sí (con mmproj) | no disponible | Depende del publicador |

El material no incluye comparaciones con otros modelos de la misma categoría; solo se compara internamente entre cuantizaciones (IQ2_M, IQ3_S, IQ3_M, Q5_K_M de referencia oficial).

## Limitaciones y advertencias

- Alucinaciones: es un modelo de lenguaje y, aunque la model card no lo cuantifica, no se informan evaluaciones de fidelidad factual ni tasas de alucinación.
- Idioma: solo japonés e inglés; el rendimiento fuera de estos idiomas no está documentado.
- Contenido no censurado: la derivación no añade capa de seguridad y el autor advierte explícitamente de que no está destinado a menores de 18 años. Puede producir contenido sensible en producción.
- Reproductibilidad de las mediciones: los datos de VRAM se tomaron en una sola GPU (RTX 5090 de 32 GB) en Windows 11; el autor indica que las tarjetas de 12, 16 y 24 GB no se han probado directamente. Las cifras en otras configuraciones son extrapolaciones.
- Arbitrariedad de evaluaciones: la comparación 512 tareas usa un único juez de IA, con un intervalo de confianza frente a IQ2_M que incluye el cero, por lo que IQ3_S e IQ3_M podrían ser equivalentes estadísticamente.
- Rendimiento de chat: las mejoras de DFlash2 son modestas en chat (0,99–1,25×); no esperar los mismos factores que en código o razonamiento.
- Licencia: Apache 2.0 exige conservar el archivo NOTICE y las atribuciones al redistribuir, además de consultar el archivo USAGE_POLICY.md del repositorio.
- Configuración predeterminada de razonamiento: el valor xhigh por defecto puede ser varias veces más lento que low; las aplicaciones deben permitir cambiar ese ajuste o añadir "Reasoning strength: 8." al prompt de sistema.
- Integración Basalt: los archivos GGUF no se ejecutan en Basalt, y el paquete NVFP4 integrado exige Basalt v0.10.0; los DFlash2 son auxiliares y no funcionan solos.
- Dependencia de cuantizaciones de terceros: al ser una derivación cuantizada, los sesgos y el comportamiento del modelo original no se revierten y pueden amplificarse con IQ2_M.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yasono-enpitsu/Muse-Glimmer-1.5-30B-Enpitsu-JA-Uncensored
- Modelo base no censurado: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Sitio del autor del modelo base: https://nokeep.ai
- Changelog v1.1: ./CHANGES.md
- Licencia: ./LICENSE
- Aviso y atribuciones: ./NOTICE
- Política de uso: ./USAGE_POLICY.md
