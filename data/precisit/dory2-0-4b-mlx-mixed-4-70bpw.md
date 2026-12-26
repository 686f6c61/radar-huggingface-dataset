# precisit/Dory2.0-4B-MLX-Mixed-4.70bpw

## Resumen

Dory2.0-4B-MLX-Mixed-4.70bpw es una cuantización de precisión mixta en formato MLX del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por precisit. Emplea el método SegKGB v2.5 con reconocimiento de bucles (*loop-aware*), diseñado específicamente para arquitecturas con capas recurrentes compartidas que se ejecutan varias veces por token. El resultado es un checkpoint de 2,25 GiB y 4,70 bits efectivos por parámetro, pensado para Apple Silicon y compatible con la librería `mlx-vlm` (versión 0.8.6 o superior).

El modelo base es una arquitectura híbrida de 4B parámetros con 14 capas de entrada, 24 capas recurrentes compartidas que se ejecutan entre 1 y 4 veces (`k = 1..4`) y 14 capas de salida, combinando Householder-3 Gated DeltaProduct, atención GQA sin codificación posicional (NoPE) y MLP con activación `relu²`. La cuantización preserva en BF16 las proyecciones de control y compuerta más sensibles, y reparte bits de 2 a 6 entre el resto de módulos mediante programación dinámica exacta.

Es relevante porque demuestra que el modelo cabe y funciona con fluidez en Macs de 8 GB o más, con una velocidad de decodificación de 40,6 tok/s a `k = 4` y 97,1 tok/s a `k = 1`, manteniendo un 84,02 % de coincidencia top-1 con el modelo BF16 de referencia en contexto de 16K.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con bucle recurrente (looped transformer); Householder-3 Gated DeltaProduct, NoPE GQA y MLP `relu²` |
| Parametros totales | 4.116.202.816 (4B); 24 capas recurrentes compartidas ejecutadas `k = 1..4` veces |
| Parametros activos | no disponible (no es MoE; el cómputo varía con `k`) |
| Longitud de contexto | no disponible en la model card (validado en evaluación a 16.352 tokens) |
| Tipos de cuantizacion | Precisión mixta SegKGB v2.5: `mxfp4@32`, `2@64`, `3@64`, `3@128`, `4@64`, `4@128`, `5@64`, `6@64`; 306 tensores estructurales y 205 proyecciones de control/gating en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | OpenMDW 1.1 (`other`) |
| Formato de pesos | MLX safetensors; carga nativa con `mlx-vlm >= 0.8.6` |

Datos adicionales del checkpoint publicado: payload exacto de 2.415.856.256 bytes (2,250 GiB, 4,6953 bpw efectivos); rango de memoria pico medida de 3,67 GiB a `k = 4`; tamaño del repositorio 2,4 GB; relación con el modelo base marcada como `quantized` sobre `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` (revisión fijada `d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be`).

## Arquitectura y entrenamiento

El modelo base Dory2.0-4B de NVIDIA es un transformer híbrido con mecanismo de bucle (*looping*): la red consta de 14 capas de entrada, un núcleo compartido de 24 capas recurrentes que se ejecutan `k` veces por token (con `k` configurable entre 1 y 4 en inferencia) y 14 capas de salida. Cada token atraviesa el núcleo común múltiples veces antes de pasar a las capas de salida, lo que permite escalar de forma elástica la capacidad de razonamiento sin añadir parámetros. El núcleo integra Householder-3 Gated DeltaProduct (un mecanismo de atención lineal/estado), atención GQA sin codificación posicional (NoPE) y capas MLP con activación `relu²`. Incluye módulos específicos de condicionamiento de bucle: `loop_conditioning.{down_proj,up_proj,adapter_gate,beta_head,gamma_head,gate_head}`, `mixer.{a_proj,b_proj}`, `mixer.z_proj`, `loop_conditioner`, `loop_seam` y `state_update.proj`.

