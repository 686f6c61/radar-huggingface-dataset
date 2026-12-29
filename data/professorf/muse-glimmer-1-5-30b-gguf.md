# professorf/Muse-Glimmer-1.5-30B-gguf

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje multimodal de tipo causal, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. Combina un transformer denso de unos 29,6 mil millones de parametros con un codificador de percepcion visual ViT-G/14 de aproximadamente 1,8 mil millones de parametros, lo que permite aceptar entradas de texto, imagen y video y producir texto. Su diseno prioriza flujos de trabajo agenticos, generacion de codigo y despliegue local eficiente.

Se trata de una evolucion de la arquitectura Muse Glimmer 1.0 que mantiene el tamano del modelo pero mejora las capacidades agenticas y de codigo, reduce la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas, y amplia la ventana de contexto hasta mas de 1 millon de tokens mediante entrenamiento con contexto extendido. El modelo incorpora cuantizacion con distilacion (QAD) en dos esquemas, NVFP4 e INT4, acompanados de borradores DFlash-2 para decodificacion especulativa.

La ficha que sigue corresponde al repositorio `professorf/Muse-Glimmer-1.5-30B-gguf`, una publicacion de terceros del autor ProfessorF (Nick V. Flor, PhD) orientada a reproducibilidad de investigacion, con pesos en formato GGUF y un tamano de repositorio de 24,4 GB. Los metadatos del Hub indican 27.854.794.240 parametros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B segun model card (27.854.794.240 en metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 (W4A16/activaciones NVFP4 en FFN) e INT4 asimetrico (grupo 256, activaciones INT8 dinamicas); en GGUF se mencionan `Q4_1` y `Q8_0` para el codificador de percepcion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); la model card original menciona pesos BF16 en el repositorio oficial |

Detalles adicionales de arquitectura recogidos en la model card:

