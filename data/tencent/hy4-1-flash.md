# tencent/Hy4.1-flash

## Resumen

Hy4.1 flash es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Tencent, publicado en Hugging Face bajo el identificador `tencent/Hy4.1-flash`. Acepta entradas de texto e imagen y genera texto, con una ventana de contexto de hasta 1 millón de tokens (1.048.576). Segun la model card, es el modelo Hy con mejor relacion coste-rendimiento hasta la fecha, con 220.000 millones de parametros totales —de los cuales 63.500 millones corresponden a parametros Engram (embeddings de n-gramas)— y solo 12.000 millones de parametros activos por token.

La arquitectura combina un backbone de lenguaje de 42 capas (1 capa densa y 41 capas MoE), atencion hibrida que intercala atencion dispersa (IndexPool) y atencion de ventana deslizante (SWA) en proporcion 1:3, LatentMoE con expertos en un espacio latente de menor dimension, y representaciones de bigramas y trigramas (Engram) recuperadas mediante hash mult cabeza. El backbone se conecta a un codificador visual adaptado de SigLIP2-So400m-Patch16-Res512 mediante un proyector MLP.

Es relevante porque introduce tres cambios arquitectonicos notables respecto a Hy4 (atencion hibrida, LatentMoE y Engram) y porque incorpora un borrador integrado de 5 capas, DFly2.1 (0,85B parametros), que reutiliza la cache KV y los indices dispersos del modelo objetivo para decodificacion especulativa de contexto largo a coste constante. Su licencia es propia (Tencent Hy License), no estandar de codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida dispersa + ventana deslizante, LatentMoE y Engram (embeddings de n-gramas) |
| Parametros totales | 220.257.630.765 (220,3B); segun la model card: 155,5B excluyendo Engram, ViT y DFly2.1; 63,5B de Engram; 0,43B de ViT; 0,85B de DFly2.1 |
| Parametros activos | 11,3B de texto + 0,43B de vision por token (16 de 512 expertos enrutados por capa MoE, mas 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | no disponible (la model card menciona una seccion de cuantizacion, sin detalle en la informacion proporcionada) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia propia de Tencent, enlace a LICENSE en el repositorio) |
| Formato de pesos | safetensors; libreria transformers; tamano del repo 440,5 GB |

## Arquitectura y entrenamiento

El backbone de lenguaje tiene 42 capas: 1 capa densa y 41 capas MoE. El patron de capas atencionales es 2 capas de atencion dispersa seguidas de 10 bloques de (3 SWA → 1 dispersa), lo que da 12 capas dispersas y 30 capas SWA. La formulacion atencional es Multi-head Latent Attention (MLA), con codificacion posicional RoPE intercalada multimodelo (MRoPE). Las capas dispersas usan 32 cabezas, `q_lora_rank` 1.024, `kv_lora_rank` 512, dimension de cabeza QK de 192 + 64, dimension de cabeza V de 256 y RoPE base 10.000.000, con seleccion de contexto disperso de hasta 2.048 tokens mediante seleccion a nivel de grupo. Las capas SWA usan 64 cabezas, los mismos rangos LoRA, dimensiones de cabeza identicas y RoPE base 10.000, con ventana causal de 512 tokens (511 precedentes + actual). El tamaño oculto es 3.072, el vocabulario 120.832 y las conexiones residuales son iHC (identity Hyper-Connections) con 4 flujos residuales.

En las redes feed-forward, la capa densa tiene tamaño intermedio 13.824; cada capa MoE tiene 512 expertos enrutados y 1 experto compartido, con dimension latente MoE de 1.536 y tamaño intermedio de experto de 1.536. Los embeddings Engram son de bigramas y trigramas, se insertan en las capas del backbone con indices 1, 11, 21 y 31, con 8 cabezas hash por orden de n-grama y vocabulario hash de 10,3M por cabeza, dimension de embedding 768 por orden (8 cabezas x 96 dimensiones) y una tabla de embeddings de 63,4B parametros. El codificador visual tiene 27 capas, tamaño oculto 1.152, tamaño intermedio 4.304, 16 cabezas de atencion, parches de 16x16, embedding posicional de 128x128 y fusion de caracteristicas visuales 2x2.

Sobre los datos de entrenamiento (numero de tokens, composicion, uso de RLHF/DPO), los detalles de finetuning y las innovaciones adicionales no se proporciona informacion en la documentacion disponible. La model card incluye una grafica de bits-per-byte sobre una validacion interna de codigo y agentes (menor es mejor) en funcion de los parametros activos, sin cifras numericas extraidas.

## Capacidades

