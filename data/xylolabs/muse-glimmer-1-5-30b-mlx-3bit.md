# Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-3bit es un checkpoint cuantizado a 3 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado originalmente por Meta Superintelligence Labs y cuantizado por Xylolabs. El modelo base es un transformer causal denso de aproximadamente 29,6B de parametros con un codificador de percepcion visual ViT-G/14 de unos 1,8B de parametros, disenado para flujos agenticos, generacion de codigo y despliegue local eficiente.

Esta variante concreta aplica cuantizacion de 3 bits con tamano de grupo 64 y escalas en BF16 a los pesos del transformer, manteniendo los 809 pesos del codificador visual, adaptadores y proyecciones en BF16. El resultado son 16,033 GB de pesos, por debajo de 4,5 bits por peso, pensado para equipos Apple Silicon con 24 GB o mas de memoria unificada.

Su relevancia radica en que permite ejecutar en local un modelo de casi 30B con contexto de 1M+ tokens y capacidad multimodal (texto, imagen y video de entrada) en hardware de consumo, a costa de una degradacion medible de precision frente a las variantes de 4, 6 y 8 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT) |
| Parametros totales | ~29,6B (incluye codificador visual de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | 3 bits MLX, group size 64, escalas BF16; vision encoder, adaptadores y proyecciones en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

Datos adicionales de arquitectura del modelo base: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con compuerta, 32 cabezas Q y 2 cabezas KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y hasta 4.096 tokens visuales por imagen.

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con atencion hibrida local/global: tres capas locales con ventana deslizante de 2048 seguidas de una capa global, lo que reduce el coste computacional en contextos largos mientras mantiene acceso global periodico. Usa GQA con ratio 16:1 y atencion con compuerta. La codificacion posicional RoPE con theta 500.000 se aplica solo en las capas locales. El codificador visual es un ViT-G/14 de 50 capas y anchura 1536 con patch de 14, que alimenta al LLM mediante adaptadores y proyecciones.

Los datos de entrenamiento provienen de contenido multimodal publico, datos de terceros e informacion de productos de Meta, curados por redes de proveedores externos y personal de Meta. El corte de conocimiento es el 28 de febrero de 2026. El modelo base incorpora destilacion con conciencia de cuantizacion (QAD) y decodificacion especulativa para acelerar la inferencia en hardware de consumo. La cuantizacion de este checkpoint concreto es obra de Xylolabs, que aplica 3 bits con grupo 64 a los pesos del transformer y conserva en BF16 el codificador visual y las capas de proyeccion.

## Capacidades

- Generacion de texto y razonamiento en un modelo denso de ~29,6B parametros.
- Generacion de codigo y tareas de programacion complejas, con enfasis declarado en flujos agenticos.
- Razonamiento multi-paso y uso de herramientas (tool calling) con trazas de razonamiento mas concisas que la version 1.0.
- Entrada multimodal: texto, imagen y video; salida exclusivamente de texto.
- Hasta 4.096 tokens visuales por imagen.
- Manejo de contexto largo de 1M+ tokens, reforzado con entrenamiento en contexto extendido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido no confirmado explicitamente; la model card menciona "trazas de razonamiento mas cortas" pero no detalla un modo think con etiquetas think.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y revisar codigo en un portatil Apple Silicon con 24 GB de memoria unificada, gracias a los 16 GB de pesos en 3 bits y al soporte de tool calling para integrarse con editores y terminales.
- Agentes autonomos de multiples pasos: con 1M+ tokens de contexto puede mantener el estado de tareas largas de ingenieria (refactorizaciones, migraciones, depuracion) sin perder el hilo de conversacion ni el historial de herramientas.
- Analisis de documentacion tecnica con imagenes: al aceptar imagenes y video, puede procesar capturas de pantalla, diagramas de arquitectura o grabaciones de errores y responder en texto, util para soporte tecnico interno.
- Procesamiento de video para resumenes: la entrada de video permite generar transcripciones y resumenes de reuniones o tutoriales en local, sin enviar datos a la nube.
- Revision de codigo en pipelines de CI/CD: el modelo puede analizar diffs y ficheros completos con contexto largo y emitir comentarios estructurados, aunque la cuantizacion de 3 bits introduce cierta perdida de precision que conviene validar en cada caso.
- Prototipado de agentes en investigacion: para desarrolladores que necesitan probar flujos agenticos multimodales en hardware de consumo sin depender de APIs externas, esta variante reduce el coste de memoria a cambio de una precision menor.
- Atencion al cliente con imagenes: conversaciones multi-turno donde el usuario adjunta capturas o fotos y el modelo responde con contexto largo, adecuado para entornos con requisitos de privacidad que exigen inferencia local.

## Benchmarks y rendimiento

La model card del checkpoint cuantizado publica metricas de fidelidad frente al modelo en BF16, medidas en NVIDIA GB10 sobre WikiText-2, chat y texto reservado (chunks de 512 tokens; el 8 bits se evaluo en FP16 para igualar sus escalas):

| Build | Pesos (GB) | KL media | Top-1 medio | Check de 7 prompts | Notas |
|---|---:|---:|---:|---:|---|
| Xylolabs MLX 3-bit | 16,033 | 0,124522 | 87,11% | 7/7 | Este repo; por debajo de 4,5 bpw; para entornos con memoria limitada |
| Xylolabs MLX 4-bit | 19,514 | 0,036091 | 93,13% | 7/7 | |
| Xylolabs MLX 6-bit | 26,478 | 0,004168 | 97,79% | 7/7 | |
| Xylolabs MLX 8-bit | 33,441 | 0,001223 | 98,26% | 7/7 | |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria estimada: 16,033 GB de pesos en 3 bits; la model card recomienda Apple Silicon con 24 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (serie M) con 24 GB+ de memoria unificada; la evaluacion de precision se realizo en NVIDIA GB10, pero el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 24 GB o mas; no esta pensado para GPUs NVIDIA consumer en formato MLX.
- Opciones de despliegue: mlx-vlm y mlx-lm (comandos `python -m mlx_vlm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona decodificacion especulativa y QAD en el modelo base, pero sin cifras concretas para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-3bit (este) | ~29,6B | 1M+ | 16,033 GB | Apache-2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-MLX-4bit | ~29,6B | 1M+ | 19,514 GB | Apache-2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-MLX-6bit | ~29,6B | 1M+ | 26,478 GB | Apache-2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-MLX-8bit | ~29,6B | 1M+ | 33,441 GB | Apache-2.0 | Hugging Face, MLX |

La comparativa se limita a las variantes del mismo autor porque no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada. La diferencia principal entre variantes es el compromiso entre tamano de pesos y fidelidad: la de 3 bits ocupa un 48% menos que la de 8 bits pero su KL media es unas 100 veces mayor (0,124522 frente a 0,001223).

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la precision de forma notable: KL media de 0,124522 y top-1 de 87,11% frente al 98,26% de la variante de 8 bits. No es recomendable para tareas donde la exactitud sea critica sin validacion previa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion agresiva puede incrementarlo.
- Idiomas soportados no documentados en la informacion disponible; no se puede garantizar un buen rendimiento multilingue.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA o entornos CUDA.
- La licencia Apache-2.0 permite uso comercial, pero la model card remite a LICENSE y USAGE_POLICY.md, que conviene revisar antes de produccion.
- El modelo base tiene fecha de corte de conocimiento del 28 de febrero de 2026; la informacion posterior no esta cubierta.
- La model card advierte de que el soporte nativo de Muse Glimmer 1.5 en motores upstream aun no esta disponible y remite a una guia temporal de inicio.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 4-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- QAD (NVIDIA): https://developer.nvidia.com/blog
