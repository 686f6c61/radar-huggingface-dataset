# oneiron-dev/Qwen3.5-4B-DFlash2-GGUF

## Resumen

Qwen3.5-4B-DFlash2-GGUF es un modelo borrador (draft model) para decodificación especulativa, derivado de Qwen/Qwen3.5-4B y publicado por el usuario oneiron-dev. No es un modelo de chat autonomo: se carga junto al modelo objetivo Qwen3.5-4B en llama.cpp para acelerar la generacion mediante el tipo de especulacion `draft-dflash2`. Su funcion es proponer tokens que el modelo grande verifica, reduciendo el coste por token generado.

Tecnicamente es una variante DFlash2 con seis capas de ventana deslizante (SWA) de 2048 tokens, `block_size=8` y ocho taps sobre el objetivo, cuantizada a GGUF y con recorte de vocabulario mediante cabezas `d2t` reducidas (65K, 98K y 131K tokens). El autor reporta en MT-Bench (80 prompts, greedy, RTX 4090) hasta 499,10 tok/s con la variante `Q4_K_M + d2t-98K`, lo que supone 2,150x sobre el modelo objetivo sin especulacion.

Su relevancia practica es directa: permite duplicar el throughput de Qwen3.5-4B en hardware de consumo (RTX 4090) sin parchear llama.cpp ni modificar el cliente, con una sobrecarga de VRAM de aproximadamente 1460 MiB sobre el objetivo. La licencia Apache 2.0 facilita su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 draft (transformer con 6 capas SWA de ventana 2048, `block_size=8`, 8 target taps) |
| Parametros totales | 1.117.680.128 (segun safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 2048 tokens por capa (configuracion del borrador) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0-mix, Q4_0_D2; cabezas `d2t` en Q4_0 (65K/98K/131K) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de tipo DFlash2, no un modelo generativo completo. Su cuerpo emplea seis capas con atencion de ventana deslizante de 2048 tokens y genera propuestas en bloques de 8 tokens (`block_size=8`), con ocho taps sobre el modelo objetivo para alinear las predicciones. La variante incorpora recorte de vocabulario (`VocaTrim`) mediante cabezas `d2t` reducidas a 65K, 98K o 131K tokens, lo que disminuye el coste de la capa de salida.

La conversion a GGUF se realizo con el `convert_hf_to_gguf.py` upstream desde SpaceB-Lab/Qwen3.5-4B-DFlash2, preservando la metadata del tokenizer del objetivo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO. La innovacion destacable es la integracion nativa con llama.cpp mediante `--spec-type draft-dflash2`, sin necesidad de parches en el motor ni cambios en el cliente.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3.5-4B en llama.cpp.
- Verificacion por el modelo objetivo: el borrador propone y el objetivo acepta o rechaza, manteniendo la distribucion del modelo grande.
- Modo greedy y muestreo probabilistico (`--spec-draft-sampling probabilistic`) para decodificacion no determinista.
- Aceleracion especialmente marcada en tareas de matemáticas, extraccion y codigo (hasta 2,680x, 2,578x y 2,363x respectivamente en el benchmark del autor).
- Compatibilidad con servidor `llama-server` y endpoints compatibles (`endpoints_compatible`).
- Soporte de cache KV cuantizada (`q8_0`) junto al objetivo.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.
- No es un modelo de chat: no debe usarse de forma autonoma para generar respuestas.

## Casos de uso

- Aceleracion de inferencia en produccion: cargar el borrador junto a `Qwen3.5-4B-Q4_K_M.gguf` con `-md` y `--spec-type draft-dflash2` para duplicar el throughput en servidores con GPU consumer, manteniendo la calidad del objetivo.
- Servicio de chat de baja latencia: con 499 tok/s en RTX 4090, el modelo permite atender conversaciones multi-turno con tiempos de primera respuesta reducidos, usando el objetivo como generador real.
- Generacion de codigo asistida: la categoria coding alcanza 548,92 tok/s (2,363x), adecuada para autocompletado en IDE o pipelines de CI/CD donde el coste por token es critico.
- Extraccion de datos estructurados: la categoria extraction logra 598,58 tok/s (2,578x), util para procesar lotes de documentos y devolver JSON validado por el objetivo.
- Razonamiento matematico por lotes: la categoria math llega a 621,92 tok/s (2,680x), apropiada para evaluaciones masivas o generacion de soluciones paso a paso.
- Despliegue en estaciones de trabajo con una sola GPU: con 4750 MiB de VRAM pico (objetivo + borrador + KV q8_0), cabe en tarjetas de 8 GB o superiores.
- Experimentacion en investigacion: comparar variantes de cuantizacion y recorte de vocabulario (`d2t` 65K/98K/131K) para estudiar el equilibrio entre tasa de aceptacion y velocidad.

## Benchmarks y rendimiento

Resultados del autor en MT-Bench (80 prompts, greedy, RTX 4090, llama.cpp upstream, cache KV q8_0):

| Arm | tok/s ponderado | vs Plain | Longitud aceptada | VRAM pico (MiB) |
|---|---:|---:|---:|---:|
| Plain target (dos ejecuciones) | 232,19 | baseline | — | — |
| ngram-mod | 232,30 | 1,000x | — | — |
| DFlash v1 Q4_K_M | 466,98 | 2,011x | 4,27 | — |
| DFlash2 Q8_0 (vocab completo) | 461,75 | 1,989x | 3,96 | 4782 |
| DFlash2 Q4_K_M (vocab completo) | 477,93 | 2,058x | 3,94 | 4422 |
| DFlash2 Q4_0-mix (vocab completo) | 476,78 | 2,053x | 3,94 | 4480 |
| DFlash2 Q4_0_D2 (vocab completo) | 476,48 | 2,052x | 3,95 | 4612 |
| DFlash2 Q4_0_D2 + d2t-65K | 486,74 | 2,096x | 3,81 | 4830 |
| DFlash2 Q4_0_D2 + d2t-98K | 496,46 | 2,138x | 3,92 | 4938 |
| DFlash2 Q4_0_D2 + d2t-131K | 493,42 | 2,125x | 3,92 | 5048 |
| DFlash2 Q4_K_M + d2t-98K | 499,10 | 2,150x | 3,92 | 4750 |
| DFlash2 Q4_0-mix + d2t-98K | 498,94 | 2,149x | 3,92 | 4808 |

Desglose por categoria para `Q4_K_M + d2t-98K`:

| Categoria | tok/s ponderado | vs Plain | Longitud aceptada |
|---|---:|---:|---:|
| coding | 548,92 | 2,363x | 4,35 |
| extraction | 598,58 | 2,578x | 4,80 |
| humanities | 390,98 | 1,684x | 3,00 |
| math | 621,92 | 2,680x | 5,01 |
| reasoning | 516,52 | 2,226x | 4,06 |
| roleplay | 461,38 | 1,986x | 3,60 |
| stem | 440,03 | 1,894x | 3,42 |
| writing | 516,85 | 2,228x | 4,10 |

Muestreo no greedy (T=1,0, top_p=0,95, top_k=20, 16 prompts): objetivo plano 231,59 tok/s; borrador greedy 480,60 tok/s (2,075x, 3,77 aceptados); borrador probabilistico 437,07 tok/s (1,887x, 3,40 aceptados). No se reportan divergencias greedy de margen amplio en ninguna variante.

## Requisitos de hardware

- VRAM pico con objetivo `Qwen3.5-4B-Q4_K_M` + borrador ganador + KV `q8_0`: 4750 MiB.
- Objetivo solo: 3290 MiB; sobrecarga del borrador: 1460 MiB.
- GPU de referencia del benchmark: RTX 4090. Cabe en tarjetas consumer de 8 GB o mas con margen para el objetivo y el borrador.
- GPU profesionales (A100, H100) no evaluadas en la informacion disponible, aunque el cuello de botella es el ancho de banda de memoria y el rendimiento escalara con el hardware.
- Despliegue mediante `llama-server` de llama.cpp con `--spec-type draft-dflash2`, `-ngl 99 -ngld 99`, `-fa on` y cache KV `q8_0`.
- Tamano de los ficheros GGUF: entre 607 MB (Q4_K_M + d2t-98K) y 853 MB (Q4_0_D2 + d2t-131K).
- Profundidad de borrador recomendada: `--spec-draft-n-max 7`, seleccionada sobre un conjunto de desarrollo sintetico de 8 prompts.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (tok/s) | Licencia |
|---|---|---:|---|---:|---|
| Qwen3.5-4B-DFlash2-GGUF (este) | draft DFlash2 | 1,12B | SWA 2048 | 499,10 (2,150x) | apache-2.0 |
| Qwen3.5-4B-DFlash-GGUF (v1, Anbeeld) | draft DFlash | no disponible | no disponible | 466,98 (2,011x) | no disponible |
| ngram-mod (llama.cpp) | especulacion n-gram | no aplica | no aplica | 232,30 (1,000x) | no disponible |
| Qwen3.5-4B sin especulacion | modelo objetivo | 4B (clase) | no disponible | 232,19 (baseline) | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo Qwen3.5-4B cargado no produce respuestas utiles.
- Requiere una version de llama.cpp con soporte de `--spec-type draft-dflash2`; versiones anteriores no lo cargaran.
- Solo declarado para ingles; el rendimiento en otros idiomas no esta documentado.
- Las tasas de aceptacion dependen de la tarea: humanities (1,684x) y stem (1,894x) mejoran menos que math o extraction.
- El muestreo probabilistico reduce la aceleracion (1,887x frente a 2,075x en greedy).
- Los benchmarks proceden del propio autor (run NE-477) y no han sido replicados de forma independiente.
- Riesgo de alucinacion heredado del modelo objetivo; el borrador no lo corrige, solo acelera.
- La licencia Apache 2.0 del borrador no exime de verificar la licencia del modelo objetivo para uso comercial.
- El recorte de vocabulario `d2t` puede limitar la cobertura en dominios con tokens poco frecuentes; conviene validar en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-4B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo DFlash2 original: https://huggingface.co/SpaceB-Lab/Qwen3.5-4B-DFlash2
- DFlash v1 (comparativa): https://huggingface.co/Anbeeld/Qwen3.5-4B-DFlash-GGUF
- Objetivo GGUF recomendado: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
