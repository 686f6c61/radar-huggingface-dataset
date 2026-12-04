# SergiioB/Qwen3.8-27B-XeBit3.6m

## Resumen

Qwen3.8-27B-XeBit3.6m es una cuantización de precisión mixta del modelo Qwen3.8-27B, publicada por el usuario SergiioB bajo licencia Apache 2.0. El checkpoint aplica el formato propietario XeBit en su variante `xebit_mixed/1` (layout `xebit_mixed_v1`), con una precisión efectiva de 3,595 bits por peso en el decodificador, y está diseñado específicamente para GPUs Intel Arc de arquitectura Xe2 (Battlemage). No es un modelo nuevo: es un artefacto de compresión pensado para ejecutar los pesos completos de Qwen3.8-27B en tarjetas de 24-32 GB.

La motivación del autor es doble. Por un lado, reducir el espacio del decodificador a 10,19 GiB frente a los 12,06 GiB de su variante XeBit4, manteniendo una divergencia KL contra BF16 de 0,0436 en el conjunto WT2 (frente a 0,0494 de un GPTQ-G128 estándar de 4 bits). Por otro, servir como formato nativo para su propio stack de inferencia `xe-serve` (v0.2.0+) y `vllm-hf-int4-g16-xpu` (v0.8.0+), ambos orientados a Intel XPU.

El checkpoint conserva en BF16 las partes sensibles: `embed_tokens`, `lm_head` (4,74 GiB en total, sin atar), la torre de visión, las normas y los pesos MTP. La parte cuantizada son 496 módulos lineales del decodificador. El repo ocupa 17,8 GB e incluye un manifiesto SHA-256 de 2.191 tensores. El modelo base Qwen3.8-27B no está documentado en la información disponible, por lo que muchos detalles de arquitectura y entrenamiento se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas de atención lineal (modelo base Qwen3.8-27B; detalles completos no disponibles) |
| Parámetros totales | 27B lógicos (el badge de HF muestra 6.357.031.152 por el empaquetado int32 de XeBit; el autor aclara que el checkpoint contiene los pesos completos de 27B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona evaluaciones a 4K y 32K) |
| Tipos de cuantización | XeBit3.6m (`xebit_mixed/1`, 3,595 bpw efectivos): 136 módulos en XeBit4 (4,255 bpw) y 360 módulos en XeBit3 (3,255 bpw); grupo 16; rotación HadAutoNoPerm (seed 101, bloque 128 o 64); residuos BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado int32 `q_pack` para los módulos XeBit) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento, no un modelo reentrenado. La asignación de bits es selectiva: los 136 módulos de mayor sensibilidad (capas de frontera L00, L01, L62 y L63, más `mlp.down_proj` y `linear_attn.out_proj`) se mantienen en XeBit4 a 4,255 bpw, mientras que los 360 módulos restantes (todas las proyecciones lineales grandes) usan XeBit3 a 3,255 bpw. Cada grupo de proyecciones fusionadas es homogéneo en bits, lo que simplifica el kernel de inferencia. La rotación HadAutoNoPerm con bloque 128 (o 64 cuando K no es múltiplo de 128) y el grupo de 16 buscan mitigar valores atípicos antes del empaquetado.

La verificación de integridad es explícita: `tensor_sha256_manifest.json` (SHA-256 `0f4a666e8cd3969cfd22445728680627f1d21f9e7144fd1a9b56abd3a55b72ec`) hashea los 2.191 tensores y el autor afirma que los 496 pares empaquetados pasan una comprobación bit-exacta de ida y vuelta. Además, hay una verificación `sign_sha256_by_k` de tipo fail-closed. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF o DPO; esos datos no están en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.8-27B; el autor reporta KL de 0,0436 en WT2 y top-1 del 91,54 % frente a BF16.
- Generación de código: KL de 0,2370 en el conjunto Code, con decodificación especulativa DFlash-2 que alcanza 152,2 tokens/s en el benchmark del autor.
- Matemáticas: 107,1 tokens/s con DFlash-2 en la misma prueba sobre una Intel Arc Pro B70.
- Tool calling y function calling: no documentado en la model card; depende de las capacidades del modelo base, no verificadas aquí.
- Razonamiento multi-paso y agentes: no documentado específicamente.
- Capacidades multilingües: no disponibles.
- Visión: la torre de visión se conserva en BF16, lo que sugiere que el modelo base es multimodal, aunque la model card no detalla tareas de visión.
- Modo thinking: no documentado.
- Decodificación especulativa: soportada mediante el checkpoint auxiliar `Qwen3.8-27B-DFlash2-XeBit4` y el flag `--dflash2` de `xe-serve`.

## Casos de uso

- Inferencia local en GPUs Intel Arc: el caso principal. Con 15,41 GiB de asignación a 4K y 17,16 GiB a 32K, cabe en tarjetas Arc Pro B60, B65 y B70 (24-32 GB) y permite ejecutar un modelo de 27B en hardware consumer profesional sin GPU NVIDIA.
- Servicio de API compatible con OpenAI: `xe-serve` expone un servidor en el puerto 8000, de modo que se puede montar un endpoint interno para aplicaciones que ya consumen la API de OpenAI sin cambiar el cliente.
- Generación de código asistida en local: el autor reporta 152,2 tokens/s con DFlash-2 en Code, lo que hace viable un asistente de autocompletado o revisión de código en un equipo de desarrollo con Arc.
- Procesamiento de documentos largos: la ventana de 32K (verificada en las pruebas de VRAM) permite resumir o extraer información de contratos, informes o expedientes sin trocear en exceso.
- Evaluación de cuantizaciones: sirve como referencia para comparar XeBit3.6m frente a GPTQ-G128 o XeBit4 en tareas de código y matemáticas, usando los JSON de Pareto publicados por el autor.
- Prototipado de pipelines multimodales: al conservar la torre de visión en BF16, se puede experimentar con entrada de imágenes en un entorno Intel XPU, siempre que el modelo base lo soporte.
- Despliegue en clústeres con `vllm-hf-int4-g16-xpu`: la integración con vLLM permite servir el modelo con batching continuo en nodos con varias Arc.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en 1× Intel Arc Pro B70 (32 GB, 230 W) con `xe-serve v0.2.0`:

| Formato | bpw | Tamaño decodificador | VRAM total 4K / 32K | WT2 KL ↓ | WT2 Top-1 ↑ | Code KL ↓ | Throughput (`xe-serve`, 1× B70) |
|---|---:|---:|---:|---:|---:|---:|---|
| XeBit4 (GPTQ-G16) | 4,26 | 12,06 GiB | 17,3 / 19,05 GiB | 0,0164 | 95,01 % | 0,0897 | 30,5 serial · 145,2 Code / 109,6 Math (+ DFlash-2) |
| XeBit3.6m (este repo) | 3,60 | 10,19 GiB | 15,41 / 17,16 GiB | 0,0436 | 91,54 % | 0,2370 | 31,1 serial · 152,2 Code / 107,1 Math (+ DFlash-2) |
| XeBit3 | 3,26 | 9,23 GiB | 14,45 / 16,20 GiB | 0,0652 | 89,43 % | 0,3245 | 30,5 serial · 145,6 Code / 109,2 Math (+ DFlash-2) |

El autor indica además que XeBit3.6m supera a un GPTQ-G128 estándar de 4 bits (0,0494 WT2 / 0,3020 Code) con solo 3,60 bpw. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 15,41 GiB a contexto de 4K y 17,16 GiB a 32K, incluyendo 4,74 GiB de `embed_tokens` + `lm_head` en BF16 y 1,00 GiB reservados por el driver.
- GPU recomendadas: Intel Arc Pro B70 (32 GB, `bmg_g31`), B60 y B65; el autor recomienda el rango de 24-32 GB.
- GPU consumer: no cabe en GPUs NVIDIA de consumo mediante este formato, que es específico de Intel XPU; no hay soporte documentado para CUDA, ROCm ni Metal.
- Opciones de despliegue: `xe-serve` v0.2.0+ (nativo) y `vllm-hf-int4-g16-xpu` v0.8.0+; no hay soporte en llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: 31,1 tokens/s en modo serial y 152,2 tokens/s en Code / 107,1 en Math con decodificación especulativa DFlash-2, medidos en 1× Arc Pro B70 a 230 W.
- Checkpoint auxiliar necesario para DFlash-2: `SergiioB/Qwen3.8-27B-DFlash2-XeBit4`, incluido su `lm_head_hfg16_int4_k32768.safetensors`.

## Comparativa con modelos similares

| Modelo | Parámetros | bpw | VRAM 4K | WT2 KL | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| XeBit3.6m (este repo) | 27B | 3,60 | 15,41 GiB | 0,0436 | Apache 2.0 | HF, solo Intel XPU |
| XeBit4 (mismo autor) | 27B | 4,26 | 17,3 GiB | 0,0164 | Apache 2.0 | HF, solo Intel XPU |
| XeBit3 (mismo autor) | 27B | 3,26 | 14,45 GiB | 0,0652 | Apache 2.0 | HF, solo Intel XPU |
| GPTQ-G128 4 bits (referencia) | 27B | ~4 | No disponible | 0,0494 | Depende del publicador | Ecosistema GPTQ genérico |

No se dispone de comparación con cuantizaciones GGUF, AWQ o EXL2 del mismo modelo base en la información proporcionada.

## Limitaciones y advertencias

- El badge de tamaño de Hugging Face (6.357.031.152) es engañoso: refleja las formas de los tensores empaquetados en int32, no los 27B lógicos. Cualquier herramienta que dimensione recursos a partir del badge subestimará el modelo.
- El formato XeBit no es estándar: solo funciona con `xe-serve` y `vllm-hf-int4-g16-xpu`, ambos del mismo autor. No hay soporte en llama.cpp, Ollama, TGI ni en el ecosistema CUDA.
- Dependencia de hardware muy concreta: GPUs Intel Arc Xe2 (Battlemage). No se ha verificado en otras generaciones de Arc ni en iGPU.
- La cuantización a 3,60 bpw degrada la calidad frente a XeBit4: la KL en Code sube de 0,0897 a 0,2370 y el top-1 en WT2 baja de 95,01 % a 91,54 %. Para tareas de código sensibles conviene evaluar XeBit4.
- Riesgo de alucinación: inherente al modelo base; no cuantificado en la información disponible.
- Sesgos: no documentados.
- Idiomas: no disponibles; no se puede confirmar el soporte multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales que no se detallan aquí.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-04: no hay validación comunitaria independiente.
- La integridad depende de la verificación SHA-256 del autor; conviene comprobar el manifiesto antes de desplegar en producción.
- No hay información sobre el dataset de entrenamiento, los tokens vistos ni el proceso de alineación del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Qwen3.8-27B-XeBit3.6m
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint DFlash-2: https://huggingface.co/SergiioB/Qwen3.8-27B-DFlash2-XeBit4
- Repositorio `xe-serve`: https://github.com/SergiioB/xe-serve
- Repositorio `vllm-hf-int4-g16-xpu`: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
