# wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4-Strata

## Resumen
Qwen4-35B-A3B-General-10in1-NVFP4-Strata es un empaquetado de inferencia en formato Strata (motor externo `Niko1221/Strata`) que convierte de forma declarada "bit-for-bit losslessly" el modelo `wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4`, derivado a su vez de `inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1` (una fusión "Uni-Merge" de diez especializaciones) sobre la base `Qwen/Qwen4-35B-A3B`. El ID es de autor individual (`wzy2786`) y no cuenta con descargas ni likes en el momento de la consulta.

Se trata de un Mixture-of-Experts (MoE) de 35B de parámetros totales con 3B activos según su nombre, cuantizado en NVFP4 con calibración NVIDIA ModelOpt en la versión upstream. El empaquetado Strata reempaqueta los expertos enrutados a `GGML_TYPE_NVFP4` con escalas FP32 por experto, mantiene las capas densas (atención, expertos compartidos y cabeza de salida) en `Q8_0` y deja router, proyecciones GDN, indexador y HC en `BF16`.

Su relevancia es de nicho: permite ejecutar en local un MoE de 35B en formato NVFP4 sin disponer de pila vLLM/SGLang, a través del runtime Strata, con licencia Apache 2.0. Al ser un artefacto de terceros sin historial de uso, debe tratarse con cautela y validarse frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) derivado de Qwen4-35B-A3B; incluye proyecciones GDN, indexador de atención y HC citadas en el pack |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 bit-exact en expertos enrutados con escalas FP32; Q8_0 en capas densas; BF16 en router/GDN/indexador/HC; GGUF más directorio `pack/` preempaquetado |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`GGML_TYPE_NVFP4`) más `pack/` (binarios `experts.bin`, tokenizer y metadatos); tamaño del repo 0,8 GB |
| Modelo base | Qwen/Qwen4-35B-A3B → inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 → wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4 |
| Tabla PLE N-gram | Omitida en el GGUF NVFP4; debe aportarse en tiempo de ejecución con `--ple-gguf` |

## Arquitectura y entrenamiento
El modelo subyacente es un MoE de la familia Qwen4 con 35B de parámetros totales y 3B activos por token. El empaquetado Strata no es un modelo nuevo sino una conversión de los pesos NVFP4 calibrados con NVIDIA ModelOpt a un formato consumible por el runtime Strata: expertos MoE en `GGML_TYPE_NVFP4` con colas de escala FP32 de 16 bytes por experto, capas densas (atención, expertos compartidos y cabeza de salida) en `Q8_0` y matrices pequeñas (router, proyecciones GDN, indexador, HC) en `BF16`.

El linaje de entrenamiento se limita a lo indicado en la model card: la variante `inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1` aplica un método de fusión ("Uni-Merge") de diez variantes generalistas con mejoras declaradas en benchmarks chinos (SecEval, C-Eval, CTI-MCQ) y de instrucciones/código/razonamiento (IFEval, MATH-500, HumanEval+, LiveCodeBench, BFCL-v3). No se proporcionan número de tokens de entrenamiento, composición del dataset ni detalles de RLHF/DPO. Tampoco se especifica innovación técnica propia del empaquetado más allá del repacking lossless y la gestión de caché de expertos (`--expert-cache auto`) y prefill (`--prefill auto`) en Strata. La tabla PLE N-gram se omite del GGUF y debe cargarse vía `--ple-gguf` con el shard estándar `Qwen4-35B-A3B-PLE-Q4.gguf`.

## Capacidades
- Generación de texto en pipeline `text-generation`, con el modelo base Qwen4-35B-A3B y la fusión Uni-Merge 10-in-1.
- Razonamiento matemático y de código, respaldado por mejoras declaradas en MATH-500 (+3.4), HumanEval+ (+3.1) y LiveCodeBench (+2.9) frente al base.
- Capacidad de seguimiento de instrucciones (IFEval +5.4) y de tool calling/function calling (BFCL-v3 +2.0 y BFCL-v3 Multi-Turn +2.6).
- Buen desempeño declarado en evaluaciones en chino (SecEval +17.4, C-Eval +16.3, CTI-MCQ +11.4).
- Ejecución local mediante runtime Strata en formato NVFP4, con caché de expertos y prefill automáticos.
- No se documentan capacidades multimodales, de visión, audio ni modo "thinking" explícito; las etiquetas think del modelo original no se mencionan en la model card disponible.

## Casos de uso
- Inferencia local en estaciones con GPU NVIDIA Blackwell (NVFP4 nativo): el pack permite cargar los expertos en NVFP4 sin depender de vLLM/SGLang, útil para prototipado rápido en máquinas de desarrollo.
- Asistentes de programación en IDE: la mejora en HumanEval+ y LiveCodeBench sobre el base hace viable su uso como autocompletado y generación de funciones en entornos locales, con tool calling para invocar linters o terminal.
- Flujos agénticos con múltiples llamadas a herramientas: la mejora en BFCL-v3 y BFCL-v3 Multi-Turn permite construir agentes con encadenamiento de funciones, siempre que se verifique el comportamiento frente al base.
- Procesamiento en chino: las mejoras grandes en SecEval, C-Eval y CTI-MCQ lo hacen atractivo para asistentes y clasificación en chino, aunque la ficha no declara lista oficial de idiomas.
- Evaluación de formatos de cuantización: como pack Strata "bit-for-bit lossless" del NVFP4 ModelOpt, sirve para comparar fidelidad de inferencia entre Strata, vLLM/SGLang y Basalt con el mismo checkpoint.
- Seguimiento de instrucciones y tareas de razonamiento general: IFEval y MATH-500 mejorados lo sitúan para asistentes conversacionales con instrucciones estrictas en entornos locales.

