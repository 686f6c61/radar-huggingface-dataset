# Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix

## Resumen

Llama-3.2-3B-Tenstorrent-Tensix es una distribucion cuantizada de Llama 3.2 3B de Meta, publicada por Xylolabs y empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo no introduce cambios en la arquitectura original: lo que aporta es un formato de pesos en tiles Tensix con precision block-floating-point (`bfloat4_b` y `bfloat8_b`) obtenido mediante GPTQ y calibracion propia, con el objetivo de ejecutar inferencia eficiente sobre aceleradores de Tenstorrent en lugar de GPU convencionales.

La relevancia actual es de nicho pero clara: permite desplegar un transformer de 3B parametros sobre hardware abierto de Tenstorrent con un consumo medido de 81 W en Blackhole p300c (limite de placa de 180 W) y un throughput sostenido de 161 tok/s en la variante BFP4, con una fidelidad frente al modelo BF16 original de 0,0440 de KL media en BFP4 y 0,0009 en BFP8. El repo ocupa 5,4 GB e incluye dos carpetas empaquetadas (`bfp4-packed/` de 2,383 GB y `bfp8-packed/` de 3,792 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, base `meta-llama/Llama-3.2-3B`), cuantizado en tiles Tensix |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la del modelo base Llama 3.2 3B) |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en atencion y MLP; resto de capas en `bf16` |
| Idiomas soportados | Ingles y coreano (`en`, `ko`) segun la model card |
| Licencia | Llama 3.2 Community License + Acceptable Use Policy |
| Formato de pesos | Tiles Tensix empaquetados en `safetensors` (carpetas `bfp4-packed/` y `bfp8-packed/`); conversibles a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura Llama 3.2 3B (transformer decoder-only con atencion por grupos y capas MLP SwiGLU) sin reentrenamiento adicional. El trabajo de Xylolabs se limita a la cuantizacion post-entrenamiento: aplica GPTQ con calibracion propia para producir pesos en formato block-floating-point que encajan en los tiles de las NPU Tensix, dejando las capas no cubiertas por la cuantizacion en `bf16`. El proceso esta implementado en el repositorio `tensix-bfp-gptq`, que tambien permite desempaquetar de vuelta a BF16.

