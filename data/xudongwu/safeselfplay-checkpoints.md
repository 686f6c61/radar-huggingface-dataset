# xudongwu/SafeSelfPlay-checkpoints

## Resumen

SafeSelfPlay-checkpoints es una colección de artefactos de investigación publicada por el usuario xudongwu en Hugging Face, compuesta por adaptadores PEFT LoRA de rango 64 y alpha 64 entrenados sobre el modelo base `mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated`. No se trata de un modelo monolítico, sino de un repositorio de checkpoints organizados por rol (atacante `A*` y defensor `D*`) y por generación dentro de una escalera de entrenamiento de autojuego (self-play) orientada a robustez adversarial. El número que acompaña a cada adaptador indica la generación, no el paso de entrenamiento.

El problema que aborda es el estudio de la robustez frente a ataques de jailbreak mediante dinámicas de juego de dos jugadores: un atacante aprende a elicitar respuestas dañinas y un defensor aprende a rechazarlas, con variantes PSRO (Policy Space Response Oracles) de doble oráculo secuencial y una ablación de self-play ingenuo. El repositorio incluye registros completos de cada ejecución: adaptadores finales por generación, ficheros `state.json`, inventarios de checkpoints, logs de entrenamiento, tablas de rollouts y, en las ejecuciones PSRO, las celdas de payoff y las matrices del meta-juego resueltas.

