# unreal36/Apex-Qwen4-35B-A3B-MLX

## Resumen

Apex-Qwen4-35B-A3B-MLX es la version cuantizada en formato MLX del modelo Apex-Qwen4-35B-A3B, desarrollado por Karl (usuario unreal36 en Hugging Face). Se trata de una arquitectura MoE (Mixture of Experts) de 35.000 millones de parametros totales y 3.000 millones de parametros activos, con capacidades de vision-lenguaje y razonamiento, disenada para ejecutarse en Apple Silicon (Mac con chips de la serie M).

El repositorio publica dos variantes: una cuantizacion de 4 bits a 4,594 bits por peso (30 GB) y otra de 8 bits a 8,560 bits por peso (56 GB), ambas convertidas mediante la libreria mlx-vlm conservando los pesos nativos de vision de Qwen4VL. El modelo base esta etiquetado con los terminos qwen4, moe, vision-language y reasoning, y su model card cita resultados de referencia como GPQA Diamond (79,80 %), ScreenSpot GUI Vision (73,75 %) o una ventana de contexto de 128K con rendimiento del 100 % en NIAH.

Resulta relevante porque permite ejecutar localmente un modelo MoE multimodal de 35B en hardware Apple Silicon con cuantizaciones de 4 y 8 bits, manteniendo la torre de vision intacta, algo poco frecuente en cuantizaciones comunitarias de modelos MoE de esta escala. La licencia Apache 2.0 facilita el uso comercial y la redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), convertida a formato MLX; incluye torre de vision Qwen4VL |
| Parametros totales | 35B (35.000 millones, segun nombre del modelo) |
| Parametros activos | 3B (3.000 millones, segun nombre del modelo) |
| Longitud de contexto | 128K (cita "128K NIAH: 100%") |
| Tipos de cuantizacion | 4-bit (4,594 bpw) y 8-bit (8,560 bpw) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 92,0 GB de repositorio por las dos variantes |
| Libreria | mlx / mlx-vlm |
| Modelo base | unreal36/Apex-Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 35B de parametros totales y 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. El repositorio MLX corresponde a una conversion cuantizada del modelo base Apex-Qwen4-35B-A3B, realizada con mlx-vlm, conservando los pesos nativos de la torre de vision Qwen4VL. Las dos variantes disponibles son 4-bit a 4,594 bpw (30 GB) y 8-bit a 8,560 bpw (56 GB).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o un modo de razonamiento extendido. Tampoco se detalla si hubo decodificacion especulativa u otras optimizaciones de inferencia embebidas. La cuantizacion MLX aplica cuantizacion lineal por bloques (el parametro bpw indica bits por peso efectivos) y mantiene la torre de vision intacta en ambos formatos.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Razonamiento matematico avanzado (referencia AIME 2025: 56,67 %).
- Generacion de codigo, con apoyo a patrones de programacion dinamica, regex y algoritmos (MBPP+: 78,57 %).
- Vision-lenguaje: procesamiento de imagenes y captura de pantalla con la torre Qwen4VL (ScreenSpot GUI Vision: 73,75 %).
- Comprension de contexto largo hasta 128K tokens (NIAH 100 %).
- Capacidad de razonamiento de multiples pasos (etiquetada como reasoning).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Capacidades multilingues: el tag de idioma es solo en, por lo que no se garantiza soporte fuera del ingles.
- Capacidad de agente de interfaz grafica: detectada en la referencia ScreenSpot (grounding y click de elementos GUI).

## Casos de uso

- Automatizacion de interfaces graficas en Mac: el modelo puede analizar capturas de pantalla con Qwen4VL y localizar botones o campos (ScreenSpot: 73,75 %) para construir agentes GUI locales en Apple Silicon.
- Asistente de programacion en local: gracias a la arquitectura MoE 35B/3B activos y al soporte de regex/algoritmos, se puede usar en editores de codigo para generacion y depuracion en estaciones de trabajo Mac sin enviar codigo a la nube.
- Razonamiento matematico asistido: la referencia de AIME 2025 (56,67 %) y MATH-500 (68,00 %) lo hacen apto para tutoria o validacion en dominios cuantitativos, siempre con verificacion humana.
- Analisis de documentos largos en ingles: la ventana de 128K con 100 % en NIAH permite resumir informes, analisis de contratos o tickets extensos en un Mac Studio de memoria unificada de 48-64 GB.
- Prototipado multimodal en investigacion: la conservacion de la torre de vision Qwen4VL y el formato MLX permiten a investigadores experimentar con prompts visuales en local sin dependencias cloud.
- Agente de escritorio con vision (RPA moderno): integracion de capturas y acciones en un flujo de automatizacion sobre macOS, aprovisionando 30 GB o 56 GB de memoria unificada segun la precision requerida.
- Generacion de codigo en pipelines internos (CI local): las dos variantes publicadas podrian invocarse mediante scripts Python sobre mlx-vlm para revisiones de codigo, siempre que el entorno de ejecucion sea Apple Silicon.

