# nex-agi/Nex-N3-266B-Phase3

## Resumen

Nex N3-266B-Phase3 es un checkpoint base pre-annealing de la familia Nex N3-266B-Base, desarrollado por el Shanghai Innovation Institute (SII) y publicado bajo el identificador nex-agi/Nex-N3-266B-Phase3. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) con 265,4B de parametros totales y 13,8B activos por token, entrenado con 15,4T de tokens a tasa de aprendizaje constante (5e-4) y con una ventana de contexto maxima de 1.048.576 tokens (1M).

El modelo captura el final de la Fase 3 del preentrenamiento, antes de aplicar el decaimiento de la tasa de aprendizaje (annealing). Por ese motivo, su uso previsto no es el despliegue conversacional directo, sino el preentrenamiento continuado (CPT) y el annealing personalizado sobre corpus de dominio: el autor indica que el checkpoint post-annealing, nex-agi/Nex-N3-266B-Base (15,8T tokens), es el adecuado para post-entrenamiento directo (SFT/RL) o evaluacion sin CPT de dominio.

Su relevancia actual radica en que combina una ventana de contexto de 1M con atencion dispersa (sparse attention) y un indexador aprendido, y libera tanto el checkpoint intermedio como el dataset de preentrenamiento (~513,9B tokens de la fase Phase3 + Decay) y una receta detallada de CPT/annealing, lo que permite reproducir o adaptar el annealing a dominios propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`NexN3ForCausalLM`, `model_type: nex_n3`) con atencion dispersa |
| Parametros totales | 265,4B |
| Parametros activos | 13,8B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en BF16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), libreria transformers con `custom_code` |

Datos adicionales de arquitectura: 43 capas (3 densas SwiGLU + 40 MoE), hidden size 4.096, tamano intermedio FFN 14.336 (densa) / 2.048 (experto), 256 expertos enrutados (6 activos) + 1 compartido por capa MoE, 64 cabezas de atencion con head dim 512, vocabulario de 129.280 tokens, conexiones residuales Identity HC (expansion rate 4), activacion SwiGLU y normalizacion RMSNorm.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo MoE con 43 capas: tres capas densas SwiGLU seguidas de 40 capas MoE. Cada capa MoE dispone de 256 expertos enrutados (6 activos por token) mas un experto compartido, lo que da los 13,8B de parametros activos sobre un total de 265,4B. El patron de atencion comienza con 2 capas SWA (sliding window attention) de ventana 128 y continua con 21 capas CSA y 20 capas HCA alternadas. Incluye un indexador aprendido de 64 cabezas con head dim 128 y seleccion top-512, lo que habilita el mecanismo de atencion dispersa necesario para sostener el contexto de 1M tokens. Las proyecciones de atencion usan Q LoRA de rango 1.024 y 8 grupos de salida con LoRA de rango 1.024.

El entrenamiento acumula 15,4T de tokens en regimen de tasa de aprendizaje constante de 5e-4: 7,5T a 64K de contexto, 4,9T a 256K y 3,0T a 1M. Al no haberse aplicado el decaimiento de LR, el checkpoint es adecuado para annealing personalizado: la receta recomendada por el autor emplea precision mixta BF16 con estado de optimizador nuevo, batch global de 64 secuencias empaquetadas de 1M tokens (~64M tokens por paso), enmascaramiento de atencion entre documentos, empaquetado consciente de longitud (ventana 32), optimizador Muon (5 iteraciones Newton-Schulz, momentum Nesterov 0,95) sobre pesos FFN/expertos y proyecciones seleccionadas de atencion, AdamW (beta1=0,9, beta2=0,95) en el resto, LR pico de 5e-5 (hasta 5e-4 si se replica el annealing completo desde la Fase 3), calentamiento del 10%, decaimiento coseno hasta el 10% del pico, weight decay 0,1 y recorte de gradiente separado de 1,0 para modelo principal e indexador. Las perdidas auxiliares incluyen KL del indexador con coeficiente 1,0 y perdidas de balanceo de carga y router a 0. El annealing sobre 400B tokens adicionales a 1M de contexto produce Nex N3-266B-Base.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento, matematicas y codigo como capacidades heredadas del preentrenamiento (el autor menciona cobertura de razonamiento general, matematicas y programacion en los datos de la fase Phase3 + Decay), aunque al ser un checkpoint pre-annealing sin SFT ni RL estos comportamientos no estan calibrados para uso directo.
- Contexto largo de hasta 1M tokens gracias a la atencion dispersa con indexador aprendido (CSA/HCA y seleccion top-512).
- No dispone de tool calling, function calling, modo thinking, vision, audio ni capacidades de agente: la model card no las documenta y advierte de que es un modelo base sin alineacion.
- No hay soporte multilingue mas alla de en y zh segun los metadatos del repositorio.

## Casos de uso

