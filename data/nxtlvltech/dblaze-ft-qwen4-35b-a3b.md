# nxtlvltech/DBlaze-FT-Qwen4-35B-A3B

## Resumen
DBlaze-FT-Qwen4-35B-A3B es un modelo borrador (drafter) para decodificación especulativa de tipo DFlash-2, desarrollado por nxtlvltech y pensado para acelerar la inferencia de `Qwen/Qwen4-35B-A3B` y sus variantes afinadas (como ThinkingCap-Qwen4-35B-A3B). No es un modelo generativo completo: es un drafter de 5 capas y aproximadamente 395 millones de parámetros con `block_size = 8`, que propone tokens que el modelo objetivo verifica después. La decodificación especulativa es matemáticamente sin pérdida: el modelo objetivo conserva únicamente los tokens que habría producido por sí mismo.

Se distribuye en dos formatos: `safetensors` en BF16 (753,7 MiB) para motores Hugging Face/SGLang y B-Line, y tres GGUF nativos de `llama.cpp` (bf16, q8_0 y q4_k_m), lo que permite desplegarlo en NVIDIA, AMD, Intel y Apple Silicon. Es un reentrenamiento del drafter `RadixArk/Qwen4-35B-A3B-Dflash2` sobre respuestas generadas por modelos Qwen4, con el objetivo de predecir mejor tokens de agente, llamadas a herramientas y modos de razonamiento corto sin etiquetas think. Su relevancia actual radica en que reduce la latencia de modelos MoE grandes sin alterar la salida y sin requerir cambios en el modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash-2 (5 capas, `block_size = 8`, `target_layers = [20, 24, 28, 32, 36]`, `target_feature_tap = "attn_input"`) |
| Parametros totales | ~395.158.784 |
| Parametros activos | no disponible (no es MoE; es un drafter denso de 5 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors y GGUF), Q8_0 (GGUF), Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (`bf16`, `q8_0`, `q4_k_m`) |

## Arquitectura y entrenamiento
El modelo es un drafter de decodificación especulativa DFlash-2 con la misma arquitectura y disposición de archivos que `RadixArk/Qwen4-35B-A3B-Dflash2`: 5 capas, ~395M de parámetros y `block_size = 8`. Toma características del modelo objetivo en las capas 20, 24, 28, 32 y 36, concretamente la entrada de atención de la capa siguiente (`target_feature_tap = "attn_input"`, equivalente a `--drafter-feat-tap 1` en B-Line). Los GGUF se convirtieron con `convert_hf_to_gguf.py --target-model-dir` de `llama.cpp` y se verificaron con `gguf.GGUFReader` (81/81 tensores, `general.architecture = "dflash"`, sin NaN/Inf).

El entrenamiento parte del drafter de RadixArk y lo reentrena sobre respuestas escritas por modelos Qwen4, usando los datasets `nvidia/Nemotron-Agentic-v1` y `nvidia/Nemotron-Post-Training-Dataset-v2`. El objetivo declarado es predecir con más frecuencia tokens de agente, llamadas a herramientas y respuestas cortas sin modo de razonamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades
- Generación de tokens candidatos (drafting) para decodificación especulativa sobre Qwen4-35B-A3B y fine-tunes compatibles.
- Predicción reforzada de tokens de agente y de llamadas a herramientas (tool calling), según el entrenamiento con Nemotron-Agentic-v1.
- Predicción de respuestas cortas en modo sin razonamiento (thinking-off).
- Integración con `llama.cpp` mediante `--spec-type draft-dflash2` y `--spec-draft-n-max 7`.
- Integración con B-Line en Intel Arc Pro B70/B60 mediante `XEN_DRAFTER_MODEL` y `--drafter-feat-tap 1`.
- Compatibilidad con motores Hugging Face/SGLang a través del formato `safetensors` idéntico al del drafter original.
- No es un modelo conversacional ni genera respuestas finales por sí mismo: su salida siempre la verifica el modelo objetivo.