La innovacion tecnica destacable es el empaquetado nativo para Tensix: los pesos se almacenan ya en el layout que consumen los kernels de Tenstorrent (`tensix-kernels`), evitando conversiones en tiempo de carga. La model card reporta fidelidad frente a BF16 mediante KL media: 0,0440 para BFP4 y 0,0009 para BFP8. En la validacion de decodificacion greedy con 32 tokens, la coincidencia con `transformers` es de 32/32 y la PCC por capa es >= 0,999979. No se documentan datos de entrenamiento propios ni fases de RLHF/DPO adicionales porque no hubo entrenamiento; los datos del modelo base son los de Llama 3.2 3B.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano, heredadas del modelo base Llama 3.2 3B.
- Razonamiento y respuesta a instrucciones segun el comportamiento del checkpoint base.
- Generacion de codigo y matematicas basicas en la medida en que lo soporta Llama 3.2 3B.
- Ejecucion nativa en NPU Tenstorrent (Wormhole y Blackhole) mediante `tensix-runner` y `tensix-kernels`.
- Dos niveles de precision seleccionables por carpeta: BFP4 (menor huella, mayor velocidad) y BFP8 (mayor fidelidad numerica).
- Desempaquetado a BF16 para inspeccion o ejecucion fuera de Tenstorrent con `tensix-bfp-gptq`.
- No se documenta soporte de tool calling, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia en NPU Tenstorrent en entornos de borde: el modelo se ejecuta sobre Blackhole p300c con 81 W medidos en BFP4, lo que lo hace adecuado para despliegues con restricciones termicas y de consumo donde no hay GPU.
- Servicio de generacion de texto en ingles a baja latencia: con 161,29 tok/s sostenidos en BFP4 y batch 1, es viable para asistentes interactivos de un solo usuario por chip.
- Prototipado de pipelines de IA sobre hardware abierto: permite validar aplicaciones de LLM en Wormhole/Blackhole antes de portar modelos mayores, usando `tensix-runner` como runtime.
- Evaluacion de cuantizacion block-floating-point: los dos niveles BFP4/BFP8 con KL medida permiten estudiar el compromiso precision-rendimiento en aceleradores Tensix.
- Generacion de texto en coreano: el modelo declara soporte de `ko`, util para aplicaciones localizadas en ese idioma sobre hardware Tenstorrent.
- Investigacion en eficiencia energetica: la metrica de 0,503 J/tok en BFP4 y 0,667 J/tok en BFP8 sirve como referencia para comparar configuraciones de despliegue.
- Desempaquetado y reutilizacion de pesos: mediante `tensix-bfp-gptq` se pueden recuperar pesos BF16 para fine-tuning ligero o analisis fuera del ecosistema Tenstorrent.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decodificacion trazada simple (MTP desactivado), `tensix-runner` `ce67aea`, `tensix-kernels` `02d7470`, TT-NN 0.83.0:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) | KL media vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.354,96 | 136,73 | 113,53 | 161,29 | 81,0 | 0,503 | 0,0440 |
| `bfp8-packed/` | 1 | 3.437,27 | 90,25 | 81,56 | 112,12 | 74,7 | 0,667 | 0,0009 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica de fidelidad reportada es la KL media frente a BF16 y la coincidencia greedy 32/32 con `transformers`.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole (probado en Blackhole p300c con limite de placa de 180 W, TT-QuietBox 2).
- Huella de pesos empaquetados: 2,383 GB en BFP4 y 3,792 GB en BFP8; el repo completo ocupa 5,4 GB.
- No esta pensado para GPU convencional: los pesos estan en formato de tiles Tensix y requieren `tensix-runner` y `tensix-kernels` para ejecutarse.
- Para ejecucion fuera de Tenstorrent es necesario desempaquetar a BF16 con `tensix-bfp-gptq` y usar un runtime estandar de transformers.
- Opciones de despliegue documentadas: `tensix-runner` (runtime propio) sobre TT-NN 0.83.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: ver tabla de benchmarks (hasta 161,29 tok/s sostenidos en BFP4 con 1 chip).
- Consumo: 81,0 W en BFP4 y 74,7 W en BFP8 en las pruebas reportadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Tenstorrent-Tensix (BFP4/BFP8) | 3B | No disponible | NPU Tenstorrent (Wormhole, Blackhole) | Llama 3.2 Community | Hugging Face (129 descargas) |
| meta-llama/Llama-3.2-3B | 3B | No disponible en esta ficha | GPU/CPU generica | Llama 3.2 Community | Hugging Face (modelo base) |
| Cuantizaciones GGUF/AWQ de Llama 3.2 3B | 3B | No disponible | GPU consumer, CPU | Llama 3.2 Community | Multiples repos comunitarios |

La diferencia principal frente al modelo base y a cuantizaciones genericas es el formato: este checkpoint solo es directamente ejecutable en NPU Tensix, a cambio de un rendimiento y consumo medidos sobre ese hardware. No se dispone de comparativas de calidad (benchmarks de tarea) frente a otras cuantizaciones en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta empaquetado para Tensix; no se puede cargar directamente en GPU o CPU sin desempaquetar a BF16, lo que anula la ventaja de compresion.
- La cuantizacion BFP4 introduce una KL media de 0,0440 frente a BF16, mayor que la de BFP8 (0,0009); para tareas sensibles a la precision conviene BFP8.
- Idiomas limitados a ingles y coreano segun la model card; el rendimiento en castellano no esta documentado.
- Licencia Llama 3.2 Community: restricciones de uso comercial y politica de uso aceptable aplicables; no es una licencia permisiva tipo Apache 2.0.
- Proyecto comunitario independiente: la model card declara explicitamente que no esta afiliado ni respaldado por Tenstorrent Inc.
- Riesgo de alucinacion heredado del modelo base Llama 3.2 3B; no se han publicado evaluaciones de seguridad o sesgo especificas para esta version cuantizada.
- Los benchmarks reportados son de un unico entorno (Blackhole p300c, batch 1, MTP desactivado); el rendimiento en Wormhole u otras configuraciones no esta documentado.
- El modelo tiene 129 descargas y 0 likes en Hugging Face, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo en Hugging Face
- Licencia y politica de uso: `LICENSE` y `USE_POLICY.md` en el repositorio del modelo
