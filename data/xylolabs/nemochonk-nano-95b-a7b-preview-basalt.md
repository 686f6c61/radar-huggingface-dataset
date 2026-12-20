# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Basalt es un paquete cuantizado en un unico fichero del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por Xylolabs. Se trata de un modelo de mezcla de expertos (MoE) de 95,2B parametros totales con 6,7B parametros activos, disenado para servir en una sola GPU H100 o H200 y con una ventana de contexto de 1M de tokens. El modelo base es multimodal (entrada de texto e imagen, salida de texto) y forma parte de la familia Mistral 5 Nano Preview, la primera colaboracion de preentrenamiento conjunto entre Mistral y NVIDIA a traves de la Nemotron Coalition.

La variante Basalt es una cuantizacion especifica para GPUs NVIDIA Blackwell (sm_120/sm_121) en formato de fichero unico `.basalt` v8. Mantiene intactos los expertos enrutados en MXFP4 nativo, el codificador de vision Pixtral y el drafter MTP, mientras que cuantiza a OBS MXFP8 (tipo 46) los pesos de atencion densa, GDP, SDSA, expertos compartidos y `lm_head`. El resultado ocupa 59,21 GB y esta pensado para despliegue de alto volumen con bajo coste de inferencia gracias a sus 6,7B parametros activos.

Su relevancia actual radica en que combina inteligencia de nivel frontera con una huella de GPU reducida, razonamiento configurable (low/high/max) y contexto de 1M tokens, lo que lo hace adecuado para copilotos, generacion de codigo y flujos agenticos largos. La licencia es la Mistral 5 Ecosystem Open-Weight License, con atribucion obligatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con codificador de vision Pixtral y drafter MTP |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados; OBS MXFP8 (tipo 46) en atencion densa, GDP, SDSA, expertos compartidos y `lm_head`; formatos alternativos GGUF, NVFP4, MLX-4bit, MLX-3bit, MLX-2bit, Sushi, Sushi-STQ-1.75bpw, Strata |
| Idiomas soportados | Aproximadamente 50 idiomas (segun la model card del modelo base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | Fichero unico `.basalt` v8 (59,21 GB); otros formatos en repositorios separados |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos de 95,2B parametros totales y 6,7B activos, con tokenizador n4-v6 de aproximadamente 262k entradas de vocabulario. Incluye un codificador de vision Pixtral para entrada de imagen y un drafter MTP (multi-token prediction) que permite decodificacion especulativa. La model card del modelo base indica que fue el primer modelo preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition; no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La variante Basalt de Xylolabs es una cuantizacion post-entrenamiento: conserva los expertos enrutados en MXFP4 y el codificador de vision y el drafter en su precision original, y cuantiza el resto de componentes a MXFP8 mediante cuantizacion OBS (optimal brain surgeon). La model card reporta que, al desempaquetar los pesos `.basalt` contra el checkpoint upstream MXFP4 + BF16, se obtiene una divergencia KL media de 0,003638 y un top-1 del 97,46% en ventanas de 512 tokens sobre WikiText-2, chat de Mistral v15 y texto retenido. En una DGX Spark (Blackwell GB10, sm_121) el servidor `basalt serve` supero 7/7 comprobaciones greedy a 27,5 tok/s sin especulacion y 46,1 tok/s con MTP.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable en tres niveles (low, high, max; por defecto high).
- Entrada multimodal: texto e imagen, con salida de texto.
- Generacion de codigo y matematicas (capacidades declaradas del modelo base; sin benchmarks publicados en la informacion disponible).
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Soporte multilingue en aproximadamente 50 idiomas.
- Flujos agenticos y de multiples pasos, con recomendacion de descomponer la tarea en pasos explicitos.
- Decodificacion especulativa mediante drafter MTP, con incremento de throughput medido de 27,5 a 46,1 tok/s en DGX Spark.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Copilotos y chat de alto volumen: con solo 6,7B parametros activos, el coste de inferencia por peticion es bajo, lo que permite servir conversaciones multi-turno a gran escala en una sola H100 o H200.
- Generacion de codigo en produccion: el modelo base esta orientado a generacion de codigo y el esfuerzo de razonamiento configurable permite ajustar latencia frente a precision por peticion.
- Resumen y analisis de documentos largos: la ventana de 1M tokens permite procesar informes, contratos o bases de codigo completas sin trocear el contexto.
- Traduccion multilingue: con aproximadamente 50 idiomas soportados, puede integrarse en pipelines de traduccion automatica o localizacion de contenido.
- Flujos agenticos de multiples pasos: el contexto de 1M tokens y el modo de razonamiento max son adecuados para agentes que mantienen estado largo y descomponen tareas complejas.
- Analisis de imagenes con salida de texto: el codificador Pixtral permite tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre imagenes.
- Investigacion y ajuste fino local: al caber en una sola GPU, investigadores pueden ejecutar y afinar el modelo sin infraestructura distribuida.

## Benchmarks y rendimiento

La model card de la variante Basalt reporta metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval, que no estan disponibles en la informacion proporcionada):

