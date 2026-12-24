# Toby-NoSkillSon/heimdall-decider-v13

## Resumen

Heimdall Decider V13 es un modelo de clasificacion de texto derivado de jhu-clsp/mmBERT-base, un encoder ModernBERT multilingue de 22 capas, 768 de dimension oculta y vocabulario de 256k tokens, con un maximo de 3.648 tokens de contexto. Lo desarrolla el usuario Toby-NoSkillSon como componente central de Heimdall, un asistente de voz para macOS que funciona en el propio dispositivo. El modelo resuelve un problema concreto de los asistentes de voz: decidir en cada turno de una conversacion transcrita si lo que se dice va dirigido al asistente, si el hablante aun no ha terminado de hablar o si se trata de voz de fondo o dirigida a otra persona.

Esta tarea, conocida como turn-taking y addressee detection, permite sustituir la palabra de activacion rigida por una conversacion manos libres mas natural. Sobre el encoder se anaden cuatro cabezas de clasificacion ligeras en FP32: `decision` (3 clases: send, wait, not_for_heimdall), `ack` (15 clases para confirmaciones breves), `suggest` (2 clases) y `command` (2 clases). El modelo se distribuye en dos formatos, un W8A8 INT8 de unos 320 MB orientado a inferencia nativa en Metal 4 NAX (M5 y posteriores) y Accelerate en CPU (M1-M4), y una version BF16 de unos 612 MB para evaluacion de referencia.

Su relevancia actual radica en que ofrece un rendimiento medido sobre 12.605 turnos reales de validacion, con una tasa de recall del 94,10%, una tasa de falsos despertares de 28 por cada 1.000 negativos y una latencia p50 de 5,69 ms en un M5 Max, lo que lo hace viable para decidir turnos en tiempo real en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT (mmBERT-base), 22 capas, dimension oculta 768, vocabulario 256k, mas 4 cabezas de clasificacion FP32 |
| Parametros totales | no disponible (el encoder base mmBERT-base no especifica el recuento exacto en la informacion disponible; el artefacto BF16 ocupa ~612 MB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | hasta 3.648 tokens |
| Tipos de cuantizacion | INT8 W8A8 (hybrid3), BF16 troncal con cabezas FP32 |
| Idiomas soportados | en, pl, de, es, fr, it, nl, pt, ru, uk |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16); binarios propios `emb.bin`, `trunk.bin`, `layout.json` (W8A8 INT8) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder ModernBERT multilingue de 22 capas con dimension oculta 768, vocabulario de 256k tokens y soporte de hasta 3.648 tokens de contexto. Sobre ese troncal se han anadido cuatro cabezas de clasificacion ligeras en FP32: `decision` con 3 clases para la accion a tomar, `ack` con 15 clases para seleccionar una confirmacion breve, `suggest` con 2 clases y `command` con 2 clases. El checkpoint distribuido corresponde al paso 3.600 de entrenamiento.

La calibracion esta bloqueada en `calibration.json` y se ajusto sobre el split de validacion reservado con la politica `recall_first_f2_locked`: temperatura 1,75 y umbral `p_send_cutoff` de 0,33. La regla de despacho aplica `softmax(logits / 1.75)` a la cabeza `decision` y emite `send` cuando `p_send >= 0.33` o cuando el argmax es `send`; en caso contrario emite `wait` si `p_wait > p_not_for_heimdall`, y `not_for_heimdall` en el resto. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La cuantizacion W8A8 hybrid3 reduce el artefacto a unos 320 MB manteniendo una paridad del 99,83% de acuerdo de accion y del 99,87% de acuerdo de argmax frente a BF16, con una KL media de 0,000652. Todos los ficheros del repositorio estan listados en `SHA256SUMS` para verificacion de integridad.

## Capacidades

- Clasificacion de turnos de conversacion en tres clases: `send` (dirigido al asistente y completo), `wait` (dirigido al asistente pero en curso) y `not_for_heimdall` (voz de fondo, medios, llamadas, menciones en tercera persona o dirigido a otra persona).
- Seleccion de confirmaciones breves mediante la cabeza `ack` de 15 clases, por ejemplo "On it." o "Let me check.".
- Deteccion de direccionamiento (addressee detection) en transcripciones rodantes de conversaciones.
- Clasificacion binaria auxiliar mediante las cabezas `suggest` y `command`.
- Soporte multilingue en diez idiomas: ingles, polaco, aleman, espanol, frances, italiano, neerlandes, portugues, ruso y ucraniano.
- Inferencia en el propio dispositivo con formatos optimizados para Apple Silicon: Metal 4 NAX en M5 y posteriores y Accelerate CPU en M1-M4.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso por si mismo.

## Casos de uso

