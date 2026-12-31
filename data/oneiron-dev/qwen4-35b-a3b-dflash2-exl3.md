# oneiron-dev/Qwen4-35B-A3B-DFlash2-EXL3

## Resumen
Qwen4-35B-A3B-DFlash2-EXL3 es un modelo borrador (drafter) cuantizado a 3,0 bits por peso en formato EXL3, publicado por oneiron-dev para acelerar la decodificacion especulativa de Qwen/Qwen4-35B-A3B en ExLlamaV3. No es un modelo generativo autonomo: su funcion es proponer tokens que el modelo objetivo valida en una sola pasada, reduciendo el coste por token generado.

Segun los datos del autor, el drafter eleva la velocidad de decodificacion voraz de 98,19 a 148,86 tokens por segundo (1,52x) en una unica NVIDIA GeForce RTX 5090, medido sobre 80 prompts de IFEval. El repositorio ocupa unos 0,4 GB y los metadatos del Hub indican 178.131.712 parametros en los pesos.

Es relevante porque la decodificacion especulativa es hoy una de las tecnicas mas efectivas para acelerar modelos MoE grandes en GPU de consumo, y este drafter permite hacerlo con una huella de memoria reducida (3,0 bpw) frente a un borrador en BF16, manteniendo un pico conjunto de 19.103,5 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer como borrador especulativo (DFlash-2) sobre Qwen4 35B A3B; detalles internos no disponibles |
| Parametros totales | 178.131.712 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del objetivo y de los ajustes de ExLlamaV3; la medicion uso -cs 4096) |
| Tipos de cuantizacion | EXL3 a 3,0 bpw |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento
El modelo es un drafter de tipo DFlash-2 convertido a EXL3 con una cuantizacion de 3,0 bits por peso. Opera en tandeм con el modelo objetivo Qwen/Qwen4-35B-A3B: en cada paso propone hasta 7 tokens (profundidad de borrador 7) que el objetivo verifica en una unica pasada de forward. No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO al borrador.

El autor solo ha probado el drafter con una build concreta del objetivo, turboderp/Qwen4-35B-A3B-exl3 en la rama 4.17bpw_h5_ng8, y exige ExLlamaV3 1.7.6 o superior con soporte nativo de DFlash-2. La longitud media de aceptacion (tau) medida fue de 2,184 tokens por paso de verificacion con este drafter de 3,0 bpw, frente a 2,194 con el borrador original en BF16.

## Capacidades
- Aceleracion de decodificacion especulativa para Qwen4-35B-A3B en ExLlamaV3 (borrador de 7 tokens por paso).
- Reduccion de huella de memoria respecto al borrador BF16 del que fue convertido.
- Uso en modo de un solo usuario con decodificacion voraz o top-k 1.
- Integracion mediante la API Python de ExLlamaV3 y el script examples/chat.py.
- No es un modelo de proposito general: no se documentan capacidades de generacion autonoma, tool calling, agentes, vision, audio ni razonamiento multi-paso.
- Idioma: solo ingles en la ficha del repositorio.

## Casos de uso
- Inferencia local interactiva en una RTX 5090: el drafter eleva la tasa de decodificacion de 98,19 a 148,86 tok/s con un unico usuario, lo que mejora la experiencia de chat y respuesta por turno en equipos de consumo.
- Asistentes de codigo en IDE en modo mono-usuario: aplicar decodificacion especulativa con un drafter de 3,0 bpw permite autocompletar bloques largos con menos latencia por token en el mismo espacio de memoria.
- Servicios de generacion de texto de baja concurrencia: cuando el despliegue atiende a un usuario a la vez, el borrador reduce el tiempo por respuesta sin cambiar el pipeline de inferencia.
- Evaluacion y benchmarking en single-GPU: util para medir el efecto de la cuantizacion 3,0 bpw frente a BF16 en la tasa de aceptacion y la velocidad efectiva.
- Ajuste fino de parametros de especulacion: el drafter permite calibrar profundidad de borrador (-ndt), top-k y cache (-cs 4096, -rs32) para equilibrar memoria pico y velocidad.
- Prototipado de despliegues ExLlamaV3: sirve como base verificada para pruebas de rendimiento con Qwen4-35B-A3B antes de escalar a configuraciones mas complejas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de decodificacion voraz agrupada (drafter EXL3 3,0 bpw) | 148,86 tok/s |
| Aceleracion frente a Qwen4 35B A3B EXL3 sin drafter | 1,516x |
| Aceleracion frente a drafter BF16 | 1,144x |
| Base sin drafter | 98,19 tok/s |
| Intervalo de confianza 95% emparejado (mejora sobre EXL3 plano) | [1,412, 1,626] |
| Longitud media de aceptacion (tau) | 2,184 tokens/paso |
| Pico de memoria GPU (objetivo + drafter + caches) | 19.103,5 MiB |
| Filas voraces con IDs identicos a decodificacion plana | 11/160 (frente a 9/160 con BF16) |
| Filas identicas al jefe BF16 | 29/160 |

