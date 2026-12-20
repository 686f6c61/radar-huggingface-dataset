# oneiron-dev/Qwen3.8-27B-DFlash2-Kapitsa-GGUF

## Resumen

Qwen3.8-27B-DFlash2-Kapitsa-GGUF es un modelo borrador (draft model) en formato GGUF para decodificación especulativa sobre el modelo objetivo Qwen3.8-27B. Lo publica el usuario oneiron-dev como builds cuantizados de nace-ai/Qwen3.8-27B-DFlash2-Kapitsa, un drafter de arquitectura DFlash2 pensado para acelerar la inferencia de Qwen3.8-27B en llama.cpp sin modificar el motor ni el cliente.

El repositorio contiene dos variantes: una de cuerpo Q4_0-mix con cabeza draft d2t de 98304 tokens en Q4_0 (la más rápida y pequeña, 1,47 GB) y una de vocabulario completo en Q8_0 (2,06 GB). Según las mediciones del autor en una RTX 4090 con llama.cpp upstream, la variante Q4_0-mix alcanza 142,64 tok/s frente a 49,55 tok/s del objetivo sin draft (2,879x), con 20316 MiB de VRAM pico.

Es relevante porque la decodificación especulativa es una de las pocas técnicas que reduce latencia en inferencia local de modelos grandes sin degradar la distribución de salida: el modelo objetivo verifica cada paso, de modo que la calidad se mantiene exacta aunque el draft proponga tokens aproximados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (draft model para decodificacion especulativa sobre Qwen3.8-27B) |
| Parametros totales | 1.924.404.480 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 4096; la cabeza d2t cubre 98304 tokens de vocabulario, no de contexto) |
| Tipos de cuantizacion | Q4_0-mix (cuerpo, con selector y proyecciones de convolucion causal en Q8_0) + cabeza d2t Q4_0; Q8_0 de vocabulario completo |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un drafter de arquitectura DFlash2 asociado al objetivo Qwen/Qwen3.8-27B (relacion base_model_relation: drafter). Se usa con el tipo de especulacion draft-dflash2 de llama.cpp upstream, cargandolo con el flag -md junto al GGUF del objetivo. La variante v2 introduce un cuerpo Q4_0-mix (selector y proyecciones de convolucion causal en Q8_0) y una cabeza draft d2t recortada a 98304 tokens en Q4_0, lo que reduce el tamano de fichero de 2.056.412.992 a 1.475.239.840 bytes y la VRAM pico de 20674 a 20316 MiB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el recorte de vocabulario de la cabeza draft (d2t): el draft solo propone tokens dentro de su tabla, y el objetivo verifica cada paso, de modo que la distribucion final de salida permanece exacta y los tokens raros fuera de la tabla caen en la verificacion del objetivo. Se conserva ademas la variante Q8_0 de vocabulario completo, que comparte el lm_head del objetivo.

## Capacidades

- Generacion de texto como drafter en decodificacion especulativa para Qwen3.8-27B.
- Propuesta de multiples tokens por paso (hasta --spec-draft-n-max 15 en las pruebas del autor) que el modelo objetivo verifica en paralelo.
- Soporte de muestreo greedy y probabilistico del draft (--spec-draft-sampling greedy o probabilistic).
- Integracion directa con llama.cpp upstream mediante --spec-type draft-dflash2, sin parches al motor.
- Compatible con servidor OpenAI-like de llama-server y con endpoints compatibles.
- No es un modelo autonomo: no genera respuestas finales por si mismo, sino candidatos que valida el objetivo.
- Capacidades multilingues limitadas al ingles segun los metadatos (los del modelo objetivo Qwen3.8-27B no se detallan en la informacion disponible).

## Casos de uso

