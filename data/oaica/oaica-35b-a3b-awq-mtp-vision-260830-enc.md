# oaica/oaica-35b-a3b-awq-mtp-vision-260830-enc

## Resumen

oaica-35b-a3b-awq-mtp-vision-260830-enc es una variante cuantizada y modificada de Kwaipilot/KAT-Coder-V2.5-Dev, un modelo MoE de la familia Qwen3.5-35B-A3B orientado a generacion de codigo. El autor (oaica) aplica una cuantizacion AWQ W4A16 con `compressed-tensors` (pack-quantized, grupo 128, asimetrica) sobre el backbone de texto, mantiene la torre de vision en bf16 e injerta una cabeza MTP (Multi-Token Prediction) en bf16 procedente de Qwen3.6-35B-A3B para habilitar decodificacion especulativa en vLLM. El objetivo declarado es el despliegue en GPUs Ampere sm_80 (A100) mediante kernels Marlin.

La relevancia de esta ficha es doble: por un lado documenta una receta concreta de cuantizacion + MTP para vLLM con mediciones reales de throughput en A100; por otro, el repositorio contiene ficheros cifrados con age, lo que lo convierte en un artefacto inutilizable sin la clave privada del operador. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen3.5-35B-A3B) con torre de vision y cabeza MTP de 1 capa |
| Parametros totales | 35B (segun nomenclatura del modelo base, no desglosado en la model card) |
| Parametros activos | 3B (segun nomenclatura "A3B", no desglosado en la model card) |
| Longitud de contexto | 8192 tokens en la configuracion de servicio medida (se menciona una configuracion de 256k en las pruebas de KV cache) |
| Tipos de cuantizacion | AWQ W4A16 (compressed-tensors pack-quantized, grupo 128, asimetrica); torre de vision y cabeza MTP en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model-mtp.safetensors` en bf16 para la cabeza MTP; shards AWQ para el backbone) |

## Arquitectura y entrenamiento

El modelo parte de Kwaipilot/KAT-Coder-V2.5-Dev, un MoE de 35B parametros totales y 3B activos de la arquitectura Qwen3.5-35B-A3B. Sobre ese backbone el autor aplica AWQ W4A16 mediante `compressed-tensors` (pack-quantized, grupo 128, asimetrico) y conserva en bf16 tanto la torre de vision como una cabeza MTP de una sola capa (`mtp.*`, procedente de Qwen3.6-35B-A3B). La injerta se realiza por symlink-graft, sin recuantizar, y requiere que `quantization_config.ignore` incluya `re:.*mtp.*` para evitar un `KeyError` en el cargador MTP de vLLM (clase vllm#36954). Se fija `text_config.mtp_num_hidden_layers = 1`.

La innovacion tecnica principal es la combinacion de cuantizacion W4A16 con decodificacion especulativa MTP sobre Ampere. El autor documenta que `--gdn-prefill-backend triton` es obligatorio (el prefill GDN con FlashInfer produce deadlock) y que no debe usarse `--kv-cache-dtype fp8` con MTP activo en Ampere, porque reduce a la mitad la velocidad de verificacion MTP (103 frente a 171 tok/s con N=1 en configuracion de 256k). La carga se realiza mediante Marlin (`CompressedTensorsWNA16MarlinMoEMethod`). No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y codigo (el modelo base es KAT-Coder-V2.5-Dev, orientado a programacion).
- Capacidades de vision gracias a la torre de vision en bf16 incluida en el repositorio.
- Decodificacion especulativa mediante cabeza MTP de 1 capa, compatible con vLLM.
- Tool calling / function calling: la configuracion de servicio incluye `--enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Prefix caching habilitado en la configuracion recomendada.
- Razonamiento multi-paso y agentes: no documentado de forma explicita en la model card.
- Capacidades multilingues: no disponibles (el campo de idiomas esta vacio).
- Modo thinking con etiquetas think: no documentado en la model card.

## Casos de uso

- Servicio de generacion de codigo en produccion con vLLM: el modelo se sirve con `--enable-auto-tool-choice` y parser `qwen3_coder`, lo que permite integrarlo como backend de asistentes de programacion que invocan herramientas (ejecucion de tests, lectura de ficheros, consultas a APIs).
- Asistente de codigo con vision para revisar capturas de pantalla o diagramas: la torre de vision en bf16 permite pasar imagenes junto a prompts de codigo, util en tareas de depuracion visual o interpretacion de diagramas de arquitectura.
- Despliegue en infraestructura Ampere existente (A100 80GB): la receta Marlin + AWQ W4A16 esta optimizada para sm_80, lo que permite reutilizar flotas A100 sin migrar a Hopper.
- Batch de alta concurrencia con MTP: con MTP(2) se miden 4861 tok/s agregados a N=128 y 166 tokens por usuario en el punto de saturacion, adecuado para cargas de generacion masiva de codigo en pipelines de CI/CD.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio documenta el punto de cruce (MTP gana hasta N≈96; AWQ plano gana en agregado a partir de N≥128), lo que lo hace util como referencia para decisiones de infraestructura.
- Generacion de codigo con contexto medio (8k tokens): la configuracion medida usa `--max-model-len 8192`, suficiente para tareas de autocompletado y refactorizacion de ficheros individuales.
- Uso como base para fine-tuning o experimentos de cuantizacion: al estar bajo Apache 2.0 y en formato safetensors, puede servir de punto de partida, siempre que se disponga de la clave age para descifrar los ficheros.

