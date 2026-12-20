# Xylolabs/Ling-3.2-flash-Strata

## Resumen

Ling-3.2-flash-Strata es un checkpoint preempaquetado del modelo inclusionAI/Ling-3.2-flash, un MoE híbrido de 560.000 millones de parámetros totales con 25.000 millones activos, optimizado para ejecutarse en hardware Tenstorrent Blackhole P300x2 (4 chips, 128 GB de GDDR6). Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent, y su objetivo es permitir la inferencia del modelo base sobre aceleradores Tensix en lugar de GPUs convencionales.

El modelo base combina 72 capas: 63 de KDA (atención con decaimiento selectivo) y 9 de MLA con absorción con compuerta, con 512 expertos enrutados top-8 más 1 experto compartido, distribuidos en 68 capas MoE. El empaquetado Strata aplica cuantización agresiva a los expertos enrutados (FWHT S2_K de 2 bits en proyecciones tempranas y tardías, y S15_5TRIT de 1,75 bits por peso en el resto), mientras que embeddings, KDA, MLA y cabezas se almacenan en Q8_G32, con un total de 139,20 GB en disco.

Su relevancia radica en que demuestra una vía de despliegue de modelos de escala frontera sobre hardware alternativo, con un perfil de rendimiento medido y reproducible en un TT-QuietBox 2. Es un artefacto de nicho: útil para quien tenga hardware Blackhole y quiera evaluar Ling-3.2-flash, no para despliegue general en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (bailing_moe_v3_vl): 72 capas, 63 KDA + 9 Gated Absorbed MLA, 512 expertos enrutados top-8 + 1 compartido |
| Parametros totales | 560.000 millones (560B) |
| Parametros activos | 25.000 millones (25B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FWHT S2_K (2 bits) en proyecciones tempranas/tardias; S15_5TRIT (1,75 bpw, 5 trits/byte) en el resto de expertos; BFP4 para KDA; Q8_G32 para MLA, densas y cabezas |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos upstream); empaquetado Strata y codigo runner: Apache-2.0 |
| Formato de pesos | Store preempaquetado Strata para Tenstorrent Blackhole (139,20 GB totales, 28,24 GiB/chip de expertos + 31,73 GiB/chip de DRAM) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE híbrido de 72 capas que alterna 63 capas KDA (un mecanismo de atención lineal con decaimiento selectivo) con 9 capas de Gated Absorbed MLA. Cada capa MoE dispone de 512 expertos enrutados con selección top-8 más un experto compartido, lo que da 34.816 expertos enrutados en total repartidos en 68 capas MoE. Los parámetros activos por token son 25B de los 560B totales, lo que reduce el coste computacional por token a pesar del tamaño del modelo.

El empaquetado Strata de Xylolabs no modifica la arquitectura, sino la representación de los pesos para caber en 128 GB de GDDR6 repartidos entre 4 chips Blackhole. Los expertos enrutados usan transformada de Walsh-Hadamard (FWHT) con cuantización S2_K de 2 bits en las proyecciones down_proj de las capas L04..07 y L68..71 y en gate/up de L04 y L71, y S15_5TRIT de 1,75 bits por peso (5 trits por byte) en el resto. Los embeddings se reparten por columnas en TP4, las cargas KDA usan BFP4 (variable STRATA_KDA_FMT=bfp4) y MLA, densas y cabezas usan Q8_G32. No se documentan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación (pipeline text-generation, tag conversational).
- Razonamiento y matemáticas: capacidades esperables de un MoE de 25B activos, aunque no se documentan benchmarks en la información disponible.
- Generación de código: no documentada explícitamente en la model card.
- Soporte multimodal: la arquitectura base es bailing_moe_v3_vl, lo que sugiere capacidad de visión, pero no se detalla en el empaquetado Strata.
- Tool calling y function calling: no documentado en la información proporcionada.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el campo de idiomas aparece como no disponible.
- Modo thinking: no documentado.
- Inferencia con decodificación especulativa (MTP): el runner lo soporta, pero los benchmarks publicados están medidos con MTP desactivado.

## Casos de uso

