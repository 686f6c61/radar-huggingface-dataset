# trl-lib/Qwen3.5-4B-SelfPlay-Kuhn

## Resumen

Qwen3.5-4B-SelfPlay-Kuhn es un adaptador LoRA de rango 32 sobre el modelo base Qwen/Qwen3.5-4B, publicado por el equipo trl-lib de Hugging Face. No es un modelo de propósito general, sino un artefacto de investigación que demuestra el entrenamiento de auto-juego (self-play) con el `AsyncGRPOTrainer` de la librería TRL aplicado a un juego de suma cero con información imperfecta: el póker de Kuhn. El adaptador aprende a jugar ambas posiciones de cada mano compitiendo contra sí mismo, con un 30% de los grupos de entrenamiento enfrentados a la mejor respuesta exacta a su estrategia actual (el *exploiter*), recalculada cada 5 pasos.

El modelo base Qwen3.5-4B es un transformer denso de 4.000 millones de parámetros de la familia Qwen; el adaptador añade un delta de bajo rango que no altera el tamaño del modelo servido. El entrenamiento se realizó durante 80 pasos con una tasa de aprendizaje constante de 1e-5, 8 partidas por grupo, 768 tokens por respuesta y el modo de razonamiento (thinking) desactivado, sobre dos GPU H200 (una para vLLM y otra para el entrenador), con un coste de entre 65 y 75 minutos por ejecución.

Su relevancia es metodológica: sirve como referencia reproducible de cómo TRL implementa GRPO asíncrono con auto-juego, cómo se mide la explotabilidad de una estrategia y qué resultados se obtienen con y sin el componente *exploiter*. El adaptador de la rama `main` juega una estrategia pura (nunca apuesta y solo iguala con el rey), lo que lo hace difícil de explotar pero no constituye un equilibrio de Nash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-4B) con adaptador LoRA de rango 32 |
| Parametros totales | 4B en el modelo base; el adaptador LoRA añade un delta de bajo rango (tamaño exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurado en el ejemplo de servicio con vLLM, `--max-model-len 16384`) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3.5-4B, un transformer denso de 4.000 millones de parámetros. La innovación no está en la arquitectura del modelo base, sino en el procedimiento de entrenamiento: GRPO asíncrono con auto-juego. En cada mano de póker de Kuhn, el modelo ocupa ambas posiciones y cada asiento recibe su propio rollout y su propia recompensa. En el 30% de los grupos, el modelo se enfrenta en su lugar a la mejor respuesta exacta a su estrategia actual (el *exploiter*), que se recalcula cada 5 pasos con 16 muestras.

Los hiperparámetros del entrenamiento son: 80 pasos, tasa de aprendizaje constante de 1e-5, LoRA de rango 32, 8 partidas por grupo, `--micro-batches 8`, 768 tokens por respuesta y thinking desactivado. Se ejecutó sobre dos GPU H200 (una dedicada a vLLM para la generación y otra al entrenador), con 65-75 minutos por ejecución. El repositorio incluye seis ramas, cada una con el adaptador del paso 80, los registros de Trackio y la evaluación de cada checkpoint en `eval.jsonl`.

## Capacidades

- Generación de texto conversacional sobre el modelo base Qwen3.5-4B.
- Juego del póker de Kuhn: el adaptador produce jugadas legales en prácticamente todas sus respuestas, frente al 57% de respuestas sin jugada legal del modelo base.
- Estrategia de póker medible: explotabilidad de 0,167 fichas por mano en las ramas `plain-seed1` y `exploiter-seed1`, frente a 0,28 del modelo base y 0,46 de un jugador aleatorio.
- Capacidades heredadas del modelo base (razonamiento, código, multilingüismo) potencialmente conservadas, aunque no evaluadas en la información disponible.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico multi-paso en la información proporcionada.
- No se documenta modo thinking activo; el entrenamiento se realizó explícitamente con thinking desactivado.

## Casos de uso

