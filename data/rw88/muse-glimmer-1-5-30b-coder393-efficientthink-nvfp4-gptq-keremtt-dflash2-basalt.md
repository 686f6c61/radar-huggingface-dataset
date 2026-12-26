# rw88/Muse-Glimmer-1.5-30B-Coder393-EfficientThink-NVFP4-GPTQ-KeremTT-DFlash2-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Coder393-EfficientThink-NVFP4-GPTQ-KeremTT-DFlash2-Basalt es un paquete de inferencia en formato Basalt publicado por el usuario rw88, que recuantiza el modelo multimodal nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink a NVFP4 mediante GPTQ y le incorpora un asistente de decodificación especulativa DFlash 2. El modelo base es de 30B parámetros y está orientado a generación de código, uso de herramientas y razonamiento con modo "efficient think" (etiquetas think), además de entrada de imagen (pipeline image-text-to-text).

El paquete ocupa 17,98 GiB y está pensado exclusivamente para GPUs NVIDIA Blackwell, con pruebas realizadas en una RTX 5090 de 32 GB de VRAM usando Basalt 0.11.0. No añade fine-tuning ni fusión de adaptadores: los pesos derivan directamente del modelo upstream y solo cambian el método de cuantización y el corpus de calibración (KeremTT/FABLE-5.2-MAX-DATABASE).

Su relevancia radica en que ofrece una alternativa de calibración que reduce un 7,96 % los tokens de razonamiento y adelanta 4,29 segundos la finalización de un lote de 563 peticiones frente al paquete NVFP4 original, manteniendo el rendimiento en HumanEval+ (153/164). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer multimodal image-text-to-text; decodificación especulativa DFlash 2) |
| Parametros totales | 30B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens configurados en el ejemplo de servicio; techo configurable de 1.048.576 tokens en pruebas |
| Tipos de cuantizacion | NVFP4 (GPTQ) para pesos; caché KV en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt pack (.basalt, 17.98 GiB), con checksums SHA256 |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la model card. Se sabe que el modelo base es Muse-Glimmer-1.5-30B-Coder393-EfficientThink, de 30B parámetros, multimodal (entrada de imagen y texto) y con un modo de razonamiento eficiente que emite etiquetas think. El paquete incorpora un asistente DFlash 2 integrado para decodificación especulativa, con una ventana de 16 candidatos en la configuración de benchmark y una tasa de aceptación del 85,05 % de tokens ofrecidos.

Los pesos no recibieron fine-tuning adicional ni fusión de adaptadores: es una recuantización NVFP4/GPTQ del modelo upstream. La única variable introducida es el corpus de calibración, KeremTT/FABLE-5.2-MAX-DATABASE. No se dispone de detalles sobre número de tokens de entrenamiento, composición del dataset original ni uso de RLHF o DPO en el modelo base. La model card advierte explícitamente que, al cambiar tanto el método de cuantización como los datos de calibración, los resultados no permiten aislar el efecto del corpus.

## Capacidades

