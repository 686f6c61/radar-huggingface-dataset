# trl-lib/Qwen3.5-4B-SelfPlay-Kuhn

## Resumen

Qwen3.5-4B-SelfPlay-Kuhn es un adaptador LoRA de rango 32 sobre el modelo base Qwen/Qwen3.5-4B, publicado por el equipo trl-lib de Hugging Face. No es un modelo de propósito general, sino un artefacto de investigación que demuestra el entrenamiento de auto-juego (self-play) con aprendizaje por refuerzo usando el `AsyncGRPOTrainer` de la librería TRL. El adaptador ha aprendido a jugar al póker de Kuhn, un juego de suma cero de dos jugadores con información imperfecta, jugando contra sí mismo.

El interés del modelo es metodológico: sirve como ejemplo reproducible de cómo aplicar GRPO asíncrono a escenarios multiagente donde el propio modelo ocupa ambos asientos de cada mano. En el 30 por ciento de los grupos de entrenamiento, el modelo se enfrenta a la mejor respuesta exacta a su estrategia actual (el *exploiter*), recalculada cada 5 pasos, una técnica destinada a reducir la explotabilidad de la política aprendida.

La relevancia es acotada: se trata de una prueba de concepto ligada al ejemplo `async_grpo_self_play` del repositorio de TRL, no de un modelo para producción. Su valor está en los registros de entrenamiento y evaluación publicados, que permiten comparar configuraciones de auto-juego y medir explotabilidad frente a una línea base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre transformer Qwen3.5-4B |
| Parametros totales | no disponible (el adaptador LoRA es una fracción del modelo base de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; la receta de servicio usa `--max-model-len 16384` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3.5-4B mediante PEFT con rango LoRA 32. El entrenamiento se realizó con el `AsyncGRPOTrainer` de TRL y el ejemplo `async_grpo_self_play`, con GRPO asíncrono como algoritmo de optimización. La receta concreta: 80 pasos, tasa de aprendizaje constante de 1e-5, 8 partidas por grupo, `--micro-batches 8`, 768 tokens por respuesta, modo de razonamiento desactivado (thinking off por defecto), sobre dos GPU H200 (una para vLLM y otra para el entrenador), con 85 a 95 minutos por ejecución.

La innovación técnica es el esquema de auto-juego con *exploiter*: el modelo ocupa ambos asientos de cada mano y cada asiento recibe su propio rollout y recompensa. En el 30 por ciento de los grupos (`--exploiter-frac 0.3`) el modelo se enfrenta a la mejor respuesta exacta a su estrategia actual, recalculada cada 5 pasos (`--exploiter-steps 5`) con 16 muestras (`--exploiter-samples 16`). Se publican seis ejecuciones (dos configuraciones por tres semillas) en ramas separadas, cada una con el adaptador del paso 80, los registros de Trackio y la evaluación de cada checkpoint.

## Capacidades

- Juego del póker de Kuhn: el adaptador produce acciones legales (pasar, apostar, igualar) en el juego de dos jugadores con información imperfecta.
- Generación de texto conversacional heredada del modelo base Qwen3.5-4B, aunque el ajuste está orientado exclusivamente a la tarea de juego.
- Reducción drástica de respuestas ilegales: el modelo base falla al dar una jugada legal en el 56 por ciento de sus respuestas; los adaptadores entrenados, en casi ninguna.
- Modo de razonamiento desactivado durante el entrenamiento (thinking off), por lo que el adaptador no está optimizado para cadenas de pensamiento largas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo específicas para este adaptador.

## Casos de uso

- Reproducción de investigación en RL multiagente: permite replicar el experimento de auto-juego con GRPO asíncrono usando la receta y los registros publicados, comparando las seis configuraciones por semilla.
- Estudio de explotabilidad: sirve para analizar cómo evoluciona la explotabilidad de una política aprendida frente a la mejor respuesta, con valores medidos (0,167 a 0,417 chips por mano en el paso 80).
- Docencia sobre información imperfecta: el póker de Kuhn es un entorno mínimo y bien definido para enseñar equilibrio de Nash, explotabilidad y auto-juego.
- Evaluación de infraestructura de RL: el ejemplo documenta un despliegue con vLLM sirviendo el modelo base con el adaptador y un entrenador separado, útil para dimensionar pipelines de RLHF/RL.
- Punto de partida para otros juegos de suma cero: la receta `async_grpo_self_play` es adaptable a otros entornos de dos jugadores cambiando el parámetro `--game`.
- Servicio con adaptadores LoRA en vLLM: demuestra el patrón de servir un modelo base con `--enable-lora --max-lora-rank 32` y múltiples adaptadores registrados como módulos.

## Benchmarks y rendimiento

Los datos publicados miden explotabilidad (chips por mano que gana la mejor respuesta contra la estrategia), donde 0 corresponde al equilibrio de Nash, 0,27 a 0,28 al modelo base y 0,46 a un jugador aleatorio.

| Rama | Configuracion | Explotabilidad en el paso 80 |
|---|---|---|
| `plain-seed42` | auto-juego simple | 0,329 |
| `plain-seed1` | auto-juego simple | 0,417 |
| `plain-seed2` | auto-juego simple | 0,417 |
| `exploiter-seed42` | 30 % de grupos contra el exploiter | 0,380 |
| `exploiter-seed1` | 30 % de grupos contra el exploiter | 0,167 |
| `exploiter-seed2` | 30 % de grupos contra el exploiter | 0,168 |

El adaptador de `main` (exploiter-seed1, paso 80) juega una estrategia pura: nunca apuesta y solo iguala con el rey. Es difícil de explotar frente al modelo base, pero no es un equilibrio, que mezclaría sus movimientos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 4B parámetros y el adaptador LoRA añade una fracción pequeña, por lo que en precisión completa rondaría los 8-10 GB y en cuantización de 4 bits podría situarse en torno a 3-4 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el entrenamiento documentado usa dos H200 (una para vLLM, otra para el entrenador). Para inferencia basta una GPU de gama media-alta.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en cuantización, aunque el autor no lo confirma.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules selfplay=trl-lib/Qwen3.5-4B-SelfPlay-Kuhn`; el ecosistema PEFT permite cargar el adaptador sobre el modelo base.
- Latencia y throughput: no disponibles; el entrenamiento completo tarda de 85 a 95 minutos por ejecución de 80 pasos en la configuración descrita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SelfPlay-Kuhn (este) | LoRA r32 sobre 4B | no disponible (servicio a 16384) | Póker de Kuhn (auto-juego) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Propósito general | no disponible | Hugging Face |
| Resto de ramas del mismo ejemplo (plain-seed*, exploiter-seed*) | LoRA r32 sobre 4B | no disponible | Póker de Kuhn | apache-2.0 | Hugging Face |

No se dispone de información sobre otros adaptadores de auto-juego comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el adaptador está entrenado exclusivamente para el póker de Kuhn; su comportamiento fuera de ese entorno no está caracterizado.
- Estrategia pura, no equilibrio: el adaptador de `main` nunca apuesta y solo iguala con el rey, lo que lo aleja del equilibrio de Nash pese a su baja explotabilidad.
- Alta varianza entre semillas: la explotabilidad oscila entre 0,167 y 0,417 según la semilla, lo que indica sensibilidad al inicializado y al muestreo.
- Sin datos de sesgo, alucinación ni comportamiento multilingüe: la model card no documenta evaluaciones de seguridad ni de calidad general.
- Licencia apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- Artefacto de investigación: no está pensado para producción ni para tareas de generación de texto abiertas; los registros de evaluación se limitan al juego.
- Modo de razonamiento desactivado en entrenamiento: no se ha optimizado para tareas que requieran cadenas de pensamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trl-lib/Qwen3.5-4B-SelfPlay-Kuhn
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Ejemplo de TRL `async_grpo_self_play`: https://github.com/huggingface/trl/tree/main/examples/async_grpo_self_play
- Panel de Trackio con las curvas de entrenamiento: https://huggingface.co/spaces/trl-lib/self-play-kuhn-trackio
- Póker de Kuhn (Wikipedia): https://en.wikipedia.org/wiki/Kuhn_poker