- Investigación en aprendizaje por refuerzo: reproducir el ejemplo `async_grpo_self_play` de TRL para estudiar cómo el auto-juego y el componente *exploiter* afectan a la explotabilidad de una estrategia en un juego de suma cero con información imperfecta.
- Evaluación de infraestructura de entrenamiento asíncrono: servir el adaptador con vLLM (`--enable-lora --max-lora-rank 32`) y ejecutar `evaluate.py` con 256 partidas y 64 muestras para validar pipelines de GRPO asíncrono de extremo a extremo.
- Docencia y divulgación: ilustrar conceptos de teoría de juegos (equilibrio de Nash, explotabilidad, estrategia pura frente a mixta) con un modelo pequeño y un juego de reglas simples y verificables.
- Comparación de semillas y configuraciones: las seis ramas del repositorio permiten analizar la varianza entre semillas (explotabilidad de 0,167 a 0,417 en auto-juego puro) y el efecto del *exploiter* (0,167 a 0,253).
- Base para experimentos de self-play en otros juegos: el adaptador y el script de entrenamiento sirven como plantilla para extender el método a juegos con espacios de acción mayores.
- Análisis de robustez del modelo base: medir la tasa de respuestas con jugada legal (57% en el base frente a casi el 100% en los adaptadores) como indicador de la capacidad del modelo para ceñirse a un formato estricto.

## Benchmarks y rendimiento

Los únicos datos publicados son las evaluaciones de explotabilidad del juego de Kuhn en el paso 80, por rama:

| Rama | Configuracion | Explotabilidad en el paso 80 (fichas/mano, menor es mejor) |
|---|---|---|
| `plain-seed42` | Auto-juego puro | 0,417 |
| `plain-seed1` | Auto-juego puro | 0,167 |
| `plain-seed2` | Auto-juego puro | 0,358 |
| `exploiter-seed42` | 30% de grupos contra el exploiter | 0,250 |
| `exploiter-seed1` | 30% de grupos contra el exploiter | 0,167 |
| `exploiter-seed2` | 30% de grupos contra el exploiter | 0,253 |
| Modelo base (referencia) | Sin entrenar | 0,280 |
| Jugador aleatorio (referencia) | Estrategia uniforme | 0,460 |
| Equilibrio de Nash (referencia) | Estrategia mixta óptima | 0,000 |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en precisión FP16 requiere aproximadamente 8 GB de pesos; en cuantización de 4 bits, alrededor de 2,5-3 GB. El adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: el entrenamiento documentado usa dos H200 (una para vLLM, otra para el entrenador). Para inferencia basta una GPU con al menos 8-10 GB de VRAM en FP16.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, especialmente con cuantización.
- Opciones de despliegue: vLLM con soporte LoRA (`--enable-lora --max-lora-rank 32 --lora-modules selfplay=...`), tal como documenta la model card. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas en la información disponible.
- Latencia y throughput: no disponibles. El entrenamiento completo de 80 pasos tardó 65-75 minutos por ejecución en el hardware descrito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SelfPlay-Kuhn | 4B + LoRA r32 | 16.384 | Adaptador de auto-juego para póker de Kuhn | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Modelo de propósito general | No disponible | Hugging Face |
| Adaptadores de la misma familia TRL self-play | 4B + LoRA | No disponible | Variantes por semilla y configuración | Apache 2.0 | Ramas del mismo repositorio |

No se dispone de información sobre otros adaptadores de auto-juego comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador de la rama `main` juega una estrategia pura (nunca apuesta y solo iguala con el rey); es difícil de explotar, pero no es un equilibrio de Nash, que requiere mezclar jugadas.
- La explotabilidad varía notablemente entre semillas (0,167 a 0,417 con auto-juego puro), lo que indica alta sensibilidad al azar del entrenamiento.
- El adaptador está especializado en el póker de Kuhn; no se ha evaluado su rendimiento en tareas generales tras el ajuste.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas específicas del adaptador; estas dependerían del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador está pensado como material de investigación y no como componente de producción.
- El repositorio tiene un tamaño de 1,9 GB y muy pocas descargas (10), por lo que no cuenta con validación comunitaria.
- El entrenamiento usó thinking desactivado; no se garantiza un comportamiento correcto si se activa el modo de razonamiento del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trl-lib/Qwen3.5-4B-SelfPlay-Kuhn
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Ejemplo de TRL `async_grpo_self_play`: https://github.com/huggingface/trl/tree/main/examples/async_grpo_self_play
- Panel de Trackio con las curvas de entrenamiento: https://huggingface.co/spaces/trl-lib/self-play-kuhn-trackio
- Póker de Kuhn (Wikipedia): https://en.wikipedia.org/wiki/Kuhn_poker
