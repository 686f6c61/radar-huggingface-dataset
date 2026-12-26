# zenlm/zen7-coder-35b-a3b-nvfp4

## Resumen

Zen 7 Coder 35B-A3B NVFP4 es la variante especializada en ingenieria de software del modelo fundacional multimodal de Mixture of Experts disperso Zen 7, desarrollado por Zen LM en colaboracion con Hanzo AI. Cuenta con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, y se deriva de la linea base canonica `v2g-hardortho-a085` (`zenlm/zen7-35b-a3b-nvfp4`) bajo licencia Apache 2.0.

El modelo se ha afinado inyectando 57 tensores densos especializados en las capas L24..35 directamente en BF16 sobre los shards canonicos y aplicando un overlay PLE (embedding por n-gramas) compuesto en FP8 con 30.180 buckets (7.098 de codigo OSS y 23.198 de identidad/MCP/world-state). Mantiene intactos los 122.882 tensores de expertos enrutados en NVFP4.

Es relevante porque combina una ventana de contexto nativa de 1M tokens con cuantizacion NVFP4 (W4A4 en expertos) y un backbone hibrido de Gated DeltaNet y Query-Sparse Attention, orientado a tareas de generacion y edicion de codigo a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso hibrido: 30 capas Gated DeltaNet + 10 capas Query-Sparse Attention (QSA), 40 capas totales, 256 expertos enrutados (top-8) + 1 experto compartido |
| Parametros totales | 35B |
| Parametros activos | ~3B por token generado |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | NVFP4 (W4A4 expertos), FP8 (PLE), BF16 (tensores densos especializados L24..35) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 64-byte-aligned), cuantizacion via ModelOpt |

## Arquitectura y entrenamiento

El backbone es un transformer hibrido de 40 capas con dos tipos de atencion: 30 capas de Gated DeltaNet (atencion lineal recurrente) y 10 capas de Query-Sparse Attention. El bloque Feed-Forward es un MoE con 256 expertos enrutados (top-8 activos por token) mas un experto compartido. Ademas incorpora un embedding PLE por n-gramas de 128 shards en FP8, con un overlay compuesto que suma 30.180 buckets (7.098 de codigo OSS y 23.198 de identidad/MCP/world-state, con 116 solapamientos sumados aditivamente en FP32). El checkpoint base es `zenlm/zen7-35b-a3b-nvfp4` (`v2g-hardortho-a085`), publicado bajo release `v20261222-v2g-hardortho-a085`.

La especializacion para codigo se realizo modificando 57 tensores densos unicos en L24..35 en BF16 sobre los shards 8..10 del base. Los 122.882/122.882 tensores NVFP4 de expertos enrutados se verificaron bit-identicos al base. El modelo no incluye adaptadores LoRA (`zero_lora = true`, `lora_layers_baked = 0`, `lora_files_count = 0`). Existe un sidecar opcional `zen7_loop` con recurrencia core de 1 a 9 veces (`extras/zen7_loop_weights.safetensors`). El empaquetado se audito con `zen7-nvfp4-packager audit --strict`, con 124.267/124.267 tensores indexados bit-exactos en 7 shards. El estado es pre-release staging, pendiente de certificacion `hanzo-gate` 12/12.

## Capacidades

- Generacion de texto y edicion de codigo orientada a ingenieria de software (especializacion principal del build).
- Razonamiento multimodal image-text-to-text (pipeline declarado en el repo).
- Ventana de contexto de 1M tokens nativa para repositorios, transcripts y documentos extensos.
- Integracion con MCP y gestion de estado de mundo (gracias al overlay PLE de identidad/MCP/world-state).
- Compatibilidad runtime sin parches con basalt, vLLM y hanzo-engine (`basalt_compatible`, `vllm_compatible`, `hanzo_engine_compatible`).
- Recurrencia opcional `zen7_loop` de 1 a 9 iteraciones.
- Soporte conversacional (tag `conversational`).
- No se documenta tool calling explicito ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente de refactorizacion sobre monorepos: gracias a la ventana de 1M tokens puede cargar un repositorio completo y proponer cambios
- Revision de codigo en CI/CD: integrar el modelo en pipelines para revisar diffs con contexto de multiples archivos
- Generacion de tests y documentacion tecnica a partir de codigo existente
- Agentes de navegacion de codigo con estado persistente mediante el overlay MCP/world-state
- Migraciones de codigo legacy: usa el contexto largo para mantener coherencia entre ficheros afectados
- Chat de soporte tecnico especializado en software con historial de conversacion extenso
- Analisis multimodal de diagramas y capturas junto a codigo (pipeline image-text-to-text)

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que solo se reportan metricas medidas con recibos (`eval_receipts/*.json`) y que la certificacion `hanzo-gate` 12/12 esta pendiente en el momento de la publicacion.

## Requisitos de hardware

- Segun la cuantizacion NVFP4 (4 bits en expertos) y los ~35B totales, la VRAM estimada para inferencia completa se situa aproximadamente entre 18 y 24 GB; el tamano exacto de pesos descargados no se indica en la ficha.
- El repositorio ocupa 212,8 GB por incluir multiples formatos y shards; el checkpoint en NVFP4 concreto es sensiblemente inferior.
- GPU recomendadas: NVIDIA Blackwell (serie B200/B100) para NVFP4 nativo; Hopper (H100/H200) y Ada (RTX 4090/L40S) mediante kernels compatibles.
- Cabe en GPU consumer de gama alta como RTX 4090 (24 GB) si se usa el formato NVFP4 tal cual y se ajusta `max-model-len`.
- Despliegue: hanzo-engine (mencionado en quickstart), vLLM (`vllm_compatible = true`), basalt (`basalt_compatible = true`). No se confirma soporte de llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput no disponibles; el Quickstart recomienda `--max-model-len 131072` aunque el modelo soporte 1M.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia estructural, el propio base `zenlm/zen7-35b-a3b-nvfp4` comparte arquitectura y parametros, pero no hay metricas publicadas que permitan comparar rendimiento con otros MoE de tamano similar (por ejemplo, mixtral-style 8x7B o DeepSeek-V2-Lite) en la ficha.

## Limitaciones y advertencias

- Modelo en estado pre-release staging: la certificacion hanzo-gate 12/12 no esta completa, por lo que no se recomienda su uso en produccion sin validacion propia.
- Solo soporta ingles (`language: en`); no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion estandar en LLM; la especializacion en codigo no elimina posibles APIs o funciones inventadas.
- La ventana declarada de 1M tokens no implica calidad equivalente en todos los rangos de longitud; el quickstart recomienda 131K por defecto.
- El repositorio incluye 212,8 GB por la multiplicidad de formatos y shards, lo que puede complicar el despliegue en entornos con cuota de disco reducida.
- La cuantizacion NVFP4 puede degradar ligeramente la precision numerica frente a BF16; conviene evaluar tareas criticas.
- Aunque la licencia es Apache 2.0, se deben consultar `LICENSE` y `NOTICE` por atribuciones upstream.
- El modelo depende de sidecar opcional `zen7_loop` para caracteristicas de recurrencia; no esta incluido por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Repositorio LICENSE: ./LICENSE
- Repositorio NOTICE: ./NOTICE