- Generación de código Python y resolución de problemas de programación (HumanEval 161/164, HumanEval+ 153/164).
- Razonamiento matemático de problemas de primaria (GSM8K 1.280/1.319, 97,04 %).
- Tool calling / function calling en llamadas simples con validación de argumentos JSON Schema (BFCL v3 Simple local 371/399).
- Modo de razonamiento con etiquetas think y esfuerzo configurable (`--reasoning-effort medium` en los ejemplos), orientado a reducir tokens de razonamiento.
- Flujos multi-paso simulados de atención al cliente: completó 24 de 24 tickets simulados con secuencias exactas de herramientas y prioridades finales, incluidos conflictos de versión.
- Entrada multimodal de imagen: prueba de humo correcta identificando un cuadrado azul a la izquierda y un círculo rojo a la derecha (verificación básica).
- Decodificación especulativa mediante asistente DFlash 2 integrado.
- Compatible con clientes OpenAI-compatible a través del endpoint `/v1` de Basalt.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de programación en producción: el modelo genera funciones Python completas con alta tasa de acierto (98,17 % en HumanEval pass@1) y puede conectarse a un cliente OpenAI-compatible para integrarse en IDE o pipelines de revisión de código.
- Agentes de tool calling: con un 92,98 % en BFCL v3 Simple local, es adecuado para asistentes que deben emitir llamadas a funciones con argumentos validados, como consultas a APIs internas o gestión de tickets.
- Automatización de atención al cliente multirronda: el pack completó las 24 workflows simuladas de tickets con conflictos de versión, por lo que encaja en sistemas de enrutado y resolución de incidencias con múltiples herramientas.
- Generación de código con razonamiento acotado por coste: el ajuste de calibración reduce un 7,96 % los tokens de razonamiento (6.653 tokens menos en tareas Python), útil para flujos batch sensibles al coste de cómputo.
- Evaluación de problemas matemáticos con contexto corto: 97,04 % en GSM8K con un límite de 1.024 tokens de salida permite usarlo en validación de resolutores aritméticos o tutores automáticos.
- Clasificación o descripción de imágenes básicas: la entrada image-text-to-text permite tareas ligeras de verificación visual, como confirmar formas y colores en pruebas automáticas de interfaz.
- Servicio local de alto rendimiento en una sola RTX 5090: 338,2 tokens/s en mediana con cinco prompts de código y 874,1 tokens/s agregados con seis clientes concurrentes lo hace apto para prototipos que no pueden usar la nube.

## Benchmarks y rendimiento

Evaluación local en RTX 5090 (32 GB), decodificación greedy, esfuerzo de razonamiento medio, KV en NVFP4, ventana DFlash 2 de 16 y hasta seis peticiones concurrentes. Una sola tentativa por ítem; prompts cortos con techo configurado de 1.048.576 tokens (no se probó precisión en contexto largo ni seis contextos completos simultáneos).

| Benchmark | KeremTT GPTQ | Upstream NVFP4 | Cambio |
|---|---:|---:|---:|
| HumanEval pass@1 | 161/164 (98,17 %) | 159/164 | +1,22 pp |
| HumanEval+ pass@1 | 153/164 (93,29 %) | 153/164 | 0,00 pp |
| BFCL v3 Simple (chequeo local) | 371/399 (92,98 %) | 373/399 | −0,50 pp |
| GSM8K test | 1.280/1.319 (97,04 %) | no disponible | — |
| Tokens de razonamiento | 89.247 | 96.969 | −7,96 % |
| Tokens de salida totales (con razonamiento) | 154.119 | 163.771 | −5,89 % |
| Tiempo de lote (563 peticiones) | 176,32 s | 180,62 s | −2,38 % |
| Throughput agregado de salida | 874,1 tok/s | 906,7 tok/s | −3,60 % |

| Medida en RTX 5090 | Resultado |
|---|---:|
| Mediana de una petición (5 prompts de código) | 338,2 tok/s |
| Rango de una petición | 293,3–397,4 tok/s |
| VRAM máxima muestreada del proceso Basalt | 20.494 MiB |
| Aceptación DFlash 2 (563 peticiones) | 85,05 % |

