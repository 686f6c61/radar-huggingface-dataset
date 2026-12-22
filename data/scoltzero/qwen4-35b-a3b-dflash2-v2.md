# scoltzero/Qwen4-35B-A3B-DFlash2-v2

## Resumen

Qwen4-35B-A3B-DFlash2-v2 es un checkpoint "madre" en BF16 de un modelo borrador (draft model) para decodificacion especulativa por difusion de bloques, desarrollado por el usuario scoltzero y publicado en Hugging Face. No es un modelo generativo autonomo: es un modelo auxiliar que se empareja con el modelo objetivo Qwen/Qwen4-35B-A3B (y con la variante cuantizada scoltzero/Qwen4-35B-A3B-MIVFP4e) para acelerar la inferencia mediante propuestas de tokens verificadas por el modelo grande.

El checkpoint ocupa unos 754 MiB en `model.safetensors` (80 tensores en `bfloat16`, 395.158.784 parametros segun los metadatos del Hub) y se ha obtenido por autodestilacion 1:1 alineada con SpecForge sobre unas 30.000 trayectorias nativas de razonamiento, codigo y llamadas a herramientas. Su relevancia radica en que la decodificacion especulativa es una de las tecnicas mas eficaces para reducir la latencia de modelos MoE grandes, y este repo documenta de forma inusualmente detallada el compromiso entre distintos tipos de carga de trabajo (pensamiento, codigo/matematicas, uso de herramientas y concurrencia).

La ficha describe el modelo tal como aparece en la informacion disponible; muchos datos propios del modelo objetivo (contexto, idiomas, cuantizaciones del modelo grande) no se detallan en la model card del borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de difusion de bloques (DFlash2) con 5 capas causales GQA, `block_size = 8`, convoluciones dinamicas de 2 taps aisladas dentro de los limites de bloque y `sliding_window = 2048` |
| Parametros totales | 395.158.784 (metadatos del Hub); 80 tensores `bfloat16` |
| Parametros activos | No disponible (el borrador no es MoE; el modelo objetivo Qwen4-35B-A3B si lo es, pero no se detalla en esta model card) |
| Longitud de contexto | No disponible para el borrador; `sliding_window = 2048` en sus capas |
| Tipos de cuantizacion | BF16 nativo; el autor documenta conversion a Q8 (`.miv`, `ninfer-metal`) mediante `packer/m5_artifact.py` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16); artefactos `.miv` Q8 para `ninfer-metal` |

## Arquitectura y entrenamiento

El borrador sigue el contrato DFlash2: cinco capas causales con atencion GQA (`is_causal = true`), `block_size = 8` y convoluciones dinamicas de dos taps estrictamente confinadas dentro de cada bloque, con ventana deslizante de 2048 tokens. Toma caracteristicas post-PLE de cinco capas del modelo objetivo (`target_layer_ids = [19, 23, 27, 31, 35]`, que corresponden a las capas reales `[20, 24, 28, 32, 36]`) mediante los taps `L_i + 1` de SpecForge, y propone bloques de tokens que el modelo objetivo valida.

El entrenamiento consistio en autodestilacion 1:1 alineada con SpecForge (commit de sglang `c19e9c7d19a873498c4fee1d789596c1a2b6e6f0`) sobre aproximadamente 30.000 trayectorias nativas de etiquetas think, codigo y llamadas a herramientas generadas por Qwen4-35B-A3B-MIVFP4e. La funcion objetivo combina la perdida Base Unary ponderada por posicion (D-PACE) con una perdida de entropia cruzada de transiciones de `CandidateSelector` (`predecessor_codebook`, `successor_codebook`, `hidden_projection`, `selector_top_k = 16`, `selector_rank = 256`, `selector_stop_gradient = false`), actualizando conjuntamente los 80 tensores del borrador mientras se mantienen congelados `embed_tokens` y `lm_head` del modelo objetivo. El checkpoint deriva de `incoai/Qwen4-35B-A3B-DFlash2`, a su vez ajustado desde `RadixArk/Qwen4-35B-A3B-Dflash2`.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa por difusion de bloques, verificadas por el modelo objetivo Qwen4-35B-A3B.
- Aceleracion de cargas de trabajo con modo de razonamiento activado (`enable_thinking=true`): el autor reporta una mejora del 4,4 % en aceptacion efectiva (`W2_SEEDED AL` 3,0274 frente a 2,9008 en v1) y entre 8,7 y 11,6 tok/s adicionales en razonamiento extendido.
- Soporte de trayectorias de codigo y matematicas, aunque en ese escenario el autor recomienda la variante v1 (4,5823 frente a 4,3718 de aceptacion efectiva, un 4,8 % mejor).
- Soporte de flujos de llamadas a herramientas (tool calling): el flujo "Claude Code" se mide en 11,35 s con 11/11 aciertos, empatado con v1 (11,30 s).
- Compatibilidad con inferencia determinista a temperatura 0 y con concurrencia por lotes (`B=4`), donde v1 obtiene 572,60 tok/s frente a 547,15 tok/s de v2 (4,7 % superior).
- Capacidades multilingues: no disponibles en la informacion proporcionada (la model card menciona una validacion `zh_think` con ganancia de +0,067 en aceptacion, pero no declara un conjunto de idiomas soportados).

