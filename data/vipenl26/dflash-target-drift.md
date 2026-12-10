# vipenl26/dflash-target-drift

## Resumen

dflash-target-drift es un conjunto de adaptadores LoRA de PEFT para el modelo objetivo Qwen/Qwen3-4B, disenados especificamente para mejorar la eficiencia de la decodificacion especulativa con el drafter congelado z-lab/Qwen3-4B-DFlash-b16. El objetivo no es mejorar la calidad del modelo, sino hacer que el modelo objetivo sea mas facil de predecir para el drafter, reduciendo el numero de pasos del objetivo necesarios durante la decodificacion especulativa. Es un proyecto de curso desarrollado entre el 10 de octubre y el 3 de diciembre de 2026.

La relevancia tecnica del trabajo reside en su enfoque poco habitual: en lugar de entrenar o ajustar el drafter (la practica habitual en decodificacion especulativa), se ajusta el modelo objetivo con LoRA en las capas 34 y 35, que quedan por encima de las capas de caracteristicas del drafter (1, 9, 17, 25, 33), de modo que las caracteristicas de entrada del drafter no cambian. Se combinan dos lineas de entrenamiento: SFT sobre rollouts liderados por el drafter y RL on-policy con una recompensa que premia respuestas correctas y un termino de "draftabilidad" (tokens por ronda bajo el drafter congelado).

El adaptador principal, `guarded-rl-main`, logra un incremento de throughput de x1.039 (intervalo de confianza del 95 %: 1.005-1.075) con una regla de aceptacion estricta y sin perdida, manteniendo la precision dentro del ruido estadistico (+0.18 puntos). Con una regla relajada (delta-4, con perdida) el throughput sube a x1.159 a costa de una caida de precision de -0.40 puntos. El alcance es acotado: un unico modelo objetivo, un unico drafter y solo decodificacion greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B |
| Parametros totales | 7,34 M por adaptador (rank 64, alpha 128) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | heredada del modelo base Qwen3-4B (no especificada en la informacion disponible) |
| Tipos de cuantizacion | no disponible (adaptadores entrenados y evaluados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA de PEFT) |

## Arquitectura y entrenamiento

Los adaptadores se aplican exclusivamente a las capas 34 y 35 del modelo objetivo Qwen3-4B, sobre todos los modulos lineales (q, k, v, o, gate, up, down), con rank 64, alpha 128 y dropout 0. La eleccion de las capas 34 y 35 es deliberada: quedan por encima de las capas de caracteristicas del drafter DFlash (1, 9, 17, 25, 33), por lo que las caracteristicas de entrada del drafter congelado no se modifican. Cada adaptador tiene 7,34 M parametros.

Se publican cinco adaptadores con tres lineas de entrenamiento. La linea SFT (`g8k0-sft`) entrena 2 epocas con lr 1e-4 sobre 34.106 filas completadas de 40.000 rollouts liderados por el drafter (regla relax-g8-k0-open, aproximadamente un 10 % de tokens generados solo por el drafter). La linea RL on-policy (`guarded-rl-main`) parte de `g8k0-sft` y optimiza una recompensa igual a correcto x (1 + ln tpr), donde tpr es tokens por ronda bajo el drafter DFlash congelado; las respuestas incorrectas reciben recompensa 0, con penalizacion KL de 0,02 respecto al objetivo original, 300 pasos x 8 prompts x 8 muestras, temperatura 1,0 y lr 2e-5, sobre prompts de entrenamiento de MATH, GSM8K y MBPP. El control `guarded-rl-lam0` usa la misma receta pero con recompensa solo por correccion (lambda 0) y KL 0,00701. Los adaptadores `dspark-g4-w1` y `dspark-g4-w3` se entrenaron con rollouts del drafter DSpark (deepseek-ai/dspark_qwen3_4b_block7) con peso 1 y 3 sobre tokens generados solo por el drafter.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen3-4B (matematicas, codigo, problemas de nivel GSM8K, MATH-500, HumanEval y MBPP).
- Aceleracion de decodificacion especulativa: reduce los pases del objetivo necesarios bajo el drafter DFlash-b16, aumentando tokens por ronda.
- Compatibilidad con la regla de aceptacion estricta (sin perdida) y con la regla relajada delta-4 (con perdida).
- Integracion directa con el ecosistema PEFT/transformers mediante `merge_and_unload()` para su uso como objetivo de DFlash.
- No anade capacidades nuevas al modelo base: no hay tool calling, agentes, vision ni audio especificos de estos adaptadores.
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas del modelo base, no evaluadas).

## Casos de uso

- Aceleracion de inferencia en produccion con decodificacion especulativa: fusionar `guarded-rl-main` en Qwen3-4B y usarlo como objetivo de DFlash para obtener un x1.039 de throughput sin perdida de precision, reduciendo coste por token en servicios de generacion de texto.
- Despliegue con regla relajada en escenarios tolerantes a errores: usar delta-4 para alcanzar x1.159 de throughput en tareas donde una caida de -0.40 puntos de precision es aceptable (por ejemplo, generacion de borradores o resumenes no criticos).
- Servicio de razonamiento matematico: el adaptador se entrena con prompts de MATH y GSM8K y mantiene la precision dentro del ruido, por lo que es adecuado para asistentes de resolucion de problemas con latencia reducida.
- Generacion de codigo asistida: a pesar de que HumanEval es el conjunto debil (-3.05 puntos con regla estricta), el adaptador puede usarse en pipelines de autocompletado donde el throughput importa mas que la precision marginal.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible para estudiar el ajuste del objetivo en lugar del drafter, con configuraciones y manifiestos de datos publicados en `training-record.json`.
- Prototipado en GPU de consumo: al ser un adaptador de 7,34 M parametros sobre Qwen3-4B, cabe en una RTX 3090 (la evaluacion se realizo en esa GPU), lo que facilita experimentacion local.
- Benchmarking de reglas de aceptacion: util para comparar reglas estrictas frente a relajadas (delta-4) midiendo el compromiso entre throughput y precision.