- Preentrenamiento continuado (CPT) de dominio: el caso principal. Se parte de este checkpoint con LR constante y se aplica annealing sobre corpus propios (legal, biomedico, financiero, codigo interno), mezclando los datos de dominio en la fase de decaimiento, donde el autor indica que tienen el mayor peso efectivo. El checkpoint esta disenado exactamente para este flujo.
- Reproduccion del annealing publicado: con la receta de la seccion 2 de la model card y los ~513,9B tokens del dataset nex-agi/Nex-N3-266B-Base-PretrainData se puede replicar el annealing de 400B tokens a 1M de contexto que da lugar a Nex N3-266B-Base, util para validar pipelines de entrenamiento o hacer ablaciones.
- Investigacion en atencion dispersa y contexto largo: el checkpoint permite estudiar el comportamiento de las capas CSA/HCA y del indexador aprendido a 1M tokens, por ejemplo midiendo la degradacion de perplejidad por posicion o la seleccion top-512 en tareas de recuperacion dentro del contexto.
- Base para post-entrenamiento propio: equipos que quieran construir su propio modelo instruido o de razonamiento pueden hacer annealing con sus datos y despues SFT/RL, en lugar de partir del checkpoint post-annealing, si su dominio necesita un sesgo fuerte hacia esos datos.
- Generacion de datos sinteticos a gran escala: al ser un modelo base de 265,4B con 13,8B activos, puede usarse tras un annealing ligero para muestrear texto y datos de entrenamiento en ingles y chino con coste de inferencia de un modelo de ~14B activos.
- Evaluacion comparativa de checkpoints intermedios: util en estudios de escalado y de dinamica de entrenamiento (comparar Phase3 pre-annealing con el post-annealing de 15,8T tokens en las mismas tareas de validacion).
- Procesamiento de documentos largos en ingles/chino tras annealing: con 1M de contexto puede abordar tareas de resumen, extraccion o pregunta-respuesta sobre libros completos o repositorios, siempre que se haya hecho el post-entrenamiento necesario para seguir instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card de Nex N3-266B-Base y a las secciones 5 y 6 del informe tecnico para los resultados completos de evaluacion; este checkpoint pre-annealing no incluye tabla de resultados propia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, los pesos en BF16 del repositorio ocupan 531,6 GB, por lo que la inferencia en BF16 requiere del orden de 532 GB o mas de memoria (sin contar cache KV); no se debe inferir el tamano a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el volumen de pesos, el despliegue en BF16 exigiria nodos multi-GPU de clase H100/H200/A100 de 80 GB (al menos 7-8 GPU solo para pesos); no cabe en GPU de consumo en BF16.
- GPU de consumo: no cabe en RTX 4090 ni similares en BF16; no se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ) en la model card, por lo que no hay una ruta de despliegue en consumer documentada.
- Opciones de despliegue: la model card solo indica `transformers` con `custom_code` (requiere `trust_remote_code`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada (`NexN3ForCausalLM`) probablemente requiera soporte especifico en esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable. Como referencia interna de la propia familia, el checkpoint post-annealing nex-agi/Nex-N3-266B-Base comparte arquitectura y parametros (265,4B totales / 13,8B activos, 1M de contexto) pero acumula 15,8T tokens frente a los 15,4T de Phase3 y si ha recibido annealing, por lo que es la alternativa directa cuando no se necesita CPT de dominio.

## Limitaciones y advertencias

- Modelo base sin alineacion: no tiene instruction tuning, alineacion de seguridad ni moderacion de contenido. El autor advierte explicitamente de que no es adecuado para uso conversacional directo ni para despliegue con usuarios finales sin SFT/RL y barreras de seguridad externas.
- Checkpoint pre-annealing: al no haberse aplicado decaimiento de LR, su calidad como modelo final es inferior a la del checkpoint post-annealing; usarlo directamente para evaluacion o post-entrenamiento sin CPT de dominio no es el flujo recomendado.
- Riesgo de alucinacion y de generacion de contenido danino: inherente a un modelo base sin alineacion; no hay evaluaciones de seguridad publicadas en la informacion disponible.
- Idiomas limitados a ingles y chino; no se documenta rendimiento en castellano ni en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin alineacion la responsabilidad del cumplimiento y de la seguridad recae en quien lo despliega.
- Requisitos de infraestructura muy elevados (531,6 GB de pesos en BF16) y arquitectura personalizada con `custom_code`, lo que limita las opciones de despliegue y exige `trust_remote_code` en transformers.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks propios, lo que dificulta la evaluacion previa a su adopcion.
- El recuento de parametros del repositorio figura como no verificado; no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nex-agi/Nex-N3-266B-Phase3
- Modelo post-annealing (Nex N3-266B-Base): https://huggingface.co/nex-agi/Nex-N3-266B-Base
- Repositorio GitHub: https://github.com/sii-nex/Nex-N3-266B-Base
- Informe tecnico (PDF): https://arxiv.org/pdf/2612.19608
- arXiv: 2612.19608
- Dataset de preentrenamiento: https://huggingface.co/datasets/nex-agi/Nex-N3-266B-Base-PretrainData
- Dataset Tiny-SFT (evaluacion): https://huggingface.co/datasets/nex-agi/Nex-N3-266B-Base-Tiny-SFT
- Space interactivo (L0 a L5 Evolution Explorer): https://huggingface.co/spaces/nex-agi/Nex-N3-266B-Base-PretrainData
