# thestashthai/Broot-Basalt

## Resumen

Broot-Basalt es un repositorio de paquetes en formato Basalt de la familia de modelos Broot, una variante MoE con lazos (looped MoE) derivada de Qwen3.8-Flash-Next a traves de Groot-65B-A6B-261023. Lo publica el usuario thestashthai bajo el paraguas del proyecto Canopy Seed, y su proposito no es ofrecer un modelo nuevo entrenado desde cero, sino distribuir conversiones de pesos ya existentes en un formato de motor alternativo (Basalt) y en variantes podadas mediante REAP (reduccion del numero de expertos).

El repositorio contiene varios ficheros que cubren distintas configuraciones: un pack de 65B en cuantizacion IQ4_XS (LoopUD), variantes REAP con 128, 64 y 32 expertos, y una version "healed" del modelo de 32 expertos tras un proceso de reparacion del router de 200 pasos. El tamano total del repo es de 386,1 GB, coherente con un modelo de 65B de parametros totales con 6B activos y multiples variantes empaquetadas.

La relevancia es fundamentalmente practica para quien quiera ejecutar la familia Broot en el motor Basalt o Adamant (fork para Ada Lovelace y Ampere) en lugar de en los runners habituales, o experimentar con el pruning de expertos. Es un artefacto de distribucion e investigacion, no un modelo con benchmarks propios publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con lazos (looped MoE), derivada de Qwen3.8-Flash-Next |
| Parametros totales | 65B (segun denominacion Broot-65B) |
| Parametros activos | 6B (denominacion A6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (LoopUD); packs sin cuantizar en variantes REAP |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como "other") |
| Formato de pesos | Basalt (.basalt); existe release GGUF separado de la familia |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) con conexiones recurrentes o "loops", heredada de Qwen3.8-Flash-Next y del checkpoint intermedio Groot-65B-A6B-261023. El modelo mantiene 65B parametros totales con 6B activos por token, lo que situa el coste de inferencia en el rango de un modelo denso de ~6B pese a la capacidad nominal de 65B. La innovacion "looped" implica reutilizar bloques en pasadas sucesivas, un patron que reduce el numero de parametros unicos necesarios para una profundidad efectiva dada.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO en la informacion proporcionada. Las variantes REAP aplican pruning de expertos (de 128 a 64 y 32) para reducir el coste de memoria y computo, y la variante "healed-s200" aplica un reentrenamiento del router de 200 pasos para recuperar calidad tras el pruning. La conversion a formato Basalt se realizo con la herramienta Adamant, un fork de Basalt (a su vez fork de Strata) orientado a GPUs Ada Lovelace y Ampere.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.8-Flash-Next, aunque no se detallan capacidades especificas en la model card.
- Codigo y matematicas: presumibles por la familia base, sin datos verificables en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Inferencia local en GPUs consumer de gama alta: la variante IQ4_XS de 65B con 6B activos permite ejecutar el modelo en una sola GPU con suficiente VRAM mediante el motor Basalt o Adamant, algo inviable con un denso de 65B.
- Experimentacion con pruning de expertos: las variantes NE128, NE64 y NE32 permiten comparar el impacto del pruning en calidad y velocidad sobre el mismo modelo base.
- Investigacion en arquitecturas con lazos: util para estudiar como afectan los loops recurrentes al rendimiento frente a profundidad densa equivalente.
- Evaluacion de motores alternativos: sirve para comparar Basalt/Adamant frente a llama.cpp o vLLM en terminos de throughput y calidad de cuantizacion.
- Despliegue en entornos con VRAM limitada: la variante NE32 reduce el numero de expertos y, con ello, la huella de memoria, permitiendo servir el modelo en hardware mas modesto.
- Reproducibilidad de conversiones: los packs documentan el proceso de conversion con Adamant, utiles como referencia para convertir otros checkpoints MoE a formato Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante IQ4_XS de 65B requiere aproximadamente 35-40 GB solo para pesos, mas overhead de contexto y KV cache; las variantes sin cuantizar en BF16/FP16 superarian los 120 GB.
- GPUs recomendadas: A100 80GB o H100 para variantes completas; RTX 4090 (24 GB) solo viable con las variantes mas agresivamente podadas y cuantizadas, probablemente con offload.
- Cabe en consumer GPU: parcialmente, con las variantes NE32 IQ4_XS en GPUs de 24 GB o superiores, sujeto a verificacion.
- Opciones de despliegue: motor Basalt, fork Adamant (Ada Lovelace / Ampere), y release GGUF separado para llama.cpp/Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Broot-Basalt (este) | 65B | 6B | no disponible | Qwen Community 1.0 | Basalt, GGUF |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | Qwen Community 1.0 | safetensors |
| Groot-65B-A6B-261023 (intermedio) | 65B | 6B | no disponible | Qwen Community 1.0 | safetensors |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un work in progress: la propia model card lo etiqueta como tal, por lo que la calidad de las variantes podadas puede no estar validada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la degradacion introducida por el pruning REAP ni por el router heal.
- Licencia restrictiva: la Qwen Community License 1.0 impone condiciones para Model-as-a-Service, negocios de asistencia con IA y productos comerciales de gran escala; revisar antes de uso comercial.
- Idiomas no declarados: no se puede garantizar cobertura multilingue.
- Formato nicho: requiere el motor Basalt o Adamant, con menor ecosistema y soporte que llama.cpp o vLLM.
- Riesgo de alucinacion: inherente a los modelos generativos; sin datos especificos de evaluacion.
- Sesgos: no documentados en la informacion disponible.
- El repositorio incluye pesos derivados de terceros; la trazabilidad de la cadena Qwen -> Groot -> Broot conviene verificarla antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/thestashthai/Broot-Basalt
- Coleccion de la familia Broot: https://huggingface.co/collections/thestashthai/the-broot-looped-moe-family-6b103189e5212571902dbb5b
- Release GGUF: https://huggingface.co/thestashthai/Broot-65B-A6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint intermedio: https://huggingface.co/GrootTeam/Groot-65B-A6B-261023
- Proyecto Canopy Seed: https://canopyseeds.com
- Write-up completo: https://canopyseeds.com/knowledge/broot-65b-looped-quant/
- Repositorio BoB: https://github.com/tyoung515-svg/bob
- Motor Basalt: https://github.com/jesdga95/basalt
- Fork Adamant: https://github.com/nixcat-dev/adamant
- Motor Strata: https://github.com/Niko1221/Strata
