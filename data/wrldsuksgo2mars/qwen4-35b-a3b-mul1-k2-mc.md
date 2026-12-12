# wrldsuksgo2mars/Qwen4-35B-A3B-MUL1-K2-MC

## Resumen

Qwen4-35B-A3B-MUL1-K2-MC es una cuantizacion multi-core (MC) del modelo Qwen4-35B-A3B, publicada por el usuario wrldsuksgo2mars en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un empaquetado de pesos cuantizados en 2 bits mediante el codebook MUL1 y el motor ExLlamaV3, orientado a reducir el peso en disco y en memoria de un MoE de gran tamano preservando la mayor parte de la calidad del original. El checkpoint base es la revision de Qwen4-35B-A3B con la actualizacion MTP del 7 de diciembre de 2026.

La innovacion principal es el concepto de "multi-core": varias vistas del mismo modelo (original en BF16, k8-compact y k6-compact) comparten los expertos enrutados K2, el router, los embeddings, la tabla PLE, la torre de vision, los tensores recurrentes de DeltaNet, las normas y las hyper-connections. Solo cambia el "core" (las proyecciones de atencion, DeltaNet, MLP de experto compartido y cabeza de vocabulario), lo que permite intercambiar vistas sin duplicar el resto del modelo.

Es relevante porque demuestra una via practica para servir un MoE de ~28.700 millones de parametros reales en un espacio de disco de 40,6 GB con pesos de 2 bits, manteniendo el modulo MTP en BF16 y reutilizando los mismos Hessians y calibracion entre variantes. Aun asi, el soporte de motor para estos paquetes MC esta en desarrollo y la comprobacion del loader no se ha ejecutado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido con gated DeltaNet, atencion, torre de vision y modulo MTP |
| Parametros totales | 28.716.182.163 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (tag "2-bit"), codebook MUL1, variantes K2 en expertos enrutados y K6/K8 en el core; PLE en F8_E4M3 con escala BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (indice original por defecto; indices compactos via cuteafd-mc.json) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE hibrido que combina capas de atencion clasica con capas de gated DeltaNet (estado recurrente lineal), ademas de una torre de vision, una tabla de embedding por capa (PLE) y un modulo MTP (multi-token prediction). La cuantizacion no reentrena el modelo: parte del checkpoint BF16 `Qwen/Qwen4-35B-A3B@c93e56b` y aplica un proceso de cuantizacion post-entrenamiento con ExLlamaV3 y el encoder GPTQModel (LDLQ batched lockstep, byte-identico al encoding por proyeccion).

La calibracion emplea el panel `agentic-quant-panel-v3`, con 1.426 prompts agenticos (1.135.459 tokens), 250 filas estandar (512.000 tokens) y 126 ventanas de contexto largo (250.940 tokens), sumando 1.898.399 tokens. Los Hessians se calculan en FP32 sobre un maximo de 128 filas con suma externa en FP64 y comprobacion de congruencia de Hadamard en FP64. Las activaciones provienen del forward del modelo fuente en BF16, sin reconstruccion cuantizada que alimente capas posteriores; las variantes K6 y K8 reutilizan los mismos Hessians. La recuperacion de rutas mantiene las filas top-8 naturales y, por debajo de 1.024 filas, rellena desde los rangos 9-16 del router sustituyendo la ultima ruta y renormalizando, con observaciones identidad XTX como ultimo recurso (183 proyecciones de experto usaron filas candidatas y 42 necesitaron observaciones identidad). El error NMSE retenido del peor modulo muestreado es 4,65e-02 para K2, 3,53e-04 para K6 y 2,88e-05 para K8.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Qwen4-35B-A3B.
- Razonamiento agentico: la calibracion se hizo sobre prompts agenticos con alto esfuerzo de razonamiento y thinking preservado, lo que sugiere soporte de flujos multi-paso.
- Function calling y esquemas de herramientas: el panel de calibracion incluye esquemas de function-call.
- Codigo y matematicas: el corpus de calibracion incluye codigo fuente real y matematicas resueltas.
- Multilingue: el panel incorpora texto multilingue (idiomas concretos no especificados).
- Contexto largo: se calibraron 126 ventanas de documentos de contexto largo.
- Vision: el paquete conserva la torre de vision del modelo base.
- Modulo MTP: se mantiene en BF16 en todas las vistas, lo que habilita decodificacion multi-token especulativa si el motor la soporta.
- No se documentan capacidades de audio ni de thinking mode explicito mas alla de las etiquetas think del formato nativo.

## Casos de uso

