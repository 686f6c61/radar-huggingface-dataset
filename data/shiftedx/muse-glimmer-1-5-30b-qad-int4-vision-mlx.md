# Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX

## Resumen

Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX es una conversion comunitaria no oficial de `meta-models/Muse-Glimmer-1.5-30B-INT4` (commit `a40eef9`) al formato MLX affine 4-bit, realizada por el usuario Shiftedx para ejecucion en Apple Silicon. El modelo original es multimodal (image-text-to-text) y utiliza cuantizacion consciente de cuantizacion (QAD, quantization-aware distillation) de Meta, con pesos INT4 que esta conversion reempaqueta sin recuantizar, preservando los enteros originales bit a bit.

El repo ocupa 16,5 GB e incluye tanto el tower de texto como el de vision, con embeddings y normas en BF16. Se distribuye bajo licencia Apache 2.0 con una politica de uso adicional (Muse Glimmer Usage Policy) y esta pensado para inferencia local en Macs con chip Apple Silicon mediante oMLX, mlx-vlm o mlx-lm.

Su relevancia radica en que ofrece una via practica de ejecutar un modelo de 30B parametros en 4 bits con vision y contexto largo (hasta 131K segun las pruebas del autor) en hardware de consumo Apple, con soporte de decodificacion especulativa (DFlash) que casi duplica el throughput en tareas de codigo y JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer 1.5, multimodal texto+vision) |
| Parametros totales | 30B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 131K (verificado en el gate de contexto 15/15 del autor) |
| Tipos de cuantizacion | INT4 affine (g128 en lineales del LM, g32 en vision q/k/proj/fc1), INT8 affine g32 en vision v_proj/fc2, BF16 en embeddings y normas |
| Idiomas soportados | no disponible (el autor reporta evaluacion en dominio "multilingual") |
| Licencia | Apache 2.0 + Muse Glimmer Usage Policy |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

La model card de esta conversion no detalla la arquitectura interna del modelo base. Lo que si documenta es el proceso de cuantizacion: los lineales del LM (418 tensores) provienen de `fractional_q4` con grupo 256 y formula `(q+offset)·scale`, reempaquetados a affine 4-bit con grupo 128 repitiendo scale y `offset·scale` x2. En el tower de vision, q/k/proj/fc1 vienen de `int4_affine` g32 con `weight_min` como bias, y v_proj/fc2 de `int8_symmetric` g32 convertidos a affine 8-bit g32 con `q+128` y bias `-128·scale`. Embeddings, normas y el resto se mantienen en BF16.

Los pesos enteros son bit-identicos a los de Meta. Con escalas almacenadas en fp16, el 74% de los pesos dequantizados son bit-exactos frente a Meta en bf16, con diferencia absoluta maxima de 0,00195; con escalas fp32 se alcanza el 100% a costa de mayor tamano. El script `glimmer_int4_to_mlx.py` reproduce la conversion desde los dos repos de Meta. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagen y texto (pipeline `image-text-to-text`), con tower de vision cuantizado incluido.
- Generacion de codigo y salida estructurada JSON (evaluado en el gate del autor).
- Tool calling / function calling: 6/6 en el gate de herramientas del autor.
- Razonamiento agentico multi-paso: 2/2 en el gate agentico.
- Control de esfuerzo de razonamiento mediante el parametro `reasoning_effort` con valores low, medium, high y xhigh (por defecto xhigh).
- Capacidades multilingues parciales (dominio "multilingual" evaluado, sin lista de idiomas publicada).
- Decodificacion especulativa con el drafter `Muse-Glimmer-1.5-30B-assistant` (DFlash2).

## Casos de uso

- Asistente de codigo local en Mac: el modelo genera codigo con KL de 0,023 frente a BF16 y 95,0% de top-1 en el dominio code, con throughput de 63,4 tokens/s usando DFlash2 en M4 Max 64 GB. Adecuado para autocompletado y generacion en IDE sin salida a la nube.
- Generacion de JSON estructurado en pipelines: alcanza 88,8 tokens/s en salida JSON con drafter, lo que lo hace viable para extraccion de campos y respuestas de API en aplicaciones locales.
- Analisis de imagenes y documentos: el tower de vision permite tareas image-text-to-text (descripcion, VQA, extraccion de texto de capturas) con 4/4 en el gate de vision del autor. Requiere aplicar el parche `patch_mlxvlm_glimmer15.py` en mlx-vlm para imagenes no cuadradas.
- Agentes con tool calling: 6/6 en herramientas y 2/2 en tareas agenticas permiten construir flujos multi-paso que invocan funciones externas, con contexto de hasta 131K tokens para mantener el historial de herramientas.
- Atencion al cliente o chat multi-turno: el contexto largo (131K) y el modo conversacional permiten mantener sesiones extensas con historial completo en local, sin coste por token.
- Razonamiento con esfuerzo configurable: el parametro `reasoning_effort` permite ajustar latencia frente a calidad, usando low para respuestas rapidas y xhigh para problemas complejos de matematicas o logica.
- Prototipado e investigacion en Apple Silicon: al cargarse directamente en mlx-vlm y mlx-lm, sirve para experimentar con modelos multimodales de 30B en hardware de consumo sin GPU dedicada.