## Casos de uso

- Aceleracion de inferencia en modo razonamiento: emparejar este borrador con Qwen4-35B-A3B y activar `enable_thinking=true` para reducir la latencia de respuestas largas con cadenas de pensamiento; es el escenario donde v2 supera a v1 con un +4,4 % de aceptacion efectiva y hasta +11,6 tok/s.
- Servicio de razonamiento extendido en produccion: el autor mide 290,9 tok/s globales y 288,3 tok/s en modo think en la prueba `w2_extra`, lo que lo hace adecuado para asistentes que generan explicaciones largas y necesitan throughput sostenido.
- Flujos agente con llamadas a herramientas: integrado en pipelines tipo Claude Code, el borrador mantiene 11/11 llamadas correctas en 11,35 s, por lo que sirve para agentes que encadenan tool calling sin penalizacion perceptible frente a v1.
- Despliegue en Apple Silicon con `ninfer-metal`: el autor proporciona un checkpoint Q8 pre-tileado (`scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2`, ~524 MiB, SQNR 45,188 dB, 0 FWHT64) listo para ejecutar en M5, evitando la conversion manual desde BF16.
- Evaluacion y desarrollo de tecnicas de decodificacion especulativa: al publicar SHA-256, configuracion de taps, hiperparametros del selector y splits de validacion, el repo sirve como referencia reproducible para investigar difusion de bloques y destilacion de borradores.
- Generacion de codigo y matematicas en modo determinista: aunque el autor recomienda v1 para este caso, v2 puede emplearse cuando se prioriza una unica pareja de checkpoints para todos los flujos; en `ValLong60 code_t00` obtiene 5,2375 frente a 5,1828 de v1 (+0,0547).
- Concurrencia moderada en servidores: con `B=4` alcanza 547,15 tok/s, suficiente para cargas multi-cliente ligeras, aunque v1 rinde un 4,7 % mas en ese regimen.

## Benchmarks y rendimiento

Comparativa en vivo (`:29183`) entre las variantes Q8 de v1 y v2:

| Carga de trabajo | v1 (incoai-Q8) | v2 (ThinkDistill-Q8) | Ganador |
|---|---:|---:|---|
| `W2_SEEDED` AL (`enable_thinking=true`) | 2,9008 | 3,0274 | v2 (+4,4 %) |
| `w2_extra` razonamiento extendido | 281,7 / 276,7 tok/s | 290,9 / 288,3 tok/s | v2 (+8,7 a +11,6 tok/s) |
| `W1_SEEDED` AL (codigo/matematicas) | 4,5823 | 4,3718 | v1 (+4,8 %) |
| `W3` flujo de herramientas Claude Code | 11,30 s (11/11) | 11,35 s (11/11) | empate |
| `W4` `T=0` AL (comprobacion de 3 rondas) | 6,1021 | 4,4435 | v1 (+37,3 %) |
| `Conc B=4` (mediana de 3 rondas) | 572,60 tok/s | 547,15 tok/s | v1 (+4,7 %) |

Ganancias de aceptacion sin varianza sobre trayectorias fijas (v2 frente a incoai v1):

