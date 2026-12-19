# vipenl26/dflash-target-drift

## Resumen

`dflash-target-drift` es un conjunto de adaptadores LoRA publicados por el usuario vipenl26 (proyecto de curso de IIIT Hyderabad, 2026) para el modelo base Qwen/Qwen3-4B. Su proposito es experimental: modificar el modelo grande (target) para que un drafter congelado de decodificacion especulativa, el DFlash-b16 de z-lab, acierte mas bloques y se reduzca la latencia de inferencia sin tocar los pesos del drafter.

El repositorio no contiene pesos del drafter, solo adaptadores PEFT (safetensors, ~0.1 GB) entrenados con SFT sobre respuestas generadas por el drafter y filtradas por la brecha de log-probabilidades del modelo grande. Los resultados publicados en la model card muestran que el ajuste mejora la velocidad (hasta x1.185 con la regla de aceptacion delta-4) pero degrada la precision entre 1.34 y 2.90 puntos porcentuales, lo que convierte al proyecto en un estudio de compromiso entre velocidad y exactitud mas que en un modelo listo para produccion.

Es relevante como referencia tecnica para quienes investigan decodificacion especulativa con drafters congelados y quieren entender el coste de alinear el target con el drafter, asi como para reproducir el pipeline de evaluacion (GSM8K, MATH-500, HumanEval, MBPP) sobre una RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B) con adaptadores LoRA PEFT (rank 64, alpha 128, dropout 0) en modulos lineales q, k, v, o, gate, up, down de las capas 34 y 35 |
| Parametros totales | 7.34 M de parametros entrenables en los adaptadores (sobre el base Qwen3-4B, cuyos parametros totales no se detallan en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los resultados publicados usan BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA; el base se descarga por separado desde Qwen/Qwen3-4B) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-4B (revision `1cfa9a7208912126459214e8b04321603b3df60c`) y los adaptadores son LoRA de rango 64 y alpha 128 aplicados exclusivamente a las capas 34 y 35 en todos los modulos lineales (q, k, v, o, gate, up, down), lo que suma 7.34 M de parametros entrenables. El drafter utilizado como referencia es z-lab/Qwen3-4B-DFlash-b16 (revision b74e3a3), que permanece congelado y no se incluye en el repositorio.

El entrenamiento es SFT durante 2 epocas con learning rate 1e-4 sobre rollouts liderados por el drafter. En el adaptador `g8k0-sft` se usaron 34,106 de 40,000 respuestas generadas por el drafter DFlash, conservando una prediccion erronea si la brecha del modelo grande era como maximo 8 nats (el 10.3 % de los tokens son solo del drafter); los prompts provienen de Nemotron Post-Training V2 y CodeAlpaca. Los adaptadores `dspark-g4-w1` y `dspark-g4-w3` se entrenaron con 34,706 filas de rollouts del drafter DSpark (DeepSeek, bloque 7) con brecha maxima de 4 nats y pesos 1 y 3 sobre los tokens solo del drafter, respectivamente. Cada carpeta incluye un `training-record.json` con la configuracion completa y el manifiesto de datos.

## Capacidades

- Generacion de texto autoregresiva heredada de Qwen3-4B, evaluada en tareas de razonamiento matematico (GSM8K, MATH-500) y generacion de codigo (HumanEval, MBPP).
- Integracion con decodificacion especulativa mediante el drafter DFlash-b16 (bloque 16) y, para los adaptadores `dspark-g4-*`, con el drafter DSpark (bloque 7).
- Regla de aceptacion opcional `delta-4`: acepta la primera prediccion erronea del drafter si el modelo grande casi coincide (brecha de hasta 4 nats), solo si una prediccion posterior acierta, con un maximo de 2 por bloque y un presupuesto por respuesta. Es una regla con perdida: puede cambiar la respuesta final.
- Modo de pensamiento desactivado ("thinking off") en todas las evaluaciones publicadas; no se documenta el comportamiento con thinking activado.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion en decodificacion especulativa: usar `g8k0-sft` o los adaptadores `dspark-g4-*` como punto de partida para estudiar cuanto se puede acelerar un drafter congelado ajustando el target, comparando tokens por comprobacion, velocidad y tiempo por respuesta frente al modelo original.
- Reproduccion de experimentos academicos: el repositorio de GitHub incluye codigo, tests, scripts de ejecucion, informe final y catalogo de experimentos, lo que permite replicar la evaluacion en GSM8K, MATH-500, HumanEval y MBPP sobre una RTX 3090 en BF16 con decodificacion greedy.
- Analisis de compromiso precision-latencia: sirve para cuantificar el coste en exactitud (-1.34 a -2.90 puntos con la regla estricta y delta-4) frente a la ganancia de velocidad (x1.110 a x1.185) antes de decidir si merece la pena desplegar un esquema de decodificacion especulativa en un servicio real.
- Estudio de reglas de aceptacion con perdida: el adaptador permite evaluar la regla `delta-4` y medir su impacto en la longitud de las respuestas (7.3 % mas largas en `g8k0-sft`) y en el tiempo por respuesta (x0.861 con delta-4 frente a x0.966 con comprobacion estricta).
- Base para experimentos de alineacion target-drafter: los adaptadores `dspark-g4-w1` y `dspark-g4-w3` permiten comparar el efecto del peso sobre tokens solo del drafter (-1.43 y -2.05 puntos respectivamente con el drafter DSpark oficial).
- Docencia y formacion: el proyecto (curso Programming AI Accelerators, IIIT Hyderabad, 2026) incluye blog, diapositivas y un informe final que documentan el metodo completo, util como material de referencia para cursos sobre aceleradores de IA.

