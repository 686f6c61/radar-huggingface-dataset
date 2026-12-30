# Uzhi-AI/Uzhi-Decide-9B-v2.5-Cleanroom-Adapter

## Resumen

Uzhi-Decide-9B-v2.5-Cleanroom es un adaptador PEFT LoRA publicado por Uzhi-AI (KingdomAI) sobre el modelo base Uzhi-Decide-9B-v2.4. El repositorio no contiene un modelo completo, sino el adaptador certificado (`adapter/`, con r=32 y lora_alpha=64 sobre 248 modulos de lenguaje/GDN), los embeddings de registro latente, recibos de auditoria y el motor de servicio de vision. El modelo resultante mantiene la ventana de contexto de 32.000 tokens y los 9.000 millones de parametros del base, con capacidades multimodales de vision intactas al 100 %.

El objetivo declarado es una actualizacion de "motor de decision" calibrado de un solo paso, entrenada mediante SFT de razonamiento corto (short-CoT) y calibracion epistemica combinada con WiSE-FT (`soup_alpha = 0.55`). La relevancia inmediata del lanzamiento radica en que el autor publica recibos de auditoria de fuga cero contra 140.178 items del Decision Index 0.3 y 231 items publicos de JevBench, ademas de una verificacion de paridad de fusion en BF16 bit a bit. Es un nicho muy especifico: no es un modelo de proposito general, sino un ajuste orientado a decisiones calibradas evaluadas con el marco interno Cleanroom del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con modulo de vision y mezcla de expertos GDN (segun referencias a modulos GDN del autor); adaptador LoRA PEFT sobre dialecto de atencion/mezcla GDN, no se detalla el tipo exacto |
| Parametros totales | 9.000 millones (heredados del modelo base v2.4) |
| Parametros activos | No disponible (el modelo base es MoE nominal, pero no se desglosa el numero de parametros activos) |
| Longitud de contexto | 32.000 tokens |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones oficiales; el recibo de paridad usa BF16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA), mas `register_embeddings.pt` (PyTorch) |

Detalles del adaptador: LoRA con rango `r=32` y `lora_alpha=64`, aplicado a 248 modulos de lenguaje/GDN, con 0 modulos de vision modificados. Tamano del repositorio: 1,2 GB. Libreria: `peft`. Pipeline: `text-generation`.

## Arquitectura y entrenamiento

El adaptador se construye sobre Uzhi-Decide-9B-v2.4 mediante una combinacion de SFT de razonamiento corto y calibracion epistemica, seguida de WiSE-FT con coeficiente de mezcla `soup_alpha = 0.55` (aplicado tanto a los factores de escala de los LoRA como a los embeddings de registro latente). El proceso de entrenamiento excluye explicitamente los modulos de vision y el proyector multimodal (`exclude_modules=".*visual.*|.*vision.*|.*mtp.*"`), de modo que los 333 tensores de vision quedan con SHA-256 identico al del base.

El autor certifica un "doble cortafuegos" de fuga cero tras auditar 140.178 items del Decision Index 0.3, 231 items publicos de JevBench y 146 items internos Dual-Box, sin solapamiento entre entrenamiento y validacion ni coincidencias con directorios de benchmark crudo. Ademas, publica un recibo de paridad de fusion: el checkpoint fusionado en BF16 con `alpha=0.55`, evaluado con `bs=1` sin padding, coincide en argmax 16 de 16 con una diferencia maxima de logit de 0,0. No se informa del numero de tokens de entrenamiento, de la composicion del dataset ni de si hubo RLHF o DPO; solo se describe la estrategia SFT con WiSE-FT.

## Capacidades

- Generacion de texto en ingles y chino.
- Decision calibrada de un solo paso con indice de decision propio (Decision Index 0.3) y evaluacion en JevBench.
- Razonamiento de cadena corta (short-CoT) bajo un prompt universal, con modo sin CoT (0 decode) como opcion principal.
- Capacidades multimodales de vision 100 % preservadas del modelo base (encoder visual y proyector de 333 tensores sin modificar).
- Calibracion epistemica: el autor reporta consistencia de parafraseo de 94,44 % en JevBench Public-231.
- Soporte de tool calling / function calling: no disponible en la documentacion del repositorio.
- Agentes multi-paso: no disponible; el modelo esta optimizado para decisiones de un paso.

## Casos de uso