La cuantización SegKGB v2.5 utilizada en este checkpoint calibra los 263 módulos cuantizables (incluyendo `embed_tokens`, `lm_head`, `mixer.z_proj` y `loop_conditioning.{down_proj,up_proj}`) a `k = 4` con réplica exacta del prefijo multibucle y sin establecimiento manual de mínimos de bits, cubriendo inglés, código y matemáticas. La asignación de bits se resuelve con programación dinámica GCD exacta sin agrupación y búsqueda minimax de tres ejes (ratio competitivo minimax del peor eje: 1,0218 en `en`, 1,0216 en `code`, 1,0213 en `math`). Se dejan intactos en BF16 los 205 tensores de proyecciones de control/gating y 306 tensores estructurales (23 `conv1d.weight` de rango 3, 77 RMSNorms, 47 vectores 1D y 159 sesgos). El motivo es que las 24 capas recurrentes se ejecutan 4 veces por token a `k = 4`, de modo que el error de cuantización se acumula de forma recursiva y la cuantización uniforme daña gravemente el núcleo recurrente mientras desperdicia precisión en las capas de una sola pasada (1×). Los histogramas de asignación son: `2@64`: 1; `3@128`: 6; `3@64`: 15; `4@128`: 30; `4@64`: 2; `5@64`: 82; `6@64`: 109; `mxfp4@32`: 18.

## Capacidades

- Generación de texto y conversación en inglés (`pipeline: text-generation`, `conversational`).
- Razonamiento con profundidad variable ajustable en inferencia (`k = 1..4`): a mayor `k`, mayor calidad de razonamiento a cambio de más cómputo por token.
- Procesamiento de código: la evaluación por dominio reporta 89,92 % de coincidencia top-1 en `code` frente al modelo BF16.
- Razonamiento matemático: dominio `math` evaluado en la calibración y asignación de bits.
- Prompt largo: validado en evaluación con contexto de 16.352 tokens.
- Ejecución local nativa en Apple Silicon mediante MLX y `mlx-vlm`.
- Llamada a herramientas y capacidades de agente: no disponible en la información proporcionada.
- Capacidades de visión o audio: la model card menciona la etiqueta `mlx-vlm`, pero no se documenta soporte multimodal en la información disponible.

## Casos de uso

- Asistente de chat local en Mac de 8 GB: el payload de 2,25 GiB y una memoria pico de 3,67 GiB a `k = 4` permiten ejecutar conversaciones con contexto de miles de tokens en equipos Apple Silicon con GPU integrada de 8 GB o más.
- Generación de código en editor local: la fidelidad de 89,92 % top-1 en el dominio `code` y los 40,6 tok/s a `k = 4` convierten el modelo en candidato para autocompletado y refactorización en `k = 1`, y para explicación o depuración con mayor profundidad de razonamiento en `k = 4`.
- Procesamiento de documentos largos en local: la evaluación a 16.352 tokens demuestra que el modelo mantiene coherencia con entradas extensas, útil para resúmenes o extracción en pipelines sin conexión.
- Razonamiento matemático en scripts locales: la calibración con dominio `math` y el modo `k = 4` habilitan resolución de problemas paso a paso en entornos privados.
- Servicio de inferencia local para herramientas de desarrollo: el modelo puede envolverse en una API local compatible con la librería `mlx-vlm` y usarse como backend de asistentes para tareas de programación y consulta.
- Evaluación de cuantizaciones en Apple Silicon: al ofrecerse la familia completa (4,70, 5,65, 6,80 y 8,76 bpw) sobre el mismo modelo base, permite comparar fidelidad (KLD, top-1) frente a velocidad y memoria para seleccionar el tier adecuado a un presupuesto de VRAM o RAM.

## Benchmarks y rendimiento

Los resultados publicados en la model card son métricas de fidelidad de cuantización y velocidad de inferencia frente al modelo BF16, medidas en Apple M5 Pro de 64 GB con MLX 0.33.0 y `mlx-vlm` 0.8.6. No se publican benchmarks estándar de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

