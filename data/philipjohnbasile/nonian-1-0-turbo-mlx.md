# philipjohnbasile/Nonian-1.0-Turbo-MLX

## Resumen

Nonian 1.0 Turbo (MLX) es una redistribucion cuantizada del modelo Qwen4-35B-A3B de Alibaba Cloud, publicada por Wisp Science Lab (autor de Hugging Face: philipjohnbasile). No se trata de un modelo entrenado desde cero: es un proceso de recuantizacion a `Fast-MixQ 4/4/4` sobre los pesos originales, con la cabeza de salida (`lm_head`) podada a 129.657 filas en ingles y codigo (denominado Fovea-EN). El objetivo declarado es reducir el coste de inferencia en Apple Silicon manteniendo la precision del modelo base.

El modelo base es un MoE (mixture of experts) de Qwen con 35B parametros nominales y 3B activos por token, aunque los safetensors reales del repositorio suman 55.721.629.587 parametros totales, lo que sugiere que el conteo incluye componentes adicionales o discrepancias entre la nomenclatura comercial y el peso real de los tensores. El repositorio ocupa 34,6 GB en nueve shards de safetensors.

Su relevancia practica es acotada pero concreta: demuestra una via para servir un MoE grande en hardware de consumo Apple (M5 Max con 128 GB) mediante cuantizacion mixta y decodificacion especulativa con un modelo draft separado. Requiere un runtime propio (incluido en el repositorio Nonian-1.0) porque `mlx-lm` estandar no interpreta correctamente la cabeza podada junto con su mapa de IDs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) |
| Parametros totales | 55.721.629.587 (segun safetensors del repo) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Fast-MixQ 4/4/4 (recuantizacion mixta desde MixQ 4/6/8); 8-bit declarado en tags |
| Idiomas soportados | Ingles (y codigo); otras lenguas via Nonian-1.0-Studio-MLX |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), 9 shards, 34,6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen4-35B-A3B: un transformer con capas de mezcla de expertos, 35B parametros nominales y aproximadamente 3B activos por token, lo que permite un coste de computo por token mucho menor que un denso equivalente. Sobre esa base, Wisp Science Lab aplica una recuantizacion en dos fases: primero MixQ con precisiones 4/6/8 bits por capa y despues Fast-MixQ 4/4/4, es decir, 4 bits uniformes. Ademas, la `lm_head` se restringe a 129.657 filas de vocabulario en ingles y codigo mas 7 filas de padding, lo que reduce el coste de la proyeccion final.

No hay reentrenamiento de los pesos base ni datos de entrenamiento propios: la model card indica explicitamente que los pesos base no se reentrenan. La innovacion tecnica esta en el serving: se combina la cabeza podada con un modelo draft separado (Nonian-1.0-DFlash2-4bit) para decodificacion especulativa, y se exige un runtime propio (Nonian-1.0) que lee de forma conjunta la cabeza podada y su mapa de IDs. Usar `mlx-lm` sin ese runtime produce salidas incorrectas porque los numeros de fila compactos se interpretan como IDs de token ordinarios.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Generacion de codigo, con enfasis declarado en tareas de programacion (tag `coding`).
- Razonamiento con controles de extension de razonamiento gestionados por el runtime (la model card menciona que el runtime puede extender el razonamiento mas alla del limite solicitado).
- Decodificacion especulativa mediante modelo draft, que acelera la generacion.
- Capacidad multilingue limitada: solo ingles en esta build; el autor remite a Nonian-1.0-Studio-MLX para otros idiomas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo thinking con etiquetas think: no confirmado en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el modelo puede autocompletar y generar funciones en un Mac con Apple Silicon, aprovechando la cuantizacion a 4 bits y la decodificacion especulativa para reducir latencia frente al modelo base en 4 bits.
- Prototipado de agentes de codigo en estacion de trabajo: al ejecutarse enteramente en local con MLX, permite iterar sobre pipelines de generacion de codigo sin coste de API ni envio de datos a terceros.
- Evaluacion comparativa de tecnicas de cuantizacion: util para investigadores que quieran reproducir el estudio WSL-TR-2026-01 sobre el impacto de Fast-MixQ 4/4/4 y la poda de cabeza en precision y velocidad.
- Servicio de chat en ingles para uso interno: el modelo puede atender conversaciones multi-turno en ingles en un entorno controlado, siempre que se acepte la perdida de cobertura de vocabulario fuera de ingles y codigo.
- Generacion aumentada por recuperacion (RAG) en ingles: integrable en pipelines que inyecten contexto en el prompt, con la salvedad de que la ventana de contexto no esta documentada en la informacion disponible.
- Banco de pruebas de decodificacion especulativa: el par Turbo + DFlash2 sirve como caso de estudio para medir aceleraciones de 3,15x a 5,13x en tiempo por respuesta correcta reportadas por el autor en un M5 Max.

## Benchmarks y rendimiento

