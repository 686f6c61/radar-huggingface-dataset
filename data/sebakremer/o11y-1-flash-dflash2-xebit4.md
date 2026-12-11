# SebaKremer/o11y-1-flash-DFlash2-XeBit4

## Resumen

o11y-1-flash-DFlash2-XeBit4 es un artefacto de decodificacion especulativa publicado por SebaKremer, no un modelo generativo autonomo. Se trata de un drafter de bloques de 5 capas basado en DFlash-2 (block-diffusion con K = 7) cuantizado a 4 bits con el esquema propietario XeBit4 (`xe2_dpas_native_v1`, `group_size=16`, `had_seed=101`), acompanado de una cabeza `lm_head` compacta de 65.536 tokens tambien en XeBit4. El drafter se empareja con el modelo denso grafanalabs/o11y-1-flash (derivado de la familia Qwen3) para acelerar la decodificacion en GPUs Intel Arc Xe2 (Battlemage) mediante el servidor xe-serve.

El modelo resuelve un problema muy concreto: la inferencia de un LLM de observabilidad (PromQL, Grafana) sobre hardware Intel Arc, donde el cuello de botella es la latencia de decodificacion autoregresiva. Con decodificacion especulativa por bloques de 7 tokens, el autor reporta 80,48 tok/s en muestreo realista y 109,09 tok/s en modo greedy determinista sobre 2x Intel Arc Pro B70 de 32 GB con tensor parallelism 2 y KV en BF16 a 262.144 tokens.

