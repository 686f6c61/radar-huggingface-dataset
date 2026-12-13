# queelius/nemotron-3.5-lightning-groundcheck-grpo

## Resumen

GroundCheck es un ajuste fino del modelo NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, desarrollado por el usuario queelius como entrada a la competicion White Circle Halo (pista ft-nemotron, con las pistas asociadas firecrawl y nebius). El modelo esta especializado en una tarea muy concreta: verificar afirmaciones contra paginas tecnicas recien extraidas de la web y citar la linea exacta que resuelve la afirmacion. Se entreno sobre una unica GPU H200 en dos etapas, primero con LoRA SFT y despues con GRPO offline.

La relevancia del modelo radica en su eficiencia: con el modo de razonamiento desactivado (thinking off), alcanza un 71,48% de precision estricta en verificacion con citas, frente al 58,06% del modelo base con thinking activado, consumiendo 21 veces menos tokens (124 frente a 2.598 tokens por respuesta). Es, por tanto, un ejemplo de especializacion agresiva mediante RL que mejora una tarea acotada a costa de capacidad general.

El modelo hereda la arquitectura Nemotron H del base (hibrida entre atencion y Mamba con expertos MoE agrupados) y cuenta con 31.577.940.288 parametros totales segun los pesos en safetensors. Su licencia es la NVIDIA Open Model License, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (transformer hibrido con capas Mamba y expertos MoE agrupados) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | 30B-A3B segun el nombre del modelo base (aproximadamente 3B activos, dato no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, una arquitectura hibrida Nemotron H que combina capas de atencion con capas Mamba y expertos MoE agrupados. El ajuste fino se realizo con la herramienta White Circle Halo en una unica GPU H200 en dos fases: primero un LoRA SFT sobre atencion, Mamba y expertos MoE agrupados (con `merge_expert_lora_on_save: true` para fusionar los adaptadores de expertos al guardar), y despues un GRPO offline con configuracion `dapo`, `kl_beta: 0.04`, `lr: 1e-5` y una penalizacion de `-0.25` por cita fabricada. El SFT se realizo en el paso 75 sobre 820 filas, e incluyo 164 filas de replay de UltraChat para mitigar el olvido catastrofico.

El dataset de entrenamiento es queelius/groundcheck-firecrawl-2026, compuesto por paginas tecnicas extraidas con Firecrawl entre noviembre y diciembre de 2026, con 29 hosts de entrenamiento. La innovacion principal es el uso de GRPO offline para reducir la fabricacion de citas: el SFT baja la tasa de fabricacion del 41,11% del base (thinking off) al 15,00%, y el GRPO la reduce adicionalmente al 12,50% (p = 0,04904). El modelo final corresponde al paso 90 de GRPO.

## Capacidades

- Verificacion de afirmaciones contra evidencia web: comprueba si una afirmacion se sostiene con una pagina dada y cita la linea exacta que la resuelve.
- Generacion de citas textuales (quote grounding): extrae el fragmento literal que fundamenta o refuta la afirmacion.
- Deteccion de afirmaciones no verificables: en el subconjunto de 69 afirmaciones no verificables de los hosts OOD alcanza un 97,10% de precision estricta con 0 citas fabricadas.
- Razonamiento con modo thinking opcional: soporta tanto thinking off (respuestas de aproximadamente 124 tokens) como thinking on (hasta 4.096 tokens, con truncamiento en el 19,72% de los casos).
- Generacion de texto conversacional: etiquetado como conversational y text-generation en Hugging Face.
- Capacidad general residual: mantiene un 71,33% en un set de sanity de 150 items (ARC, GSM8K e instrucciones tipo IFEval), frente al 80,00% del base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Verificacion de noticias y articulos tecnicos: dado un texto y una pagina fuente recien extraida, el modelo determina si la afirmacion se sostiene y devuelve la cita literal, lo que permite construir pipelines de fact-checking automatizado con trazabilidad.
- Moderacion de contenido con evidencia: comprobar afirmaciones de usuarios contra documentacion oficial y adjuntar la linea exacta que las respalda o refuta, reduciendo falsos positivos en la moderacion.
- Asistentes de investigacion documental: integrar el modelo en un flujo RAG donde, tras recuperar paginas con Firecrawl, el modelo verifica cada afirmacion generada y cita la fuente, minimizando alucinaciones en informes.
- Auditoria de respuestas generadas por otros LLM: usar el modelo como verificador de segundo nivel que revisa si las afirmaciones de un modelo mayor estan respaldadas por las fuentes recuperadas y marca las no verificables.
- Generacion de resumenes con citas verificables: producir resumenes de documentacion tecnica donde cada frase va acompanada de la cita literal de la fuente, adecuado para entornos regulatorios o de compliance.
- Deteccion de desinformacion en dominios tecnicos: clasificar afirmaciones como verificables o no verificables y cuantificar la tasa de fabricacion, util para sistemas de alerta temprana en medios especializados.
- Evaluacion de calidad de pipelines de scraping: medir si las paginas extraidas contienen la evidencia necesaria para resolver afirmaciones concretas, lo que ayuda a diagnosticar coberturas incompletas en el crawler.

## Benchmarks y rendimiento

Evaluacion sobre 360 items en hosts ausentes del entrenamiento (240 en 13 hosts OOD y 120 en 8 hosts nuevos), semilla 42, con thinking off salvo indicacion contraria:

| Modelo / variante | Precision estricta (360) | Fabricacion de citas | Tokens medios | Truncados |
|---|---:|---:|---:|---:|
| Base, thinking off | 46,11% | 41,11% | 166,4 | 0,28% |
| Base, thinking on | 58,06% | 9,17% | 2.598,7 | 22,50% |
| SFT (paso 75), thinking off | 70,83% | 15,00% | 127,3 | 0,00% |
| GRPO paso 60, thinking off | 70,56% | 13,89% | 123,2 | 0,00% |
| Modelo final (GRPO paso 90), thinking off | 71,67% | 12,50% | 123,3 | 0,00% |
| Modelo final, thinking on | 58,89% | 7,78% | 2.279,7 | 19,72% |

Medias de tres semillas (42, 137, 2026) para el modelo final con thinking off: precision estricta 71,48% +/- 0,32, fabricacion 12,69% +/- 0,32 y 124,0 +/- 0,95 tokens por respuesta. Con thinking on: 59,72% +/- 1,94. En afirmaciones no verificables de hosts OOD (n = 69): 97,10% de precision estricta con 0/69 citas fabricadas, frente al 17,39% de fabricacion del base. Test de McNemar pareado exacto (n = 360, semilla 42): modelo final frente a base con thinking off, +103/-11 en precision estricta (p = 6,92e-20) y 9 peor / 112 mejor en fabricacion (p = 9,23e-24).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63,2 GB de pesos, por lo que se necesitan al menos 64 GB de VRAM solo para los pesos, mas margen para cache KV y activaciones.
- GPU recomendadas: H200 (usada en el entrenamiento), H100 de 80 GB o A100 de 80 GB para BF16 sin cuantizar.
- GPU de consumo: no cabe en GPUs consumer de 24 GB en BF16; requeriria cuantizacion a 4 bits (no publicada en la informacion disponible) para intentar encajar en una RTX 4090.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles; como referencia, el modelo genera respuestas de aproximadamente 123 tokens con thinking off, lo que reduce el coste por consulta frente a las 2.599 tokens del base con thinking on.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision estricta (360) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| GroundCheck (este modelo) | 31,6B (MoE) | no disponible | 71,48% (thinking off) | NVIDIA Open Model License | Hugging Face |
| Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 30B-A3B (MoE) | no disponible | 58,06% (thinking on) | NVIDIA Open Model License | Hugging Face |
| Alternativas de verificacion de afirmaciones | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de verificacion con citas en la informacion proporcionada.

## Limitaciones y advertencias

- Caida de capacidad general: el set de sanity de 150 items (ARC, GSM8K e IFEval) baja del 80,00% del base al 71,33% del modelo final, una perdida de 8,67 puntos porcentuales pese a las 164 filas de replay de UltraChat.
- GRPO no mejora la precision sobre el SFT: la diferencia es de +14/-11 items (p = 0,69); su unico efecto significativo es reducir la fabricacion de citas del 15,00% al 12,50% (p = 0,04904).
- La fabricacion cero es un resultado de subgrupo: solo se cumple en las 69 afirmaciones no verificables de los hosts OOD; en los hosts nuevos hay 2 citas fabricadas y la tasa global es del 12,50%.
- Modo thinking on degradado: el limite de 4.096 tokens trunca el 19,72% de las respuestas y el paso 90 rinde peor que el paso 60 (58,89% frente a 63,33%).
- Especializacion estrecha: el modelo esta disenado para verificacion con citas sobre paginas tecnicas de noviembre-diciembre de 2026; su rendimiento fuera de ese dominio y formato no esta validado.
- Idiomas soportados no documentados: no hay informacion sobre capacidades multilingues.
- Licencia: NVIDIA Open Model License, con posibles restricciones para uso comercial; conviene revisar los terminos antes de desplegar en produccion.
- Riesgo de alucinacion residual: aunque reducido, el 12,50% de fabricacion de citas en el conjunto completo implica que no debe usarse sin supervision en flujos donde una cita falsa tenga consecuencias legales o editoriales.
- Sin datos de contexto maximo, cuantizaciones publicadas ni benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queelius/nemotron-3.5-lightning-groundcheck-grpo
- Dataset: https://huggingface.co/datasets/queelius/groundcheck-firecrawl-2026
- Writeup e inspector de citas (Space): https://huggingface.co/spaces/queelius/nemotron-groundcheck-arena
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Herramienta White Circle Halo: https://github.com/whitecircle/halo
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