- Clasificacion y priorizacion de decisiones con umbrales calibrados: el modelo emite una puntuacion de decision de un solo paso con consistencia alta entre parafraseos (94,44 %), adecuado para routing de tickets, triaje de incidencias o enrutado de consultas en soporte.
- Evaluacion rapida de prompts de decision en produccion: la latencia medida en RTX PRO 6000 (314,5 ms de media en modo P1 con N=300) permite servir decisiones interactivas con presupuesto de 300-400 ms por peticion.
- Procesos de revision con imagen y texto: gracias a la preservacion intacta de 333 tensores de vision, puede aceptar capturas, formularios o documentos escaneados junto a una consulta textual de decision.
- Auditoria y cumplimiento de pipelines automatizados: los recibos de cortafuegos de fuga cero y de paridad de fusion permiten sostener un modelo de decision en dominios regulados donde se exige trazabilidad del conjunto de entrenamiento.
- Routing multilingue chino-ingles: al cubrir `en` y `zh` con una misma ventana de 32K tokens, encaja en sistemas de atencion bilingues con contexto de conversacion o documentos largos.
- Experimentos de investigacion en calibracion epistemica: el adaptador es un caso aislado y reproducible de WiSE-FT con un parametro `alpha=0.55` documentado paso a paso, util como linea base en estudios de calibracion.
- Despliegue ligero de un adaptador de 1,2 GB: al ser un LoRA sobre v2.4, permite actualizar un servicio ya desplegado sin redistribuir 9B de pesos completos, reduciendo costes de almacenamiento y despliegue.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | v2.4 | v2.5-Cleanroom | Delta |
|---|---:|---:|---:|
| Cleanroom P0 (0-decode, sin tokens CoT) — 4.854 items | 62,26 | 62,81 | +0,55 |
| Cleanroom P0 — All-36 Artifact-Free | 61,96 | 62,19 | +0,23 |
| Cleanroom P1 (p80-safe, 1 prompt CoT universal) — 4.854 | 62,65 | 62,92 | +0,27 |
| Cleanroom P1 — All-36 Artifact-Free | 62,34 | 62,49 | +0,15 |
| Latencia RTX PRO 6000 (1,08x), N=300, P1 | 426,5 ms media | 314,5 ms media / 432,8 ms p80 | -112,0 ms |
| JevBench Public-231 (stock vLLM BF16, 1 pasada) | — | 82,25 % (190/231), p50 = 60,8 ms | consistencia de parafraseo 94,44 % |

No se publican resultados estandar de MMLU, HumanEval, GSM8K ni otros benchmarks generales. Las metricas del autor son internas a su marco Cleanroom y JevBench.

## Requisitos de hardware

- VRAM estimada: los 9B del modelo base en BF16 requieren en torno a 18-20 GB de VRAM; en cuantizacion de 8 bits, unos 9-10 GB; en 4 bits, unos 5-7 GB. El adaptador LoRA (1,2 GB) se suma a la huella del base.
- GPU de datacenter: A100 40/80 GB, H100, RTX PRO 6000 (medido en la model card a 314,5 ms medios en BF16).
- GPU de consumo: cabe en una RTX 4090 (24 GB) en BF16 con margen justo, y en tarjetas de 16 GB solo con cuantizacion de 8 bits o inferior.
- Opciones de despliegue: `transformers` + `peft` (recomendado por el autor para fusionar), vLLM en BF16 (el autor menciona "stock vLLM BF16" en las pruebas de JevBench). No se documenta soporte de llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia: 314,5 ms de media y 432,8 ms de percentil 80 en RTX PRO 6000 con N=300 en modo Cleanroom P1; 60,8 ms de mediana en JevBench Public-231 con vLLM BF16 a una pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Uzhi-Decide-9B-v2.5-Cleanroom | 9B | 32K | Apache-2.0 | Adaptador PEFT en Hugging Face | Motor de decision calibrado, vision nativa preservada, eval internas. |
| Uzhi-Decide-9B-v2.4 (base) | 9B | 32K | Apache-2.0 | Modelo completo | Es el mismo motor sin el ajuste Cleanroom; sirve de linea base directa. |
| Modelos generales de 9B como Gemma-2-9B | 9,2B | 8K | Gemma Terms | Peso completo | No son motores de decision calibrados, por lo que la comparativa numerica no es homogenea. |
| Modelos de decision calibrada en la misma categoria | No disponible | No disponible | No disponible | No disponible | No se identifican alternativas publicas en la informacion suministrada. |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo; el modelo solo se distribuye en ingles y chino, con riesgo de degradacion fuera de esos dos idiomas.
- Riesgo de alucinacion: no se ha medido de forma independiente; las metricas son internas y estan definidas sobre un indice de decision propio del autor, no sobre evaluaciones de terceros.
- Limitacion de contexto: 32.000 tokens, lo que restringe el uso con documentos o historiales mas largos.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base v2.4 debe respetarse tambien; verificar sus terminos si difieren.
- No es un modelo de proposito general: etiquetado como "decision-engine", optimizado para decisiones de un paso; no hay soporte documentado de tool calling, agentes ni codigo.
- Despliegue: requiere fusionar el adaptador con WiSE-FT (`alpha=0.55`) y mezclar `register_embeddings.pt`; una carga directa del LoRA sin ese paso no reproduce las metricas reportadas.
- Las latencias se midieron en una RTX PRO 6000 con GPU libre; los valores en GPUs compartidas o de gama inferior pueden ser mayores.
- La documentacion no detalla el numero de tokens de entrenamiento ni la composicion del dataset, lo que dificulta evaluar sesgos de origen.
- El modelo tiene 0 descargas y 0 "likes" en el momento del registro, por lo que no existe validacion por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Uzhi-AI/Uzhi-Decide-9B-v2.5-Cleanroom-Adapter
- Modelo base: https://huggingface.co/Uzhi-AI/Uzhi-Decide-9B-v2.4
- Repositorio de pesos y recibos: incluidos en el repositorio de Hugging Face (`adapter/`, `certifications/`, `engine/uzhi_vision_engine.py`).
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion disponible.
