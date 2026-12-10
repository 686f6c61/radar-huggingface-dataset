# UnitX/Phi-GDI-Zero-8B-A1.5B-Preview

## Resumen

Φ-GDI-Zero-8B-A1.5B (Preview v0.1) es un modelo de lenguaje de tipo Mixture-of-Experts disperso (sparse MoE) desarrollado por UnitX y Sensum, entrenado completamente desde cero sin partir de ningún modelo base existente. Cuenta con 8,21 mil millones de parametros totales y 1,53 mil millones de parametros activos por token (sin contar embeddings), lo que lo situa en la categoria de modelos eficientes en computo de inferencia. La version publicada es un checkpoint temprano de escalado entrenado con solo 256.200 millones de tokens, muy por debajo de los 5 a 36 billones de tokens que consumen los modelos abiertos de 7-8B convencionales.

El objetivo declarado del lanzamiento no es competir como chatbot generalista, sino demostrar empiricamente un paradigma de entrenamiento propietario (denominado GDI) que reduce drasticamente el corpus de preentrenamiento y el tiempo de reloj de entrenamiento manteniendo estabilidad numerica. El pipeline completo esta verificado de extremo a extremo: preentrenamiento desde cero, annealing de contexto largo hasta 4.096 tokens, ajuste supervisado (SFT) y aprendizaje por refuerzo con recompensa verificable (RL/GRPO), sin colapso del modelo.

Es relevante ahora porque ofrece evidencia reproducible de eficiencia de muestra en codigo y razonamiento estructurado: con 20 veces menos datos de preentrenamiento que las lineas base de 7B, alcanza un 14,63% en HumanEval (0-shot pass@1) y multiplica por 2,71 sus resultados en GSM8K tras el RL. La licencia es Apache 2.0 y los pesos estan en BF16 nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sparse MoE (Mixture-of-Experts disperso), entrenado desde cero |
| Parametros totales | 8.207.098.882 (8,21B) |
| Parametros activos | 1.532.912.642 (1,53B, sin embeddings) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 nativo) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, ~16 GB), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo es un transformer con capas MoE dispersas: de los 8,21B parametros totales solo se activan 1,53B por token (excluyendo embeddings), lo que reduce el coste de inferencia frente a un denso de tamano equivalente. Se entrena integramente desde cero, sin trasplante de pesos ni fine-tuning de un base existente, con una ventana de contexto de 4.096 tokens y precision BF16 nativa. La inferencia se expone a traves de `transformers` con soporte de KV-cache.

El pipeline de entrenamiento consta de cuatro fases: preentrenamiento desde cero sobre 256.200 millones de tokens, annealing de contexto largo hasta 4.096 tokens, SFT con 200.000 ejemplos y RL/GRPO con recompensa verificable (outcome-verifiable). La innovacion declarada es el paradigma de optimizacion dinamica GDI, que segun el autor comprime el corpus y el tiempo de entrenamiento manteniendo convergencia sin colapso. No se detalla en la informacion disponible la composicion exacta del dataset, la configuracion de expertos (numero de expertos, top-k) ni si hubo fases adicionales de alineacion como DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico: resolucion de problemas de aritmetica y algebra (GSM8K, Hendrycks MATH).
- Generacion de codigo: completado de funciones Python evaluado con HumanEval en 0-shot.
- Razonamiento de sentido comun y preguntas de opcion multiple (ARC-Challenge, MMLU).
- Entrenamiento con RL de recompensa verificable, lo que indica capacidad de mejorar en tareas con verificador automatico (matematicas, codigo).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Modo thinking explicito, vision o audio: no disponible.

## Casos de uso

- Evaluacion de paradigmas de entrenamiento eficiente: investigadores pueden reproducir el pipeline base → SFT → RL/GRPO sobre un modelo de 8B totales / 1,5B activos para estudiar eficiencia de muestra con solo 256B tokens, comparando la curva de mejora frente a lineas base densas.
- Generacion asistida de codigo en entornos con presupuesto de computo limitado: con 14,63% en HumanEval 0-shot pass@1, es adecuado para autocompletado de funciones sencillas o generacion de snippets en herramientas internas donde no se requiere estado del arte.
- Tutoria matematica de nivel basico y medio: los 21,15% en GSM8K y 9,56% en MATH permiten resolver problemas aritmeticos y de algebra elemental, util para prototipos de asistentes educativos con verificacion humana.
- Experimentacion con RL verificable: su backbone estable tras GRPO lo hace util como banco de pruebas para investigar tecnicas de recompensa verificable y reward hacking en modelos pequenos.
- Despliegue en hardware de gama media: al activar solo 1,53B parametros por token, puede servir como modelo de chat interno en ingles o chino en GPUs consumer con cuantizacion, una vez convertido a GGUF (no incluido en el release).
- Investigacion de arquitecturas MoE desde cero: sirve como referencia abierta (Apache 2.0) para estudiar el comportamiento de MoE dispersos entrenados con corpus reducidos y su escalado posterior.
- Clasificacion y respuesta a preguntas de opcion multiple: con 38,23% en ARC-Challenge 25-shot, puede emplearse en pipelines de filtrado o etiquetado semiautomatico donde el coste por token importa.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el 100% de cada conjunto de test oficial, sin submuestreo:

