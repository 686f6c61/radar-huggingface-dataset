# willhar/Muse-Glimmer-1.5-30B-assistant-Hermes-GGUF

## Resumen

Muse-Glimmer-1.5-30B-assistant-Hermes-GGUF es un drafter de decodificacion especulativa (DFlash-2) afinado por willhar a partir de `meta-models/Muse-Glimmer-1.5-30B-assistant`, distribuido en formato GGUF Q8_0 para su uso con llama.cpp. No es un modelo de generacion autonoma, sino un modelo auxiliar que propone tokens candidatos para el modelo objetivo Muse-Glimmer-1.5-30B, acelerando la decodificacion sin alterar la distribucion de salida del modelo principal.

El ajuste se ha orientado a mejorar el rendimiento dentro de Hermes Agent, un entorno de agente con llamadas a herramientas. Segun la model card, el drafter incrementa el TPS de Hermes entre un 2 % y un 10 % respecto al drafter base, manteniendo resultados planos en prompts no pertenecientes a Hermes. El entrenamiento se realizo con aproximadamente 2 millones de tokens en una unica RTX 3090.

Su relevancia practica radica en que es un reemplazo directo ("drop-in") del drafter original: mantiene la misma arquitectura DFlash2DraftModel, los mismos 81 tensores y la misma configuracion, por lo que puede sustituirse en un despliegue de llama.cpp existente sin cambios de configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (drafter de decodificacion especulativa DFlash-2, 5 capas, hidden 6656, capas objetivo [1, 13, 25, 37, 49], block_size 16, selector_rank 256, selector_top_k 16, vocabulario 202048) |
| Parametros totales | 2.772.159.744 (~2,77 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el contexto lo determina el modelo objetivo; el ejemplo de uso emplea `-c 65536`) |
| Tipos de cuantizacion | Q8_0 (unica build publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (se aplica la `USAGE_POLICY.md` del modelo upstream) |
| Formato de pesos | GGUF (`dflash-Muse-Glimmer-1.5-30B-Hermes-Q8_0.gguf`, 2,96 GB, 81 tensores) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash-2 de 5 capas con dimension oculta de 6656, que atiende a las capas 1, 13, 25, 37 y 49 del modelo objetivo y opera con bloques de 16 tokens (`block_size 16`). Incorpora un mecanismo de seleccion con rango 256 y top-k 16 sobre un vocabulario de 202048 entradas. La forma y el numero de tensores son identicos a los del drafter upstream, lo que garantiza compatibilidad directa con llama.cpp y `llama-server` mediante `--spec-type draft-dflash2`.

El afinado se realizo con aproximadamente 2 millones de tokens sobre una unica GPU RTX 3090, partiendo de `meta-models/Muse-Glimmer-1.5-30B-assistant`. La model card no detalla la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; el foco del entrenamiento fue la mejora de la tasa de aceptacion en prompts de Hermes Agent. No se documenta ninguna innovacion tecnica adicional mas alla de la decodificacion especulativa DFlash-2 con muestreo probabilistico del draft.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa con llama.cpp (`--spec-type draft-dflash2`).
- Aceleracion de la inferencia del modelo objetivo Muse-Glimmer-1.5-30B en escenarios de agente con llamadas a herramientas (Hermes Agent).
- Compatibilidad con muestreo probabilistico del draft (`--spec-draft-sampling probabilistic`) y control del numero maximo de tokens especulados (`--spec-draft-n-max 16`).
- Reemplazo directo del drafter upstream: misma configuracion, mismos tensores y plan de capas objetivo.
- No es un modelo conversacional por si mismo: no genera respuestas finales, solo candidatos para el modelo objetivo.
- Soporte multilingue: no disponible.

## Casos de uso

- Despliegue de Hermes Agent con llama.cpp: sustituir el drafter base por este GGUF para obtener un aumento del 2 % al 10 % en tokens por segundo en flujos de agente, sin tocar la configuracion del servidor.
- Servidor de produccion con `llama-server`: cargar el modelo principal (`Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf`) y este drafter Q8_0 en una segunda GPU (`--spec-draft-device CUDA1`) para reducir la latencia de decodificacion en tareas agenticas.
- Pipelines de agentes con muchas llamadas a herramientas: la model card reporta una tasa de aceptacion del 26,9 % frente al 24,0 % del base, con una longitud media aceptada de 5,04 frente a 4,60, lo que reduce el tiempo de pared en tareas de agente (229 s frente a 348 s en sus pruebas).
- Evaluacion comparativa de drafters: usar el benchmark de aceptacion de 221 prompts con bootstrap emparejado como metodologia para medir mejoras de decodificacion especulativa en nuevos afinados.
- Optimizacion de costes en inferencia local: al acelerar la decodificacion en una RTX 3090 de entrenamiento y en GPUs consumer con llama.cpp, permite servir el modelo de 30 B con menor latencia por token.
- Investigacion sobre decodificacion especulativa: el repositorio documenta configuracion exacta (plan de capas, block_size, selector) y resultados emparejados por prompt, util como referencia reproducible.

## Benchmarks y rendimiento

### Benchmark de aceptacion Hermes (221 prompts, llama.cpp DFlash-2, T=0,8, top-p 0,95, top-k 64)

Metrica: longitud media aceptada agrupada (1 + aceptados/pasos). Delta = este modelo menos el base; IC del 95 % por bootstrap emparejado.

| Semilla | Base | Este modelo | Delta | IC 95 % | P(>base) | Victorias | Aceptacion base | Aceptacion este modelo |
|---|---:|---:|---:|---|---:|---:|---:|---:|
| 1234 | 4,386 | 4,688 | +0,302 | [+0,050, +0,564] | 0,99 | 122/221 | 23,2 % | 25,3 % |
| 2345 | 4,658 | 4,946 | +0,288 | [+0,046, +0,526] | 0,99 | 127/221 | 25,1 % | 27,1 % |
| 3456 | 4,808 | 4,867 | +0,059 | [-0,213, +0,335] | 0,67 | 109/221 | 26,2 % | 26,7 % |
| Agrupado | 4,611 | 4,831 | +0,220 | prompt [+0,074, +0,377] · sesion [+0,102, +0,338] | 0,999 | — | 24,8 % | 26,4 % |

Guardia OOD con 35 prompts no pertenecientes a Hermes: base 3,346 frente a 3,364 de este modelo (delta por semilla entre -0,050 y +0,057, todos los intervalos incluyen 0).

### Tarea agentica (3 ejecuciones por modelo, T=0,8)

| Metrica | Base | Este modelo |
|---|---:|---:|
| Tasa de aceptacion del draft | 24,0 % | 26,9 % |
| Longitud media aceptada | 4,60 | 5,04 |
| Tokens/s de decodificacion (ponderado, desde /metrics) | 95,7 | 103,7 |
| Tokens decodificados (3 ejecuciones) | 66 632 | 48 121 |
| Tiempo de pared medio | 348 s | 229 s |
| Llamadas a API / a herramientas (media) | 21,0 / 23,0 | 26,7 / 30,7 |

## Requisitos de hardware

- VRAM para el drafter: aproximadamente 3 GB en Q8_0 (archivo de 2,96 GB, 2,77 B parametros).
- El drafter se ejecuta junto al modelo objetivo de 30 B; el presupuesto total de VRAM depende de la cuantizacion del modelo principal (en el ejemplo de la model card se usa `Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf`).
- GPU recomendadas: RTX 3090 (usada para el entrenamiento de 2 M de tokens); el drafter cabe en cualquier GPU consumer con al menos 3 GB libres y puede ubicarse en una GPU distinta a la del modelo principal (`--spec-draft-device CUDA1`).
- Opciones de despliegue: llama.cpp y llama-server con `--spec-type draft-dflash2`. No se documentan builds para vLLM, TGI u Ollama.
- Configuracion de ejemplo documentada: `-ngld 99 -ngl 99 -mg 0 -fa on -c 65536 -b 512 -np 1`.
- Latencia y throughput: 95,7 tok/s de decodificacion con el drafter base frente a 103,7 tok/s con este drafter en la tarea agentica de prueba; tiempo de pared medio de 229 s frente a 348 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-Hermes-GGUF (este) | 2,77 B | no disponible (lo fija el modelo objetivo) | Longitud media aceptada 4,831; aceptacion 26,4 % en Hermes | Apache 2.0 | GGUF Q8_0 en Hugging Face, 0 descargas, 1 like |
| Drafter base DFlash-2 de `meta-models/Muse-Glimmer-1.5-30B-assistant` | 2,77 B (misma forma) | no disponible | Longitud media aceptada 4,611; aceptacion 24,8 % en Hermes | Apache 2.0 | Referenciado como upstream |
| Modelo objetivo Muse-Glimmer-1.5-30B-assistant | 30 B (por nombre) | no disponible | No disponible | Apache 2.0 (con `USAGE_POLICY.md`) | Referenciado como upstream |

## Limitaciones y advertencias

- Es un drafter, no un modelo generativo autonomo: no debe desplegarse como modelo principal.
- La mejora de rendimiento esta medida especificamente en Hermes Agent; en prompts generales (OOD) el efecto es plano y los intervalos de confianza incluyen cero.
- El repositorio tiene 0 descargas y 1 like: no existe validacion comunitaria independiente de los resultados declarados.
- La model card no detalla composicion del dataset de entrenamiento, idiomas soportados ni si hubo RLHF/DPO.
- El estado de la licencia Apache 2.0 va acompanado de la obligacion de cumplir la `USAGE_POLICY.md` del modelo upstream, que no se reproduce en el repositorio.
- El benchmark de aceptacion se realizo con parametros de muestreo concretos (T=0,8, top-p 0,95, top-k 64) y con `--spec-draft-n-max 16`; otros ajustes pueden alterar la mejora.
- Una de las tres semillas del benchmark (3456) no alcanza significacion estadistica (P(>base) = 0,67), por lo que la mejora no es uniforme entre ejecuciones.
- Riesgo de alucinacion: no aplica directamente al drafter, ya que la salida final la valida el modelo objetivo; cualquier rechazo del draft penaliza el rendimiento en lugar de degradar la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/willhar/Muse-Glimmer-1.5-30B-assistant-Hermes-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Documentacion de llama.cpp (decodificacion especulativa): https://github.com/ggml-org/llama.cpp
