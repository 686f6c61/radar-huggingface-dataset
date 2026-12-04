# SergiioB/Qwen3.8-27B-XeBit3

## Resumen

Qwen3.8-27B-XeBit3 es una cuantización de 3 bits del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario SergiioB. El checkpoint emplea el esquema propietario XeBit3 (`xebit3_g16/1`, layout `xebit3_g16_v1`) con una precisión efectiva de 3,255 bits por peso (bpw) en las 496 capas lineales del decodificador, y está diseñado específicamente para ejecutarse en GPUs Intel Arc Xe2 (arquitectura Battlemage) mediante los runtimes xe-serve (v0.2.0+) y vllm-hf-int4-g16-xpu (v0.8.0+).

El objetivo es hacer viable la inferencia de un modelo de 27.000 millones de parámetros en GPUs de consumo profesional con 24-32 GB de VRAM, como la Intel Arc Pro B70. Según la model card, el decodificador ocupa 9,23 GiB y la asignación total en GPU alcanza 14,45 GiB con `max_seq=4096`, 16,20 GiB con `max_seq=32768` y 17,67 GiB con 32K más decodificación especulativa DFlash-2.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización de muy baja precisión con verificación de integridad byte a byte (manifiesto SHA-256 sobre 2.191 tensores); por otro, es un caso poco habitual de optimización vertical para el ecosistema Intel XPU, con resultados de velocidad medidos en hardware real (hasta 145,6 tok/s en código con DFlash-2 sobre una Arc Pro B70 a 230 W).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.8); cuantización XeBit3 con rotación Hadamard y empaquetado int32 |
| Parametros totales | 27B lógicos (el badge de Hugging Face muestra 6.098.117.872 elementos safetensors por el empaquetado de pesos de 3 bits en int32) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 32.768 tokens soportados en la configuración documentada (max_seq=32768); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | XeBit3 a 3,255 bpw (grupo de 16, `xebit3_g16_v1`); existe un checkpoint complementario DFlash-2 en XeBit4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos empaquetados en int32 con manifiesto `tensor_sha256_manifest.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3.8 con 27.000 millones de parámetros. Esta publicación no entrena el modelo: aplica una cuantización post-entrenamiento de tipo GPTQ con un esquema propietario denominado XeBit3. Cada una de las 496 capas lineales del decodificador se cuantiza a 3,255 bpw con tamaño de grupo 16. Antes del empaquetado se aplica una rotación Hadamard (`HadAutoNoPerm`, con `had_seed=101` y `had_block=128` cuando la dimensión K es múltiplo de 128, o 64 en caso contrario), técnica habitual para redistribuir valores atípicos y reducir el error de cuantización.

El proceso incorpora verificación de integridad byte a byte: el manifiesto SHA-256 (hash `9ff0a11bba18927aa7665e72d7cbfcf8d292508149073cb41d9da5b1000aa10a`) cubre los 2.191 tensores y confirma que los 496 pares empaquetados superan una comprobación de ida y vuelta bit a bit. La model card no detalla el dataset de calibración, el número de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base, por lo que esos datos figuran como no disponibles. La innovación técnica destacable es la decodificación especulativa DFlash-2, disponible como checkpoint separado (`Qwen3.8-27B-DFlash2-XeBit4`) y que acelera la generación en código y matemáticas.

## Capacidades

- Generación de texto y razonamiento en modo "think" (etiquetas think) y modo sin razonamiento explícito (`--no-think`), según la configuración de inferencia documentada.
- Generación de código: la model card reporta evaluaciones específicas sobre un conjunto de código (KL 0,32447, PPL 2,825, 86,06 % de acierto Top-1 frente a BF16).
- Razonamiento matemático: se documenta un modo Math con Think ON y DFlash-2 que alcanza 109,2 tok/s.
- Decodificación especulativa mediante DFlash-2, con paridad de logits verificada frente a la ruta estándar (max_abs_diff = 0,00000000 en 248.320 comparaciones).
- Compatibilidad con vLLM a través del fork `vllm-hf-int4-g16-xpu` (v0.8.0+), lo que habilita el serving con API compatible con OpenAI.
- Soporte nativo en xe-serve (v0.2.0+), con paridad entre la ruta AOT (`bmg_g31`) y `--force-spirv`.
- Tool calling, function calling, capacidades de agente, visión, audio y cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Serving de un modelo de 27B en GPUs Intel Arc de 24-32 GB: con 14,45 GiB de asignación a 4K de contexto, una Arc Pro B70 puede alojar el modelo completo con margen para caché KV, algo imposible con pesos BF16.
- Generación de código en local para equipos de desarrollo con hardware Intel: la model card mide 145,6 tok/s en código con `--no-think` y DFlash-2, suficiente para autocompletado interactivo y generación de funciones en un IDE.
- Asistente de razonamiento matemático: el modo Think ON con decodificación especulativa alcanza 109,2 tok/s, adecuado para resolución paso a paso de problemas y verificación de cálculos.
- Despliegue en estaciones de trabajo con una única GPU: el repo de 16,8 GB cabe en disco y en VRAM de una Arc Pro B60/B65/B70, lo que permite entornos de desarrollo sin clúster.
- Evaluación de cuantizaciones de 3 bits: el manifiesto SHA-256 y las métricas KL frente a BF16 (WT2 KL 0,06524, PPL 8,330, 89,43 % Top-1) sirven como referencia reproducible para investigar el impacto de precisiones sub-4 bits.
- Integración en pipelines con vLLM: el fork `vllm-hf-int4-g16-xpu` expone el modelo mediante API compatible con OpenAI, lo que facilita conectarlo a orquestadores de agentes y herramientas existentes.
- Prototipado de inferencia en XPU: xe-serve permite validar kernels SYCL/SPIR-V y comparar rutas AOT frente a JIT con paridad de logits documentada.

## Benchmarks y rendimiento

Evaluación de 64 capas en causal verdadero frente a BF16 (fichero `xebit3_qwen38_64l_results.json`):

| Conjunto | KL | PPL | Top-1 |
|---|---|---|---|
| WT2 | 0,06524 | 8,330 | 89,43 % |
| Code | 0,32447 | 2,825 | 86,06 % |

Rendimiento medido en 1× Intel Arc Pro B70 (32 GB, 230 W) con xe-serve v0.2.0, T=1,0, p=0,95, k=20, 512 tokens:

| Configuración | Throughput |
|---|---|
| Serial | 30,5 tok/s |
| Code (`--no-think`, DFlash-2) | 145,6 tok/s |
| Math (Think ON, DFlash-2) | 109,2 tok/s |
| Explain | 64,4 tok/s |

Paridad verificada: AOT (`bmg_g31`) frente a `--force-spirv` con max_abs_diff = 0,00000000 (n=248.320); greedy `--dpas-m1` frente a `--dflash2` con ndiff = 0. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,45 GiB con `max_seq=4096`; 16,20 GiB con `max_seq=32768`; 17,67 GiB con 32K más DFlash-2. Incluye 1,00 GiB de reserva.
- GPU recomendadas: Intel Arc Pro B60, B65 y B70 (24-32 GB), arquitectura Battlemage (Xe2). Verificación real sobre 1× Arc Pro B70 de 32 GB.
- GPU de consumo: una Arc Pro B50 de 16 GB queda al límite a 4K de contexto (15,45 GiB con reserva) y depende de la VRAM utilizable reportada por el sistema operativo. No se documenta soporte para GPUs NVIDIA o AMD.
- Opciones de despliegue: xe-serve v0.2.0+ (nativo) y vllm-hf-int4-g16-xpu v0.8.0+ (fork de vLLM). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 30,5 tok/s en serial; 64,4 tok/s en Explain; 109,2 tok/s en Math con Think ON y DFlash-2; 145,6 tok/s en Code con `--no-think` y DFlash-2, todo sobre una Arc Pro B70 a 230 W.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-27B-XeBit3 | 27B | 32K documentado | 3,255 bpw (XeBit3) | Apache 2.0 | Intel Arc Xe2 |
| Qwen3.8-27B (BF16) | 27B | no disponible | BF16 | Apache 2.0 | GPU con ~54 GB+ de VRAM |
| Qwen3.8-27B-DFlash2-XeBit4 | 27B | 32K documentado | 4 bpw (XeBit4) | Apache 2.0 | Intel Arc Xe2 |
| Cuantizaciones GPTQ/AWQ de 4 bits de modelos 27B | 27B | según base | 4 bpw | según base | NVIDIA/AMD (típicamente) |

La comparativa con cuantizaciones estándar de la comunidad (GPTQ, AWQ, GGUF Q4) es cualitativa: no se dispone de resultados de benchmarks cruzados en la información proporcionada. La diferencia principal de XeBit3 es su dependencia de runtimes propios para Intel XPU, frente a la portabilidad de GGUF o el soporte amplio de GPTQ en vLLM estándar.

## Limitaciones y advertencias

- Dependencia de runtimes específicos: solo funciona con xe-serve o con el fork `vllm-hf-int4-g16-xpu`; no es compatible con llama.cpp, Ollama, TGI ni con el vLLM upstream sin ese fork.
- Restricción de hardware: orientado a GPUs Intel Arc Xe2 (Battlemage); no se documenta soporte para NVIDIA, AMD ni CPU.
- Precisión de 3,255 bpw: la degradación frente a BF16 es medible (KL 0,32447 en código, Top-1 86,06 %); en tareas sensibles a la precisión puede requerir validación adicional.
- El badge de tamaño de Hugging Face (6.098.117.872 elementos) no refleja los 27B lógicos por el empaquetado en int32; herramientas que confíen en ese dato pueden dimensionar mal el despliegue.
- En una Arc Pro B50 de 16 GB el modelo queda al límite a 4K de contexto; no se garantiza su funcionamiento.
- No se documentan sesgos, riesgos de alucinación específicos, cobertura idiomática ni restricciones adicionales de la licencia Apache 2.0 más allá de las habituales.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado el 4 de diciembre de 2026; se trata de una publicación muy reciente y sin validación comunitaria.
- La licencia Apache 2.0 se hereda del modelo base, pero la model card no detalla obligaciones de atribución adicionales para la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Qwen3.8-27B-XeBit3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint DFlash-2: https://huggingface.co/SergiioB/Qwen3.8-27B-DFlash2-XeBit4
- Runtime xe-serve: https://github.com/SergiioB/xe-serve
- Fork de vLLM para XPU: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