## Casos de uso
- Aceleración de inferencia de Qwen4-35B-A3B en producción: se carga como drafter junto al modelo objetivo en `llama-server` con `--spec-type draft-dflash2`, reduciendo la latencia por token sin cambiar las respuestas.
- Despliegue en estaciones con GPU Intel Arc Pro B70/B60: los scripts `serve-1card.sh` y `serve-2card.sh` de B-Line configuran `XEN_DRAFTER_MODEL` y `--drafter-feat-tap 1` para servir ThinkingCap-Qwen4-35B-A3B en formato 4-bit con el drafter adjunto.
- Flujos agénticos con tool calling: al estar reentrenado sobre Nemotron-Agentic-v1, predice mejor los tokens de llamadas a herramientas, lo que aumenta la tasa de aceptación en pipelines de agentes.
- Asistentes con respuestas breves sin razonamiento extendido: el drafter favorece tokens de salida corta en modo thinking-off, útil en atención al cliente o clasificación donde no se requiere cadena de pensamiento.
- Evaluación comparativa de drafters: al compartir arquitectura y disposición de archivos con RadixArk, permite sustituirlo directamente para medir tasas de aceptación y throughput en distintos motores.
- Despliegue con huella de VRAM mínima: la variante `q4_k_m` (229,2 MiB) permite añadir decodificación especulativa en entornos con poco margen de memoria, como GPUs de consumo o configuraciones multi-GPU ajustadas.
- Integración en pipelines de CI/CD para benchmarking de latencia: los archivos `SHA256SUMS` y la verificación con `gguf.GGUFReader` permiten automatizar comprobaciones de integridad antes de servir el modelo.

## Benchmarks y rendimiento
La model card incluye una tabla de resultados verificados en B-Line (Intel Arc Pro B70, un usuario, frente al drafter de RadixArk en las mismas dos tarjetas), pero los valores numéricos de throughput (`tok/s`) no están disponibles en la información proporcionada. Sí se indica que, en las pruebas realizadas, cada respuesta fue idéntica byte a byte a la obtenida con el drafter de RadixArk, lo que confirma la naturaleza sin pérdida de la decodificación especulativa. El throughput en `llama.cpp` no ha sido medido por el autor.

## Requisitos de hardware
- VRAM estimada del drafter: ~754 MiB en BF16 (`safetensors` o GGUF bf16), ~411 MiB en Q8_0 y ~229 MiB en Q4_K_M.
- VRAM total: la del modelo objetivo Qwen4-35B-A3B (no incluida en esta ficha) más la del drafter.
- GPU medidas: Intel Arc Pro B70, en configuraciones de una y dos tarjetas, con B-Line.
- Otras GPU: compatible con NVIDIA, AMD y Apple Silicon a través de `llama.cpp`; el autor no ha publicado mediciones en estas plataformas.
- GPU de consumo: el drafter en Q4_K_M (229 MiB) cabe en cualquier GPU moderna, pero el modelo objetivo de 35B MoE condiciona el requisito real de memoria.
- Motores de despliegue: `llama.cpp` (`llama-server` con `--spec-type draft-dflash2`), B-Line (Intel Arc Pro B70/B60) y motores Hugging Face/SGLang mediante `safetensors`.
- Latencia y throughput: no disponibles; el autor solicita a la comunidad que comparta GPU y `tok/s` en la pestaña Community.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DBlaze-FT-Qwen4-35B-A3B | ~395M (drafter, 5 capas) | no disponible | Sin cifras publicadas; respuestas idénticas al drafter original | Apache 2.0 | safetensors + GGUF (bf16, q8_0, q4_k_m) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | ~395M (drafter, 5 capas) | no disponible | Referencia base del reentrenamiento | no disponible en la información | safetensors |
| Qwen/Qwen4-35B-A3B (objetivo) | 35B totales (MoE) | no disponible | Modelo objetivo que verifica los tokens | no disponible en la información | safetensors |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | no disponible | no disponible | Fine-tune compatible con este drafter | no disponible en la información | no disponible |

## Limitaciones y advertencias
- No es un modelo autónomo: sin un modelo objetivo compatible (Qwen4-35B-A3B o fine-tunes) no produce respuestas utilizables.
- El rendimiento de aceptación depende de usar la característica correcta (`--drafter-feat-tap 1` / `attn_input`); con `--drafter-feat-tap 0` el drafter recibe entradas distintas a las de entrenamiento y predice peor, aunque las respuestas finales siguen siendo idénticas.
- Requiere una build de `llama.cpp` con soporte para Qwen4 DFlash-2; versiones sin ese soporte no cargarán el GGUF con arquitectura `dflash`.
- El throughput en `llama.cpp` no ha sido medido por el autor; las cifras de B-Line provienen de un único usuario y no constituyen un benchmark reproducible completo.
- `config.json` conserva `"quantization_config": null`, lo que provoca un aviso de análisis inocuo en Hugging Face ("quantization_config must be an object").
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de alucinación; al ser un drafter, estos riesgos recaen sobre el modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias del modelo objetivo y de los datasets de entrenamiento (Nemotron) antes de desplegar en producción.

## Enlaces
- Hugging Face: https://huggingface.co/nxtlvltech/DBlaze-FT-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Fine-tune compatible: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- B-Line (repositorio): https://github.com/nxtlvlyt/b-line
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Agentic-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
