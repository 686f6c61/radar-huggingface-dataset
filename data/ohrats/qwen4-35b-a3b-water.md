# OhRats/Qwen4-35B-A3B-Water

## Resumen

OhRats/Qwen4-35B-A3B-Water es una familia de cuantizaciones de tipo "water quant" del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario OhRats (OhRats-Technologies) bajo la librería stcquant. Se trata de un modelo de arquitectura MoE (Mezcla de Expertos) de 35B parámetros totales con 3B parámetros activos, del que se ofrecen múltiples niveles de compresión que van desde 37,70 GB hasta 8,20 GB, todos derivados de una única asignación de bits por capa calculada de forma analítica.

El interés de esta publicación no reside en el modelo base, sino en el método de cuantización: asignación de bits mediante "reverse water-filling" (Probit-Margin Majorize-Minimize con un único multiplicador lagrangiano) y cuantización trellis con restricción de entropía de 8 estados (ECTCQ), empaquetada con rANS condicional bit-exacto. El autor reporta que el nivel water-34.4g iguala o supera en fidelidad a UD-Q8_K_XL con un tamaño 1,80 veces menor, y que water-10g supera a UD-IQ2_XS con un tamaño 2,40 veces menor, medido en KL y Top-1 sobre un protocolo común de WikiText de 2.046 tokens.

