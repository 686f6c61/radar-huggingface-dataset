# Walkowicz/kairos-phronesis-2.0-maxi-mlx

## Resumen

Kairos Phronesis 2.0 Maxi es un ajuste fino (fine-tune) del modelo base IFM/K2-Horizon-7B, publicado por el usuario Walkowicz bajo licencia Apache 2.0. A pesar de que el nombre comercial indica "7B", la model card especifica 9.000 millones de parametros y una ventana de contexto de 512K tokens. El modelo esta orientado a la toma de decisiones, la calibracion de respuestas y el uso bilingue ingles-portugues, con soporte multimodal segun las etiquetas de la model card.

Esta publicacion concreta es la variante MLX, es decir, pesos convertidos y cuantizados para ejecucion sobre Apple Silicon mediante la libreria MLX. Se distribuyen tres precisiones (5 bits, 8 bits y bf16), cada una con verificacion de coseno de dequantizacion, lo que permite validar la perdida de fidelidad introducida por la cuantizacion. El repositorio ocupa 6,4 GB e incluye los proyectores multimodales, el tokenizador y la plantilla de chat.

La relevancia de esta ficha radica en que el modelo combina un contexto muy largo (512K) con un enfoque declarado en calibracion y decision-making, y se ofrece en formatos listos para Mac con chip de Apple. No obstante, no hay descargas ni likes registrados y no se han publicado resultados de benchmarks estandar en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (familia k2_horizon, configuracion personalizada; detalles no disponibles) |
| Parametros totales | 9.00B (segun model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512K tokens |
| Tipos de cuantizacion | 5-bit affine (group_size=64), 8-bit affine (group_size=64), bfloat16 |
| Idiomas soportados | en, pt (portugues, con etiqueta pt-br) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); GGUF y Modelfile de Ollama en el repo hermano |

## Arquitectura y entrenamiento

El modelo es un fine-tune de IFM/K2-Horizon-7B, un transformer con configuracion propia denominada k2_horizon. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, pero si menciona un proceso de calibracion por buckets sobre datos held-out (held-out per-bucket calibration) y una verificacion de coseno tras la dequantizacion. Esto sugiere que el ajuste se centro en mejorar la calibracion de las respuestas y en preservar la fidelidad numerica tras la cuantizacion.

La publicacion MLX incluye tres variantes con sus metricas de fidelidad: 5 bits con coseno minimo 0.998471 y medio 0.998668; 8 bits con coseno minimo 0.999609 y medio 0.999745; y bf16 con coseno 1.000000. Ademas, cada variante incorpora proyectores multimodales (mm_projectors.safetensors, 143 MB), lo que confirma la naturaleza multimodal del modelo. No se especifica si hubo RLHF o DPO, ni la innovacion de atencion concreta que permite el contexto de 512K.

## Capacidades

- Generacion de texto y razonamiento orientado a la toma de decisiones (decision-making).
- Calibracion de respuestas, con metricas declaradas de holdout (83,17%) y gauntlet (90,00%).
- Capacidades multimodales, a traves de los proyectores incluidos en cada variante.
- Bilinguismo ingles-portugues, con enfasis en portugues de Brasil (pt-br).
- Soporte de plantilla de chat (chat_template.jinja) para conversaciones multi-turno.
- Contexto largo de hasta 512K tokens, adecuado para documentos extensos.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de reclamaciones de incumplimiento de SLA: la model card incluye un ejemplo explicito de prompt para evaluar una reclamacion de breach de SLA de forma concisa, aprovechando el enfoque en decision-making y calibracion.
- Analisis de contratos y documentacion legal en portugues e ingles: el contexto de 512K permite procesar expedientes completos sin fragmentacion, manteniendo coherencia entre secciones.
- Triaje y clasificacion de incidencias en atencion al cliente: el modelo puede emitir decisiones calibradas con niveles de confianza, utiles para enrutar casos a humanos o a automatizaciones.
- Procesamiento de documentacion tecnica bilingue: empresas con operaciones en Brasil y mercados angloparlantes pueden usar un unico modelo para resumir y comparar documentacion en ambos idiomas.
- Prototipado local en Mac con Apple Silicon: las variantes de 5 y 8 bits permiten ejecutar el modelo en un portatil o Mac Studio sin GPU dedicada, ideal para pruebas de concepto y desarrollo offline.
- Sistemas de soporte a la decision con requisito de trazabilidad: la verificacion de coseno de dequantizacion y las metricas de holdout facilitan auditar la fidelidad del modelo cuantizado antes de desplegarlo.
- Asistentes multimodales en dispositivos Apple: los proyectores incluidos permiten combinar texto e imagen en flujos locales de analisis de documentos escaneados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas internas de calibracion y fidelidad de cuantizacion:

| Metrica | 5-bit | 8-bit | bf16 |
|---|---:|---:|---:|
| Coseno de dequantizacion minimo | 0.998471 | 0.999609 | 1.000000 |
| Coseno de dequantizacion medio | 0.998668 | 0.999745 | 1.000000 |
| Tamano total de pesos | 6.19 GB | 9.56 GB | 18.00 GB |
| Numero de shards | 3 | 5 | 9 |
| Holdout | 83.17% (global, sin desglose por variante) | | |
| Gauntlet | 90.00% (global, sin desglose por variante) | | |

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 6,2 GB para 5 bits, 9,6 GB para 8 bits y 18 GB para bf16, mas el overhead de ejecucion y los proyectores (143 MB).
- Plataforma objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No se indica soporte oficial para GPU NVIDIA en esta publicacion.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 16 GB o superior para 5 bits; 24 GB o mas recomendable para 8 bits; 32 GB o mas para bf16.
- Opciones de despliegue: mlx_lm (libreria oficial de MLX), y GGUF/Ollama a traves del repositorio hermano Walkowicz/kairos-phronesis-2.0-maxi.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kairos Phronesis 2.0 Maxi (MLX) | 9.00B | 512K | Apache 2.0 | Hugging Face (MLX) | Fine-tune de K2-Horizon-7B, bilingue en/pt, multimodal |
| IFM/K2-Horizon-7B (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo base del que deriva este fine-tune |
| Alternativas de 7-9B con contexto largo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria (por ejemplo, Llama 3.1 8B o Qwen2.5 7B) sin inventar datos, por lo que se omite dicha comparacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un fine-tune bilingue en/pt, puede presentar sesgos culturales o linguisticos no documentados.
- Riesgo de alucinacion: no cuantificado; las metricas de calibracion (holdout 83,17%) no equivalen a una evaluacion de veracidad.
- Limitaciones de contexto o idioma: solo se declaran ingles y portugues; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base IFM/K2-Horizon-7B, no indicada en la informacion disponible.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes, y no se han publicado benchmarks estandar; su uso en produccion requiere validacion propia.
- La variante MLX esta limitada a Apple Silicon; para otros entornos hay que acudir al repositorio GGUF/Ollama.
- El nombre comercial "7B" no coincide con los 9.00B declarados en la model card; conviene verificar el conteo real de parametros antes de dimensionar el hardware.

## Enlaces

- Hugging Face (esta publicacion MLX): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-maxi-mlx
- Repositorio hermano con GGUF y Modelfile de Ollama: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-maxi
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- BENCHMARK.md (evaluacion empirica): referenciado en la model card, sin URL directa disponible
- DATASET_CARD.md (linaje del dataset): referenciado en la model card, sin URL directa disponible
