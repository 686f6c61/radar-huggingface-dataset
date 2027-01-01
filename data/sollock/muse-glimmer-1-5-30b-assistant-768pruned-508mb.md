# Sollock/Muse-Glimmer-1.5-30B-assistant-768Pruned-508mb

## Resumen

Muse-Glimmer-1.5-30B-assistant-768Pruned-508mb es un modelo borrador (*drafter*) de decodificación especulativa DFlash 2 publicado por Sollock, derivado del drafter oficial `meta-models/Muse-Glimmer-1.5-30B-assistant`. No es un modelo de lenguaje autónomo: genera propuestas de tokens que el modelo objetivo congelado de 30B parámetros (`meta-models/Muse-Glimmer-1.5-30B`) verifica antes de emitirlos, por lo que la calidad de salida final depende del objetivo y no del borrador.

Su aportación principal es el recorte drástico de tamaño: se han podado un 96,2 % las anchuras MLP (de 19.968 a 768 unidades en los cinco SwiGLU MLP), reduciendo los parámetros de 2,77B a 0,85B y el peso empaquetado en GGUF de aproximadamente 1,50 GiB a 510 MiB. El modelo se destiló en unos 87 minutos sobre una única H200 y se exportó a GGUF nativo con cuantización `Q4_0` en las capas lineales densas, `Q8_0` en el `CandidateSelector` y `F32` en normalizaciones y bases de convolución.