- Aceleracion de inferencia local en una sola GPU: cargar el drafter con -md junto a Qwen3.8-27B-UD-Q4_K_M.gguf en llama-server para pasar de 49,55 a 142,64 tok/s en una RTX 4090, con 20316 MiB de VRAM pico.
- Asistentes conversacionales de un solo usuario: en cargas interactivas con -np 1, la decodificacion especulativa reduce la latencia por token y mejora la experiencia en generacion de respuestas largas.
- Generacion de codigo asistida: la categoria coding alcanza 3,386x frente al objetivo sin draft (longitud de aceptacion en vivo 5,51), lo que resulta util en asistentes de autocompletado y edicion de codigo.
- Extraccion estructurada de datos: la categoria extraction logra 4,476x (longitud de aceptacion 7,34), adecuada para pipelines que convierten texto en JSON o campos tabulares.
- Razonamiento matematico en local: la categoria math alcanza 4,480x (longitud de aceptacion 7,34), la mayor mejora medida, util para resolver problemas paso a paso con baja latencia.
- Despliegue en entornos con VRAM ajustada: la variante Q4_0-mix ocupa 1,47 GB en disco y reduce la VRAM pico frente a la v1 Q8_0, lo que permite mantener el draft cargado en tarjetas de 24 GiB con contexto moderado.
- Evaluacion comparativa de tecnicas de especulacion: el repositorio incluye protocolo A/B/B/A con dos lineas base en frio y spread A/A del 0,10%, util como referencia reproducible para medir aceleraciones en otros objetivos.

## Benchmarks y rendimiento

Mediciones del autor en RTX 4090 con llama.cpp upstream, run NE-326-qwen38-27b-kapitsa-vocatrim-d2t-r5, sobre 80 prompts de MT-Bench (8 categorias equilibradas), decodificacion greedy, un solo usuario, --spec-draft-n-max 15 y cache KV q8_0:

| Arm | Tok/s ponderado | vs Plain (IC bootstrap) | vs v1 Q8_0 | Long. aceptacion en vivo | ms/paso | VRAM pico (MiB) | Divergencias de margen grande |
|---|---:|---:|---:|---:|---:|---:|---:|
| Objetivo sin draft (dos ejecuciones en frio) | 49,55 | linea base | — | — | 20,18 | — | — |
| Q8_0 vocabulario completo (v1) | 138,50 | 2,795x [2,603; 3,017] | linea base | 4,71 | 33,97 | 20674 | 0 |
| Q8_0 + cabeza d2t-98K Q8_0 | 139,92 | 2,824x [2,630; 3,049] | 1,010x | 4,68 | 33,42 | 21376 | 0 |
| Q4_0-mix + cabeza d2t-98K Q4_0 (v2) | 142,64 | 2,879x [2,688; 3,099] | 1,030x | 4,63 | 32,47 | 20316 | 0 |

Desglose por categoria de la variante v2 (Q4_0-mix + d2t-98K Q4_0):

| Categoria | vs Plain | Long. aceptacion en vivo | ms/paso |
|---|---:|---:|---:|
| coding | 3,386x | 5,51 | 32,82 |
| extraction | 4,476x | 7,34 | 33,09 |
| humanities | 2,143x | 3,43 | 32,27 |
| math | 4,480x | 7,34 | 33,03 |
| reasoning | 3,250x | 5,24 | 32,52 |
| roleplay | 2,172x | 3,46 | 32,15 |
| stem | 2,734x | 4,38 | 32,36 |
| writing | 2,289x | 3,66 | 32,26 |

Muestreo no greedy (T=1.0, top_p=0.95, top_k=20, 16 prompts):

| Configuracion | Tok/s | vs Plain | Long. aceptacion en vivo |
|---|---:|---:|---:|
| Objetivo sin draft | 49,79 | linea base | — |
| Draft greedy (--spec-draft-sampling greedy) | 124,88 | 2,508x | 3,94 |
| Draft probabilistico (--spec-draft-sampling probabilistic) | 123,89 | 2,488x | 3,97 |

## Requisitos de hardware

