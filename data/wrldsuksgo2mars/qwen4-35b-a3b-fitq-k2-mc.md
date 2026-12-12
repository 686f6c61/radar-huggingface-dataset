# wrldsuksgo2mars/Qwen4-35B-A3B-FITQ-K2-MC

## Resumen

Qwen4-35B-A3B-FITQ-K2-MC es una cuantizacion de 2 bits del modelo Qwen4-35B-A3B, publicada por el usuario wrldsuksgo2mars. Se trata de un empaquetado "multi-core" (MC) que ofrece tres vistas del mismo checkpoint (original en BF16, k8-compact y k6-compact) compartiendo los expertos enrutados K2, el router, los embeddings, la torre de vision y los tensores recurrentes de DeltaNet. El objetivo es reducir el peso en disco y en memoria de un modelo MoE de gran tamano manteniendo una calidad verificada mediante NMSE sobre un conjunto de validacion reservado.

El modelo base, Qwen4-35B-A3B, es un Mixture-of-Experts de Qwen con arquitectura hibrida que combina atencion, capas recurrentes gated DeltaNet y un modulo MTP (multi-token prediction). La cuantizacion emplea el codebook FITQ (formato de Morrowmake/fitq) con escalas de fila en FP16 y codigos de 2 bits para los expertos enrutados, mientras que el nucleo (proyecciones de atencion, DeltaNet, MLP de experto compartido y cabeza de vocabulario) se ofrece en tres variantes de precision.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion agresiva (2 bits) sobre un MoE moderno con validacion cuantitativa explicita; por otro, advierte de que el motor de inferencia aun no soporta completamente estos paquetes MC, por lo que no es un artefacto listo para produccion. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts hibrida (atencion + gated DeltaNet recurrente + MTP), empaquetado multi-core con codebook FITQ |
| Parametros totales | 28.747.639.443 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (FITQ K2 para expertos enrutados); nucleo en BF16 original, K8 o K6; tabla PLE en F8_E4M3 con escala BF16 |
| Idiomas soportados | no disponible (la calibracion incluye texto multilingue, pero no se enumeran idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout MC propietario de cuteafd; requiere motor con decodificacion FITQ) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion con capas recurrentes gated DeltaNet (con proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj`, y tensores `in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`), un router de expertos y un MLP de experto compartido, ademas de una torre de vision y un modulo MTP. El empaquetado MC mantiene en BF16 los expertos enrutados K2, el router, el gate del experto compartido, los embeddings, la tabla PLE, la torre de vision, los tensores recurrentes DeltaNet, las normas y las hyper-connections; el modulo MTP permanece en BF16 en todas las vistas.

La cuantizacion se realizo con el encoder GPTQModel (commit fd7a373) usando LDLQ batched lockstep, con busqueda de semilla 787 y sigma_reg 0.025. La calibracion totalizo 1.898.399 tokens: 1.426 prompts agenticos (1.135.459 tokens), 250 filas estandar (512.000 tokens) y 126 ventanas de contexto largo (250.940 tokens). Las activaciones BF16 originales alimentaron las matrices de Hessian de cada capa (productos FP32 sobre hasta 128 filas, suma externa FP64). El codebook FITQ usa una escala de fila FP16 por caracteristica de salida (`fitq_srow`), lado 1 y beam keep 1024. Los errores NMSE en el split reservado fueron 4,82e-02 para K2 (limite 0,08), 3,39e-04 para K6 y 7,58e-05 para K8. El paquete incluye `reply-ref-00001-of-00001.safetensors` con la media por capa y experto de la entrada natural a la proyeccion down en FP32.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM de proposito general; la cuantizacion preserva las capacidades del original segun la validacion NMSE.
- Codigo y matematicas: la calibracion incluye codigo fuente real y matematicas resueltas, lo que sugiere soporte para estas tareas.
- Tool calling / function calling: la calibracion incluye esquemas de llamada a funciones y prompts agenticos, indicando soporte para function calling.
- Razonamiento agentico multi-paso: los prompts de calibracion se renderizaron con "high reasoning effort" y etiquetas think preservadas.
- Capacidades multilingues: la calibracion incluye texto multilingue, aunque no se especifican los idiomas.
- Vision: el paquete incluye torre de vision en BF16, por lo que el modelo base soporta entrada de imagenes.
- Contexto largo: la calibracion incluye 126 ventanas de contexto largo, lo que sugiere capacidad de manejar documentos extensos.
- Modulo MTP: soporte de multi-token prediction en BF16 para decodificacion especulativa.

## Casos de uso

- Despliegue en hardware con VRAM limitada: la vista k6-compact reduce el payload indexado a 32,23 GiB, permitiendo ejecutar un MoE de ~28,7B parametros en GPUs de 48 GB con cuantizacion de 2 bits, siempre que el motor soporte FITQ.
- Investigacion en cuantizacion extrema: el paquete incluye `per-module-errors.csv` con error de entrenamiento, bits efectivos por peso y conteos de recuperacion enrutada, util para estudiar el impacto de 2 bits en MoE.
- Evaluacion de tecnicas multi-core: las tres vistas (original, k8, k6) comparten calibracion y Hessians, lo que permite comparar el efecto de la precision del nucleo de forma controlada.
- Atencion al cliente con contexto largo: si el modelo base soporta ventanas extensas (se calibraron ventanas de contexto largo), podria gestionar conversaciones multi-turno con historial amplio, aunque la longitud exacta no esta documentada.
- Generacion de codigo asistida: la calibracion con codigo fuente real y esquemas de function calling sugiere utilidad en pipelines de CI/CD y asistentes de programacion, sujeto a validacion en el motor.
- Razonamiento agentico: los prompts de calibracion con etiquetas think y alto esfuerzo de razonamiento apuntan a uso en agentes que planifican multiples pasos, condicionado al soporte del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa es el NMSE en el split reservado:

| Vista | NMSE peor modulo muestreado | Limite |
|---|---:|---:|
| K2 (expertos enrutados) | 4,82e-02 | 0,08 |
| K6 (nucleo) | 3,39e-04 | 0,001 |
| K8 (nucleo) | 7,58e-05 | 0,0001 |

## Requisitos de hardware

- VRAM estimada: el payload indexado de la vista original es 34,47 GiB, k8-compact 32,68 GiB y k6-compact 32,23 GiB. A esto hay que sumar el modulo MTP en BF16, la tabla PLE y overhead del runtime, por lo que se recomienda al menos 48 GB de VRAM.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs profesionales con >=48 GB. No se indica compatibilidad con RTX 4090 (24 GB), que seria insuficiente para el payload completo.
- Cabe en consumer GPU: no, segun los tamanos indicados; se requeriria offloading a CPU o particionado.
- Opciones de despliegue: el paquete usa la libreria `cuteafd` y requiere un motor con decodificacion FITQ (`exl3-codebook-fitq`). El autor indica que el soporte de motores para paquetes MC de Qwen4 "se esta anadiendo" y que la comprobacion del loader del motor "aun no se ha ejecutado". No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-K2-MC | 28,7B (safetensors) | no disponible | 2 bits FITQ + nucleo BF16/K6/K8 | Apache-2.0 | Hugging Face, motor no validado |
| Qwen4-35B-A3B (base) | ~35B (nominal) | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 | ~35B (nominal) | no disponible | FP8 | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El motor de inferencia aun no soporta completamente los paquetes MC de Qwen4: el autor confirma que la comprobacion del loader no se ha ejecutado, por lo que el artefacto no es apto para produccion sin validacion previa.
- La cuantizacion a 2 bits de los expertos enrutados introduce error (NMSE 4,82e-02 en el peor modulo), que puede degradar tareas sensibles a precision.
- El formato de pesos es propietario (layout MC de cuteafd) y no es compatible con contenedores estandar como GGUF o safetensors convencionales.
- La tabla PLE se tomo de la release FP8 oficial (escala 0,005126953125), no del BF16 original, lo que introduce una dependencia externa.
- No se enumeran idiomas soportados ni longitud de contexto, lo que impide garantizar cobertura linguistica o ventanas concretas.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; aplican los del modelo base Qwen4-35B-A3B.
- La licencia Apache-2.0 permite uso comercial, pero el uso en produccion requiere que el motor FITQ este validado y que se verifiquen las condiciones de la licencia del modelo base.
- El repositorio registra 0 descargas y 0 likes, y fue creado el 2026-12-12, por lo que carece de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ-K2-MC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 del base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Encoder GPTQModel: https://github.com/tpurtell/GPTQModel