## Benchmarks y rendimiento

Datos declarados en la model card (mejoras de `Uni-Merge 10-in-1` frente a `Qwen4-35B-A3B` base). No se reportan resultados propios del empaquetado Strata NVFP4, sólo la afirmación de conversión lossless.

| Benchmark | Base Qwen4-35B-A3B | Uni-Merge 10-in-1 | Ganancia |
|---|---:|---:|---:|
| SecEval | 60,6 | 78,0 | +17,4 |
| C-Eval | 59,8 | 76,1 | +16,3 |
| CTI-MCQ | 63,0 | 74,4 | +11,4 |
| IFEval | 76,3 | 81,7 | +5,4 |
| MATH-500 | 79,6 | 83,0 | +3,4 |
| HumanEval+ | 87,8 | 90,9 | +3,1 |
| LiveCodeBench | 48,0 | 50,9 | +2,9 |
| BFCL-v3 Multi-Turn | 35,1 | 37,8 | +2,6 |
| BFCL-v3 | 84,3 | 86,3 | +2,0 |

No se han publicado resultados MMLU, GSM8K ni comparativas frente a modelos externos en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,8 GB (pack + GGUF NVFP4), lo que sugiere un empaquetado muy comprimido que carga expertos bajo demanda mediante `--expert-cache auto`. El requisito real depende del buffer de caché de expertos y del prefill configurado.
- GPU recomendadas: NVFP4 requiere soporte nativo de la arquitectura Blackwell (familia RTX 50 / B100 / B200 / GB200) para ejecución óptima; no se garantiza funcionamiento en Ampere o Ada sin emulación de NVFP4.
- Inferencia en GPU de consumo: no confirmada; el tamaño comprimido cabe en VRAM de consumo, pero las capacidades NVFP4 limitan la lista a GPUs Blackwell. No hay datos para RTX 4090 en NVFP4 nativo.
- Despliegue: runtime `Niko1221/Strata` (comando `strata` con `--pack`, `--native`, `--native-dense-gguf`, `--ple-gguf`, `--expert-cache auto`, `--prefill auto`). Para vLLM/SGLang debe usarse el repo estándar ModelOpt `wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4`; para motor Basalt, el pack `.basalt` correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B / 3B activos | No disponible | SecEval 60,6; C-Eval 59,8; IFEval 76,3; MATH-500 79,6; HumanEval+ 87,8 | Apache 2.0 | Qwen/Qwen4-35B-A3B |
| Uni-Merge-Qwen4-35B-A3B-General-10in1 | 35B / 3B activos | No disponible | SecEval 78,0; C-Eval 76,1; IFEval 81,7; MATH-500 83,0; HumanEval+ 90,9 | Apache 2.0 | inclusionAI |
| Qwen4-35B-A3B-General-10in1-NVFP4 (ModelOpt) | 35B / 3B activos | No disponible | No disponible de forma independiente | Apache 2.0 | wzy2786 |
| Qwen4-35B-A3B-General-10in1-NVFP4-Basalt | 35B / 3B activos | No disponible | No disponible | Apache 2.0 | wzy2786 |
| Qwen4-35B-A3B-General-10in1-NVFP4-Strata (este) | 35B / 3B activos | No disponible | Idéntico al upstream si la conversión es lossless | Apache 2.0 | Este repo |

## Limitaciones y advertencias
- Artefacto de terceros: autor individual, 0 descargas y 0 likes en el momento de la consulta; sin revisión comunitaria ni verificación independiente de la conversión "bit-for-bit lossless".
- Dependencia de un runtime no estándar (Strata): sin soporte de vLLM/SGLang directamente; para esos motores debe utilizarse el repo ModelOpt NVFP4.
- Requiere cargar la tabla PLE N-gram por separado (`--ple-gguf`); sin ella, el comportamiento puede degradarse de forma no trivial.
- NVFP4 está orientado a hardware Blackwell; no hay confirmación de funcionamiento en GPUs Ampere/Ada.
- Contexto e idiomas no declarados: no es posible garantizar ventanas largas ni cobertura multilingüe más allá de lo heredado de Qwen4-35B-A3B.
- Riesgo de alucinación no evaluado para la fusión Uni-Merge; las mejoras en benchmarks no implican fiabilidad en producción.
- La mejora en benchmarks chinos (SecEval, C-Eval, CTI-MCQ) puede estar sesgada hacia ese dominio y no trasladarse al castellano.
- Licencia Apache 2.0 heredada, sin restricciones comerciales adicionales conocidas, pero conviene verificar las condiciones de Strata y del checkpoint base antes de uso comercial.
- No hay métricas de latencia, throughput ni estabilidad de la cuantización NVFP4 en producción.

## Enlaces
- Página del modelo: https://huggingface.co/wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4-Strata
- Upstream ModelOpt NVFP4 (vLLM/SGLang): https://huggingface.co/wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4
- Variante Basalt: https://huggingface.co/wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4-Basalt
- Fusión Uni-Merge: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata: https://huggingface.co/Niko1221/Strata (referencia `docs/NVFP4.md` citada en la model card)