- VRAM estimada: 20316 MiB pico en la configuracion medida (objetivo Qwen3.8-27B-UD-Q4_K_M + draft Q4_0-mix d2t-98K, contexto 4096, cache KV q8_0, -ngl 99 -ngld 99 -fa on, -np 1).
- La variante Q8_0 de vocabulario completo sube la VRAM pico a 20674 MiB (v1) o 21376 MiB con cabeza d2t-98K Q8_0.
- GPU recomendadas: RTX 4090 (24 GiB) es la plataforma validada por el autor. No se han publicado mediciones para A100, H100 ni otras GPU.
- En tarjetas de 24 GiB con contexto mas largo que 4096, el autor recomienda quitar -md o usar un draft de ventana deslizante mas pequeno (RedHatAI).
- Opciones de despliegue: llama.cpp upstream (llama-server o llama-cli) con --spec-type draft-dflash2; no requiere parches al motor ni cambios en el cliente.
- Tamano en disco: 1.475.239.840 bytes (Q4_0-mix d2t-98K) y 2.056.412.992 bytes (Q8_0 vocabulario completo).
- Throughput medido: 142,64 tok/s en greedy con un usuario y 124,88 tok/s con muestreo probabilistico/greedy del draft; 32,47 ms por paso en la variante v2.
- Bajo batching paralelo intenso, la decodificacion batched sin draft es mas rapida que la especulativa.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (RTX 4090, greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| oneiron-dev/Qwen3.8-27B-DFlash2-Kapitsa-GGUF (v2 Q4_0-mix d2t-98K) | Draft DFlash2 GGUF | 1.924.404.480 | no disponible | 142,64 tok/s (2,879x vs Plain) | apache-2.0 | Hugging Face, 1347 descargas |
| oneiron-dev Qwen3.8-27B-DFlash2-Kapitsa-GGUF (v1 Q8_0 vocabulario completo) | Draft DFlash2 GGUF | no disponible | no disponible | 138,50 tok/s (2,795x vs Plain) | apache-2.0 | Hugging Face, mismo repo |
| nace-ai/Qwen3.8-27B-DFlash2-Kapitsa | Draft DFlash2 (origen) | no disponible | no disponible | no disponible | apache-2.0 (segun el repo derivado) | Hugging Face |
| RedHatAI draft de ventana deslizante (mencionado por el autor) | Draft para Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos publicados de otros drafters comparables (por ejemplo, variantes EAGLE o MTP para Qwen3.8-27B) en la informacion proporcionada.

## Limitaciones y advertencias

- Cabeza d2t de vocabulario reducido: solo propone tokens dentro de su tabla de 98304 tokens; el objetivo verifica cada paso, por lo que la distribucion de salida es exacta, pero los tokens raros fuera de la tabla caen en la verificacion del objetivo y reducen la tasa de aceptacion.
- Memoria: cargar el draft anade VRAM junto al objetivo de 27B (20316 MiB pico); en tarjetas de 24 GiB con contexto largo conviene quitar -md o usar un draft de ventana deslizante mas pequeno.
- Concurrencia alta: con batching paralelo intenso, la decodificacion batched sin draft es mas rapida que la especulativa.
- Empates cercanos en greedy: el autor menciona un limite sobre empates cercanos en decodificacion greedy, aunque el texto disponible esta truncado; en las pruebas se registraron 0 divergencias de margen grande en 32 prompts reproducidos.
- Idioma: los metadatos declaran solo ingles (en); no se detalla el soporte multilingue del objetivo Qwen3.8-27B.
- Dependencia de version: requiere llama.cpp con soporte de --spec-type draft-dflash2; versiones anteriores del motor no cargaran el draft.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar la licencia del modelo objetivo Qwen3.8-27B por separado.
- Riesgo de alucinacion: heredado del modelo objetivo; el draft no altera la distribucion final verificada, pero si el objetivo alucina, el draft no lo corrige.
- No es un modelo autonomo: no debe desplegarse sin el objetivo Qwen3.8-27B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.8-27B-DFlash2-Kapitsa-GGUF
- Modelo draft de origen: https://huggingface.co/nace-ai/Qwen3.8-27B-DFlash2-Kapitsa
- Modelo objetivo (GGUF recomendado en el ejemplo): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la informacion disponible papers, blogs, demos ni repositorios adicionales.