Las diferencias de precisión son estadísticamente no concluyentes (tests exactos bilaterales emparejados, p ≥ 0,625). BFCL v3 Simple es un chequeo local no oficial de una sola categoría, sin ejecución de herramientas. No se realizaron ejecuciones emparejadas de GSM8K ni de la prueba de velocidad de petición única frente al upstream.

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria: el formato NVFP4 depende de esas arquitecturas. El pack se probó en una RTX 5090 de 32 GB a 500 W de límite de potencia.
- Tamaño del pack: 17,98 GiB. La VRAM pico observada durante los prompts de código fue de 20.494 MiB, por lo que buffers de ejecución y caché KV requieren memoria adicional más allá del archivo.
- No hay datos de compatibilidad con GPUs consumer no Blackwell, A100, H100 ni de cuantizaciones GGUF alternativas de este pack.
- La configuración de benchmark usó seis slots concurrentes; el ejemplo de servicio local arranca con un slot y contexto de 32K.
- Despliegue: Basalt 0.11.0 con soporte Muse. El archivo requiere Basalt y no se carga directamente en Transformers ni en llama.cpp.
- Rendimiento: 338,2 tok/s de mediana en petición única y 874,1 tok/s agregados con seis clientes; 85,05 % de aceptación en decodificación especulativa DFlash 2.
- La model card advierte de que los tiempos pueden variar entre ejecuciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Rendimiento disponible |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Coder393-EfficientThink NVFP4-GPTQ-KeremTT (este pack) | 30B | 32K configurado; hasta 1.048.576 en pruebas | Basalt NVFP4, Blackwell | apache-2.0 | HumanEval 161/164; HumanEval+ 153/164; GSM8K 97,04 % |
| Muse-Glimmer-1.5-30B-Coder393-EfficientThink NVFP4 upstream (nerkyor) | 30B | no disponible | Basalt NVFP4, Blackwell | no disponible | HumanEval 159/164; HumanEval+ 153/164; tokens de razonamiento +7,96 % |
| Muse-Glimmer-1.5-30B-Coder393-EfficientThink (modelo base nerkyor) | 30B | no disponible | no disponible | no disponible | no disponible |

No se dispone de alternativas de otros fabricantes con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Atado a hardware Blackwell y al runtime Basalt 0.11.0: no funciona en Transformers, llama.cpp ni GPUs no Blackwell según la model card.
- La VRAM pico (20.494 MiB) supera el tamaño del archivo (17,98 GiB); el ejemplo con un solo slot y 32K de contexto no cubre los seis slots del benchmark.
- No se ha probado la precisión en contexto largo ni seis contextos completos simultáneos a pesar del techo configurado de 1.048.576 tokens.
- Los resultados de precisión frente al upstream no son concluyentes (p ≥ 0,625); BFCL v3 Simple es un chequeo local no oficial y no ejecuta herramientas.
- La prueba multimodal es un smoke test mínimo; no hay evidencia de capacidades de visión más allá de identificar formas y colores simples.
- No se especifican idiomas soportados, sesgos conocidos ni comportamiento ante alucinaciones.
- Hay que verificar el checksum SHA256 del archivo antes de servirlo; el autor lo incluye en el repositorio.
- Las mediciones de velocidad provienen de una sola ejecución por configuración y pueden variar.
- Aunque la tarjeta declara Apache 2.0, el modelo base y su linaje de datos no documentan sus propias condiciones; conviene revisar la licencia del upstream antes de uso comercial.
- El paquete es de terceros (rw88) sobre un modelo de nerkyor; no es una publicación oficial del creador original.

## Enlaces

- Hugging Face: https://huggingface.co/rw88/Muse-Glimmer-1.5-30B-Coder393-EfficientThink-NVFP4-GPTQ-KeremTT-DFlash2-Basalt
- Modelo base: https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink
- Pack NVFP4 upstream: https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink/tree/0965a6ea5f6d98673cfbf191c5e8195469030a9e/Basalt
- Basalt 0.11.0: https://github.com/jesdga95/basalt/releases/tag/v0.11.0
- Corpus de calibración: https://huggingface.co/datasets/KeremTT/FABLE-5.2-MAX-DATABASE
- EvalPlus (HumanEval+): https://github.com/evalplus/evalplus
- BFCL v3 Simple: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard/tree/61fc0608cfd831fcfbbaa676ebdfef0ed963eeda
- GSM8K: https://huggingface.co/datasets/openai/gsm8k/tree/740312add88f781978c0658806c59bc2815b9866