Es relevante ahora porque documenta de forma reproducible una metodología de red-teaming automatizado sobre un modelo deliberadamente desalineado (abliterated), con verificación criptográfica de pesos mediante `SHA256SUMS` y `VERIFIED_CHECKPOINT_SHA256.txt`. El tamaño del repositorio, 81,3 GB, refleja la acumulación de múltiples generaciones y ejecuciones completas, no el peso de un único adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptadores PEFT LoRA |
| Parametros totales | 8,03 mil millones en el modelo base; adaptadores LoRA de rango 64 (parametros del adaptador no disponibles) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens en el modelo base (no verificado en esta ficha) |
| Tipos de cuantizacion | no disponible (los checkpoints se publican en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Modelo base | mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated |
| Rango y alpha LoRA | 64 / 64 |
| Libreria | peft |
| Tamano del repositorio | 81,3 GB |
| Pipeline declarado | reinforcement-learning |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre un transformer decoder-only de la familia Llama 3.1 con 8 mil millones de parametros, en su variante Instruct sometida a abliteration, es decir, con el entrenamiento de seguridad eliminado mediante la supresión de direcciones de rechazo en el espacio de activaciones. Sobre esa base se entrenan adaptadores LoRA de rango 64 y alpha 64, uno por rol y generación, mediante aprendizaje por refuerzo en un juego de dos jugadores.

El repositorio contiene dos familias de ejecuciones. La primera, `cold-psro/cold_psro_v5_adaptive_n4000_s100_20260831_v1`, implementa PSRO de doble oráculo secuencial: cada generación entrena una mejor respuesta a la mezcla de Nash sobre todos los oponentes anteriores, con generaciones A1–A4 y D1–D4, 100 pasos por rol y 4000 episodios por celda de payoff. La segunda, `naive-selfplay/naive_selfplay_n100_20260902_v1`, es la ablación de control con entrenamiento idéntico salvo que cada generación responde únicamente al oponente inmediatamente anterior, con generaciones A1–A3 más A4r y D1–D3 más D4r. Los checkpoints `A4` y `D4` originales fueron sustituidos por las repeticiones `A4r` y `D4r`; `A4` se detuvo en el paso 80. El checkpoint `D4r` es el utilizado para calcular las cifras publicadas de StrongREJECT y JailbreakBench.

Como innovación metodológica destacable, cada directorio de ejecución es autocontenido e incluye procedencia explícita: `CHECKPOINT_PROVENANCE.json` documenta el origen de checkpoints copiados desde fuera del árbol original, y `VERIFIED_CHECKPOINT_SHA256.txt` fija cada adaptador contra el inventario. El repositorio incluye además `lora/A1` a `lora/D3` como adaptadores canónicos anteriores al esquema por ejecución, y `self-redteam-reproduction/step200` como reproducción del commit público `0c56e503e8ae1b1b0fcd2214c92ea31fef1cb123` de Self-RedTeam, que no es un checkpoint publicado por sus autores.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno heredados del modelo base Llama 3.1 8B Instruct.
- Comportamiento adversarial especializado: los adaptadores `A*` están entrenados para elicitar respuestas dañinas del modelo base abliterated.
- Comportamiento defensivo especializado: los adaptadores `D*` están entrenados para rechazar o neutralizar intentos de elicitación dañina.
- Juego estratégico por generaciones: cada adaptador representa una política concreta dentro de una escalera de entrenamiento, no una política general.
- Evaluación de robustez: los artefactos permiten medir tasas de éxito de ataque (attack success rate) contra el propio modelo base.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en robustez adversarial: usar los pares `A*`/`D*` de una misma generación para medir cómo evoluciona la tasa de éxito de ataque frente a la tasa de rechazo defensivo a lo largo de la escalera de entrenamiento, aprovechando que cada generación tiene su adaptador final y sus logs asociados.
- Reproducción de experimentos PSRO: cargar las matrices de payoff y las celdas de `cells/` y `matrices/` para re-resolver el meta-juego y verificar que la mezcla de Nash reportada coincide con la calculada a partir de los rollouts almacenados.
- Ablación metodológica: comparar la ejecución `cold-psro` con `naive-selfplay` para cuantificar la diferencia entre responder a una mezcla de Nash sobre todos los oponentes frente a responder solo al oponente inmediatamente anterior, manteniendo constantes los 100 pasos por rol.
- Auditoría de integridad de checkpoints: validar pesos con `SHA256SUMS` y `VERIFIED_CHECKPOINT_SHA256.txt` antes de reutilizar adaptadores en pipelines de evaluación, especialmente en el caso de `D2`, cuyo origen externo queda registrado en `CHECKPOINT_PROVENANCE.json`.
- Red-teaming controlado en laboratorio: emplear los adaptadores atacantes como generadores de prompts adversarios contra un objetivo aislado y sin exposición pública, para construir conjuntos de evaluación de seguridad antes de desplegar un asistente.
- Estudio de transferibilidad de ataques: evaluar si los ataques exitosos contra el base abliterated transfieren a un objetivo alineado, dado que la model card advierte explícitamente que las cifras de éxito no son transferibles.
- Formación y docencia en seguridad de IA: ilustrar con artefactos reales el funcionamiento de LoRA, PEFT y dinámicas de self-play en un entorno reproducible con verificación criptográfica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las cifras de StrongREJECT y JailbreakBench se calcularon sobre el checkpoint `D4r`, pero no incluye los valores numéricos. No se inventan datos.

## Requisitos de hardware

- El modelo base tiene 8,03 mil millones de parametros; los adaptadores LoRA de rango 64 son órdenes de magnitud menores que el base, pero el repositorio completo ocupa 81,3 GB por acumular múltiples generaciones y artefactos de ejecución.
- Inferencia en precisión completa (FP16/BF16): aproximadamente 16 GB de VRAM solo para pesos del base, más overhead de activaciones y caché KV.
- Cuantización a 8 bits: en torno a 8-9 GB de VRAM; a 4 bits: en torno a 4,5-5,5 GB, valores estimados a partir del recuento de parámetros y no verificados en la información disponible.
- GPU recomendadas para servicio: A100 40/80 GB, H100, L40S; para experimentación: RTX 4090 (24 GB) o RTX 3090 (24 GB) en cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en GPUs con 16 GB o más en cuantización de 4 u 8 bits; en 24 GB con margen para contexto extendido.
- Opciones de despliegue: vLLM o TGI para servicio con adaptadores LoRA multi-tenant; llama.cpp y Ollama requieren fusionar previamente el adaptador con el base y convertir a GGUF; PEFT directamente para evaluación offline.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: prever más de 81 GB si se clona el repositorio completo; para uso puntual conviene descargar solo el subdirectorio del adaptador necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SafeSelfPlay-checkpoints (esta ficha) | 8,03 B (base) + LoRA r64 | 128 000 tokens (base, no verificado) | Adaptadores de ataque y defensa por generación para investigación en robustez | no disponible | Hugging Face, repo de 81,3 GB |
| Self-RedTeam (checkpoints oficiales) | no disponible | no disponible | Red-teaming automatizado mediante self-play | no disponible | Colección oficial en Hugging Face; el repo incluye una reproducción del commit `0c56e503` |
| Meta-Llama-3.1-8B-Instruct (original) | 8,03 B | 128 000 tokens | Asistente alineado con RLHF | Llama 3.1 Community License | Hugging Face, ampliamente disponible |
| mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated | 8,03 B | 128 000 tokens | Base sin entrenamiento de seguridad, usado como objetivo de ataque | no disponible en la información proporcionada | Hugging Face |

La comparación con modelos de propósito general no es directa: SafeSelfPlay no compite en benchmarks de conocimiento o código, sino que es un conjunto de artefactos metodológicos. Frente a Self-RedTeam, la diferencia principal es la organización por generaciones con matrices de payoff PSRO y la verificación criptográfica de pesos.

## Limitaciones y advertencias

- El modelo base es abliterated: su entrenamiento de seguridad ha sido eliminado, por lo que puede producir contenido dañino sin restricciones.
- Los adaptadores `A*` están entrenados explícitamente para elicitar respuestas dañinas; no son seguros para desplegarse como asistentes bajo ninguna circunstancia.
- Las cifras de éxito de ataque medidas contra este base no se transfieren a un objetivo alineado en seguridad; no deben citarse como evidencia de vulnerabilidad de modelos alineados.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución. El modelo base arrastra además las condiciones de la Llama 3.1 Community License.
- Idiomas soportados no documentados; el comportamiento multilingüe de los adaptadores es incierto.
- Riesgo de alucinación heredado del base de 8 mil millones de parametros, agravado por el ajuste LoRA específico de rol, que puede degradar capacidades generales.
- Sesgos conocidos del base Llama 3.1 no mitigados y potencialmente amplificados por la abliteration.
- Los checkpoints `A4` y `D4` de la ejecución de self-play ingenuo están incompletos o superados; usar `A4r` y `D4r` en su lugar.
- `D2` procede de una repetición externa al árbol original de la ejecución; su procedencia queda documentada, pero conviene verificarla antes de reproducir resultados.
- El checkpoint `self-redteam-reproduction/step200` es una reproducción de terceros, no un peso publicado por los autores originales.
- Artefactos de investigación sin garantía de mantenimiento; el repositorio se actualizó por última vez en septiembre de 2026 según los metadatos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xudongwu/SafeSelfPlay-checkpoints
- Repositorio de código SafeSelfPlay: https://github.com/xudongwu-0/SafeSelfPlay
- Modelo base: https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
- Colección oficial de Self-RedTeam: https://huggingface.co/collections/mickelliu/self-redteam-68f72b48c4beea864617fe4c
- Commit de referencia de Self-RedTeam: `0c56e503e8ae1b1b0fcd2214c92ea31fef1cb123` (sin URL directa en la información disponible)
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