| Benchmark | Conjunto de test | Base (256B) | SFT (200K) | RL / GRPO v3 | Mejor ganancia vs Base |
|---|---|---|---|---|---|
| GSM8K (5-shot, strict) | 1.319 | 7,81% | 17,36% | 21,15% | +13,34% (2,71x) |
| Hendrycks MATH (7 subconjuntos) | 5.000 | 3,64% | 9,56% | 7,40% | +5,92% (2,63x) |
| HumanEval (0-shot pass@1) | 164 | 11,59% | 14,02% (raw 14,63%) | 12,80% | +2,43% (raw +3,04%) |
| ARC-Challenge (25-shot) | 1.172 | 36,69% | 38,14% | 38,23% | +1,54% |
| MMLU (5-shot, 57 materias) | 14.042 | 27,71% | 25,17% | 24,84% | sin mejora |
| Media macro de 5 benchmarks | — | 17,49% | 20,85% | 20,88% | +3,39% |

No se han publicado resultados de benchmarks comparativos directos con modelos de referencia en la informacion disponible; el autor solo cita de forma cualitativa que supera la mitad del pass rate de codigo de lineas base de 7B entrenadas con 5,9T tokens, sin cifras concretas de esos modelos.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16,4 GB solo para pesos; con KV-cache para 4.096 tokens y overhead de runtime, se recomienda al menos 20-24 GB de VRAM.
- En cuantizacion de 8 bits: unos 8-9 GB de pesos, viable en GPUs de 12-16 GB (RTX 4080, RTX 4070 Ti Super).
- En cuantizacion de 4 bits: unos 4,5-5 GB, viable en GPUs de 8 GB (RTX 3060 Ti, RTX 4060); la conversion a GGUF no esta incluida en el release y deberia generarse localmente.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) o superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via oficial; vLLM, llama.cpp, Ollama o TGI requeririan conversion y validacion del codigo custom, no documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponible; al activar solo 1,53B parametros por token se espera un coste de inferencia inferior al de un denso de 8B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Φ-GDI-Zero-8B-A1.5B (Preview) | 8,21B / 1,53B | 4.096 | Apache 2.0 | Pesos BF16 en HF | GSM8K 21,15%, MATH 9,56%, HumanEval 14,63%, MMLU 24,84% |
| Qwen2.5-7B | 7,6B denso | 32.768 (128K con RoPE) | Apache 2.0 | Pesos en HF, amplio ecosistema | MMLU ~74%, GSM8K ~85% (cifras publicas del autor de Qwen) |
| Mistral-7B-v0.3 | 7,2B denso | 32.768 | Apache 2.0 | Pesos en HF | MMLU ~60%, GSM8K ~40% (cifras publicas) |
| Mixtral-8x7B | 46,7B / 12,9B | 32.768 | Apache 2.0 | Pesos en HF | MMLU ~70% (cifras publicas) |

La comparacion debe interpretarse con cautela: los modelos de referencia se entrenaron con corpus de billones de tokens, mientras que Φ-GDI-Zero se limita a 256B en esta preview. Las cifras de los comparables provienen de sus respectivas documentaciones publicas y no de una evaluacion conjunta con este modelo.

## Limitaciones y advertencias

- Modelo en fase preview temprana: el propio autor lo posiciona como validacion de paradigma, no como chatbot generalista; el conocimiento enciclopedico (MMLU 24,84%) esta muy por debajo de modelos de 7-8B convencionales.
- Cobertura linguistica limitada a ingles y chino; no se declara soporte de castellano ni de otros idiomas.
- Ventana de contexto corta (4.096 tokens) frente a los 32K-128K habituales en la categoria, lo que limita casos de uso con documentos largos.
- Riesgo de alucinacion elevado en conocimiento factual por el corpus reducido; no se documentan tasas de alucinacion medidas.
- MMLU empeora tras SFT y RL (27,71% → 24,84%), lo que sugiere olvido catastrofico parcial en conocimiento general durante el postentrenamiento.
- No hay informacion sobre sesgos demograficos, filtrado de datos ni evaluaciones de seguridad.
- Requiere `trust_remote_code=True` y codigo custom (`phi_gdi_zero`), lo que anade superficie de riesgo y complica la integracion con stacks estandar como vLLM sin trabajo adicional.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de calidad para produccion; el modelo no deberia desplegarse en entornos criticos sin evaluacion propia.
- El release incluye dos ramas (SFT en `main` y RL/GRPO v3 en `grpo-v3`); es necesario verificar el hash SHA-256 antes de usar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnitX/Phi-GDI-Zero-8B-A1.5B-Preview
- UnitX: https://unitxfi.com
- Sensum: https://sensumai.org
- Fichero de hashes (referenciado en la model card): https://huggingface.co/UnitX/Phi-GDI-Zero-8B-A1.5B-Preview/blob/main/SHA256SUMS.txt
- Rama RL/GRPO v3: https://huggingface.co/UnitX/Phi-GDI-Zero-8B-A1.5B-Preview/tree/grpo-v3