| Parametro | Valor |
|---|---|
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido |
| Tamano de ventana deslizante | 2048 |
| Atencion con compuerta (gated attention) | Si |
| Cabezas de atencion (Q / KV) | 32 / 2 (GQA 16:1) |
| Dimension de cabeza | 128 |
| Tipo de FFN | SwiGLU |
| Dimension intermedia FFN | 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Codificador de percepcion | ViT-G/14 de ~1,8B, 50 capas, anchura 1536, patch 14 |
| Vocabulario | 202.048 (200.000 tokens BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen + video; salida: texto |
| Fecha de corte de conocimiento | 2026-02-28 |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con patron de atencion hibrido que alterna tres capas locales de ventana deslizante de 2048 tokens con una capa global, lo que reduce el coste computacional en contextos largos. Emplea atencion con compuerta, GQA con relacion 16:1 (32 cabezas de consulta y 2 de clave-valor) y FFN SwiGLU con dimension intermedia de 19.968. La codificacion posicional RoPE con theta de 500.000 se aplica unicamente en las capas locales. El codificador de percepcion es un ViT-G/14 de unas 50 capas y anchura 1536, con patch de 14, que aporta hasta 4.096 tokens visuales por imagen.

Los datos de entrenamiento son contenido multimodal procedente de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados y enriquecidos por proveedores externos y personal de Meta. La model card no detalla el numero de tokens ni si se aplicaron fases de RLHF o DPO. La innovacion principal en el plano de despliegue es la combinacion de cuantizacion con distilacion (QAD) para generar dos esquemas de cuantizacion (NVFP4 e INT4) a partir del modelo BF16, junto con borradores DFlash-2 de ~2,8B y 5 capas (W4A16, entrenados con QAT) para decodificacion especulativa, mas codificadores de percepcion con PTQ de precision mixta. La model card reporta una perdida media de precision del 1,3 % para NVFP4 y del 2,0 % para INT4 frente al modelo de precision completa, con consumos de memoria similares.

## Capacidades

- Generacion de texto, razonamiento y codigo, con enfasis declarado en tareas de codigo complejas y flujos agenticos multi-paso.
- Entrada multimodal nativa de imagen y video, con salida exclusivamente textual.
- Uso de herramientas y llamadas a funciones, con secuencias de llamadas mas concisas segun la model card.
- Razonamiento multi-paso para agentes, con trazas de razonamiento mas cortas que en la version 1.0.
- Manejo de contexto largo de mas de 1 millon de tokens, reforzado con entrenamiento en contexto extendido.
- Despliegue local optimizado mediante cuantizacion QAD y decodificacion especulativa con borradores DFlash-2.
- Compatibilidad con endpoints segun los tags del repositorio (`endpoints_compatible`) y uso conversacional (`conversational`).
- No hay informacion disponible sobre capacidades de audio ni sobre un modo de pensamiento explicito.

## Casos de uso

- Asistente de codigo en local: con 1M+ tokens de contexto y pesos GGUF cuantizados, puede mantener el estado de un repositorio completo y sugerir cambios coherentes sin salir de la maquina del desarrollador.
- Agente autonomo de tareas multi-paso: la combinacion de tool calling conciso y ventana de contexto amplia permite orquestar cadenas largas de acciones (busqueda, edicion de ficheros, ejecucion de pruebas) con menos overhead de tokens de razonamiento.
- Revision de codigo en pipelines de CI/CD: el modelo puede analizar diffs y ficheros de configuracion, invocar herramientas para consultar reglas o ejecutar analisis estaticos y devolver diagnosticos textuales.
- Analisis de imagenes tecnicas en soporte: el codificador ViT-G/14 permite procesar capturas de pantalla, diagramas o fotos de errores en documentacion y generar explicaciones junto con el texto de soporte.
- Procesado de video para extraccion de informacion: la entrada de video combinada con contexto largo habilita resumenes de grabaciones, transcripcion asistida de contenido visual y generacion de descripciones estructuradas.
- Atencion al cliente con historial extenso: la ventana de 1M+ tokens permite arrastrar conversaciones, registros y documentacion adjunta sin truncar, manteniendo consistencia entre turnos.
- Investigacion reproducible con llama.cpp u Ollama: el formato GGUF publicado por terceros facilita repetir experimentos sobre hardware de consumo, aunque la ficha advierte de que no es el repositorio oficial de Meta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 24,4 GB, por lo que la inferencia en cuantizacion de 4 bits requiere en torno a 25-30 GB de memoria considerando KV cache y overhead del runtime; en BF16 el modelo completo (~29,6B de parametros) superaria los 60 GB.
- GPU recomendadas: Blackwell (B200, RTX 50) para NVFP4 nativo; pre-Blackwell (A100, H100) y GPUs AMD/Intel para esquemas INT4/W4A16; Apple M5+ con Neural Accelerators para INT8 nativo.
- GPU de consumo: el repositorio GGUF esta pensado para ese escenario, aunque las cifras de 24,4 GB exceden la VRAM de tarjetas de gama de consumo de 24 GB sin particionado o descarga de capas a RAM; en RTX 3090/4090 de 24 GB encajaria parcialmente con offload.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes GGUF; la model card oficial menciona el motor `muse-inference` basado en PyTorch, ExecuTorch y Helion, y advierte de que el soporte nativo en motores upstream aun no esta disponible y remite a una guia de inicio temporal.
- Latencia y throughput: no disponibles. La model card afirma aceleracion mediante decodificacion especulativa con borradores DFlash-2, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B | ~29,6B (denso, + ViT-G/14) | 1M+ | Texto, imagen, video (entrada) | Apache 2.0 | Repositorio oficial en meta-models y copia GGUF de terceros |
| Muse Glimmer 1.0 | No disponible | No disponible | No disponible | No disponible | Mencionada como arquitectura base; sin datos en la informacion disponible |
| Alternativas del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos suficientes sobre modelos comparables (ni parametros, ni contexto ni resultados) mas alla de la referencia a Muse Glimmer 1.0 como base arquitectonica.

## Limitaciones y advertencias

- Este repositorio es una publicacion de terceros (ProfessorF / Nick V. Flor) orientada a reproducibilidad de investigacion; no es el repositorio oficial de Meta, aunque la model card citada procede del modelo original.
- Aunque el pipeline declarado es `image-text-to-text`, la model card oficial indica que la salida es exclusivamente textual.
- Los idiomas soportados no estan documentados en los metadatos; no hay garantia de calidad multilingue fuera del ingles.
- Riesgo de alucinacion inherente a un modelo de lenguaje de este tipo; no se han publicado evaluaciones de fidelidad o tasas de error en la informacion disponible.
- Sesgos conocidos no documentados; el dataset proviene de fuentes publicas, terceros y productos de Meta, con los sesgos que ello implica.
- La cuantizacion NVFP4 e INT4 reduce la precision media en un 1,3 % y un 2,0 % respectivamente frente a BF16, segun la propia model card; en GGUF la degradacion puede ser mayor si la cuantizacion aplicada no coincide con los esquemas entrenados por QAD.
- El soporte nativo en motores upstream aun no esta disponible, lo que puede requerir versiones parcheadas o el motor `muse-inference`.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar atribuciones y avisos de terceros al redistribuir el GGUF.
- El corte de conocimiento es 2026-02-28; informacion posterior no estara reflejada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/professorf/Muse-Glimmer-1.5-30B-gguf
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion KV cache NVFP4: https://arxiv.org/abs/2609.19969
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Documentacion de QAD (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