## Benchmarks y rendimiento

Los resultados citados provienen de la model card y remiten al repositorio principal `unreal36/Apex-Qwen4-35B-A3B`. No se indica el harness ni el conjunto de referencia exacto contra el que se calculan las variaciones.

| Benchmark | Resultado | Diferencia indicada |
|---|---:|---:|
| GPQA Diamond | 79,80 % | +5,56 % |
| ScreenSpot GUI Vision | 73,75 % | +18,75 % |
| AIME 2025 | 56,67 % | +6,67 % |
| MBPP+ | 78,57 % | +1,85 % |
| MATH-500 | 68,00 % | +1,60 % |
| MMLU-Pro | 79,93 % | +0,68 % |
| 128K NIAH | 100 % | no indicado |

No se han publicado resultados especificos para la variante MLX cuantizada en la informacion disponible; el autor remite al repositorio del modelo base BF16. No se especifica la comparativa de referencia ("+X %" frente a que modelo) ni los hiperparametros de evaluacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 30 GB para 4-bit (4,594 bpw) y 56 GB para 8-bit (8,560 bpw), segun el propio repo.
- Mac recomendados: 4-bit en Mac Studio o MacBook Pro con 48-64 GB de memoria unificada; 8-bit en Mac Studio o MacBook Pro con 96-192 GB.
- No cabe en GPU consumer con 24 GB (RTX 4090, RTX 3090) en estas cuantizaciones: 4-bit requiriria al menos ~30 GB de VRAM. Para ese hardware habria que recurrir a la version GGUF de menor precision del repo hermano.
- Despliegue: mlx-vlm (recomendado por el autor, con ejemplo `python -m mlx_vlm.generate`), huggingface-cli para descarga selectiva por subcarpeta (`--include "4bit/*"` o `"8bit/*"`).
- Otras variantes del modelo base: FP8 para vLLM/SGLang, GGUF para llama.cpp/Ollama/LM Studio, BF16 y `.basalt` para Blackwell (repositorios enlazados en la seccion de enlaces).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han aportado comparativas detalladas con modelos como Qwen2.5-VL, Mixtral o DeepSeek-V2 en la informacion disponible. Se indica lo siguiente a partir de los datos publicos:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad MLX |
|---|---|---|---|---|
| Apex-Qwen4-35B-A3B-MLX (este) | MoE 35B / 3B activos | 128K | Apache 2.0 | Si (4-bit y 8-bit) |
| Apex-Qwen4-35B-A3B (BF16 base) | MoE 35B / 3B activos | 128K | Apache 2.0 | No (BF16) |
| Apex-Qwen4-35B-A3B-GGUF | MoE 35B / 3B activos | 128K | Apache 2.0 | No (GGUF) |
| Apex-Qwen4-35B-A3B-FP8 | MoE 35B / 3B activos | 128K | Apache 2.0 | No (FP8) |
| Apex-Qwen4-35B-A3B-Abliterated | MoE 35B / 3B activos | 128K | Apache 2.0 | No indicado |

Comparativa con modelos de otras familias: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El tag de idioma es solo `en`; el soporte en castellano u otros idiomas no esta garantizado.
- Modelo publicado por un autor comunitario (`unreal36`) con 0 descargas y 1 like: no hay evidencia publica de validacion independiente mas alla de los benchmarks del autor.
- Los incrementos porcentuales de los benchmarks ("+5,56 %", "+18,75 %", etc.) no especifican el modelo de referencia ni el harness, por lo que deben interpretarse con cautela.
- El modelo es una cuantizacion de otro modelo; las prestaciones numericas del repo base (BF16) no son directamente extrapolables a 4-bit u 8-bit.
- Sesgos: no se detalla la composicion del dataset ni filtros, por lo que se recomienda auditar antes de uso en produccion con colectivos sensibles.
- Riesgo de alucinacion tipico de los modelos MoE de razonamiento: aplicar verificacion en codigo y matematicas en produccion.
- Uso comercial permitido por Apache 2.0, pero el modelo base podria tener condiciones adicionales derivadas de Qwen4VL; revisar las licencias del modelo base antes de distribuir.
- `lang: en` y `pipeline: no disponible`: no clasificado por la libreria como tarea especifica; el consumidor debe fijar la configuracion via mlx-vlm.
- Requisitos de memoria altos (30-56 GB): inviable en MacBook Air o configuraciones basicas de memoria unificada.
- No hay informacion sobre modo de razonamiento extendido, etiquetas `think` o tool calling en el repositorio MLX, aunque el tag `reasoning` aparezca en el modelo base.

## Enlaces

- Repositorio principal (MLX): https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-MLX
- Modelo base (BF16 + benchmarks completos): https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B
- Version FP8 (vLLM / SGLang): https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-FP8
- Version GGUF (llama.cpp / Ollama / LM Studio): https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-GGUF
- Variante Abliterated: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-Abliterated
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