La relevancia actual es doble: por un lado, demuestra que la cuantización con asignación analítica de bits puede batir a los GGUF dinámicos de Unsloth en la frontera tasa-distorsión; por otro, ofrece un modelo MoE de 35B con 3B activos desplegable en GPUs de consumo a partir de los niveles de 8–20 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), según etiquetas `moe` y `qwen4` |
| Parametros totales | 35B (según el nombre del modelo, Qwen4-35B-A3B) |
| Parametros activos | 3B (según el nombre del modelo, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ECTCQ de 8 estados empaquetado con rANS condicional; niveles water-8g, water-10g, water-13.9g, water-16.5g, water-18.6g, water-20.6g, water-24.6g, water-30.4g, water-34.4g y water-37.5g |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors por shards (`embed_head.safetensors`, `layer_00`..`layer_39.safetensors`, `engram_00`..`engram_15.safetensors`) más `platonic_manifest.json`; librería stcquant |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un MoE de 35B parámetros totales y 3B activos. Esta publicación no entrena un modelo nuevo: cuantiza los pesos del modelo base mediante una asignación de bits por capa derivada de la sensibilidad Fisher-Rao y de una ley de enrutamiento MoE de un parámetro (Probit-Margin). La asignación se resuelve con "reverse water-filling" mediante un método Majorize-Minimize con un único multiplicador lagrangiano, sin heurísticas ni recortes fijados a mano, y los teoremas centrales están verificados en Lean 4.

La codificación de cada peso usa ECTCQ de 8 estados empaquetado con rANS condicional bit-exacto, lo que permite almacenar los pesos en un flujo entrópico compacto y recuperarlos sin pérdida de bits al descomprimir. El resultado se distribuye en diez subdirectorios de cuantización, cada uno con su manifiesto `platonic_manifest.json` que registra el multiplicador lagrangiano exacto, los parámetros Probit-Margin y el tamaño en bytes por shard. Cada shard se verificó en GPU mediante ida y vuelta `pack_rht_ectcq` / `unpack_rht_ectcq` antes de la subida. No hay información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades heredadas; no se detallan en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible en la información proporcionada.
- Capacidad diferencial de esta publicación: cuantización con diez niveles de fidelidad/tamaño seleccionables, desde 37,70 GB hasta 8,20 GB, con fidelidad medida frente a BF16 en KL y Top-1.

## Casos de uso

- Despliegue de un MoE de 35B en GPU de consumo: los niveles water-10g (10,19 GB) y water-13.9g (14,32 GB) caben en GPUs con 12–16 GB de VRAM, permitiendo servir un modelo de 35B parámetros totales con 3B activos en hardware de gama alta de escritorio.
- Servicio en producción con presupuesto de memoria ajustado: el nivel water-20.6g (20,84 GB) ofrece Top-1 de 91,40% frente a BF16 y KL de 0,04206, adecuado para inferencia en GPUs de 24 GB (RTX 4090, L4) con margen para KV cache.
- Evaluación de técnicas de cuantización: los diez niveles y el manifiesto con parámetros lagrangianos permiten reproducir la frontera tasa-distorsión y comparar con GGUF de Unsloth bajo el mismo protocolo de 2.046 tokens de WikiText.
- Sustitución de cuantizaciones GGUF en pipelines existentes: el nivel water-34.4g (34,65 GB) iguala o supera a UD-Q8_K_XL (62,29 GB) con 1,80 veces menos tamaño, útil cuando el ancho de banda de memoria o el almacenamiento son limitantes.
- Investigación en teoría de la información aplicada a modelos: los teoremas verificados en Lean 4 y el código en OhRats-Technologies/stcquant permiten auditar la asignación de bits y extender el método a otros modelos MoE.
- Inferencia en entornos con VRAM muy limitada: el nivel water-8g (8,20 GB) permite cargar el modelo en GPUs de 8–10 GB, a costa de un Top-1 de 80,69% y KL de 0,20241 frente a BF16.
- Validación de integridad de pesos en despliegue: la verificación bit-exacta de ida y vuelta de `pack_rht_ectcq` / `unpack_rht_ectcq` sirve como control de calidad antes de servir el modelo.

## Benchmarks y rendimiento

Evaluación sobre un protocolo común de WikiText de 2.046 tokens frente a logits de referencia en BF16 (suelo de discrepancia entre kernels BF16: KL = 0,02424, Top-1 = 93,35%). Todos los tamaños incluyen los bytes reportados.

| Nivel Water | Tamano Water | Nivel Unsloth comparable | Tamano Unsloth | Ventaja de tamano | KL Water (vs. BF16) | KL Unsloth (vs. BF16) | Top-1 Water | Top-1 Unsloth |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| water-37.5g | 37,70 GB | BF16 Floor / UD-Q8_K_XL | 62,29 GB | 1,65x menor | 0,02441 | 0,02611 | 92,96% | 92,82% |
| water-34.4g | 34,65 GB | UD-Q8_K_XL (supera) | 62,29 GB | 1,80x menor | 0,02511 | 0,02611 | 92,82% | 92,82% |
| water-30.4g | 30,71 GB | UD-Q6_K_XL (supera) | 52,21 GB | 1,70x menor | 0,03151 | 0,03202 | 92,47% | 91,89% |
| water-24.6g | 24,85 GB | UD-Q5_K_XL (igualado) | 43,20 GB | 1,74x menor | 0,03462 | 0,03434 | 91,98% | 91,45% |
| water-20.6g | 20,84 GB | UD-Q4_K_XL (supera) | 36,24 GB | 1,74x menor | 0,04206 | 0,04354 | 91,40% | 90,47% |
| water-18.6g | 19,40 GB | UD-Q3_K_XL (supera) | 30,88 GB | 1,59x menor | 0,05179 | 0,06575 | 89,98% | 89,20% |
| water-16.5g | 17,13 GB | UD-Q3_K_XL (supera) | 30,88 GB | 1,80x menor | 0,05807 | 0,06575 | 89,69% | 89,20% |
| water-13.9g | 14,32 GB | UD-Q2_K_XL (supera) | 27,68 GB | 1,93x menor | 0,08046 | 0,10844 | 88,22% | 86,41% |
| water-10g | 10,19 GB | UD-IQ2_XS (supera) | 24,47 GB | 2,40x menor | 0,14493 | 0,17300 | 84,51% | 82,85% |
| water-8g | 8,20 GB | Ultra-compacto (< IQ2_XS) | 24,47 GB | 2,98x menor | 0,20241 | 0,17300 | 80,69% | 82,85% |

Notas del autor: water-37.5g satura el suelo de discrepancia entre kernels BF16 (KL 0,02441 frente al suelo 0,02424; exceso de KL 0,00017). water-8g es el único nivel que queda por debajo de su referencia comparable en KL y Top-1.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del nivel elegido, de 8,20 GB (water-8g) a 37,70 GB (water-37.5g) solo para pesos; hay que añadir KV cache y overhead de runtime.
- GPU recomendadas: H100 o A100 de 80 GB para water-37.5g y water-34.4g; A100 40 GB o L40S 48 GB para water-30.4g y water-24.6g; RTX 4090 o L4 de 24 GB para water-20.6g y water-18.6g; RTX 4080/4090 o GPUs de 16 GB para water-16.5g y water-13.9g; GPUs de 12 GB para water-10g; GPUs de 8–10 GB para water-8g.
- Cabe en GPU de consumo: sí, desde water-10g (10,19 GB) hacia abajo; water-8g (8,20 GB) es el nivel más compacto.
- Opciones de despliegue: la librería stcquant (referenciada en la model card) es el runtime asociado; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL / Top-1 en WikiText 2.046) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OhRats/Qwen4-35B-A3B-Water (water-20.6g) | 35B totales, 3B activos | no disponible | 0,04206 / 91,40% | no disponible | Hugging Face, repo 9,1 GB |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, 3B activos | no disponible | referencia (suelo KL 0,02424 / 93,35%) | no disponible | Hugging Face |
| Unsloth UD-Q4_K_XL (Qwen4-35B-A3B) | 35B totales, 3B activos | no disponible | 0,04354 / 90,47% | no disponible | Hugging Face (tamano 36,24 GB) |
| Unsloth UD-Q8_K_XL (Qwen4-35B-A3B) | 35B totales, 3B activos | no disponible | 0,02611 / 92,82% | no disponible | Hugging Face (tamano 62,29 GB) |