| Metrica | Valor |
|---|---|
| Tamano del fichero | 59,21 GB |
| Wiki KL | 0,003459 |
| Chat KL | 0,002565 |
| Held KL | 0,004891 |
| Mean KL | 0,003638 |
| Top-1 | 97,46% |
| Answers | 7/7 |

Medido en NVIDIA H200 desempaquetando los pesos `.basalt` contra el checkpoint upstream MXFP4 + BF16 en ventanas de 512 tokens. En NVIDIA DGX Spark (GB10, sm_121): 27,5 tok/s sin especulacion (`--spec 0`) y 46,1 tok/s con MTP, con 7/7 comprobaciones greedy superadas.

## Requisitos de hardware

- VRAM: el fichero `.basalt` ocupa 59,21 GB, por lo que se recomienda un minimo de 64 GB de VRAM o memoria unificada.
- GPU recomendadas: NVIDIA Blackwell (sm_120/sm_121); el modelo base declara 1x H100 o 1x H200 en FP8.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; el requisito de 64 GB+ de VRAM o memoria unificada excluye la mayoria de GPU de consumo, salvo plataformas con memoria unificada como DGX Spark (GB10).
- Despliegue: servidor `basalt` (repositorio github.com/jesdga95/basalt) con `basalt serve <fichero>.basalt --vision dynamic`. Existen formatos alternativos GGUF, NVFP4 y MLX para otros entornos.
- Latencia y throughput: 27,5 tok/s en DGX Spark sin especulacion y 46,1 tok/s con MTP.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card del modelo base afirma que iguala el rendimiento de otros modelos frontera de codigo abierto, pero no incluye cifras de comparacion.

## Limitaciones y advertencias

- La model card del modelo base indica explicitamente que no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: no se reportan tasas; aplican las advertencias habituales de modelos de lenguaje en tareas factuales.
- La cuantizacion introduce una divergencia respecto al checkpoint original (Mean KL 0,003638, Top-1 97,46%), por lo que el comportamiento puede diferir ligeramente del modelo base.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License con atribucion obligatoria (NOTICE); es necesario revisar los terminos antes de uso comercial.
- La variante Basalt esta especificamente optimizada para GPUs NVIDIA Blackwell (sm_120/sm_121); en otras arquitecturas debe usarse uno de los formatos alternativos.
- El modelo es una version Preview del modelo base, con la inestabilidad que ello implica para produccion.
- No se dispone de informacion sobre sesgos conocidos ni sobre el detalle de los idiomas soportados.

## Enlaces

- Hugging Face (Basalt): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Formato GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Formato NVFP4: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Formato MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Formato MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Formato MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Formato Sushi: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi
- Formato Sushi-STQ-1.75bpw: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw
- Formato Strata: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model
- Servidor basalt: https://github.com/jesdga95/basalt
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