Fidelidad frente a BF16 con contexto de 16.352 tokens y `k = 4`:

| Modelo | Payload | BPW ef. | KLD medio ↓ | KLD P99 ↓ | Top-1 ↑ | Prefill / Decode (`k = 4`) | RAM pico |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dory2.0-4B-BF16 (referencia) | 7,67 GiB | 16,00 | 0,00000 | 0,0000 | 100,00 % | 961 / 15,7 tok/s | 8,76 GiB |
| Dory2.0-4B-4bit uniforme (nativ-community) | 2,71 GiB | 5,65 | 0,08349 | 0,6866 | 85,55 % | 1004 / 36,3 tok/s | 4,08 GiB |
| Dory2.0-4B-NVFP4 (NVIDIA, searched-3p5gb) | 3,26 GiB | 6,80 | 0,03534 | 0,3741 | 91,26 % | no nativo en `mlx-vlm` | no disponible |
| Este repo (Mixed 4,70 bpw) | 2,25 GiB | 4,70 | 0,11036 | 0,9710 | 84,02 % | 978 / 40,6 tok/s | 3,67 GiB |
| Mixed 5,65 bpw | 2,71 GiB | 5,65 | 0,03730 | 0,4011 | 90,87 % | 975 / 35,2 tok/s | 4,09 GiB |
| Mixed 6,80 bpw | 3,26 GiB | 6,80 | 0,00758 | 0,0764 | 95,65 % | 1000 / 30,8 tok/s | 4,64 GiB |
| Mixed 8,76 bpw | 4,20 GiB | 8,76 | 0,00141 | 0,0107 | 97,97 % | 1037 / 25,5 tok/s | 5,52 GiB |

Desglose de fidelidad de este tier (4,70 bpw) por dominio, con la misma ventana de 16.352 tokens y `k = 4`: `en` KLD 0,08198 y top-1 84,66 %; `code` KLD 0,05963 y top-1 89,92 %; `recent2026` KLD 0,09550 y top-1 87,16 %; `sv` KLD 0,20435 y top-1 74,34 %. Global: P50 0,04770, P99.9 2,6928 y perplejidad 11,3692. La identidad del tokenizador se mantiene en 20/20 (100 %), y las verificaciones `smt quantize --verify` y `smt check quantized` pasan bit a bit.

Rendimiento elástico por número de bucles (Apple M5 Pro de 64 GB, prompt canónico de 1078 tokens, `max_tokens = 128`, temperatura 0,0, mediana de 3 ejecuciones): la model card solo aporta en la información disponible el dato de decodificación para `k = 1` (97,1 tok/s) y `k = 4` (40,6 tok/s); el resto de la tabla por `k` está truncado.

## Requisitos de hardware

