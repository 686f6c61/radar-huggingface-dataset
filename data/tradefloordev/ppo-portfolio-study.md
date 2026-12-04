# tradefloordev/ppo-portfolio-study

## Resumen

`tradefloordev/ppo-portfolio-study` es un conjunto de cinco políticas PPO entrenadas con Stable-Baselines3 sobre el entorno `Tradefloor/Portfolio-v0`, un simulador de gestión de cartera del proyecto tradefloor. No es un modelo de lenguaje ni una red neuronal de gran tamano: es un estudio reproducible de aprendizaje por refuerzo (RL) aplicado a un problema de asignación de activos con 8 acciones, episodios de 20 días y 6 pasos por día, con acciones de asignación de hasta 2x apalancamiento.

El autor lo publica como referencia negativa: ninguna de las cinco políticas superó a una cartera de pesos iguales en los 100 mercados simulados de validación. Cada ejecución perdió frente a equal weight en entre 79 y 88 de esos 100 mercados, con un turnover de 40 a 54 veces el valor inicial de la cuenta por episodio, frente a 1,35 de equal weight. Los costes de transacción se comen cualquier ganancia.

La relevancia es metodológica: el diseno experimental se fijó antes de ejecutar los entrenamientos, se reportan las cinco semillas, y los pesos se publican en safetensors sin pickles, de modo que cargar una política no ejecuta código. Sirve como baseline honesto para quien investigue RL en finanzas y como ejemplo de cómo documentar resultados negativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (política y función de valor) sobre observaciones del entorno, vía `MlpPolicy` de Stable-Baselines3 |
| Parametros totales | no disponible (depende de la dimensionalidad de observación y acción del entorno; no se publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno con episodios de 20 días x 6 pasos = 120 pasos) |
| Tipos de cuantizacion | no aplica; pesos en safetensors en precisión de entrenamiento (float32) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT o Apache-2.0 (`license: other`, `license_name: mit-or-apache-2.0`) |
| Formato de pesos | `policy.safetensors` por ejecución, más `vecnormalize.json` y `train.json` |

## Arquitectura y entrenamiento

Cada política es un `MlpPolicy` de Stable-Baselines3 2.9.2 con PPO. El entrenamiento usa `VecNormalize` con normalización de observaciones y recompensas y recorte de observaciones en 10. Hiperparámetros: 200.704 pasos por ejecución (200.000 solicitados, ejecutados en rollouts completos de 2.048 pasos), `n_steps=2048`, `batch_size=256`, `learning_rate=3e-4`, `gamma=0.99`, `gae_lambda=0.95`, `ent_coef=0`. Las cinco ejecuciones solo difieren en la semilla de la política (0 a 4). Cada una tardó unos 40 minutos en un Mac con Apple silicon, solo CPU.

El entorno es `Tradefloor/Portfolio-v0` con ajustes por defecto: 8 acciones, 20 días de 6 pasos, acciones de asignación con apalancamiento de hasta 2x, recompensa de log-return y preset `pt-v22` de tradefloor 0.12.0. Los mercados de entrenamiento son las semillas 0 a 255, agrupadas. La evaluación se hace sobre las 100 semillas de `tradefloor.gym.HELD_OUT_SEEDS`, con acciones deterministas. El diseno, incluido el test estadístico, se fijó antes de cualquier ejecución.

## Capacidades

- Asignación de cartera en el entorno simulado `Tradefloor/Portfolio-v0`: produce un vector de asignación sobre 8 activos con apalancamiento de hasta 2x.
- Política determinista: la evaluación se realiza con `deterministic=True`, sin muestreo estocástico.
- Integración con Gymnasium: el entorno se registra importando `tradefloor.gym` y se instancia con `gym.make`.
- Carga segura de pesos: `policy.safetensors` se carga con `safetensors.torch.load_file`; no hay pickles, por lo que cargar una ejecución no ejecuta código.
- Reproducibilidad: `train.json` por ejecución registra ajustes, semillas de entrenamiento y versiones de librerías; `vecnormalize.json` guarda media y varianza de observaciones.
- Evaluación estandarizada: `rl.evaluate_policy` con `seeds=tradefloor.gym.HELD_OUT_SEEDS` y resumen por política.
- No soporta tool calling, agentes, multilingüismo, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Baseline negativo en investigación de RL financiero: sirve para comparar nuevos algoritmos o recompensas contra un PPO estándar ya evaluado en 100 mercados held-out, con resultados publicados y código de puntuación reproducible.
- Estudio de costes de transacción: el turnover de 40 a 54 veces el valor de la cuenta por episodio frente a 1,35 de equal weight permite analizar cómo una penalización de turnover o un presupuesto mayor podrían cambiar el resultado, tal como sugiere el autor.
- Validación de pipelines de RL: el flujo de carga (descarga con `snapshot_download`, `PPO` de SB3, `load_file` de safetensors, `Frozen` para las estadísticas de VecNormalize) es un ejemplo funcional de despliegue sin pickles.
- Docencia y divulgación: caso concreto de diseno experimental preregistrado y reporte de todas las semillas, útil para ensenar buenas prácticas en ML empírico.
- Generación de datasets offline: el grupo de datasets `tradefloordev/tradefloor` en Minari incluye episodios del mismo entorno, uno de ellos actuado por PPO seed 0, para entrenamiento offline o imitación.
- Pruebas de regresión de entornos: al fijar tradefloor 0.12.0, las puntuaciones son exactas; sirve para detectar cambios de comportamiento si una versión posterior altera el modelo de mercado.