## Benchmarks y rendimiento

Resultados publicados en la model card (RTX 3090, decodificacion greedy, BF16; precision sobre 2,240 problemas de GSM8K, MATH-500, HumanEval y MBPP; velocidad en tokens por segundo sobre 160 prompts x 3 ejecuciones; intervalos de confianza al 95 % por bootstrap emparejado; n.s. = no significativo):

| Modelo grande | Comprobacion | Tokens por comprobacion | Velocidad | Tiempo por respuesta | Precision (puntos) |
|---|---|---:|---:|---:|---:|
| Original (referencia DFlash) | estricta | 6.77 | x1.000 | x1.000 | 85.18 % correctas |
| Original | delta-4 | x1.132 | x1.097 | x0.934 | -0.85 [-1.96, +0.31] |
| `g8k0-sft` (LoRA Eval 2) | estricta | x1.035 | x1.110 | x0.966 (n.s.) | -1.34 [-2.41, -0.31] |
| `g8k0-sft` (LoRA Eval 2) | delta-4 | x1.161 | x1.185 | x0.861 | -2.90 [-4.15, -1.65] |
| Full finetune, 36 capas (no subido) | estricta | x1.034 | x1.054 | x0.902 | -3.35 [-4.78, -1.92] |
| Full finetune, 36 capas (no subido) | delta-4 | x1.155 | x1.194 | x0.807 | -5.36 [-6.88, -3.84] |

Notas adicionales de la model card: las respuestas de `g8k0-sft` son un 7.3 % mas largas, por lo que el tiempo por respuesta solo baja un 3.4 % (no significativo). En ambos modelos entrenados el intervalo de precision queda por debajo de cero: entrenar hacia el drafter tambien cambia las decisiones propias del modelo y algunas rompen respuestas. Los adaptadores `dspark-g4-w1` y `dspark-g4-w3`, evaluados con el drafter oficial DSpark (DeepSeek, bloque 7), obtienen -1.43 y -2.05 puntos y x1.015 y x1.000 tokens por comprobacion.

## Requisitos de hardware

- Los adaptadores ocupan ~0.1 GB en disco y se aplican sobre Qwen3-4B en BF16; la VRAM necesaria para inferencia depende del modelo base (no se detalla en la informacion disponible).
- Las evaluaciones publicadas se ejecutaron en una RTX 3090 (24 GB) con BF16 y decodificacion greedy, sin GPU compartida.
- No se documentan requisitos para otras GPU (A100, H100, RTX 4090, etc.) ni estimaciones de VRAM por cuantizacion.
- Despliegue: la model card muestra el uso con `transformers` + `peft` (`PeftModel.from_pretrained` y `merge_and_unload`) y el decodificador oficial DFlash (commit 94e4abc). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la referencia original rinde 6.77 tokens por comprobacion a velocidad x1.000; con `g8k0-sft` y delta-4 se alcanza x1.185 de velocidad y x0.861 de tiempo por respuesta. No se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dflash-target-drift` (`g8k0-sft`) | 7.34 M (LoRA sobre Qwen3-4B) | no disponible | -1.34 puntos (estricta), x1.110 velocidad | apache-2.0 | Hugging Face (adaptadores PEFT) |
| Qwen/Qwen3-4B original (referencia DFlash) | modelo completo (no detallado) | no disponible | 85.18 % correctas, x1.000 | no disponible en la informacion | Hugging Face |
| Full finetune 36 capas (no subido) | todas las capas | no disponible | -3.35 puntos (estricta), x1.054 velocidad | no disponible | no publicado |
| z-lab/Qwen3-4B-DFlash-b16 (drafter) | drafter congelado, bloque 16 | no disponible | drafter de referencia | no disponible en la informacion | Hugging Face (revision b74e3a3) |

## Limitaciones y advertencias

- Solo se evaluo con decodificacion greedy; el muestreo no se probo.
- Un unico modelo grande (Qwen3-4B) y un unico drafter (DFlash-b16); DSpark solo se uso para los adaptadores `dspark-g4-*`.
- La calidad conversacional (MT-Bench) no se evaluo.
- El ajuste degrada la precision de forma significativa: -1.34 puntos con comprobacion estricta y -2.90 con delta-4 en `g8k0-sft`; los intervalos de confianza quedan por debajo de cero.
- La regla `delta-4` es lossy: puede cambiar la respuesta final, y las respuestas son un 7.3 % mas largas, lo que reduce la ganancia real de tiempo por respuesta.
- El repositorio no contiene pesos del drafter; hay que descargar DFlash-b16 por separado.
- El proyecto es un trabajo de curso (2026) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma o contexto en la informacion disponible.
- La licencia apache-2.0 cubre los adaptadores; el uso comercial del modelo base Qwen3-4B depende de su propia licencia, no detallada aqui.
- Las carpetas `guarded-rl-main`, `guarded-rl-lam0` y `eval/` corresponden a una ejecucion posterior (30 de noviembre a 2 de diciembre de 2026) que no aparece en las diapositivas finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vipenl26/dflash-target-drift
- Codigo, tests, scripts, informe final y catalogo de experimentos: https://github.com/vipenl26/dflash-target-drift
- Blog del proyecto: https://vipenl26.github.io/dflash-target-drift/
- Drafter DFlash-b16: https://huggingface.co/z-lab/Qwen3-4B-DFlash-b16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