- RAM/VRAM necesaria: 3,67 GiB de memoria pico medida a `k = 4` en Apple M5 Pro con `mlx-vlm`; el payload de pesos es de 2,25 GiB. Cabe con holgura en Macs de 8 GB o más, incluidos modelos con GPU integrada de 8 GB.
- GPU recomendadas: Apple Silicon (documentado en Apple M5 Pro de 64 GB); no hay datos para NVIDIA/AMD porque el checkpoint es MLX nativo.
- Compatibilidad con GPU de consumo: validada en Apple Silicon de gama de Mac de 8 GB o superior; no se documenta soporte en GPU dedicadas de consumidor.
- Opciones de despliegue: `mlx-vlm >= 0.8.6` sobre MLX 0.33.0. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX safetensors.
- Latencia y throughput: prefill de 978 tok/s y decodificación de 40,6 tok/s a `k = 4` (prompt de 1078 tokens, 128 tokens generados); 97,1 tok/s de decodificación a `k = 1`. Referencia BF16 en el mismo entorno: 961 tok/s de prefill y 15,7 tok/s de decodificación a `k = 4`.
- Herramientas de cuantización y verificación: `smt` (repositorio `precisit/smt-poc`, revisión `a6f60382`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BPW ef. / payload | KLD medio (16K) | Top-1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Este repo (Mixed 4,70 bpw) | 4.116 millones | no disponible | 4,70 / 2,25 GiB | 0,11036 | 84,02 % | OpenMDW 1.1 | MLX, Apple Silicon |
| Dory2.0-4B-4bit uniforme (nativ-community) | 4.116 millones | no disponible | 5,65 / 2,71 GiB | 0,08349 | 85,55 % | no disponible | MLX, Apple Silicon |
| Dory2.0-4B-NVFP4 (NVIDIA) | 4.116 millones | no disponible | 6,80 / 3,26 GiB | 0,03534 | 91,26 % | no disponible | NVIDIA / NVFP4, dequant en memoria |
| Dory2.0-4B-BF16 (NVIDIA) | 4.116 millones | no disponible | 16,00 / 7,67 GiB | 0,00000 | 100,00 % | no disponible | MLX y otros formatos |

Frente a la cuantización uniforme de 4 bits (5,65 bpw efectivos), este tier ocupa un 17 % menos de espacio y decodifica un 12 % más rápido, a cambio de un aumento de KLD medio de 0,08349 a 0,11036 y una caída de top-1 del 85,55 % al 84,02 %. Frente a la NVFP4 de NVIDIA, este tier es un 31 % más pequeño pero con peor fidelidad (KLD 0,11036 frente a 0,03534) y no dispone de ruta de ejecución nativa en `mlx-vlm`. Frente al BF16, ocupa un 71 % menos de espacio y decodifica 2,6 veces más rápido a `k = 4`.

## Limitaciones y advertencias

- Solo inglés (`language: en`); no se ha entrenado ni evaluado para otros idiomas, y el dominio `sv` (sueco) en la evaluación de calibración tiene la peor fidelidad (KLD 0,20435 y top-1 74,34 %).
- Riesgo de alucinación inherente a los modelos de 4B parámetros; la model card no documenta evaluaciones de seguridad ni tasas de alucinación.
- Fidelidad top-1 de 84,02 % frente al BF16 a `k = 4` en contexto largo: un 15,98 % de tokens divergen de la distribución de referencia, y el P99 de KLD es 0,9710, lo que indica colas de error significativas en algunos tokens. Para tareas sensibles conviene usar los tiers de 5,65, 6,80 o 8,76 bpw.
- Dependencia de `mlx-vlm >= 0.8.6` y de MLX 0.33.0 para el rendimiento medido; no hay soporte nativo documentado en vLLM, llama.cpp, Ollama o TGI, lo que restringe el despliegue a Apple Silicon salvo conversión adicional.
- La licencia es OpenMDW 1.1 (`other`); no se detallan en la información disponible las restricciones concretas de uso comercial, por lo que hay que consultar el enlace de la licencia antes de desplegar en producción.
- El número de descargas del repositorio es 0 y la verificación de parámetros está marcada como no verificada en el recuento; el checkpoint es muy reciente (creado el 26 de diciembre de 2026) y no cuenta con validación comunitaria amplia.
- No se documenta soporte de herramientas, agentes ni multimodalidad; la etiqueta `mlx-vlm` aparece en los metadatos pero no hay evidencia de capacidades de visión.
- La información disponible no incluye la longitud máxima de contexto oficial, ni resultados de benchmarks de capacidad estándar (MMLU, HumanEval, GSM8K), por lo que no se debe asumir rendimiento fuera de las métricas publicadas.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-4.70bpw
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Colección de cuantizaciones: https://huggingface.co/collections/precisit/dory20-4b-mlx-segkgb-6b2f543170350b9df507ec9f
- Otros tiers de la familia: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-5.65bpw · https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-6.80bpw · https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-8.76bpw
- Cuantización uniforme 4-bit de referencia: https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-4bit
- Variante NVFP4 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
- Librería de inferencia: https://github.com/Blaizzy/mlx-vlm
- Herramienta de cuantización y verificación: https://huggingface.co/precisit/smt-poc (revisión `a6f60382`)
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