| Split de validacion | incoai v1 | DFlash2-v2 (30K) | Delta |
|---|---:|---:|---:|
| `Val150 th_AL` | 5,0388 | 5,0987 | +0,0599 |
| `ValLong60 th_AL` | 4,8891 | 5,0102 | +0,1211 |
| `ValLong60 code_t00` | 5,1828 | 5,2375 | +0,0547 |
| `w1_rust AL_t00` | 4,167 | 4,350 | +0,183 |
| `w2_raft` | 3,293 | 3,446 | +0,153 |
| `zh_think` | 2,383 | 2,450 | +0,067 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores miden aceptacion del borrador y throughput de decodificacion especulativa, no calidad del modelo objetivo.

## Requisitos de hardware

- VRAM para el borrador: ~754 MiB en BF16; ~524 MiB en la variante Q8 `.miv` (SQNR 45,188 dB, sin FWHT64). El modelo objetivo Qwen4-35B-A3B requiere memoria adicional no detallada en esta model card.
- GPU recomendadas: no disponibles de forma explicita; el autor documenta ejecucion en Apple Silicon M5 con `ninfer-metal` y menciona compatibilidad con `sglang` y `text-generation-inference` por etiquetas.
- Cabe en GPU de consumo: el borrador en si ocupa menos de 1 GiB, pero el requisito real lo marca el modelo objetivo, cuyos pesos no se detallan aqui.
- Opciones de despliegue: `ninfer-metal` (via artefactos `.miv` Q8 generados con `packer/m5_artifact.py convert`), `sglang` y `text-generation-inference`; la model card marca `inference: false` para carga directa con transformers.
- Latencia y throughput: en `Conc B=4` la pareja con v2 alcanza 547,15 tok/s; en razonamiento extendido 290,9 tok/s globales. El flujo de herramientas completa 11/11 llamadas en 11,35 s.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-v2 (este) | Borrador DFlash2 BF16 | 395.158.784 | No disponible (`sliding_window` 2048) | Mejor en razonamiento (`enable_thinking=true`): +4,4 % AL | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2 | Borrador Q8 pre-tileado | No disponible (~524 MiB) | No disponible | Derivado de v2; recomendado en M5/ninfer-metal para thinking | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v1 | Borrador Q8 desde incoai | No disponible | No disponible | Mejor en codigo/matematicas (+4,8 %), T=0 (+37,3 %) y B=4 (+4,7 %) | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador DFlash2 upstream (SpecForge) | No disponible | No disponible | Base de la que derivan incoai y v2 | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Qwen4-35B-A3B (o su variante MIVFP4e) y un runtime compatible con decodificacion especulativa; la model card indica `inference: false`.
- El rendimiento depende del tipo de carga: v2 mejora el modo pensamiento, pero v1 es claramente superior en codigo/matematicas (+4,8 %), en generacion determinista a `T=0` (+37,3 %) y en concurrencia `B=4` (+4,7 %); elegir mal la variante puede degradar la latencia.
- La aceptacion efectiva del borrador no garantiza la calidad del texto generado; los benchmarks publicados miden aceptacion y throughput, no precision de tareas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la model card; el borrador solo propone tokens que el modelo objetivo verifica, por lo que el riesgo de calidad recae en el modelo grande.
- Idiomas: no se declara un conjunto soportado; solo hay una validacion `zh_think` con ganancia marginal (+0,067).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base (`incoai/Qwen4-35B-A3B-DFlash2`, `RadixArk/Qwen4-35B-A3B-Dflash2`) y del modelo objetivo Qwen4-35B-A3B, no detalladas aqui.
- El checkpoint esta orientado a flujos concretos (`ninfer-metal` en Apple M5, `sglang`, `text-generation-inference`); fuera de esos runtimes la integracion no esta documentada.
- Los datos de rendimiento provienen de pruebas del propio autor en un entorno concreto (`:29183`), sin replicacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/scoltzero/Qwen4-35B-A3B-DFlash2-v2
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo base upstream: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante cuantizada del objetivo: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e
- Borrador Q8 v2: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2
- Borrador Q8 v1: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v1
- Repositorio DFlash: https://github.com/z-lab/dflash