Condiciones: una NVIDIA GeForce RTX 5090, ExLlamaV3 1.7.6, un usuario, 80 prompts de IFEval, decodificacion voraz, profundidad de borrador 7, hasta 128 tokens nuevos, tasas agrupadas sin prefill.

## Requisitos de hardware
- VRAM: el pico conjunto de objetivo, drafter y caches fue de 19.103,5 MiB en RTX 5090, sin contar el contexto adicional del usuario; el drafter aislado ocupa aproximadamente 0,4 GB en disco.
- GPU probada: NVIDIA GeForce RTX 5090 (32 GB).
- Cabida en GPU de consumo: si, en RTX 5090; con 19,1 GiB de pico, GPUs de 24 GB (por ejemplo RTX 4090) pueden quedar al limite segun la longitud de contexto y los ajustes de cache.
- Despliegue: ExLlamaV3 1.7.6 o superior, API Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este formato EXL3.
- Latencia y throughput: 148,86 tok/s voraces con el drafter y 98,19 tok/s sin el, en un solo usuario sobre RTX 5090; no compatible con batching (el autor recomienda decodificacion agrupada sin especulacion para multiples usuarios).

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-EXL3 | Borrador especulativo | EXL3 3,0 bpw | no disponible | 148,86 tok/s; 1,52x sobre objetivo | apache-2.0 | Hugging Face (oneiron-dev) |
| Qwen4-35B-A3B-DFlash2 (BF16) | Borrador especulativo | BF16 | no disponible | 1,144x inferior a la version EXL3 3,0 bpw | no disponible | no disponible |
| Qwen4-35B-A3B EXL3 (sin drafter) | Modelo objetivo | EXL3 (4,17 bpw, rama h5_ng8) | no disponible | 98,19 tok/s | apache-2.0 (base) | Hugging Face (turboderp) |

No se han identificado en la informacion disponible otros borradores comparables para Qwen4-35B-A3B.

## Limitaciones y advertencias
- No es un modelo autonomo: requiere el objetivo Qwen4-35B-A3B y ExLlamaV3 1.7.6+; su funcion es unicamente especulativa.
- El autor no firmo resultados verificados (metrics con verified: false) y la liberacion se acepto bajo una regla relativa de rendimiento, no de exactitud.
- La salida puede diferir de la decodificacion plana del objetivo: solo 11/160 filas voraces coincidieron con los IDs de token de la decodificacion EXL3 plana; esto implica que el texto generado puede variar respecto al objetivo sin borrador.
- Rendimiento validado solo con una build concreta del objetivo (turboderp/Qwen4-35B-A3B-exl3, rama 4.17bpw_h5_ng8); otras builds no se probaron.
- No recomendado para servidores con batching: con varios usuarios simultaneos puede ser mas rapido el decodificado agrupado convencional.
- Consumo de VRAM elevado: 19,1 GiB en el pico conjunto, que debe sumarse al contexto del usuario.
- Idioma declarado solo ingles; no hay informacion sobre soporte multilingue.
- Repositorio sin descargas ni likes y creado el 30 de diciembre de 2026; el soporte comunitario es inexistente por el momento.
- No hay datos disponibles sobre sesgos, alucinacion o comportamiento fuera del ingles.

## Enlaces
- Hugging Face: https://huggingface.co/oneiron-dev/Qwen4-35B-A3B-DFlash2-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo EXL3 probado: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/4.17bpw_h5_ng8
- Metadatos de la release: https://huggingface.co/oneiron-dev/Qwen4-35B-A3B-DFlash2-EXL3/resolve/main/oneiron-release.json