Es relevante para despliegues en GPU de consumo: en una RTX 3090 con contexto de 131.072 tokens y el modelo objetivo de 30B cuantizado a `Q4_K`, el borrador añade solo 0,80 GiB de VRAM frente al 1,95 GiB del drafter oficial, y alcanza 77,3 tok/s con `--draft-k 8` frente a 49,6 tok/s sin decodificación especulativa (1,56× de aceleración).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash 2 (red densa tipo transformer con MLPs SwiGLU de anchura 768) sobre estados ocultos del objetivo; verificada por `meta-models/Muse-Glimmer-1.5-30B` |
| Parametros totales | 855.231.744 (metadatos del Hub); 0,85B según la model card |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma independiente; se ha probado con contexto de 131.072 tokens en el objetivo en configuración `strata-glimmer` |
| Tipos de cuantizacion | GGUF `Q4_0` en capas lineales densas, `Q8_0` en `CandidateSelector`, `F32` en normalizaciones y bases de convolución; disponible también en `bf16` (`model.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (principal, 510 MiB) y safetensors en `bf16` (1,59 GiB) |

## Arquitectura y entrenamiento

Se trata de un drafter DFlash 2 que consume directamente cinco estados ocultos con separación de 5 tomas del modelo objetivo (`L1, L13, L25, L37, L49`) y comparte con él el `lm_head`. El modelo objetivo permanece congelado y verifica cada token emitido, de modo que el drafter no puede degradar la calidad de la generación final. La innovación técnica es la poda de anchura: los cinco MLP SwiGLU del drafter oficial, de 19.968 unidades cada uno, concentraban el 71,9 % de los parámetros (3,71 GiB en `bf16`); al reducirlos a 768 unidades se eliminan 3,57 GiB de pesos en `bf16` manteniendo las 81 claves de tensores estándar y sin kernels personalizados.

El entrenamiento consistió en una destilación de aproximadamente 87 minutos sobre una única H200, partiendo de `meta-models/Muse-Glimmer-1.5-30B-assistant`. No se indica en la información disponible el número de tokens de destilación, la composición del dataset ni el uso de RLHF o DPO. Se conserva una estructura denominada `CandidateSelector`, con codebooks de rango 256, que debe mantenerse en `Q8_0` o `bf16`: al cuantizarla a `Q4_0` el RMSE de los codebooks se multiplica por 16 y se pierde un 11,7 % de reducción de barrido a cambio de ahorrar solo unos 49 MiB. La exportación a GGUF nativo emplea un emparejado empaquetado (`Q4_0` + `Q8_0` selector + `F32` normalizaciones).

## Capacidades

- Generación de borradores (*drafting*) de tokens para decodificación especulativa en el modelo objetivo Muse-Glimmer-1.5-30B.
- Aceleración de modelos en dominios de código, matemáticas y SQL, chats y Q&A, y generación creativa, con los mayores incrementos en matemáticas.
- Integración con el motor `strata-glimmer` mediante los parámetros `--draft`, `--draft-k` y `--host-selector`.
- Control del ancho de verificación mediante `--draft-k` (8 o 15), que ajusta el coste de verificación en el objetivo.
- Soporte de cuantización y reempaquetado a GGUF, incluyendo la opción de mover el `CandidateSelector` a RAM del sistema con `--host-selector 1`.
- No dispone de capacidades propias de generación de texto, razonamiento, tool calling, visión, audio ni multilingüismo: todas esas funciones residen en el modelo objetivo verificado.
- No es compatible con flujos que requieran un modelo autónomo, ya que su salida se verifica siempre contra el objetivo de 30B.

## Casos de uso

- Aceleración de inferencia local en GPU de consumo: en una RTX 3090 de 24 GiB con el objetivo de 30B en `Q4_K` y contexto de 131.072 tokens, el borrador añade solo 0,80 GiB de VRAM y sube la decodificación de 49,6 a 77,3 tok/s en el barrido de 8 prompts.
- Despliegue de modelos grandes con presupuesto de VRAM ajustado: frente al drafter oficial, que requiere 1,95 GiB adicionales, este libera 1,15 GiB de memoria, lo que permite mantener KV cache o el propio modelo objetivo en GPU en tarjetas de 24 GiB.
- Generación de código en entornos de desarrollo locales: el benchmark informado registra hasta 2,04× de aceleración con `T=0.0` y `--draft-k 8` en prompts de código (100,0 tok/s) y hasta 1,66× con muestreo `T=0.7` (75,2 tok/s).
- Inferencia de matemáticas y consultas SQL de forma interactiva: es el dominio con mayor ganancia, con hasta 3,09× (141,7 tok/s) con muestreo `T=0.7` y 2,44× (123,9 tok/s) con `T=0.0`.
- Servidores de chat con muestreo por defecto (`T=0.7`): con `--suffix 1` y `--draft-k 15` se obtiene 1,67× de velocidad global (75,7 tok/s frente a 45,4 tok/s) y un 1,29× en prompts conversacionales, sin regresiones en los 8 prompts evaluados.
- Evaluación de técnicas de poda de drafter y de sensibilidad a cuantización: el repositorio de GitHub asociado incluye scripts de entrenamiento, exportador GGUF y los JSON completos de benchmarks, útiles para reproducir estudios de compresión de borradores especulativos.
- Optimización de servidores con memoria de sistema disponible: con `--host-selector 1` los codebooks del `CandidateSelector` (unos 197 MiB sin empaquetar en `bf16`) se mueven a RAM fijada, lo que libera VRAM adicional en configuraciones con contexto muy largo.

## Benchmarks y rendimiento

Resultados medidos con `strata-glimmer` sobre `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` en una RTX 3090 de 24 GiB (`--ctx 131072`, `--kv auto`, `--vision-mode cpu`, 100 % del modelo de 30B en GPU), 8 prompts (2 de código, 2 de matemáticas/SQL, 2 de chat/Q&A, 2 creativos), `max_tokens=256`, `cache_prompt=false` y 1 calentamiento descartado:

| Configuracion | `--suffix` | `--draft-k` | Temp | Decodificacion agregada | Aceleracion vs. sin drafter | Avg Acc / Sweep | VRAM (`nvidia-smi`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Línea base (DFlash OFF) | 0 | — | 0.0 | 49,6 tok/s | 1,00× | 0,00 | 16.104 MiB |
| Pruned768 ON (`k=15`) | 0 | 15 | 0.0 | 74,6 tok/s | 1,50× | 1,50 | 16.964 MiB |
| Pruned768 ON (`k=8`) | 0 | 8 | 0.0 | 77,3 tok/s | 1,56× | 1,44 | 16.956 MiB |
| Línea base, serve por defecto (DFlash OFF) | 1 | — | 0.7 | 45,4 tok/s | 1,00× | 0,00 | 16.104 MiB |
| Pruned768 ON (`k=15`, con muestreo) | 1 | 15 | 0.7 | 75,7 tok/s | 1,67× | 1,39 | 16.964 MiB |

Aceleraciones por dominio con `T=0.7`: matemáticas 3,09× (141,7 tok/s), código 1,66× (75,2 tok/s), creativo 1,45× (66,2 tok/s), chat 1,29× (57,5 tok/s), con 0 regresiones. Con `T=0.0` y `k=8`, hasta 2,44× en matemáticas (123,9 tok/s) y 2,04× en código (100,0 tok/s).

Comparación controlada frente al DFlash 2 denso oficial (1× H200 NVL, PyTorch eager), sobre 5 splits externos de HuggingFace (60 prompts distintos × 128 tokens × `T ∈ {0.0, 0.7}`: HumanEval test, GSM8K test, MiniPile test, UltraChat test, OASST2 non-EN val; cuantización `Q4_0` simulada, deriva de reloj de -0,14 %):

| Metrica | Denso oficial (19.968) | Pruned 768 | Retenido |
|---|---:|---:|---:|
| Reducción de barrido en HBM del objetivo (media de 5 dominios) | 3,323× | 2,861× | 86,1 % |
| Aceleración de pared en PyTorch eager (media de 5 dominios) | 1,957× | 1,681× | 85,9 % |
| Regresiones de pared (< 1,0×) | 0 / 10 | 0 / 10 | — |

Sensibilidad a cuantización simulada (`bf16 → Q8 → Q4 → Q3 → Q2`, 5 splits externos):

| Precision (cuant-descuant simulada en `bf16`) | Tam. empaquetado est. | Mean Sweep Cut | Sweep Cut vs `bf16` | Mean Acc | Acc vs `bf16` |
|---|---:|---:|---:|---:|---:|
| `bf16` referencia | 1.631 MiB | 3,043× | 100,0 % | 2,061 | 100,0 % |
| `Q8_0` todo | ~867 MiB | 2,974× | 97,7 % | 1,991 | 96,6 % |
| `Q4_0` lineales + `Q8_0` selector (este GGUF) | 510 MiB | 2,915×–2,942× | 95,8 % | 1,931–1,957 | 93,7 % |
| `Q3_0` lineales + `Q8_0` selector | 419 MiB | 2,866× | 94,2 % | 1,882 | 91,3 % |
| `Q4_0` lineales + `Q4_0` selector (cliff del selector) | ~461 MiB | 2,560× | 84,1 % | 1,575 | 76,4 % |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K como puntuación de precisión) en la información disponible; los datos anteriores miden velocidad y aceptación de borradores.

## Requisitos de hardware

- VRAM estimada para inferencia: el borrador ocupa 510,07 MiB empaquetado en GGUF; junto al objetivo de 30B en `Q4_K` y contexto de 131.072 tokens consume 16.956–16.964 MiB medidos con `nvidia-smi` en una RTX 3090 (frente a 16.104 MiB sin drafter, es decir, +0,80 GiB).
- GPU recomendadas: RTX 3090 de 24 GiB como referencia validada; por tamaño de peso, cualquier GPU con al menos 24 GiB para ejecutar objetivo más borrador. Los benchmarks de comparación frente al drafter oficial se hicieron en 1× H200 NVL, y el entrenamiento en 1× H200.
- Cabe en GPU de consumo: sí, en la clase RTX 3090/4090 de 24 GiB (siempre que el objetivo de 30B cuantizado quepa también en la misma GPU). El borrador por sí solo ocupa 510 MiB.
- Opciones de despliegue: motor `strata-glimmer` (validado, con parámetros `--draft`, `--draft-k` y `--host-selector`); formato GGUF compatible con herramientas de cuantización GGUF. No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados en la información disponible.
- Latencia y throughput estimados: 74,6–77,3 tok/s con el objetivo de 30B en RTX 3090 a `T=0.0` (1,50–1,56×), 75,7 tok/s con muestreo a `T=0.7` (1,67×), hasta 141,7 tok/s en matemáticas a `T=0.7`.
- Ajustes recomendados: `--draft-k 8` supera al `15` por defecto en GPU de consumo (77,3 frente a 74,6 tok/s) al reducir la anchura de verificación del objetivo de 16 a 9 tokens manteniendo el 98,3 % de tokens aceptados; `--host-selector 1` mueve unos 197 MiB de codebooks en `bf16` a RAM fijada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano empaquetado | Contexto | Rendimiento (mean sweep cut / velocidad) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Pruned 768 GGUF) | 0,85B | 510 MiB | Probado a 131.072 en el objetivo | 2,861× (H200 eager); 77,3 tok/s en RTX 3090 | MIT | HuggingFace |
| DFlash 2 oficial (`Muse-Glimmer-1.5-30B-assistant`) | 2,77B | ~1.500 MiB | Probado a 131.072 en el objetivo | 3,323× (H200 eager); 74,6 tok/s con `k=15` en RTX 3090 | No disponible | HuggingFace |
| Línea base sin borrador (solo objetivo 30B `Q4_K`) | 30B | No disponible | 131.072 | 0,00 / 49,6 tok/s en RTX 3090 a `T=0.0` | MIT (según este repo; objetivo no disponible) | HuggingFace |

El pruned retiene el 86,1 % de la reducción de barrido del oficial con un 69,3 % menos de parámetros y un consumo de VRAM de 0,80 GiB frente a 1,95 GiB del oficial. No hay en la información disponible otros borradores DFlash 2 comparables de terceros.

## Limitaciones y advertencias

- No es un modelo autónomo: no genera respuestas finales y no puede emplearse sin el modelo objetivo `meta-models/Muse-Glimmer-1.5-30B` y un motor que soporte DFlash 2 (validado con `strata-glimmer`).
- La poda del 96,2 % de anchura MLP reduce la aceptación de borradores: la media de `Adv Acc / Sweep` baja de 1,50 (oficial) a 1,39–1,44 y la reducción de barrido del 3,323× al 2,861× (-13,9 %).
- Cuantizar el `CandidateSelector` a `Q4_0` provoca un salto de un 16× en el RMSE de los codebooks y una pérdida del 11,7 % de reducción de barrido; debe mantenerse en `Q8_0` o `bf16` al recuantizar desde `bf16`.
- El tamaño de contexto declarado no está publicado para el borrador; los 131.072 tokens se refieren a la configuración de prueba del modelo objetivo, no a un límite propio documentado.
- No hay datos sobre idiomas soportados ni sobre sesgos: la información disponible no publica declaraciones al respecto.
- Las cifras de cuantización están simuladas mediante cuant-descuant en `bf16`; las desviaciones del GGUF empaquetado en hardware real pueden diferir ligeramente.
- Riesgo de alucinación no evaluado de forma específica para el drafter; la verificación contra el objetivo hace que la salida final sea la del modelo de 30B, pero las ganancias de velocidad dependen de las características del prompt y decrecen en dominios conversacionales (1,29×).
- Restricciones de licencia: MIT, uso comercial permitido, pero sujeta a la disponibilidad y condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` y del motor `strata-glimmer`.
- La sección de alcance y limitaciones de la model card está truncada en la información disponible ("Verified on" sin continuación), por lo que pueden existir advertencias adicionales del autor no recogidas aquí.
- Modelo muy reciente (creado el 2026-12-28) y con baja adopción (222 descargas, 2 likes); el soporte de herramientas de terceros no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sollock/Muse-Glimmer-1.5-30B-assistant-768Pruned-508mb
- Repositorio con código, scripts de entrenamiento, exportador GGUF y JSON completos de benchmarks: https://github.com/Sollockk/dflash2-prune
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base asistente (drafter oficial de referencia): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