## Benchmarks y rendimiento

Fidelidad frente a Meta BF16 (KL de vocabulario completo, 2 x 2048 tokens retenidos por dominio):

| Dominio | Esta conversion (QAD) KL / top-1 | RTN 4-bit g64 desde BF16 (18 GB) KL / top-1 |
|---|---:|---:|
| code | 0,023 / 95,0% | 0,027 / 94,7% |
| prose | 0,054 / 91,4% | 0,059 / 90,6% |
| agentic | 0,114 / 92,6% | 0,104 / 93,7% |
| multilingual | 0,104 / 87,5% | 0,082 / 88,2% |
| all | 0,074 | 0,068 |

Gate de calidad del autor (Shiftedx Bench 0.5.1, oMLX + DFlash): 35/37 — tools 6/6, agentic 2/2, vision 4/4, quality 8/10, context 15/15 (hasta 131K). La build RTN obtiene 34/37 (context 14/15).

Velocidad en M4 Max 64 GB, oMLX 0.8.7, 1 peticion, greedy (tokens/s):

| Configuracion | code | prose | agent | JSON |
|---|---:|---:|---:|---:|
| sin draft | 29,6 | 29,6 | 29,6 | 29,6 |
| + DFlash2 drafter | 63,4 | 40,1 | 55,5 | 88,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria pico estimada por el autor: aproximadamente 15,5 GB para el modelo, mas el drafter y la KV cache. El repo pesa 16,5 GB en disco.
- Hardware objetivo: Apple Silicon. Las mediciones se realizaron en un M4 Max con 64 GB de memoria unificada; no se proporcionan datos para otros chips.
- No hay informacion sobre ejecucion en GPUs NVIDIA (A100, H100, RTX 4090) porque el formato es MLX, especifico de Apple Silicon.
- Opciones de despliegue: oMLX >= 0.8.7 (con `model_settings.json` para habilitar DFlash), mlx-vlm y mlx-lm (identificador `muse_glimmer`).
- Throughput medido: 29,6 tokens/s sin drafter y entre 40,1 y 88,8 tokens/s con DFlash2 segun dominio.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Este modelo (Muse-Glimmer 1.5 30B QAD INT4 MLX) | 30B (sin verificar) | hasta 131K | INT4/INT8 affine + BF16 | Apache 2.0 + Usage Policy | Apple Silicon (MLX) |
| Muse-Glimmer-1.5-30B-INT4 (Meta) | 30B | no disponible | QAD INT4 original | Apache 2.0 + Usage Policy | no disponible |
| Muse-Glimmer-30B-MXFP4-Vision-MLX (Shiftedx) | 30B | no disponible | MXFP4 | Apache 2.0 + Usage Policy | Apple Silicon (MLX) |
| Muse-Glimmer-30B-MXFP8-Vision-MLX (Shiftedx) | 30B | no disponible | MXFP8 | Apache 2.0 + Usage Policy | Apple Silicon (MLX) |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias (Llama, Qwen, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada a Meta; el soporte y las garantias dependen de la comunidad.
- Requiere un parche en mlx-vlm (`patch_mlxvlm_glimmer15.py`) para corregir el muestreo de la tabla de posiciones en imagenes no cuadradas, hasta que se integre el PR #52262 de transformers.
- El recuento de parametros de 30B no esta verificado por Hugging Face; no debe inferirse VRAM a partir de el.
- La fidelidad frente a BF16 empeora ligeramente en los dominios agentic (KL 0,114 frente a 0,104 de RTN) y multilingual (0,104 frente a 0,082), donde la build RTN es algo mejor.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de factualidad.
- Lista de idiomas no disponible; el rendimiento multilingue es el dominio con peor top-1 (87,5%).
- Licencia Apache 2.0 con Muse Glimmer Usage Policy adicional: revisar restricciones de uso antes de despliegue comercial.
- El modelo esta vinculado a Apple Silicon (MLX); no es portable directamente a CUDA sin conversion adicional.
- La decodificacion especulativa requiere descargar el drafter `Muse-Glimmer-1.5-30B-assistant` en BF16, que aumenta la memoria pico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo BF16 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter para decodificacion especulativa: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Build MXFP4: https://huggingface.co/Shiftedx/Muse-Glimmer-30B-MXFP4-Vision-MLX
- Build MXFP8: https://huggingface.co/Shiftedx/Muse-Glimmer-30B-MXFP8-Vision-MLX
- PR de transformers mencionado (#52262): no disponible (URL no proporcionada en la informacion)
