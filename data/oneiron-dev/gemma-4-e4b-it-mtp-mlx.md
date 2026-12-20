# oneiron-dev/gemma-4-E4B-it-MTP-MLX

## Resumen

`gemma-4-E4B-it-MTP-MLX` es un drafter de decodificacion especulativa basado en multi-token prediction (MTP) para el modelo `google/gemma-4-E4B-it`, desarrollado por oneiron-dev y distribuido en formato MLX para Apple Silicon. Su funcion no es generar texto de forma autonoma, sino proponer varios tokens candidatos por paso que el modelo objetivo (el Gemma 4 E4B-it cuantizado a 4 bits) valida, acelerando la decodificacion sin alterar la salida greedy.

El modelo parte del asistente oficial de Google (`gemma-4-E4B-it-qat-q4_0-unquantized-assistant`, licencia Apache-2.0) y aplica destilacion on-policy en dos etapas (R9 y R10) contra el modelo objetivo cuantizado a 4 bits, congelando la tabla de embeddings, los 2.048 centroides del router y el orden de tokens. El resultado es un cuerpo asistente de 4 capas y anchura 256 exportado en un layout MLX de 98 tensores en 4 bits (45.233.384 bytes).

Su relevancia es practica: la cuantizacion post-entrenamiento del asistente oficial a 4 bits degrada la longitud de aceptacion frente a los estados ocultos reales del objetivo cuantizado. Este drafter corrige esa brecha y consigue 128,721 tok/s en un Apple M4 Max de 64 GB, frente a 59,866 tok/s de decodificacion plana (2,1502x de aceleracion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Asistente MTP tipo transformer de 4 capas y anchura 256, con router de dos etapas top-32 sobre 2.048 centroides y vocabulario de 262.144 tokens |
| Parametros totales | No disponible (el repo declara un layout de 98 tensores en 4 bits de 45.233.384 bytes; no se publica el recuento de parametros) |
| Parametros activos | No disponible (no es MoE; el router opera sobre clusters de vocabulario, no sobre expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (layout MLX `public-bf16`, 98 tensores); tabla de embeddings congelada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en layout MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El drafter es un asistente de prediccion multi-token de 4 capas con anchura 256, derivado del asistente oficial de Google. Mantiene congelados siete tensores: la tabla de embeddings en 4 bits, los 2.048 centroides del router y el orden de tokens, de modo que los 262.144 tokens del vocabulario siguen siendo alcanzables mediante el router nativo de dos etapas con top-32 por cluster. Solo se entrena el cuerpo del asistente, que propone tokens candidatos que el modelo objetivo valida; unicamente el objetivo confirma tokens, por lo que la salida greedy coincide con la decodificacion plana (0 de 32 prompts con diferencias).

El entrenamiento se realizo en dos A100 con destilacion on-policy contra el objetivo emparejado (`lmstudio-community/gemma-4-E4B-it-MLX-4bit`, revision `ce713a0013bb7090305edfb8e3773a07ccae35c1`). La etapa R9 duro 1.200 pasos (checkpoint conservado en el paso 900, semilla R9 `e3cfbb3c...`) y la etapa R10 aplico destilacion de prefijos de stream durante 1.440 pasos con `peak_lr=1.5e-05`, conservando el checkpoint EMA del paso 1440 por menor numero de rondas en el conjunto de desarrollo de 64 prompts (4.797 -> 4.741). En la comprobacion previa de promocion en el entrenador (64 prompts emparejados, n=4, 9.624 tokens), el checkpoint R10 EMA paso frente a `stock_bf16` (4.519 -> 4.370 rondas, reduccion relativa del 3,30%, cota inferior unilateral del 95% de +2,48%) pero no supero la barra de promocion del 2% frente a la semilla R9 (4.415 -> 4.370 rondas, +1,02%, cota inferior de +0,20% > 0); se acepto para confirmacion sellada en M4 bajo `allow_stat_sig_vs_seed`.

## Capacidades

- Prediccion multi-token (MTP) como drafter de decodificacion especulativa para `google/gemma-4-E4B-it` cuantizado a 4 bits en MLX.
- Aceleracion de la decodificacion greedy sin cambios en la salida: el objetivo es el unico que confirma tokens.
- Router de dos etapas top-32 sobre 2.048 centroides que mantiene accesibles los 262.144 tokens del vocabulario.
- Compatibilidad con el runner MLX incluido (`example_mlx.py` y `run_drafter.py`) con profundidad especulativa configurable (`n_max`).
- Soporte de decodificacion determinista con `temperature=0.0` y semilla fija.
- No es un modelo generativo autonomo: no se le debe usar sin el modelo objetivo emparejado.
- Soporte multilingue limitado al ingles segun la model card.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local acelerada en Apple Silicon: emparejar este drafter con `lmstudio-community/gemma-4-E4B-it-MLX-4bit` en un Mac con chip M-series para reducir la latencia de decodificacion en torno a 2,15x respecto a decodificacion plana, manteniendo salidas greedy identicas.
- Asistentes de chat en local con presupuesto de memoria ajustado: el drafter ocupa 45,2 MB en 4 bits, por lo que anadir la aceleracion especulativa apenas incrementa el consumo de memoria del objetivo.
- Generacion de codigo interactiva en portatiles: al mantener la salida identica a la decodificacion plana, es adecuado para completar codigo en editores locales sin riesgo de divergencia en las sugerencias.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible para medir longitud de aceptacion y speed-up frente a asistentes cuantizados post-entrenamiento.
- Pipelines de generacion por lotes pequenos en estaciones de trabajo Mac: con `n_max=4` y panel de 32 prompts se observa una longitud media de aceptacion de 2,900 tokens por ronda.
- Prototipado de servidores de inferencia MLX: el runner incluido permite integrar el drafter en scripts de Python 3.12 con MLX 0.33.0 para pruebas de rendimiento controladas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`) en un panel held-out de 32 prompts, decodificacion especulativa greedy de un solo usuario en Apple M4 Max de 64 GB con MLX, hasta 256 tokens generados incluyendo prefill, cuatro bloques simetricos ABBA, dispersion A/A del 0,263%, `slab_take` identico y profundidad congelada `n_max=4`:

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion (tok/s) | 128,721 |
| Aceleracion frente a decodificacion plana | 2,1502x (IC bootstrap emparejado del 95%: [1,9990, 2,3110]x) |
| Aceleracion frente a `mlx-community/gemma-4-E4B-it-qat-assistant-4bit` | 1,0326x (IC emparejado del 95%: [1,0185, 1,0478]x) |
| Tokens aceptados medios por ronda | 2,900 (frente a 2,829 del asistente rival) |
| Prompts con diferencias frente a decodificacion plana | 0/32 |

Referencia de la decodificacion plana del objetivo: 59,866 tok/s. El asistente rival alcanza 124,653 tok/s. En la comprobacion previa del entrenador (64 prompts, n=4, 9.624 tokens) el checkpoint R10 EMA redujo las rondas de 4.519 a 4.370 frente a `stock_bf16` (+3,30% relativo, cota inferior unilateral del 95% de +2,48%) y de 4.415 a 4.370 frente a la semilla R9 (+1,02% relativo, cota inferior de +0,20%).

## Requisitos de hardware

- VRAM/ memoria unificada: el drafter ocupa 45.233.384 bytes (45,2 MB) en 4 bits; el modelo objetivo `gemma-4-E4B-it-MLX-4bit` debe cargarse adicionalmente y su huella no se detalla en la informacion disponible.
- Hardware de referencia: Apple M4 Max con 64 GB de memoria unificada; requiere Apple Silicon con Python 3.12 y MLX.
- GPU recomendadas: Apple Silicon (M-series) con MLX; no se documenta soporte para A100, H100 ni RTX 4090 en este formato.
- Cabe en GPU de consumo: si, en chips Apple Silicon; no se confirma compatibilidad con GPUs NVIDIA de consumo en este repositorio.
- Despliegue: MLX 0.33.0 con los runners incluidos (`example_mlx.py`, `run_drafter.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 128,721 tok/s en M4 Max de 64 GB con `n_max=4` y decodificacion greedy de un solo usuario.
- Dependencias: `mlx==0.33.0`, `numpy==2.5.3`, `tokenizers==0.22.2`, `huggingface_hub`.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Velocidad en M4 Max | Tokens aceptados/ronda | Licencia |
|---|---|---|---|---|---|
| `oneiron-dev/gemma-4-E4B-it-MTP-MLX` | Drafter MTP destilado on-policy | 4 bits MLX | 128,721 tok/s | 2,900 | Apache-2.0 |
| `mlx-community/gemma-4-E4B-it-qat-assistant-4bit` | Asistente oficial cuantizado post-entrenamiento | 4 bits MLX | 124,653 tok/s | 2,829 | No disponible en la informacion proporcionada |
| `google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant` | Asistente oficial sin cuantizar (159 MB) | BF16 | No disponible | No disponible | Apache-2.0 |
| Decodificacion plana del objetivo | Sin drafter | 4 bits MLX | 59,866 tok/s | No aplica | No aplica |

## Limitaciones y advertencias

- Solo funciona emparejado con `google/gemma-4-E4B-it` en la revision concreta del objetivo MLX 4 bits (`ce713a0013bb7090305edfb8e3773a07ccae35c1`); con otros objetivos o cuantizaciones el rendimiento de aceptacion puede degradarse.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); se obtuvieron en un unico entorno (Apple M4 Max de 64 GB) y con un panel de 32 prompts.
- La mejora frente al asistente rival de mlx-community es modesta (1,0326x) y la ganancia frente a la semilla R9 no supero la barra de promocion del 2% del entrenador.
- El drafter no genera texto por si mismo: no debe desplegarse sin el modelo objetivo y sin un runner que implemente la verificacion especulativa.
- Idioma limitado al ingles segun la model card; el comportamiento en otros idiomas no esta documentado.
- No se redistribuyen los pesos del objetivo ni los tokenizers en este repositorio; deben descargarse por separado (ver NOTICE y LICENSE).
- Licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribucion y el NOTICE deben respetarse; el asistente base de Google tambien es Apache-2.0.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad; al ser un drafter, la calidad del texto depende integramente del modelo objetivo.
- Requiere Apple Silicon y MLX; no hay soporte documentado para CUDA ni para otros runtimes de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-MTP-MLX
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Asistente oficial de Google (origen): https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant
- Objetivo MLX 4 bits emparejado: https://huggingface.co/lmstudio-community/gemma-4-E4B-it-MLX-4bit
- Asistente rival de mlx-community: https://huggingface.co/mlx-community/gemma-4-E4B-it-qat-assistant-4bit
- Fuente de la evaluacion sellada en M4 Max: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-MTP-MLX
