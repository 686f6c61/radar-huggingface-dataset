# SirScalpel/DeepSeek-V4.1-SharedHead-Drafter-v6-Research

## Resumen

DeepSeek-V4.1-Shared-Head-Drafter-v6-Research es un borrador especulativo externo de estilo EAGLE de 3 capas desarrollado por SirScalpel para el modelo DeepSeek-V4.1-Flash. Se trata de un sidecar de 47,21 MiB en INT8 (94,08 MiB en BF16) que consume estados ocultos de las capas 37, 38 y 39 del modelo objetivo y reutiliza sus embeddings y su cabeza de salida congeladas, con el fin de proponer tokens candidatos que el modelo grande verifica en paralelo.

El interés de este repositorio no es su rendimiento, sino su valor como resultado negativo documentado: el autor publica pesos, registros de evaluación, benchmark A/B en vivo y un postmortem tecnico tras fallar el criterio de promocion a produccion (`val_general top1 >= 52,0%` y `dl_k5 >= 2,60`, obteniendo 40,86% y 1,619 en la epoca 25). En inferencia real con dos GPU de 16 GB, el borrador externo rinde entre 22,8 y 27,4 tok/s frente a los 90-190 tok/s de la autospeculacion nativa `dspark` del modelo objetivo.

Es relevante ahora porque documenta de forma cuantitativa tres modos de fallo concretos en decodificacion especulativa sobre MoE grandes: desajuste de capacidad frente a un MoE de 384 expertos, reemplazo en lugar de cascada de la especulacion nativa y brecha entre aceptacion offline y aceptacion en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador especulativo EAGLE externo, transformer de 3 capas (`3L`, `d=1024`, `n_heads=16`, `n_kv_heads=4`, `head_dim=64`, `d_ff=2560`) con cabeza compartida con el modelo objetivo |
| Parametros totales | No disponible en numero de parametros; pesos de 47,21 MiB (INT8) y 94,08 MiB (BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 y BF16; reutiliza embeddings `Q8_0` y cabeza de salida `Q6_K` congeladas del modelo objetivo |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | `EGL2` (39 tensores, `flags=0xb`); archivos `ds_eagle_v6_full_int8.eagl2` y `ds_eagle_v6_full_bf16.eagl2` |

## Arquitectura y entrenamiento

El borrador es un modelo auxiliar de 3 capas que toma tres taps de estado oculto del objetivo (`tap_layers=[37, 38, 39]`, con dimension de modelo `D=5120`) y predice tokens siguientes apoyandose en los embeddings `Q8_0` (670,7 MiB fijados en host UVA, 0 MiB de VRAM) y en la cabeza de salida `Q6_K` del objetivo (`V=129.280`, 0,0% OOV). El vocabulario completo se comparte, de ahi el nombre "Shared-Head", lo que evita duplicar la matriz de salida pero obliga a recorrer 129.280 filas `Q6_K` en cada paso autoregresivo de borradorado.

El entrenamiento duro 25 epocas (996,8 s de tiempo total de pared, mejor checkpoint en la epoca 25) sobre 1.330.666 registros de profesor, combinando el conjunto `v2` (867.406 registros) y `v3` (463.260) de prompts generales y trazas de agente Hermes. La funcion de perdida combino destilacion KL Top-64 desde el profesor, entropia cruzada, perdida de rollout a 4 pasos y alineamiento de estados ocultos. La progresion de validacion muestra sobreajuste a plantillas: en `val_hermes` alcanza 63,25% Top-1 y `dl_k5` de 2,556, mientras que en `val_general` se queda en 40,86% Top-1 y `dl_k5` de 1,619.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre DeepSeek-V4.1-Flash; no es un modelo conversacional autonomo.
- Mejor rendimiento en estructuras cerradas y plantillas: 76,05% Top-1 en `tool_calls` y 78,17% en `think` dentro de `val_hermes`, 58,45% en `json` dentro de `val_general`.
- Rendimiento aceptable en codigo: 52,29% Top-1 en `val_general` y 61,47% en `val_hermes`.
- Rendimiento pobre en texto abierto: 27,07% Top-1 en `prose` y 30,60% en `general_qa` en `val_general`.
- Soporte de tool calling unicamente como predictor de tokens de llamadas a herramientas; no ejecuta herramientas por si mismo.
- Pensamiento multi-paso: no es una capacidad del borrador, aunque predice bien secuencias de etiquetas think dentro de trazas Hermes.
- Capacidades multilingues: no disponibles; no hay datos de idiomas en la informacion proporcionada.
- Capacidades especiales: ninguna adicional; su unico proposito es acelerar la inferencia del modelo objetivo.

## Casos de uso

- Investigacion sobre decodificacion especulativa en MoE grandes: el repositorio sirve como caso de estudio reproducible de un borrador externo fallido, con pesos INT8/BF16, registros de evaluacion y un postmortem que documenta los tres modos de fallo; util para evitar repetir el mismo camino de diseno.
- Referencia para disenar borradores con cabeza compartida: los datos de latencia (5,9 ms por ventana de borrador en la ejecucion de referencia v3 con la cabeza `Q6_K` de 129.280 filas) permiten estimar el presupuesto de latencia real de esta tecnica antes de construir un sidecar propio.
- Calibracion de puertas de promocion: el umbral publicado (`val_general top1 >= 52,0%` y `dl_k5 >= 2,60`) y su evaluacion fallida sirven como plantilla para definir gates de aceptacion en pipelines de investigacion de especulacion.
- Analisis de brecha entre evaluacion offline y en vivo: comparar el 52,29% de aceptacion offline en codigo con el 18% en vivo permite disenar protocolos de evaluacion que detecten deriva de distribucion antes de promover un borrador.
- Estudio de arquitecturas de cascada: el postmortem senala que el borrador reemplaza `dspark` en lugar de encadenarse con el; el artefacto sirve de base para experimentos que implementen cascada (borrador externo delante de la autospeculacion nativa).
- Docencia y formacion tecnica: ejemplo real y medido de por que un sidecar de 47,21 MiB entrenado con 1,33M de registros no puede igualar la distribucion de 24 expertos enrutados de un MoE de 384 expertos.

## Benchmarks y rendimiento

Evaluacion offline en la mejor epoca (25), `ds_eagle_v6_full_verify.json`. Puerta de promocion fallida (`hard_gate_gen_52_dl26: false`).

`val_general` (3.764 tokens, 0,0% OOV):

| Dominio | Tokens | Top-1 | `dl_k5` | `dl_k8` |
|---|---:|---:|---:|---:|
| Overall | 3.764 | 40,86% | 1,619 | 1,630 |
| `json` | 361 | 58,45% | 2,239 | n/a |
| `code` | 1.004 | 52,29% | 1,677 | n/a |
| `math_think` | 764 | 44,11% | 1,696 | n/a |
| `general_qa` | 634 | 30,60% | 1,488 | n/a |
| `prose` | 1.001 | 27,07% | 1,354 | n/a |

`val_hermes` (1.679 tokens, 0,0% OOV):

| Dominio | Tokens | Top-1 | `dl_k5` | `dl_k8` |
|---|---:|---:|---:|---:|
| Overall | 1.679 | 63,25% | 2,556 | 2,783 |
| `tool_calls` | 263 | 76,05% | 3,190 | n/a |
| `think` | 284 | 78,17% | 3,123 | n/a |
| `prose` | 191 | 74,35% | 3,114 | n/a |
| `code` | 436 | 61,47% | 2,500 | n/a |
| `json` | 505 | 45,54% | 1,552 | n/a |

Benchmark A/B en vivo con dos GPU de 16 GB, motor de inferencia propio de doble GPU frente a la autospeculacion nativa `dspark`:

| Motor / modo | Carga | Throughput | `dl` medio | Tasa de aceptacion | Notas |
|---|---|---:|---:|---:|---|
| `v6_full` (INT8) | Codigo | 22,8 tok/s | 1,4 | 18% | Borrador externo de 3 capas con cabeza compartida (5,9 ms de borrador en la referencia v3) |
| `v6_full` (INT8) | Razonamiento | 27,4 tok/s | 1,3 | 34% | Desactiva `dspark` cuando se habilita |
| `dspark` integrado (frio) | Codigo / razonamiento | 40,1 a 45,7 tok/s | 2,7 a 3,2 | 71% a 79% | Usa 24 expertos reales del MoE de 384 |
| `dspark` integrado (caliente) | Mezcla de produccion | 90 a 190 tok/s | 5,1 a 7,7 | alta | Linea base activa en produccion |

## Requisitos de hardware

- VRAM del borrador: 47,21 MiB en INT8 y 94,08 MiB en BF16; los embeddings `Q8_0` (670,7 MiB) se fijan en memoria de host UVA con 0 MiB de VRAM adicional y la cabeza `Q6_K` se comparte con el objetivo.
- GPU del benchmark: dos GPU de consumo de 16 GB con el motor de doble GPU del autor; el borrador cabe de sobra en cualquier GPU de consumo, pero el requisito real es la VRAM del modelo objetivo DeepSeek-V4.1-Flash, no disponible en la informacion proporcionada.
- Aceleradores recomendados: no disponibles; el autor solo reporta configuracion de doble GPU de 16 GB para el benchmark A/B.
- Opciones de despliegue: formato propietario `EGL2` consumido por el motor de inferencia del autor mediante el flag `--eagle-draft`; no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 5,9 ms por ventana de borrador en la ejecucion de referencia v3; 22,8 tok/s en codigo y 27,4 tok/s en razonamiento con el borrador habilitado, frente a 90-190 tok/s con `dspark` caliente.
- Advertencia de despliegue: activar `--eagle-draft` reemplaza `dspark` en lugar de encadenarse con el, por lo que el despliegue degrada el rendimiento neto.

## Comparativa con modelos similares

| Aspecto | Drafter v6 (este) | `dspark` integrado en DeepSeek-V4.1 | Borradores EAGLE externos genericos |
|---|---|---|---|
| Naturaleza | Sidecar externo de 3 capas con cabeza compartida | Autospeculacion nativa con 24 expertos reales del MoE de 384 | No disponible en la informacion proporcionada |
| Tamano de pesos | 47,21 MiB (INT8) / 94,08 MiB (BF16) | Parte del modelo objetivo; no separable | No disponible |
| Datos de entrenamiento | 1.330.666 registros de profesor, 25 epocas | No disponible | No disponible |
| `dl_k5` en general | 1,619 | 2,7 a 3,2 (frio) y 5,1 a 7,7 (caliente) en vivo | No disponible |
| Aceptacion en vivo | 18% en codigo, 34% en razonamiento | 71% a 79% (frio) | No disponible |
| Throughput en vivo | 22,8 a 27,4 tok/s | 40,1 a 45,7 tok/s (frio); 90 a 190 tok/s (caliente) | No disponible |
| Licencia | other | La del modelo objetivo, no disponible | No disponible |
| Disponibilidad | Repositorio publico en Hugging Face | Integrado en el motor del modelo objetivo | No disponible |

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: falla la puerta de promocion (`val_general top1 >= 52,0%` y `dl_k5 >= 2,60`), con 40,86% y 1,619.
- Desajuste de capacidad: un sidecar de 3 capas y 47,21 MiB entrenado con 1,33M de registros no aproxima la distribucion de 24 expertos enrutados de un MoE de 384 expertos.
- Sobreajuste a plantillas: 78,17% en `think` y 76,05% en `tool_calls` frente a 27,07% en `prose` y 30,60% en `general_qa`.
- Brecha entre offline y en vivo: 52,29% de aceptacion offline en codigo frente a 18% en vivo, indicando deriva de condicionamiento durante la generacion real.
- Reemplazo en lugar de cascada: `--eagle-draft` desactiva `dspark`, provocando una regresion neta de rendimiento (de 40,1-45,7 tok/s a 22,8-27,4 tok/s en frio).
- Coste de borradorado alto: recorrer la cabeza `Q6_K` de 129.280 filas y hacer busquedas de embeddings en host UVA cuesta 5,9 ms por ventana, dejando poco margen de latencia.
- Licencia "other" sin terminos detallados en la informacion disponible: no se puede confirmar el uso comercial ni las restricciones asociadas; el campo `base_model` implica ademas las condiciones del modelo base.
- Idiomas, contexto y parametros totales no disponibles: no hay datos para evaluar comportamiento multilingue ni longitudes largas.
- Sin pipeline declarado ni usuarios: repo de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin garantia de mantenimiento.
- Recomendacion del autor: no sustituir la autospeculacion dispersa nativa por un borrador autoregresivo pequeno salvo que se implemente en cascada o supere `dl >= 3,0` en texto general fuera de distribucion con menos de 2 ms por ventana.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/SirScalpel/DeepSeek-V4.1-SharedHead-Drafter-v6-Research
- Modelo base: https://huggingface.co/SirScalpel/DeepSeek-v4.1-flash-1214-Oblit-Scalpel
- Sitio del autor: https://sirscalpel.pages.dev