Es relevante para quienes despliegan LLMs de dominio observabilidad en hardware Intel y necesitan throughput alto sin renunciar a exactitud: el autor verifica `ndiff = 0` en generacion greedy de PromQL. Su utilidad esta atada al ecosistema xe-serve y a la GPU Xe2; no es un modelo para uso general ni para otros backends de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2, drafter de difusion por bloques de 5 capas (K = 7) sobre transformer base Qwen3 |
| Parametros totales | 494.145.280 (safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (configurado en xe-serve); cabeza compacta de 65.536 tokens |
| Tipos de cuantizacion | XeBit4 (`xe2_dpas_native_v1`, `group_size=16`, `had_seed=101`); 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (incluye `o11y_c_lmhead_64k.safetensors`) |

## Arquitectura y entrenamiento

El componente principal es un drafter DFlash-2 de 5 capas que predice bloques de 7 tokens mediante difusion por bloques (block-diffusion speculative drafting), en lugar de la decodificacion especulativa token a token clasica. Se cuantiza con XeBit4, un esquema de 4 bits con group size 16 y transformada Hadamard (had_seed=101) orientado a las DPAS nativas de las GPUs Intel Xe2. La cabeza `lm_head` se reduce a un vocabulario compacto de 65.536 tokens priorizado, tambien en XeBit4, para abaratar el coste de proyeccion del drafter.

El modelo base es grafanalabs/o11y-1-flash (Apache-2.0, commit `fa9d1604b16a9f6bbbca0604132d75925a3a186c`), un LLM especializado en observabilidad derivado de Qwen3, y el drafter procede de incoai/Qwen3.8-27B-DFlash2 (commit `015e795645c74b1a0eeef3b570031fb62e769bc5`, Apache-2.0). No se dispone de informacion sobre el dataset de entrenamiento del drafter, numero de tokens, ni si hubo RLHF/DPO. La innovacion tecnica es la combinacion de block-diffusion con cuantizacion XeBit4 nativa para Xe2 y una cabeza compacta, integrada en xe-serve mediante los flags `--dflash2` y `--dflash2-lmhead`.

## Capacidades

- Decodificacion especulativa por bloques de 7 tokens como drafter del modelo o11y-1-flash.
- Aceleracion de generacion de PromQL y codigo con exactitud verificada en modo greedy (`ndiff = 0`).
- Generacion determinista (greedy) y muestreo estocastico (T=1.0, P=0.95, K=20).
- Integracion con xe-serve mediante tensor parallelism (`--tp 2`) y KV cache en BF16.
- Soporte de contexto largo: hasta 262.144 tokens configurados.
- No es un modelo autonomo: no genera texto por si mismo sin el modelo base emparejado.
- No soporta tool calling, agentes, vision ni audio por si mismo (depende del modelo base).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Aceleracion de inferencia de PromQL en produccion: desplegar o11y-1-flash con este drafter en xe-serve para reducir la latencia de generacion de consultas PromQL en asistentes de observabilidad, aprovechando los 109,09 tok/s en modo greedy.
- Generacion determinista de codigo de dashboards: usar `--greedy` para obtener salidas reproducibles (`ndiff = 0`) en pipelines de CI/CD que validan configuraciones de Grafana.
- Asistente de guardias (on-call) con contexto largo: el contexto de 262.144 tokens permite incluir historicos de alertas, logs y metricas en una sola ventana para diagnostico multi-turno.
- Despliegue en hardware Intel Arc: equipos con 2x Arc Pro B70 de 32 GB pueden servir el modelo con 25,01 GiB (Rank 0) y 23,39 GiB (Rank 1) de VRAM, sin necesidad de GPUs NVIDIA.
- Servicio OpenAI-compatible de bajo coste: xe-serve expone el endpoint con `--served-model-name grafanalabs/o11y-1-flash`, permitiendo integrarlo en herramientas existentes.
- Investigacion en decodificacion especulativa: banco de pruebas para comparar block-diffusion (DFlash-2) frente a MTP-K3 (+18% reportado) en hardware Xe2.
- Reduccion de coste por token en entornos con VRAM limitada: el drafter ocupa 1,6 GB y libera 1,28 GiB de VRAM en Rank 0 frente al MTP embebido.

## Benchmarks y rendimiento

Resultados reportados por el autor en 2x Intel Arc Pro B70 32 GB, `--tp 2`, KV BF16 a 262.144 tokens:

| Escenario | Throughput | Aceleracion | Tokens/paso | Notas |
|---|---|---|---|---|
| Muestreo realista (T=1.0, P=0.95, K=20, seed=42) | 80,48 tok/s | +18% vs MTP-K3; 2,40x vs serial | 2,90 | 3,96 ms por borrador de bloque de 7 tokens |
| Greedy PromQL/codigo (`--greedy`) | 109,09 tok/s | 3,25x vs serial | 3,98 | `ndiff = 0` verificado |
| VRAM Rank 0 | 25,01 GiB | - | - | 1,28 GiB menos que MTP embebido |
| VRAM Rank 1 | 23,39 GiB | - | - | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 25,01 GiB (Rank 0) y 23,39 GiB (Rank 1) con `--max-seq 262144 --kv-quant bf16 --no-mtp`; el drafter en si ocupa 1,6 GB en disco.
- GPU recomendadas: 2x Intel Arc Pro B70 de 32 GB (verificado por el autor). Requiere arquitectura Xe2 (Battlemage) por el esquema XeBit4.
- GPUs consumer: no hay datos de ejecucion en Arc consumer (A770, B580); el esquema XeBit4 esta disenado para DPAS nativas Xe2, por lo que la compatibilidad con otras GPUs no esta confirmada.
- Opciones de despliegue: exclusivamente xe-serve (https://github.com/SergiioB/xe-serve) con flags `--dflash2` y `--dflash2-lmhead`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 3,96 ms por borrador de bloque de 7 tokens en el escenario de muestreo.
- Throughput: 80,48 tok/s (muestreo) y 109,09 tok/s (greedy) segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Hardware | Licencia |
|---|---|---|---|---|---|
| o11y-1-flash-DFlash2-XeBit4 (este) | 494 M (drafter) | 262.144 | Block-diffusion especulativa 4-bit | Intel Arc Xe2 | Apache-2.0 |
| MTP-K3 (embebido en o11y-1-flash) | no disponible | 262.144 | Multi-token prediction | Intel Arc Xe2 | Apache-2.0 |
| Decodificacion serial (sin drafter) | no disponible | 262.144 | Autoregresiva clasica | Intel Arc Xe2 | - |

El autor reporta +18% frente a MTP-K3 y 2,40x-3,25x frente a decodificacion serial. No se dispone de comparativas con drafters de otras familias (EAGLE, Medusa) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base o11y-1-flash y el servidor xe-serve; no funciona en vLLM, llama.cpp ni Ollama.
- Dependencia de hardware: el esquema XeBit4 esta atado a DPAS nativas de Intel Xe2; no hay garantia de funcionamiento en otras GPUs.
- Exactitud condicionada: `ndiff = 0` solo se verifica en modo greedy; en muestreo estocastico la salida puede diferir de la decodificacion serial.
- Sesgos y alucinaciones: no documentados para este artefacto; hereda los del modelo base o11y-1-flash, no evaluados aqui.
- Idiomas: no disponibles; el modelo base esta orientado a observabilidad, no a generacion multilingue general.
- Licencia Apache-2.0 permite uso comercial, pero se deben preservar las atribuciones a incoai/Qwen3.8-27B-DFlash2 y grafanalabs/o11y-1-flash.
- Repositorio con 0 descargas y 0 likes: sin validacion independiente de la comunidad.
- Fecha de creacion futura (2026-12-11) en los metadatos de Hugging Face; verificar la integridad antes de desplegar en produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SebaKremer/o11y-1-flash-DFlash2-XeBit4
- Modelo base cuantizado: https://huggingface.co/SebaKremer/o11y-1-flash-XeBit8.6
- Modelo base de observabilidad: https://huggingface.co/grafanalabs/o11y-1-flash
- Drafter original: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Servidor xe-serve: https://github.com/SergiioB/xe-serve