- Despliegue en hardware con VRAM limitada: al ocupar 40,6 GB en disco y usar pesos de 2 bits, permite cargar un MoE de ~28.700 millones de parametros en una sola GPU de 48 GB (A6000, L40S) o en dos GPUs de 24 GB, algo inviable con el BF16 original.
- Evaluacion de tecnicas de cuantizacion: util para investigadores que comparan codebooks (MUL1 frente a MCG o FITQ) y anchos de experto (K2, K3) sobre el mismo corpus y Hessians, ya que los paquetes comparten calibracion.
- Servicio de agentes con function calling: el formato nativo de chat y los esquemas de herramientas calibrados permiten integrarlo en orquestadores de agentes que necesitan razonamiento multi-paso y llamadas a APIs.
- Generacion de codigo en pipelines internos: el corpus de calibracion incluye codigo real, lo que favorece tareas de autocompletado y refactorizacion en entornos con presupuesto de memoria ajustado.
- Procesamiento de documentos largos con vision: la torre de vision y las ventanas de contexto largo calibradas permiten tareas de extraccion y resumen sobre PDFs o imagenes escaneadas.
- Prototipado en estaciones de trabajo: la vista k6-compact (32,17 GiB de payload) reduce aun mas el peso para pruebas en equipos con 32-40 GB de VRAM, a costa de mayor error de cuantizacion.
- Investigacion sobre decodificacion especulativa: el modulo MTP en BF16 permite experimentar con decodificacion multi-token sin degradar la calidad de las predicciones auxiliares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de cuantizacion:

| Metrica | K2 | K6 | K8 |
|---|---|---|---|
| NMSE retenido, peor modulo muestreado | 4,65e-02 | 3,53e-04 | 2,88e-05 |
| Limite de aceptacion | 0,08 | 0,001 | 0,0001 |

## Requisitos de hardware

- VRAM estimada: el payload indexado es de 34,41 GiB (vista original), 32,62 GiB (k8-compact) y 32,17 GiB (k6-compact); a esto hay que sumar el modulo MTP en BF16, la cache KV y el overhead del runtime, por lo que se recomienda al menos 40-48 GB de VRAM para la vista original.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB, A6000 48 GB. En consumer, solo GPUs de 48 GB como la RTX 6000 Ada o configuraciones multi-GPU (2x RTX 4090 de 24 GB) con reparto de capas.
- Cabe en consumer GPU: no de forma comoda en una sola GPU de 24 GB; si en configuraciones de dos GPU o en GPUs profesionales de 48 GB.
- Opciones de despliegue: el paquete esta pensado para el runtime `cuteafd`, con seleccion de vista mediante la variable `CORE_VIEW` (original, k8-compact, k6-compact). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; el soporte de motor para paquetes MC de Qwen4 esta en desarrollo y la comprobacion del loader no se ha ejecutado.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B activos nominales, el coste por token deberia ser bajo en computo, pero la decuantizacion en 2 bits y la ausencia de kernels optimizados verificados impiden dar cifras fiables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MUL1-K2-MC | 28,7B reales (35B-A3B nominal) | no disponible | 2 bits MUL1, multi-core K2/K6/K8 | Apache-2.0 | Hugging Face, runtime cuteafd (soporte en desarrollo) |
| Qwen4-35B-A3B (BF16) | 35B-A3B nominal | no disponible | BF16 | Apache-2.0 | Hugging Face, ecosistema estandar |
| Qwen4-35B-A3B-FP8 | 35B-A3B nominal | no disponible | FP8 | Apache-2.0 | Hugging Face, vLLM/TGI |
| Paquetes MCG K2, FITQ K2 y FITQ K3 del mismo autor | mismos parametros | no disponible | 2-3 bits, otros codebooks | Apache-2.0 | Hugging Face, mismo runtime |

La ventaja frente al BF16 y al FP8 es el menor espacio en disco y VRAM; la desventaja es la dependencia de un runtime poco extendido y la falta de verificacion del loader.

## Limitaciones y advertencias

- Soporte de motor incompleto: la model card indica que el soporte de Qwen4 MC en el motor esta en desarrollo y que la comprobacion del loader no se ha ejecutado, aunque el paquete paso sus pruebas de empaquetado, retenido y golden-decode.
- Dependencia de `cuteafd`: no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita su uso en produccion estandar.
- Perdida de calidad por cuantizacion: el NMSE retenido del peor modulo en K2 es 4,65e-02, muy por encima del de K6 y K8; las tareas sensibles a precision pueden degradarse.
- Riesgo de alucinacion: inherente al modelo base, no cuantificado en la informacion disponible.
- Sesgos: no documentados; dependen del modelo base Qwen4-35B-A3B.
- Idiomas: no se especifican los idiomas soportados ni la cobertura multilingue real.
- Contexto: la longitud de contexto no se declara en la ficha; solo se sabe que se calibraron ventanas de contexto largo.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del runtime `cuteafd`.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-MUL1-K2-MC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base usada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Version FP8 (fuente de la escala PLE): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/96ea0a8503cae69ab63ba4710bce595e50d2998e
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Encoder GPTQModel: https://github.com/tpurtell/GPTQModel/tree/fd7a373bf9cf0daeacc8343240e43b985ee04a90
- Licencia: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-MUL1-K2-MC/blob/main/LICENSE