## Benchmarks y rendimiento

Resultados en RTX 3090, decodificacion greedy, BF16. Precision sobre 2.240 problemas (GSM8K 1.319, MATH-500 500, HumanEval 164, MBPP 257; limite 2.048 tokens). Velocidad sobre 160 prompts (5 conjuntos x 32, incluido MT-Bench), 3 pasadas, GPU en exclusiva. Intervalos de confianza del 95 % por bootstrap emparejado.

| Adaptador | Regla | Throughput | Tiempo total | Tokens por ronda | Cambio de precision |
|---|---|---:|---:|---:|---:|
| ninguno (referencia) | estricta | x1.000 (146,6 tok/s) | x1.000 | 6,773 | 0 (85,18 %) |
| `guarded-rl-main` | estricta (sin perdida) | x1.039 [1.005, 1.075] | x0.937 | x1.030 [1.021, 1.039] | +0.18 [-0.89, +1.21] |
| `guarded-rl-main` | delta-4 (con perdida) | x1.159 [1.111, 1.209] | x0.853 | x1.148 | -0.40 [-1.52, +0.71] |
| ninguno | delta-4 (con perdida) | x1.097 | - | x1.132 | -0.85 [-1.96, +0.31] |
| `guarded-rl-lam0` | estricta | no cronometrado | - | x1.020 [1.010, 1.030] | +0.54 [-0.49, +1.56] |
| `g8k0-sft` | estricta | x1.110 (longitud x1.073) | x0.966 (n.s.) | x1.035 [1.024, 1.046] | -1.34 [-2.41, -0.31] |
| `g8k0-sft` | delta-4 | x1.185 | x0.861 | x1.161 | -2.90 [-4.15, -1.65] |

Los adaptadores `dspark-g4-w1` y `dspark-g4-w3` se evaluaron con el drafter oficial DSpark, no con DFlash: W1 -1.43 puntos y x1.015 tokens por ronda; W3 -2.05 puntos y x1.000. Ambos fallaron. El conjunto debil es HumanEval (`guarded-rl-main` estricto -3.05 puntos; con delta-4 -4.88 puntos; ningun intervalo excluye 0). MT-Bench no tiene evaluador en este estudio.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,1 GB; el modelo base Qwen3-4B en BF16 requiere aproximadamente 8-9 GB, por lo que el conjunto completo cabe en GPUs de consumo de 12 GB o mas.
- GPU utilizada en la evaluacion: RTX 3090 (BF16, GPU en exclusiva).
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y similares con al menos 12 GB de VRAM en BF16; con cuantizacion del base se reduce el requisito, aunque la informacion no especifica cuantizaciones probadas.
- Opciones de despliegue: transformers + PEFT (con `merge_and_unload()`), decodificador oficial DFlash (commit 94e4abc); vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: 146,6 tok/s de referencia en RTX 3090; x1.039 con `guarded-rl-main` estricto y x1.159 con delta-4.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la informacion proporcionada (se trata de adaptadores especificos para un drafter concreto). Como referencia interna, se comparan las lineas de adaptadores publicadas:

| Adaptador | Parametros | Throughput (estricto) | Cambio de precision | Licencia |
|---|---:|---:|---:|---|
| `guarded-rl-main` | 7,34 M | x1.039 | +0.18 | apache-2.0 |
| `guarded-rl-lam0` | 7,34 M | no cronometrado | +0.54 | apache-2.0 |
| `g8k0-sft` | 7,34 M | x1.110 | -1.34 | apache-2.0 |
| `dspark-g4-w1` | 7,34 M | no aplica (otro drafter) | -1.43 | apache-2.0 |
| `dspark-g4-w3` | 7,34 M | no aplica (otro drafter) | -2.05 | apache-2.0 |

## Limitaciones y advertencias

- Solo se evaluo decodificacion greedy; el muestreo no se probo.
- Un unico modelo objetivo (Qwen3-4B) y un unico drafter (DFlash-b16); la generalizacion a otros pares no esta demostrada.
- La ganancia de `guarded-rl-main` es pequena: aproximadamente un tercio proviene del termino de draftabilidad de la recompensa (control lambda 0: x1.010 [1.0002, 1.020]) y el resto del punto de partida `g8k0-sft`.
- La calidad de chat (MT-Bench) no se evalua; solo la penalizacion KL la protege, por lo que el deterioro conversacional no esta medido.
- HumanEval es el conjunto debil: -3.05 puntos con regla estricta y -4.88 con delta-4, sin que los intervalos excluyan 0.
- La regla delta-4 es con perdida (no sin perdida) y puede degradar la precision.
- Los adaptadores DSpark fallaron contra su drafter base y no deben usarse con DFlash.
- Riesgo de sesgos y alucinaciones: no documentado en la informacion disponible; heredado del modelo base Qwen3-4B.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene su propia licencia que debe respetarse.
- Los paths de `training-record.json` corresponden a las maquinas de entrenamiento y pueden no ser reproducibles directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vipenl26/dflash-target-drift
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Drafter DFlash-b16: https://huggingface.co/z-lab/Qwen3-4B-DFlash-b16
- Drafter DSpark: https://huggingface.co/deepseek-ai/dspark_qwen3_4b_block7
- Repositorio de codigo y documentacion: GitHub `vipenl26/dflash-target-drift` (informe final en `docs/final-report-2026-12-03.md`)
