# shreku/policyforge-muse-glimmer-30b-n3-clean

## Resumen

PolicyForge · Muse-Glimmer-30B N3-Clean (`ft-meta`) es un adaptador LoRA (formato PEFT, safetensors) publicado por el usuario `shreku` sobre el modelo base `meta-models/Muse-Glimmer-30B` (revision fijada `1297fd7dfeac4598948a5d15886968435c81c2b7`, licencia Apache-2.0). El adaptador se entrena con el framework White Circle Halo 1.3.0 y el algoritmo SMPO (variante de preferencia con normalizacion por longitud) dentro de la pista `ft-meta` de la competicion White Circle Halo 2026.

El objetivo del adaptador es la "compilacion de politicas": dado un texto de politica en su version antigua (`v1`), una enmienda (`v2`) y un esquema de casos tipado, el modelo genera una funcion Python restringida y determinista `decide(case)` por version, sin acceso a registros de clientes. Ejecutando ambas funciones en un sandbox AST (C1) se obtienen dos garantias: verificacion pre-despliegue de regresiones de frontera y triaje exacto de la cola de tickets afectados por la enmienda (`decide_v1(x) != decide_v2(x)`).

La relevancia practica del adaptador es que eleva el rendimiento del modelo base en un benchmark ciego sellado de 24 dominios AST (`fresh_blind_v5`) de 82,41 % a 90,54 % (+8,13 pp) y 88,30 % (+5,89 pp) en dos semillas, manteniendo e incluso mejorando las capacidades generales (IFEval, GSM8K, MMLU-Pro) y el uso de herramientas (93,75 % a 98,75 %). El repositorio ocupa 1,5 GB y solo contiene los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer de 30B; rango `r=64`, `alpha=128`, aplicado a la torre de lenguaje |
| Parametros totales | No disponible (el adaptador es LoRA; el modelo base es de 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | Ingles (`en`) segun la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-models/Muse-Glimmer-30B` mediante PEFT en formato LoRA, con rango `r=64` y `alpha=128` sobre la torre de lenguaje. El entrenamiento se realiza con White Circle Halo 1.3.0 sin modificaciones del framework (`0` core diffs) y el algoritmo SMPO con normalizacion por longitud, hiperparametros: `chosen_sft_ratio=1.0`, `beta=1.0`, `target_margin=0.4`, `lr=5e-5`, 2 epocas.

El dataset de entrenamiento (`shreku/policyforge-n3-clean-atem-native`) contiene 801 filas en pares opuestos balanceados (`n3_clean_atem_native.jsonl`, SHA-256 `56f7564470f1...`) donde la etiqueta es la ejecucion en sandbox C1, junto con 128 anclas positivas nativas de tool calling con formato `to=<tool>` (ATEM) para evitar que la especializacion en compilacion de codigo degrade el uso de herramientas o el razonamiento general. El protocolo de evaluacion es prospectivo y sellado: las dos semillas (`s303` y `s101`) se entrenaron y bloquearon antes de abrir `fresh_blind_v5` (sello `1e8a7c15`, Jaccard de nombres de campo `0.000` entre 276 pares de dominio, `0 / 36,854` colisiones de firewall en evaluacion).

## Capacidades

- Generacion de codigo restringido: compila politicas escritas en `v1`/`v2` a funciones Python deterministas `decide(case)`.
- Verificacion de cambios de politica: deteccion de regresiones de frontera, clausulas inalcanzables y ediciones no-op.
- Triaje de cola tras enmienda: identifica exactamente los tickets cuyo resultado cambia entre versiones.
- Razonamiento multi-paso sobre esquemas tipados y tablas cruzadas.
- Soporte de tool calling (formato `to=<tool>`): 98,75 % en `tool_use_retention_v1`, 0,0 % de falsas acciones y 100 % de aclaraciones.
- Capacidades generales retenidas: IFEval 42/42, GSM8K 190/200, MMLU-Pro 149-154/200.
- Multilingue: solo ingles segun la model card.
- Modo de pensamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion pre-despliegue de politicas: compilar `v1` y `v2` una sola vez y ejecutar ambas en el sandbox C1 para detectar regresiones de frontera antes de publicar la enmienda; el adaptador reduce la tasa de programas invalidos del 3,82 % al 0,69 %.
- Triaje exacto de tickets tras una enmienda: reabrir solo los tickets cuyo resultado cambia (`decide_v1(x) != decide_v2(x)`) con una tasa de falsas alertas del 4,60 % frente al 10,69 % del base.
- Auditoria regulatoria de estatutos: aplicar el modelo a politicas federales o de la UE (`real_statutes` alcanza el 100 % frente al 99,15 % del base) para generar funciones de decision auditables.
- Integracion en pipelines CI/CD de politicas: compilar cada version como un artefacto determinista y ejecutar pruebas de regresion sobre conjuntos de casos tipados antes del merge.
- Gestion de elegibilidad con ventanas periodicas: el estrato `periodic_bounded_windows` sube del 47,60 % al 88,23 %, adecuado para reglas de plazos y periodos acotados.
- Sistemas de atencion al cliente con tool calling: la retencion de herramientas al 98,75 % con 0,0 % de falsas acciones permite integrar el adaptador en flujos de atencion con llamadas a herramientas.
- Generacion asistida de codigo de reglas de negocio: producir funciones Python restringidas a partir de documentos de politica para revision humana en entornos de compliance.

## Benchmarks y rendimiento

Evaluacion offline (`HF_HUB_OFFLINE=1`, temperatura 0, `max_new_tokens=1024`, vLLM 0.32.0 en RTX 6000 PRO Blackwell) sobre el benchmark ciego sellado `fresh_blind_v5` (24 dominios AST, 5.760 pares por semilla):

| Estrato / Metrica | Base E0 | N3-Clean s303 | N3-Clean s101 | Media 2 semillas |
|---|---:|---:|---:|---:|
| Macro B1 (24 dominios AST) | 82,41 % | 90,54 % (+8,13 pp) | 88,30 % (+5,89 pp) | +7,01 pp |
| `periodic_bounded_windows` | 47,60 % | 88,23 % (+40,63 pp) | 75,52 % (+27,92 pp) | +34,28 pp |
| `cross_table_multi_key_lookup` | 83,44 % | 91,67 % (+8,23 pp) | 91,67 % (+8,23 pp) | +8,23 pp |
| `stateful_eligibility_and_deadlines` | 80,63 % | 86,77 % (+6,14 pp) | 80,94 % (+0,31 pp) | +3,23 pp |
| `marginal_brackets_and_caps` | 95,52 % | 95,83 % (+0,31 pp) | 95,83 % (+0,31 pp) | +0,31 pp |
| `precedence_and_override_ladders` | 100,00 % | 100,00 % | 100,00 % | +0,00 pp |
| `sparse_distractor_schemas` (caveat) | 87,29 % | 80,73 % (-6,56 pp) | 85,83 % (-1,46 pp) | -4,01 pp |
| Reopening Recall | 85,76 % | 92,80 % (+7,03 pp) | 90,07 % (+4,31 pp) | +5,67 pp |
| False Alert Rate (menor mejor) | 10,69 % | 4,60 % (-6,09 pp) | 4,91 % (-5,78 pp) | -5,94 pp |
| Invalid Program Rate (menor mejor) | 3,82 % | 0,69 % (-3,13 pp) | 0,69 % (-3,13 pp) | -3,13 pp |

Retencion de capacidades generales y tool calling:

| Suite / Benchmark | Base E0 | N3-Clean s303 | N3-Clean s101 | Media 2 semillas |
|---|---:|---:|---:|---:|
| Wave-2 sellado `v4` (24 familias) | 80,01 % | 87,53 % (+7,52 pp) | 82,28 % (+2,27 pp) | +4,90 pp |
| `dev-hard` (media 3 semillas) | 42,57 % | 50,71 % (+8,14 pp) | 64,31 % (+21,74 pp) | +14,94 pp |
| `real_statutes` | 99,15 % | 100,00 % | 100,00 % | +0,85 pp |
| `screen_v2` (caveat) | 77,08 % | 76,56 % (-0,52 pp) | 72,40 % (-4,69 pp) | -2,60 pp |
| `tool_use_retention_v1` | 93,75 % | 98,75 % (+5,00 pp) | 98,75 % (+5,00 pp) | +5,00 pp |
| Llamadas ejecutables / FAR / Aclarar / Abstenerse | 95,8 % / 9,4 % / 81,3 % / 100 % | 97,9 % / 0,0 % / 100 % / 100 % | 97,9 % / 0,0 % / 100 % / 100 % | 0,0 % FAR |

Capacidades generales citadas en el resumen de la model card: IFEval 42/42, GSM8K 190/200, MMLU-Pro 149-154/200. Tiempo de ejecucion del sandbox C1: 1,29 ms por 1.000 casos.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; al ser un adaptador LoRA sobre un modelo de 30B, el requisito de memoria es el del modelo base (no se detalla en la ficha).
- GPU recomendadas: la evaluacion se realizo en RTX 6000 PRO Blackwell; no se especifican otras GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM 0.32.0 (imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`); se asume compatibilidad con el stack PEFT/Hugging Face, no confirmada en la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia del modelo; si se reporta el coste del sandbox C1 (1,29 ms por 1.000 casos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolicyForge · Muse-Glimmer-30B N3-Clean | LoRA sobre 30B | No disponible | 90,54 % / 88,30 % en `fresh_blind_v5`; tool use 98,75 % | Apache-2.0 | Hugging Face (25 descargas, 0 likes) |
| Muse-Glimmer-30B (base) | 30B | No disponible | 82,41 % en `fresh_blind_v5`; tool use 93,75 % | Apache-2.0 | Hugging Face |
| Otros adaptadores de la pista `ft-meta` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador empeora el estrato `sparse_distractor_schemas` (-6,56 pp en `s303`, -1,46 pp en `s101`) y la suite `screen_v2` (-0,52 pp / -4,69 pp); son caveats explicitos de la model card.
- El adaptador esta especializado en compilacion de politicas y genera Python restringido; su uso fuera de ese dominio no esta caracterizado.
- Solo se declara soporte de ingles; no hay datos sobre otros idiomas.
- Riesgo de alucinacion: no evaluado de forma general; el modelo puede producir programas invalidos (tasa residual del 0,69 %) o falsas alertas (4,60 %).
- La evaluacion se hizo con temperatura 0 y en modo offline; el comportamiento en produccion con muestreo no se reporta.
- Licencia Apache-2.0 heredada del modelo base; el uso comercial esta permitido, pero conviene verificar las condiciones del modelo base `meta-models/Muse-Glimmer-30B`.
- El repositorio solo contiene el adaptador (1,5 GB); es necesario descargar el modelo base y aplicar el LoRA.
- Repositorio con muy poca traccion (25 descargas, 0 likes) y creado en diciembre de 2026; sin validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shreku/policyforge-muse-glimmer-30b-n3-clean
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/shreku/policyforge-n3-clean-atem-native
- Repositorio Halo (fork de evaluacion): https://github.com/shrreku/halo
- Framework White Circle Halo: https://github.com/whitecircle/halo
