# Xylolabs/Ling-3.2-flash-Strata-tt-model

## Resumen

Ling-3.2-flash-Strata-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo inclusionAI/Ling-3.2-flash sobre hardware Tenstorrent Blackhole. No es un modelo nuevo: es una adaptación de inferencia que empaqueta los pesos cuantizados del modelo base en el formato Strata y los integra con el stack de software de Tenstorrent (tt-strata, tensix-runner y tensix-kernels sobre ttnn 0.83.0).

El modelo base es un MoE híbrido de 560B parámetros totales y 25B activos, con 63 capas KDA (Kernelized Delta Attention) y 9 capas Gated Absorbed MLA, más 512 expertos enrutados con top-8 y un experto compartido. El bundle está orientado a servir ese modelo en un anillo de 4 chips Blackhole p300c (128 GB GDDR6) con paralelismo TP4+EP4, lo que resulta relevante para equipos que quieren evaluar modelos MoE de gran escala en aceleradores no-GPU.

La licencia del bundle de scripts y configuración es Apache-2.0, mientras que los pesos subyacentes de inclusionAI/Ling-3.2-flash permanecen bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 63 capas KDA + 9 capas Gated Absorbed MLA, 512 expertos enrutados top-8 + 1 compartido |
| Parametros totales | 560B |
| Parametros activos | 25B |
| Longitud de contexto | 4.224 tokens por defecto (configuración del bundle) |
| Tipos de cuantizacion | G=128 mixta S2_K + S15_5TRIT; BFP4 fusionado para TP4 KDA; embeddings column-sharded TP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos upstream); Apache-2.0 (scripts y configuración del bundle) |
| Formato de pesos | Strata pre-empaquetado (store de ~139 GB); carga desde Xylolabs/Ling-3.2-flash-Strata |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-flash emplea una arquitectura MoE híbrida que combina 63 capas KDA (Kernelized Delta Attention, una variante de atención lineal con estado recurrente) y 9 capas Gated Absorbed MLA (Multi-head Latent Attention). El bloque MoE usa 512 expertos enrutados con selección top-8 más un experto compartido, lo que da lugar a 560B parámetros totales con solo 25B activos por token. Esta combinación busca reducir el coste de atención en contextos largos manteniendo capacidad de representación mediante el componente MLA.

El bundle de Xylolabs no entrena el modelo: transforma y cuantiza los pesos para su ejecución en Blackhole mediante un esquema mixto S2_K + S15_5TRIT con grupo G=128, con BFP4 fusionado en las capas KDA bajo TP4 y embeddings particionados por columna. El despliegue usa paralelismo tensor 4 (TP4) y paralelismo de expertos 4 (EP4) repartidos en 4 chips, con 31,73 GiB por chip. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo texto únicamente (sin visión, audio ni multimodalidad).
- Razonamiento y generación de código heredados del modelo base, sin datos específicos de evaluación en el bundle.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- Decodificación especulativa: el bundle indica que las métricas publicadas son con MTP desactivado (plain decode).
- Inferencia con un único usuario concurrente (`max_num_seqs: 1`).

## Casos de uso

- Evaluación de modelos MoE de gran escala en hardware Tenstorrent: el bundle permite levantar Ling-3.2-flash en un anillo de 4 chips Blackhole sin construir el pipeline de cuantización desde cero, útil para laboratorios que comparan aceleradores no-GPU frente a GPUs.
- Prototipado de aplicaciones de texto con contexto medio (hasta 4.224 tokens): suficiente para asistentes de redacción, resumen de documentos cortos y clasificación de texto en un entorno de un solo usuario.
- Investigación en atención lineal y arquitecturas híbridas: al exponer capas KDA y MLA en un stack abierto (tt-strata, tensix-kernels), sirve para estudiar el comportamiento de atención lineal en producción sobre silicio Tensix.
- Benchmarking de cuantización mixta: el esquema S2_K + S15_5TRIT con BFP4 en KDA permite medir el impacto de la cuantización en calidad y throughput frente a pesos en mayor precisión.
- Servicio local de un asistente de texto en entornos con hardware Tenstorrent: mediante `tt-model serve` se expone un endpoint HTTP en el puerto 20000 para integraciones internas.
- Validación de pipelines de despliegue: los scripts de instalación (SFPI 7.96.0, tt-model-manager) permiten probar flujos de aprovisionamiento y arranque de modelos grandes en clusters Blackhole pequeños.

## Benchmarks y rendimiento

Datos publicados en la model card para el perfil p300x2 (4 chips TP4+EP4, 31,73 GiB/chip, batch 1, decodificación plana sin MTP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT | pp512 | tg128 (d=0) | tg128 (d=4096) | Vatios | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p300x2 | 512 | 128 | 1 | 13,22 s | 38,7 tok/s | 3,53 tok/s | 3,48 tok/s | 151,5 W | 42,96 |

Las comprobaciones greedy indican 7/7 aciertos. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Requiere 4 chips Tenstorrent Blackhole en anillo 1x4 (2x p300c, 128 GB GDDR6 en total) para servir con EP4+TP4.
- Memoria por chip: 31,73 GiB según el perfil p300x2.
- Almacenamiento: el store cuantizado Strata ocupa aproximadamente 139 GB y se descarga en el primer arranque desde Xylolabs/Ling-3.2-flash-Strata, salvo que se pase `--store`.
- Sistema: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0, tt-model-manager; `install.sh` aprovisiona SFPI 7.96.0 en el venv si la toolchain del host difiere.
- No cabe en GPU de consumo: el bundle está diseñado exclusivamente para Blackhole.
- Despliegue mediante `tt-model pull`, `tt-model serve --port 20000`, `tt-model check` y `tt-model stop`.
- Rendimiento estimado: TTFT de 13,22 s con ISL 512, 38,7 tok/s en prefill (pp512) y 3,48-3,53 tok/s en generación (tg128) con un usuario.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-Strata-tt-model (este bundle) | 560B / 25B | 4.224 tokens (bundle) | 38,7 tok/s pp512; 3,5 tok/s tg128 en 4x Blackhole | MIT (pesos) + Apache-2.0 (scripts) | Hugging Face, hardware Blackhole |
| inclusionAI/Ling-3.2-flash (base) | 560B / 25B | no disponible | no disponible | MIT | Hugging Face |
| Alternativas MoE de escala comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere hardware muy específico: 4 chips Blackhole en anillo 1x4; no es ejecutable en GPU convencionales ni en CPU.
- Descarga inicial de ~139 GB para el store cuantizado si no se indica `--store`.
- Solo texto, un único usuario concurrente (`max_num_seqs: 1`) y contexto por defecto de 4.224 tokens; no apto para cargas multi-usuario o contextos largos sin reconfiguración.
- Idiomas soportados no documentados en el bundle.
- El rendimiento de generación (3,5 tok/s) es bajo para aplicaciones interactivas en tiempo real.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de calidad en esta ficha.
- Licencias: los scripts y la configuración del bundle son Apache-2.0; los pesos de inclusionAI/Ling-3.2-flash siguen la licencia MIT upstream, que debe respetarse en uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las métricas publicadas son con MTP desactivado y batch 1; el throughput en otros regímenes no está documentado.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Ling-3.2-flash-Strata-tt-model
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Store de pesos Strata: https://huggingface.co/Xylolabs/Ling-3.2-flash-Strata
- Repositorio tt-strata: https://github.com/XylolabsInc/tt-strata/tree/346db6f12aab733b9db7a188467b9e42d904e3e0
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/c8c51c386f0ecc502a1105d4c5311db225e69774
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/fbc29ef6ad18b1bbc89cb3a51f976b248697f061
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