- Evaluación de Ling-3.2-flash en hardware Tenstorrent: el checkpoint permite probar el modelo base sobre un TT-QuietBox 2 o un P300x2 sin necesidad de reempaquetar pesos, usando `tt-model serve` o el runner `tt_strata`.
- Investigación en cuantización extrema de MoE: el esquema S15_5TRIT (1,75 bpw) y FWHT S2_K sirve como referencia reproducible para estudiar el impacto de cuantizaciones sub-2 bits en modelos de 560B.
- Benchmarking de inferencia en aceleradores alternativos: el perfil publicado (38,7 tok/s de prefill, 3,53 tok/s de decodificación, 42,96 J/tok) permite comparar Blackhole frente a GPU en la misma carga.
- Prototipado de asistentes conversacionales en entornos con hardware Blackhole: con batch 1 y contexto de 512 tokens de entrada, es adecuado para demos y validaciones de calidad, no para producción de alta concurrencia.
- Estudio de arquitecturas híbridas KDA+MLA: el checkpoint conserva la estructura de 63 capas KDA y 9 MLA, útil para analizar el comportamiento de atención lineal con decaimiento en modelos grandes.
- Validación de pipelines de despliegue con tt-model-manager: el flujo `tt-model pull` / `serve` / `check` sirve para integrar el modelo en infraestructura de pruebas con Tenstorrent.

## Benchmarks y rendimiento

Datos medidos en TT-QuietBox 2 (4x Blackhole p300c, 1x4 FABRIC_1D, 180 W/chip), batch 1, decodificación simple (MTP desactivado), ttnn 0.83.0, suma hwmon a 4 Hz:

| Perfil | ISL | OSL | Usuarios | TTFT | pp512 | tg128 (d=0) | tg128 (d=4096) | W | J/tok | Checks |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p300x2 | 512 | 128 | 1 | 13,22 s | 38,7 tok/s | 3,53 tok/s | 3,48 tok/s | 151,5 W | 42,96 | 7/7 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM: 139,20 GB de store total; 28,24 GiB/chip de expertos y 31,73 GiB/chip de DRAM en un P300x2 de 4 chips con 128 GB de GDDR6.
- GPU recomendadas: no aplica; el checkpoint está empaquetado específicamente para Tenstorrent Blackhole P300x2 (4x p300c). No es ejecutable en GPU NVIDIA o AMD sin reconvertir los pesos al formato original.
- Consumer GPU: no cabe en ninguna GPU de consumo; el modelo base en precisión completa supera ampliamente la VRAM disponible.
- Opciones de despliegue: tt-model-manager (`tt-model pull/serve/check` con Xylolabs/Ling-3.2-flash-Strata-tt-model) o el runner directo `tt_strata.runners.ling32_flash_runner` con `--serve --port 20000`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 13,22 s con ISL 512; prefill pp512 de 38,7 tok/s; decodificación tg128 de 3,53 tok/s (d=0) y 3,48 tok/s (d=4096); consumo de 151,5 W y 42,96 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-Strata (este) | 560B total / 25B activos | No disponible | 38,7 tok/s pp512, 3,53 tok/s tg128 en P300x2 | MIT (pesos) / Apache-2.0 (empaquetado) | Solo hardware Blackhole |
| inclusionAI/Ling-3.2-flash (base) | 560B total / 25B activos | No disponible | No disponible en esta ficha | MIT | Pesos originales, ejecutables en GPU con infraestructura adecuada |
| Alternativas MoE de escala similar (p. ej. DeepSeek-V3, Qwen3-MoE) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base porque la información proporcionada no incluye datos de modelos terceros comparables en el mismo empaquetado o hardware.

## Limitaciones y advertencias

- El checkpoint está empaquetado exclusivamente para Tenstorrent Blackhole P300x2; no es portable a GPU sin reconversión de pesos.
- La cuantización S15_5TRIT (1,75 bpw) y S2_K (2 bits) en expertos puede degradar la calidad respecto al modelo base; no se publican evaluaciones de calidad que cuantifiquen esa pérdida.
- El rendimiento medido es de batch 1 con MTP desactivado; el throughput de 3,53 tok/s en decodificación limita su uso a demos y validación, no a producción interactiva.
- No se documentan idiomas soportados ni comportamiento multilingüe.
- No se documentan capacidades de tool calling, agentes ni modo thinking en el empaquetado.
- Riesgo de alucinación no evaluado en la información disponible.
- La licencia MIT de los pesos upstream permite uso comercial, pero el código de empaquetado y runner es Apache-2.0 con atribución a Xylolabs y Jiyong Youn; revisar obligaciones de atribución antes de redistribuir.
- Proyecto comunitario independiente: no hay soporte oficial de Tenstorrent ni de inclusionAI sobre este empaquetado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-Strata
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Paquete tt-model: https://huggingface.co/Xylolabs/Ling-3.2-flash-Strata-tt-model
- Repositorio tt-strata: https://github.com/XylolabsInc/tt-strata/tree/346db6f12aab733b9db7a188467b9e42d904e3e0
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ling-3.2-flash-Strata/blob/main/BENCHMARKS.md