## Benchmarks y rendimiento

Puntuación sobre los 100 mercados de `tradefloor.gym.HELD_OUT_SEEDS`, retornos por episodio de 20 días, turnover como valor negociado sobre patrimonio neto inicial. "vs equal weight" cuenta los mercados en que la política supera a equal weight, con test de signos bilateral exacto.

| Política | Mediana % | Media % | Peor % | Drawdown máx. % | Turnover | vs equal weight |
|---|---:|---:|---:|---:|---:|---|
| cash | 0,000 | 0,000 | 0,000 | 0,000 | 0,00 | 39-61, p=0,035 |
| equal weight | 1,079 | 0,861 | -9,155 | 12,579 | 1,35 | referencia |
| random actions | -6,233 | -6,501 | -16,869 | 17,667 | 70,45 | 0-100, p<1e-29 |
| PPO seed 0 | -0,807 | -1,230 | -12,060 | 12,623 | 40,56 | 12-88, p<1e-14 |
| PPO seed 1 | -1,219 | -1,254 | -15,509 | 15,562 | 43,58 | 21-79, p<1e-8 |
| PPO seed 2 | -0,637 | -1,013 | -14,703 | 14,703 | 42,54 | 20-80, p<1e-8 |
| PPO seed 3 | -1,425 | -1,799 | -15,232 | 17,633 | 48,37 | 12-88, p<1e-14 |
| PPO seed 4 | -1,635 | -1,765 | -14,327 | 18,916 | 53,52 | 12-88, p<1e-14 |

## Requisitos de hardware

- Entrenamiento: unos 40 minutos por ejecución en un Mac con Apple silicon, solo CPU; no requiere GPU.
- Inferencia: carga y ejecución en CPU; el modelo es una MLP pequena cuyo tamano depende de la dimensionalidad del entorno, no publicada.
- VRAM estimada: no disponible; al ser una MLP y ejecutarse en CPU en el ejemplo oficial, no se reporta consumo de VRAM.
- GPU recomendadas: no aplica para este estudio; cualquier GPU compatible con PyTorch serviría, pero no se documenta.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer, aunque no se aportan medidas.
- Opciones de despliegue: Stable-Baselines3 2.9.2 con `tradefloor[rl]==0.12.0`, `safetensors` y `huggingface_hub`; el ejemplo oficial usa `device="cpu"`. No se documenta vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ppo-portfolio-study (este) | PPO + MLP | Tradefloor/Portfolio-v0 | no disponible | 120 pasos/episodio | MIT o Apache-2.0 | Hugging Face |
| random actions (baseline del estudio) | Política aleatoria | Tradefloor/Portfolio-v0 | no aplica | 120 pasos/episodio | MIT o Apache-2.0 | Incluido como referencia en el estudio |
| equal weight (baseline del estudio) | Regla fija | Tradefloor/Portfolio-v0 | no aplica | 120 pasos/episodio | MIT o Apache-2.0 | Incluido como referencia en el estudio |
| Otras políticas RL financieras públicas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los mercados son simulados por el modelo de tradefloor, no precios reales; los resultados no trasladan directamente a mercados reales.
- Las políticas no son para trading real, tal como advierte el autor.
- Ninguna ejecución superó a equal weight: entre 79 y 88 derrotas de 100 mercados por ejecución, con p<1e-8 o menor en todos los casos.
- El resultado cubre un único entorno, un único algoritmo y un único presupuesto de entrenamiento; no se probaron penalización de turnover, presupuestos mayores ni otros ajustes.
- Las puntuaciones son exactas bajo tradefloor 0.12.0; una versión posterior con otro modelo de mercado puede puntuar distinto las mismas políticas.
- Sesgos conocidos: no se documentan sesgos de datos más allá de la naturaleza simulada del entorno.
- Riesgo de alucinación: no aplica (no es un modelo generativo de texto).
- Restricciones de licencia: doble licencia MIT o Apache-2.0, uso comercial permitido bajo los términos de cualquiera de las dos; consultar el enlace de licencia del repositorio.
- Para producción: la carga es segura (sin pickles), pero el rendimiento financiero demostrado es negativo frente a una regla trivial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tradefloordev/ppo-portfolio-study
- Repositorio tradefloor: https://github.com/simoncoombes/tradefloor
- Script del estudio: https://github.com/simoncoombes/tradefloor/blob/69d8d1e616d52c43ce4de3dcad8810cb95274d58/examples/rl-gymnasium/study.py
- Licencia MIT: https://github.com/simoncoombes/tradefloor/blob/main/LICENSE-MIT
- Dataset Minari: https://huggingface.co/datasets/tradefloordev/tradefloor