- Asistente de voz en macOS sin palabra de activacion: el modelo clasifica cada fragmento de la transcripcion y decide si actuar, esperar o ignorar, permitiendo conversaciones manos libres mas naturales que con un wake word rigido.
- Filtrado de voz de fondo y medios: al etiquetar como `not_for_heimdall` la television, llamadas telefonicas o conversaciones ajenas, evita despertares espurios del asistente.
- Gestion de turnos en conversaciones multi-participante: distingue cuando un hablante esta a mitad de frase (`wait`) y cuando ha terminado (`send`), reduciendo interrupciones prematuras.
- Confirmaciones habladas inmediatas: la cabeza `ack` permite emitir una confirmacion breve mientras el asistente procesa la orden, mejorando la sensacion de respuesta inmediata.
- Despliegue en portatiles Apple sin GPU dedicada: el formato W8A8 de 320 MB y la latencia p50 de 5,69 ms en M5 Max lo hacen apto para ejecucion local con bajo consumo de memoria.
- Investigacion sobre addressee detection y turn-taking multilingue: sirve como punto de partida con licencia MIT y evaluacion publicada sobre 12.605 turnos reales.
- Integracion en pipelines de transcripcion en tiempo real: como clasificador de texto puro puede insertarse tras un ASR para enrutar segmentos hacia acciones del asistente.

## Benchmarks y rendimiento

Evaluacion sobre 12.605 turnos reales de validacion reservada (paso 3.600, formato W8A8):

| Metrica | Valor |
|---|---|
| Recall | 94,10% (MRR 5,90%) |
| Precision | 79,56% |
| F2 | 0,9078 |
| F1 | 0,8622 |
| Tasa de falsos despertares | 28,0 por cada 1.000 negativos |
| Paridad BF16 vs W8A8 (accion) | 99,83% |
| Paridad BF16 vs W8A8 (argmax) | 99,87% |
| KL media BF16 vs W8A8 | 0,000652 |
| Latencia M5 Max NAX W8A8 | 5,69 ms p50, 21,63 ms p95 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 320 MB para el formato W8A8 y 612 MB para el BF16 troncal con cabezas FP32.
- GPU recomendadas: el diseno apunta a Apple Silicon, con Metal 4 NAX en M5 y posteriores y Accelerate CPU en M1-M4; el formato BF16 puede ejecutarse en MLX o PyTorch para evaluacion.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon dado el reducido tamano; no se ha indicado soporte especifico para GPUs NVIDIA en la informacion disponible.
- Opciones de despliegue: runtime nativo de Heimdall con Metal 4 NAX y Accelerate CPU; MLX o PyTorch para el checkpoint BF16. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 5,69 ms p50 y 21,63 ms p95 en un M5 Max con el formato W8A8 y aceleracion NAX. El throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Heimdall Decider V13 | no disponible (encoder 22 capas, 768 oculto, vocabulario 256k) | 3.648 tokens | Clasificacion de turnos y addressee detection | MIT | Hugging Face, checkpoint en dos formatos |
| jhu-clsp/mmBERT-base | no disponible | hasta 8.192 tokens (segun model card del base, no verificable en esta informacion) | Encoder multilingue base | MIT | Hugging Face |
| Otros clasificadores de turn-taking | no disponible | no disponible | Deteccion de turno en asistentes de voz | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un clasificador, no un generador: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La precision del 79,56% implica una tasa apreciable de falsos positivos; la tasa de falsos despertares de 28 por cada 1.000 negativos puede ser sensible en entornos con ruido o television de fondo.
- El umbral `p_send_cutoff` de 0,33 y la temperatura 1,75 estan fijados con una politica orientada a recall; ajustarlos sin recalibrar puede degradar el equilibrio precision-recall.
- La evaluacion se realizo sobre 12.605 turnos de un unico dominio (asistente de voz en macOS); el rendimiento fuera de ese escenario no esta verificado.
- El soporte multilingue abarca diez idiomas, pero no se detallan metricas por idioma, por lo que el rendimiento en espanol u otros idiomas distintos del ingles no esta cuantificado.
- La cuantizacion W8A8 introduce pequenas diferencias frente a BF16 (paridad del 99,83% en accion y 99,87% en argmax); para aplicaciones sensibles conviene usar BF16.
- El modelo esta disenado para los runtimes nativos de Heimdall; no se ha documentado integracion con servidores de inferencia estandar.
- Aunque la licencia MIT permite uso comercial, el modelo hereda las caracteristicas del encoder base mmBERT-base, por lo que conviene verificar los sesgos multilingues inherentes al pretraining.
- No hay datos publicados sobre latencia en hardware distinto de Apple Silicon ni sobre consumo energetico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Toby-NoSkillSon/heimdall-decider-v13
- Modelo base jhu-clsp/mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Proyecto Heimdall: https://tobynoskillson.com/heimdall