Los datos disponibles son autoinformados por el autor, en seis suites pareadas de 1.720 items por sistema, sobre un unico Apple M5 Max de 128 GB, y no han sido replicados de forma independiente. La comparacion es contra Qwen4-35B-A3B en 4 bits con configuracion de serving estandar.

| Metrica | Nonian 1.0 Turbo | Qwen4-35B-A3B 4-bit (stock) |
|---|---|---|
| Tiempo por respuesta correcta | 3,15x a 5,13x menor | referencia |
| Suites con mayor precision | 5 de 6 | 1 de 6 |
| Limite de generacion alcanzado | 8/1.720 | 151/1.720 |
| Tokens de salida solicitados | 2.048 | 12.288 |
| IFEval con restricciones de idioma | 9/31 | 24/31 |

Advertencias del propio autor: gran parte de la diferencia de precision se debe a que el modelo stock agota su limite de generacion; en los items que stock completo, ninguna suite muestra diferencia estadisticamente significativa. Los sistemas difieren en cuantizacion, stack de serving y controles de razonamiento, y el autor no reclama mejores pesos. No se publican cifras de MMLU, HumanEval o GSM8K desagregadas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o mas; RSS estable observado de 21,4 a 23,2 GiB y carga en frio de aproximadamente 33 a 34 GiB.
- Hardware medido: unicamente Apple M5 Max con 128 GB; no hay mediciones en otros chips.
- Sistema operativo: macOS 15 o posterior, con Python 3.12 y `mlx 0.32.5`.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este formato; el modelo es exclusivamente MLX.
- Despliegue: runtime propio `nonian_cli.py mlx-serve` del repositorio Nonian-1.0, que escucha en `127.0.0.1:8097`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Dependencias: `mlx-lm` en el commit `0d4d3d04f8ab7ce4a51e7209e8615755a48ba94d`, `mlx-vlm` desde `Neywa-Labs/mlx-vlm`, `transformers 5.25.1`, `tokenizers 0.23.3`, `numpy 2.3.5` y `safetensors 0.8.0`. No se distribuye lock file.
- Modelo draft adicional necesario: Nonian-1.0-DFlash2-4bit, descargado por separado.
- Latencia y throughput: solo se reporta la mejora relativa de 3,15x a 5,13x en tiempo por respuesta correcta; no hay cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Nonian 1.0 Turbo (MLX) | 55,7B totales, 3B activos | no disponible | Apache-2.0 | MLX, Apple Silicon | Recuantizado 4/4/4, cabeza podada a ingles/codigo, requiere runtime propio |
| Qwen4-35B-A3B (stock 4-bit) | 35B nominales, 3B activos | no disponible | Apache-2.0 | MLX u otros segun distribucion | Modelo base; referencia de la comparacion del autor |
| Nonian-1.0-Studio-MLX | no disponible | no disponible | Apache-2.0 | MLX, Apple Silicon | Variante multilingue de la misma familia |
| Nonian-1.0-DFlash2-4bit | no disponible | no disponible | Apache-2.0 | MLX, Apple Silicon | Modelo draft para decodificacion especulativa |

No hay datos publicados que permitan comparar este modelo con alternativas de otros ecosistemas (por ejemplo, densos de 30-40B en GGUF) en igualdad de condiciones de hardware.

## Limitaciones y advertencias

- Dependencia estricta de un runtime propietario del autor: `mlx-lm` estandar produce salidas incorrectas con esta cabeza podada.
- Vocabulario restringido a ingles y codigo (129.657 filas); el rendimiento en otros idiomas cae drasticamente (9/31 frente a 24/31 en IFEval con restricciones de idioma).
- Solo medido en un Apple M5 Max de 128 GB; el comportamiento en otros chips Apple es desconocido.
- Benchmarks autoinformados y no replicados, con diferencias de configuracion entre sistemas que el propio autor reconoce como factor confusor.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser una recuantizacion a 4 bits, cabe esperar degradacion adicional frente al modelo base en tareas sensibles a precision.
- Sesgos: no documentados en la model card; heredados del modelo base Qwen4-35B-A3B.
- Longitud de contexto no documentada, lo que dificulta planificar cargas con prompts largos.
- Sin lock file de dependencias, lo que complica la reproducibilidad en produccion.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse los avisos de modificacion (seccion 4(b)) y los third-party notices del repositorio.
- Sin descargas ni likes en el momento de la consulta, y creado y actualizado el mismo dia: madurez y soporte comunitario practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Nonian-1.0-Turbo-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime y model card principal: https://huggingface.co/philipjohnbasile/Nonian-1.0
- Modelo draft: https://huggingface.co/philipjohnbasile/Nonian-1.0-DFlash2-4bit
- Variante multilingue: https://huggingface.co/philipjohnbasile/Nonian-1.0-Studio-MLX
- Informe tecnico WSL-TR-2026-01: https://wisp.science/research/wsl-tr-2026-01/
- Wisp Science Lab: https://wisp.science/