La comparación directa es con los cuantizados GGUF dinámicos de Unsloth del mismo modelo base: en todos los niveles salvo water-8g, la cuantización water obtiene menor KL o mayor Top-1 con un tamaño entre 1,59 y 2,40 veces menor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; los sesgos heredados del modelo base Qwen4-35B-A3B no se documentan.
- Riesgo de alucinación: no se reporta evaluación de alucinación; los benchmarks publicados se limitan a KL y Top-1 sobre WikiText de 2.046 tokens, no a tareas generativas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada; antes de uso comercial hay que consultar la licencia del modelo base Qwen/Qwen4-35B-A3B y la del repositorio.
- Caveat de producción: el runtime requerido es la librería stcquant, no estándar frente a vLLM, llama.cpp o TGI; la integración con esos ecosistemas no está documentada.
- Caveat de evaluación: los benchmarks comparan contra logits BF16 con un suelo de discrepancia entre kernels de KL 0,02424, por lo que las diferencias por debajo de ese valor no son distinguibles; además, la evaluación se limita a un protocolo de 2.046 tokens de WikiText.
- Caveat de madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 18 de diciembre de 2026; no hay evidencia de uso en producción.
- Caveat de integridad: el autor afirma verificación bit-exacta de ida y vuelta en GPU de cada shard, pero no se aportan hashes ni logs de verificación en la información disponible.
- El nivel water-8g empeora respecto a su referencia comparable (KL 0,20241 frente a 0,17300; Top-1 80,69% frente a 82,85%), por lo que no debe asumirse que todos los niveles batan a los GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OhRats/Qwen4-35B-A3B-Water
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Código, pruebas en Lean 4 y scripts de reproducción: https://github.com/OhRats-Technologies/stcquant
- Imagen de la frontera de Pareto: `assets/qwen4_pareto_wall.png` (referenciada en la model card)
- Imagen de la frontera con KL en exceso: `assets/qwen4_water_excess_kl_wall.png` (referenciada en la model card)