## Benchmarks y rendimiento

Mediciones del autor en A100 SXM4 80GB, contexto 8k, 400 tokens generados, greedy, ignore_eos, streaming:

| Configuracion | N=1 (tok/s) | N=32 agg (por usuario) | N=64 agg | N=128 agg | N@≥30/u | Longitud de aceptacion |
|---|---|---|---|---|---|---|
| AWQ + MTP(2) | 198.5 | 2936 (99) | 3902 (66) | 4861 | 166 | 2.26 |
| AWQ plano | 145.2 | 2095 (79) | 3668 (60) | 5026 | ~180 | – |

Notas del autor: las salidas greedy son identicas con y sin MTP; el uso de VRAM es de 73.7 GB con `gpu-memory-utilization 0.90`; la torre de vision esta incluida pero el benchmark es solo de texto. Punto de cruce: MTP gana por usuario y en agregado hasta N≈96; AWQ plano gana en agregado a partir de N≥128. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 73.7 GB con `gpu-memory-utilization 0.90` en A100 80GB (contexto 8k, torre de vision incluida).
- GPU objetivo: Ampere sm_80, especificamente A100 80GB SXM4 segun las mediciones. No se documenta soporte en otras arquitecturas.
- GPU consumer: no disponible; el peso cuantizado W4A16 del backbone mas torre de vision y MTP en bf16 hace improbable que quepa en GPUs consumer de 24 GB.
- Despliegue: vLLM 0.24 con kernels Marlin (`CompressedTensorsWNA16MarlinMoEMethod`), `VLLM_DISABLED_KERNELS=HummingLinearKernel`, `--gdn-prefill-backend triton`, `--enable-prefix-caching`, `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`.
- Latencia y throughput: 198.5 tok/s a N=1 con MTP(2); 145.2 tok/s a N=1 sin MTP; hasta 4861 tok/s agregados a N=128 con MTP.
- Restriccion importante: no usar `--kv-cache-dtype fp8` con MTP en Ampere.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oaica-35b-a3b-awq-mtp-vision-260830-enc | 35B totales / 3B activos | 8k en configuracion medida (256k mencionado) | 198.5 tok/s N=1 (A100, MTP) | Apache 2.0 | Repo con ficheros cifrados age; inutilizable sin clave privada |
| Kwaipilot/KAT-Coder-V2.5-Dev | 35B totales / 3B activos | no disponible | no disponible | no disponible | Publico en Hugging Face |
| Qwen3.5-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Publico en Hugging Face |
| Qwen3.6-35B-A3B (origen de la cabeza MTP) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Publico en Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio esta cifrado con age: todos los ficheros `*.age` requieren la clave privada del operador para descifrarse. Sin ella el modelo es inutilizable, aunque la model card publique la clave publica del destinatario (`age19qgcqq4snawr6gz3cs8echcra98pyxgck2yvsrj7a40383vlcyvsp9vk77`).
- El modelo base es una variante "Dev" de KAT-Coder, lo que puede implicar inestabilidad o comportamiento no final; no se documenta su estado de madurez.
- La cuantizacion AWQ W4A16 introduce perdida de precision frente a bf16; no se proporcionan comparativas de calidad frente al modelo base.
- Riesgo de alucinacion en generacion de codigo: no documentado, pero inherente a modelos de este tipo; no hay evaluaciones de fidelidad.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- La receta de servicio esta muy acoplada a vLLM 0.24 y a kernels Marlin en Ampere; otras versiones o arquitecturas pueden fallar.
- No usar `--kv-cache-dtype fp8` con MTP en Ampere (penalizacion de velocidad de verificacion).
- `--gdn-prefill-backend triton` es obligatorio: el prefill GDN con FlashInfer produce deadlock.
- La licencia Apache 2.0 permite uso comercial, pero el cifrado del repositorio limita de facto la reutilizacion.
- El contexto medido en la configuracion recomendada es de 8192 tokens; el uso de 256k solo se menciona en pruebas de KV cache, no como configuracion validada.

## Enlaces

- Hugging Face: https://huggingface.co/oaica/oaica-35b-a3b-awq-mtp-vision-260830-enc
- Modelo base: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Linea AWQ referenciada: https://huggingface.co/oaica/oaica-35b-malay-coder-awq-260827
- Issue de vLLM mencionado (clase vllm#36954): no disponible como URL en la informacion proporcionada