- Generacion de texto a partir de entradas de texto y de imagen (pipeline `image-text-to-text`).
- Razonamiento y trabajo de conocimiento cotidiano, segun las secciones de mejoras de la model card ("Everyday knowledge work").
- Desarrollo frontend, segun la seccion dedicada de la model card.
- Computer use (uso de ordenador/agentes que interactuan con interfaces), segun la seccion dedicada de la model card.
- Formato instruct y conversacional.
- Ventana de contexto de hasta 1M de tokens, con decodificacion especulativa de contexto largo mediante DFly2.1.
- Hasta 2.048 tokens de contexto disperso seleccionado por capa en las capas de atencion dispersa.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no detalladas; los idiomas soportados no estan disponibles.
- Modo de razonamiento explicito ("thinking"): no mencionado en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos: con una ventana de 1M de tokens, el modelo puede ingestar informes, expedientes o libros completos en una sola pasada y responder preguntas sobre ellos sin fragmentacion ni recuperacion externa.
- Atencion al cliente multirronda: conversaciones de largo alcance con memoria de contexto extensa, manteniendo el hilo de interacciones previas gracias a la ventana de 1M tokens y al formato conversacional/instruct.
- Desarrollo frontend asistido: generacion de codigo de interfaz de usuario (componentes, estilos, maquetacion) apoyandose en la seccion de mejoras de desarrollo frontend documentada por el autor.
- Agentes de computer use: automatizacion de tareas sobre interfaces graficas o navegadores, donde el modelo recibe capturas de pantalla (entrada de imagen) y produce acciones en texto, en linea con la seccion de computer use de la model card.
- Despliegue en flujos agenteicos con decodificacion especulativa: el borrador DFly2.1 (0,85B) reutiliza la cache KV y los indices dispersos del objetivo, lo que permite servir contextos muy largos con coste de generacion constante y bajo, adecuado para pipelines de agentes con muchas llamadas.
- Analisis de imagenes con texto asociado: clasificacion y descripcion de documentos escaneados, capturas y figuras, usando el codificador visual SigLIP2-So400m-Patch16-Res512 con fusion 2x2 de caracteristicas.
- Investigacion sobre eficiencia de modelos MoE: la combinacion de LatentMoE, atencion hibrida y Engram lo convierte en un objeto de estudio para experimentos de reduccion de activaciones y memoria en contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye dos referencias graficas: bits-per-byte en una validacion interna de codigo y agentes frente a parametros activos (menor es mejor) y un apartado de "few-shot pretrain benchmark eva..." que queda truncado en la informacion proporcionada. No se han podido extraer cifras numericas de esas graficas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. Como referencia aritmetica, con 220,3B parametros totales, la carga en FP16/BF16 requiere del orden de 440 GB de pesos (el repositorio ocupa 440,5 GB en safetensors); con cuantizacion agresiva de 4 bits el peso teorico baja a ~110 GB, sin contar cache KV ni activaciones. Estos calculos son estimaciones, no datos del autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, el despliegue en precision completa requiere multiples aceleradores de gama alta (clase H100/H200 o superior) y nodos multi-GPU.
- ¿Cabe en GPU de consumo? No en precision completa. Solo seria viable con cuantizacion muy agresiva y reparto en varias GPU de gran VRAM; no hay datos oficiales que lo confirmen.
- Opciones de despliegue documentadas: transformers (libreria indicada), API compatible con OpenAI, vLLM, SGLang, y una seccion de "Inference Frameworks" con vLLM y SGLang. La model card menciona tambien DFly2.1 para decodificacion especulativa y una seccion de cuantizacion sin detalle extraido.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa con DFly2.1 se describe como de coste bajo y constante para contexto largo, pero sin cifras publicadas en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1 flash (Tencent) | 220,3B (155,5B sin Engram/ViT/DFly2.1) | 11,3B texto + 0,43B vision | 1.048.576 | tencent-hy-license | Hugging Face, ModelScope, AtomGit |
| Hy4 (referencia citada) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia propia: `tencent-hy-license`, no una licencia de codigo abierto estandar. Es imprescindible revisar el archivo LICENSE del repositorio antes de cualquier uso comercial o redistribucion; no se detallan aqui los terminos.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue ni calidad fuera de los idiomas evaluados por el autor.
- Riesgo de alucinacion: no se documenta evaluacion de veracidad ni tasa de alucinacion en la informacion proporcionada.
- Sesgos: no se documentan analisis de sesgos ni evaluaciones de seguridad en la informacion disponible.
- En la model card aparece la etiqueta de razonamiento habitual en este tipo de fichas, pero no se describe un modo de razonamiento activable ni sus costes asociados; no hay datos sobre el efecto de esa etiqueta en el rendimiento.
- Tamano muy grande: 440,5 GB en safetensors y 220,3B parametros totales implican requisitos de memoria e infraestructura considerables; la cuantizacion disponible no esta detallada.
- Datos de entrenamiento no publicados en la informacion disponible (tokens, composicion, RLHF/DPO), lo que limita la evaluacion de riesgos de contaminacion y de sesgo.
- El modelo es reciente (creado el 22 de diciembre de 2026, actualizado el 24 de diciembre de 2026) y con muy poca actividad en el Hub (6 descargas, 3 likes): el ecosistema de herramientas, cuantizaciones de terceros y validaciones independientes es practicamente inexistente.
- La seccion de benchmarks de la model card aparece truncada en la informacion proporcionada; no se deben asumir cifras de rendimiento.
- La decodificacion especulativa con DFly2.1 requiere soporte especifico en el framework de inferencia; no se detalla la compatibilidad con todas las opciones de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Model card en chino: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
