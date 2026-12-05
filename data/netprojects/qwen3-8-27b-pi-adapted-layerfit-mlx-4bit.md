# netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit

## Resumen

Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit es una cuantizacion en 4 bits del modelo harness-hub/Qwen3.8-27B-pi-adapted, una adaptacion del Qwen3.8-27B de Alibaba orientada al agente de programacion "pi". La publica netprojects (Paris Michalas), un tercero no afiliado ni a Alibaba Cloud ni al equipo Qwen ni a harness-hub, y esta empaquetada especificamente para Apple Silicon mediante el framework MLX.

El valor diferencial del build es la tecnica LayerFit, una busqueda por capas que asigna precision de forma no uniforme: mide cuanto degrada cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) al bajar de bits y reparte el mismo presupuesto de tamano donde mas ayuda. Segun la model card, frente a un 4-bit estandar del mismo tamano mejora la concordancia top-1 con bf16 del 92,7% al 94,1% y reduce el error KL un 38% (de 0,0359 a 0,0224).

El resultado ocupa 16,5 GB en disco, esta pensado para Macs de 32 GB, conserva la torre de vision en bf16, mantiene un contexto de 262K tokens e incluye la cabeza de prediccion multi-token (MTP) del modelo original cuantizada a 8 bits. Los pesos son safetensors en formato MLX estandar, de modo que cargan con mlx-lm, mlx-vlm y LM Studio sin modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atencion lineal, tag qwen3_5; pesos en formato MLX con receta LayerFit por capas |
| Parametros totales | 28.206.101.232 (28,2 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | 4 bits mixta (LayerFit); torre de vision en bf16; cabeza MTP en 8 bits; existen builds de 2, 2.5, 3, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 16,5 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer multimodal de la familia Qwen3.5 (tag qwen3_5) con atención lineal en parte de sus bloques, adaptado por harness-hub para el agente de programacion "pi" (harness-adapter). La model card de esta cuantizacion no detalla el volumen ni la composicion del dataset de entrenamiento del modelo base, ni si hubo RLHF, DPO u otras fases de alineamiento; esos datos corresponden a la card del modelo original y no se reproducen aqui.

La innovacion tecnica del build es LayerFit: en lugar de aplicar el mismo numero de bits a todas las capas, se mide la sensibilidad de cada bloque a la cuantizacion y se asigna mas precision a los que mas degradan la salida, manteniendo fijo el presupuesto total de tamano. La receta exacta esta en `layerfit-recipe.json` del repositorio. Ademas, se conserva la cabeza de prediccion multi-token (MTP) en 8 bits, lo que permite usarla como modelo borrador para decodificacion especulativa con `--draft-kind mtp` en mlx-vlm. La torre de vision se mantiene en bf16 para no degradar la entrada de imagen.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno con ventana de 262K tokens.
- Generacion y edicion de codigo, con etiquetas de agente y adaptacion al agente de programacion pi.
- Entrada de imagen (image-text-to-text): descripcion, analisis y respuesta sobre imagenes.
- Tool calling y function calling, verificado en la propia card (3/3 en la prueba de tool call y coding).
- Modo de razonamiento (thinking) con etiquetas think, verificado 2/2 en la card.
- Razonamiento matematico basico: GSM8K-50 con thinking desactivado da 44/50.
- Decodificacion especulativa mediante la cabeza MTP incluida, para acelerar la generacion.
- Capacidades multilingues: no declaradas en la card; el harness de evaluacion incluyo pasajes en varios idiomas, pero no se especifica la lista soportada.

## Casos de uso

- Asistente de programacion en local en un Mac: el modelo esta adaptado al agente pi y soporta tool calling, por lo que puede integrarse en un flujo de edicion de codigo con llamadas a herramientas sobre el sistema de archivos o la terminal, sin enviar codigo a la nube.
- Revision de imagenes tecnicas: capturas de pantalla, diagramas o fotos de pizarras pueden enviarse como entrada de imagen (torre de vision en bf16) y pedir al modelo que extraiga texto, explique un diagrama o detecte errores.
- Analisis de repositorios completos: con 262K tokens de contexto cabe una base de codigo mediana o varios archivos y su historial en una sola pasada, util para auditoria de dependencias o explicacion de arquitectura.
- Atencion al cliente con contexto largo: conversaciones multi-turno con historial extenso y documentos adjuntos caben en la ventana de contexto, con la ventaja de ejecucion local y sin coste por token.
- Prototipado de agentes multi-paso: la combinacion de tool calling, modo thinking y decodificacion especulativa MTP permite iterar rapido en un Mac de 32 GB sin infraestructura GPU.
- Procesamiento por lotes de documentos con imagen y texto: clasificacion o resumen de facturas, formularios o informes escaneados en un portatil, manteniendo los datos en el dispositivo.
- Evaluacion y experimentacion academica: al ser Apache-2.0 y cargar en mlx-lm y mlx-vlm, sirve como banco de pruebas reproducible de cuantizacion mixta y decodificacion especulativa en hardware de consumo.

## Benchmarks y rendimiento

Datos publicados en la model card de esta cuantizacion (no son benchmarks del modelo base completo):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 44/50 |
| Tool call y coding (3 pruebas) | 3/3 pass |
| Thinking (2 pruebas) | 2/2 pass |
| Entrada de imagen | pass |
| Concordancia top-1 con bf16 (4-bit estandar) | 92,7% |
| Concordancia top-1 con bf16 (LayerFit 4-bit) | 94,1% |
| Error KL frente a bf16 (4-bit estandar) | 0,0359 |
| Error KL frente a bf16 (LayerFit 4-bit) | 0,0224 (38% menor) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval u otros benchmarks estandar para esta cuantizacion; la card remite a la del modelo base para los resultados del editor.

## Requisitos de hardware

- VRAM/memoria unificada: 16,5 GB de pesos en disco; la card recomienda un Mac de 32 GB para este build, dejando margen para macOS y prompts largos (el autor estima la descarga en torno al 60% de la memoria como maximo).
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB (serie M). Para 24 GB existe el build de 3 bits (13,1 GB); para 16 GB, los de 2 bits (9,1 GB, solo texto) y 2,5 bits (11,5 GB); para 48 GB o mas, los builds de 6 y 8 bits.
- GPU de consumo: si, en Macs Apple Silicon; el formato MLX no esta pensado para GPUs NVIDIA o AMD.
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (imagen y texto), LM Studio; tambien admite decodificacion especulativa con `--draft-kind mtp`.
- Ajuste de memoria: la card sugiere `sudo sysctl iogpu.wired_limit_mb=12800` como modo "stretch" en Macs de 16 GB, cerrando otras aplicaciones y limitando los prompts a unos miles de tokens.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Este modelo (LayerFit MLX 4-bit) | 28,2 B | 262K | 4 bits mixta, vision bf16, MTP 8 bits | Apache-2.0 | Apple Silicon (MLX) |
| Qwen3.8-27B-pi-adapted (base) | 28,2 B | 262K (segun card del base) | bf16 | Apache-2.0 | Generica |
| Qwen3.8-27B-pi-adapted MLX 6-bit (mismo autor) | 28,2 B | 262K | 6 bits | Apache-2.0 | Apple Silicon (MLX) |
| Qwen3.8-27B-pi-adapted MLX 8-bit (mismo autor) | 28,2 B | 262K | 8 bits | Apache-2.0 | Apple Silicon (MLX) |

El autor indica que LayerFit aporta poco a partir de 6 bits, por lo que el build de 4 bits es el que mas se beneficia de la tecnica. No se dispone de datos de rendimiento comparativo con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits: aunque LayerFit reduce la perdida frente a bf16, no es identica al modelo original; la concordancia top-1 con bf16 es del 94,1%, no del 100%.
- La model card no declara lista de idiomas soportados; el rendimiento fuera del ingles (y del castellano en particular) no esta verificado.
- No se publican datos de sesgos, toxicidad ni tasas de alucinacion para esta cuantizacion; deben evaluarse en el caso de uso concreto.
- El modelo base esta adaptado al agente pi (harness-adapter); su comportamiento fuera de ese harness puede diferir del Qwen3.8-27B original.
- Solo funciona en Apple Silicon con MLX; no es desplegable en vLLM, TGI o GPUs NVIDIA sin conversion previa.
- En Macs de 16 GB el build de 4 bits no cabe; hay que usar los de 2 o 2,5 bits, con perdida de calidad y, en el de 2 bits, sin vision.
- La licencia Apache-2.0 permite uso comercial, pero el autor no esta afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; conviene revisar LICENSE y NOTICE del repositorio.
- LayerFit es una marca registrada de NetProjects; la tecnica y la receta estan documentadas, pero la garantia de soporte es la del autor, no la de un gran fabricante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Build de 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
