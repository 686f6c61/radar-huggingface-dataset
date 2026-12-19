# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-2bit-MLX-Dn8

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-2bit-MLX-Dn8 es una cuantizacion de 2 bits de alta precision (formato oQ2h de oMLX) del modelo Qwen4-35B-A3B de Qwen, modificado con la herramienta Heretic (version 2.1.0, variante ARA) para reducir drásticamente las negativas a responder. Lo publica el usuario Tyne-kor en Hugging Face y esta pensado para ejecutarse en Macs con Apple Silicon mediante la aplicacion oMLX.

El modelo conserva la arquitectura MoE de Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos), el codificador de vision y la cabeza MTP (multi-token prediction) del original. La cuantizacion oQ2h aplica transformadas de Hadamard por capa y una busqueda de flujos de bits trellis en GPU, tile a tile (16x16), para aproximar los pesos originales mucho mejor que un redondeo afino de 2 bits convencional: segun el autor, la divergencia KL frente al modelo original baja de 0,525 (oQe) a 0,206 (oQh), un 61 % menos.

Es relevante porque ocupa solo 27,3 GB en disco (frente a los 35,18 GB del GGUF de 4 bits de la version anterior) y permite ejecutar un modelo MoE multimodal de 35B en memoria unificada de un Mac de gama alta. La contrapartida es que solo funciona en oMLX 0.8.6rc2 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador de vision y cabeza MTP |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2h (trellis 2-bit, formato oQh v2 de oMLX); el repo base ofrece BF16, GGUF 2/4 bits, Basalt NVFP4/MXFP8 y MLX oQ4e |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX oQh v2 con codigos trellis) |

## Arquitectura y entrenamiento

La arquitectura base es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, ampliado con un codificador de vision para entrada imagen-texto y una cabeza MTP para decodificacion especulativa. El modelo parte de los pesos BF16 originales de Qwen y se modifica con Heretic ARA 2.1.0, una tecnica de "abliteracion" que busca ediciones de bajo rango (LoRA) que reduzcan las respuestas de rechazo con la menor deriva posible respecto al modelo original.

En esta version Dn8, la busqueda cubrio 319 ensayos completados en diez estudios y selecciono una edicion de rango LoRA 24 sobre las capas 20 a 38 (19 capas), alterando 31 matrices de pesos (26,2 % menos que la version de diciembre de 2026, que tocaba 42). Se impusieron tres limites separados de divergencia KL (inicio, mitad y final de la respuesta, cada uno por debajo de 0,04) medidos sobre 100 prompts inocuos con el modo de pensamiento desactivado, obteniendo valores medios de 0,029 / 0,022 / 0,023 nats. Las negativas sobre los 100 prompts daninos de Heretic bajaron de 88 a 8. Despues del merge se cuantizo a oQ2h: rotacion Hadamard por capa y busqueda trellis 16x16 en GPU, un proceso que tardo 18 h 56 min en un Mac mini M4 Pro de 64 GB (frente a 35 min del build oQ4e).

## Capacidades

- Generacion de texto y razonamiento en modo pensamiento (etiquetas think) y sin el.
- Entrada multimodal imagen-texto (pipeline image-text-to-text) gracias al codificador de vision conservado.
- Generacion de codigo y matematicas, heredada de Qwen4-35B-A3B.
- Capacidad multilingue limitada a ingles y coreano segun la model card.
- Reduccion sustancial de negativas: 8 de 100 prompts daninos siguen siendo rechazados.
- Decodificacion especulativa mediante la cabeza MTP conservada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el modelo cabe en 27,3 GB de memoria unificada, por lo que un Mac con 32 GB o mas puede ejecutar un MoE multimodal de 35B sin GPU dedicada, usando oMLX 0.8.6rc2 o superior.
- Analisis de imagenes con descripcion y preguntas en ingles o coreano: el codificador de vision permite tareas de image-text-to-text como extraccion de datos de capturas o documentos.
- Generacion de codigo en local para entornos con requisitos de privacidad: al ejecutarse en el propio equipo, el codigo no sale de la maquina.
- Investigacion sobre alineacion y seguridad: la diferencia controlada de KL (0,029 / 0,022 / 0,023) y el recuento de negativas (8/100) lo convierten en un punto de comparacion util frente al Qwen4-35B-A3B original.
- Evaluacion de cuantizacion trellis 2-bit: permite medir en la practica la perdida de calidad de oQ2h frente a oQ4e o BF16 en tareas reales.
- Prototipado de asistentes conversacionales sin filtros de rechazo para dominios creativos o de ficcion, donde las negativas del modelo base interrumpen el flujo.
- Despliegue en entornos con memoria limitada: el tamano de 27,3 GB lo hace viable donde un modelo de 35B en BF16 (70 GB) no cabria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son las metricas internas de Heretic y de la cuantizacion:

| Metrica | Valor |
|---|---|
| Negativas en 100 prompts daninos (Heretic) | 8 / 100 (frente a 88 / 100 del original) |
| KL media inicio / mitad / final de respuesta | 0,029 / 0,022 / 0,023 nats |
| Matrices de pesos modificadas | 31 (LoRA rango 24, capas 20-38) |
| KL de cuantizacion 2-bit (oQe vs oQh, mismo modelo base) | 0,525 vs 0,206 (61 % menor) |
| Tiempo de cuantizacion oQ2h | 18 h 56 min en Mac mini M4 Pro 64 GB |

## Requisitos de hardware

- VRAM/memoria: 27,3 GB en disco; en memoria unificada se necesita al menos ese tamano mas margen para el contexto, por lo que se recomienda un Mac con 32 GB o mas (el autor uso un Mac mini M4 Pro de 64 GB).
- GPU: solo Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra); no es compatible con GPU NVIDIA ni AMD.
- No cabe en GPU de consumo NVIDIA; en Mac, cabe en modelos con 32 GB de memoria unificada o superior.
- Despliegue: exclusivamente oMLX 0.8.6rc2 o superior; mlx-lm, mlx-vlm y otras aplicaciones MLX no pueden cargarlo. Para otras herramientas existe el build MLX de 4 bits (oQ4e) en formato estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Uncensored-2bit-MLX-Dn8 | 35B totales / 3B activos | no disponible | MLX oQ2h, 27,3 GB | Apache 2.0 | Solo oMLX 0.8.6rc2+ |
| Qwen4-35B-A3B-Heretic-Uncensored-4bit-MLX-Dn8 | 35B / 3B | no disponible | MLX oQ4e estandar | Apache 2.0 | Compatible con mlx-lm y mlx-vlm |
| Qwen4-35B-A3B-Heretic-GGUF (2 bits) | 35B / 3B | no disponible | GGUF, 26,43 GB | Apache 2.0 | Para llama.cpp y derivados |
| Qwen4-35B-A3B original | 35B / 3B | no disponible | BF16 | Apache 2.0 | Sin modificacion Heretic |

## Limitaciones y advertencias

- Compatibilidad muy restringida: solo carga en oMLX 0.8.6rc2 o posterior; otras herramientas MLX fallan.
- La cuantizacion a 2 bits, aunque sea trellis, introduce perdida de calidad frente a BF16; la KL de 0,206 corresponde a un modelo base de misma arquitectura, no necesariamente a este checkpoint.
- La reduccion de negativas (abliteracion) puede degradar la seguridad del modelo: 8 de 100 prompts daninos siguen rechazandose, pero el resto se responde, lo que lo hace inadecuado para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El recuento de parametros (35B/3B) procede del nombre del modelo y no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo derivado hereda las obligaciones de atribucion del original.
- La longitud de contexto no se especifica en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-2bit-MLX-Dn8
- Modelo base BF16: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn8
- Build MLX 4 bits: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-MLX-Dn8
- Build GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Build Basalt NVFP4: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic: https://github.com/p-e-w/heretic
- oMLX: https://github.com/jundot/omlx
- Issue de Basalt: https://github.com/jesdga95/basalt/issues/1540
