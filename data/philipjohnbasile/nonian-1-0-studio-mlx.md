# philipjohnbasile/Nonian-1.0-Studio-MLX

## Resumen

Nonian 1.0 Studio (MLX) es una requantización de `Qwen/Qwen4-35B-A3B` publicada por el autor philipjohnbasile bajo la marca Wisp Science Lab. Se distribuye en formato MLX con cuantización de 8 bits y un esquema propietario denominado `Fast-MixQ 4/4/4`, manteniendo el vocabulario completo de 248.320 filas del modelo base y el `model_type` `qwen4_exp`. No se reentrena ningún peso: el trabajo consiste en inferencia y reempaquetado de pesos para Apple Silicon.

El modelo base es un transformer de tipo MoE (mixture of experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura `35B-A3B`. El repositorio ocupa 34,8 GB repartidos en nueve shards de safetensors. Su propuesta diferencial es corregir el comportamiento multilingüe de la versión cuantizada estándar: según las métricas autoinformadas por el autor, la tasa de respuestas en el idioma solicitado pasa de 24/31 a 31/31 en el subconjunto de restricciones de idioma de IFEval, y de 389/541 a 440/541 en el conjunto completo.

Es relevante ahora porque cubre un nicho concreto: despliegue local de un MoE grande en Macs con Apple Silicon y memoria unificada abundante, con énfasis en fidelidad de idioma en siete lenguas (inglés, chino, japonés, coreano, francés, alemán y español), algo poco habitual en builds cuantizados de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`model_type` `qwen4_exp`) |
| Parametros totales | 35B (según nomenclatura `Qwen4-35B-A3B`) |
| Parametros activos | 3B (según nomenclatura `A3B`) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit, esquema `Fast-MixQ 4/4/4` |
| Idiomas soportados | en, zh, ja, ko, fr, de, es |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, 34,8 GB |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos derivada de `Qwen/Qwen4-35B-A3B`, con 35.000 millones de parámetros totales y 3.000 millones activos por token. La model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos pertenecen al modelo base y no se reproducen en esta ficha.

La contribución técnica del autor es una requantización a 8 bits con el esquema `Fast-MixQ 4/4/4` que conserva el vocabulario íntegro de 248.320 filas, a diferencia de la variante Turbo del mismo proyecto, que lo poda a 129.657 IDs de salida. El runtime Nonian 1.0 incluye mejoras de servido medidas en un Apple M5 Max de 128 GB: sesiones de prefijo automáticas, continuidad de delta RoPE en caliente y admisión de snapshots previos al clonado, con aceleraciones de TTFT de 19,2x a 30,5x en prompts repetidos y de 8,8x a 10,3x en prompts extendidos. También existe un modo opcional `--wide-spec` de decodificación especulativa en cascada (Tier-0 de búsqueda de sufijos y Tier-1 de tramos forzados por gramática con respaldo autoregresivo).

## Capacidades

- Generación de texto conversacional y de instrucciones en siete idiomas (inglés, chino, japonés, coreano, francés, alemán y español).
- Cumplimiento de restricciones de formato e idioma: 31/31 en el subconjunto de restricciones de idioma de IFEval y 440/541 en el conjunto completo, según métricas autoinformadas.
- Razonamiento y código en inglés, si bien el autor recomienda la variante Turbo para inglés y código por su decodificación especulativa DFlash2.
- Decodificación autoregresiva voraz por defecto, sin decodificación especulativa activa en esta build.
- Modo de decodificación especulativa opcional `--wide-spec` mediante el runtime Nonian 1.0.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente multilingüe local en macOS: el modelo responde en el idioma solicitado con una tasa del 100% en el subconjunto de 31 prompts de restricción de idioma, lo que lo hace adecuado para usuarios que alternan entre español, francés, alemán y lenguas asiáticas en una misma sesión.
- Servidor de inferencia privado en Apple Silicon: el runtime `nonian_cli.py mlx-serve` expone un endpoint en `127.0.0.1:8097`, apto para entornos donde los datos no pueden salir de la máquina.
- Aplicaciones de escritorio con cliente de barra de menús: MetalBar.app actúa como cliente opcional sobre el servidor local, útil para prototipos de asistentes en macOS 15 o posterior.
- Procesamiento por lotes de instrucciones con restricciones de formato: el 81,3% de cumplimiento en IFEval (541 prompts) permite usarlo en tareas de transformación de texto con plantillas y validación posterior.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de la poda de vocabulario frente al vocabulario completo en tareas multilingües.
- Investigación sobre decodificación especulativa en MoE: el modo `--wide-spec` con cascada Tier-0/Tier-1 permite experimentar con aceleración de inferencia en hardware Apple.
- Chat de contexto repetido con caché de prefijo: las mejoras de TTFT de 19x a 30x en prompts repetidos lo hacen viable para sesiones con system prompts largos y estables.

## Benchmarks y rendimiento

Métricas autoinformadas por el autor en un Apple M5 Max de 128 GB, con `langdetect 1.0.9` y comparación contra `mlx-community/Qwen4-35B-A3B-4bit-text` congelado:

| Partición | Studio 248K | Stock 4-bit | Delta pp | McNemar p (exacto) |
|---|---|---|---|---|
| Restricción de idioma (31) | 31/31 (100,0%) | 24/31 (77,4%) | +22,6 | 0,016 |
| IFEval completo (541) | 440/541 (81,3%) | 389/541 (71,9%) | +9,4 | 7,0e-6 |

| Métrica | Studio | Stock 4-bit |
|---|---|---|
| Tiempo por respuesta correcta | 12,8 s | 51,46 s |
| Respuestas cortadas por límite de longitud (541) | 9 | 53 |
| Memoria pico RSS | 21,8 GiB estable, 33,3 GiB en carga en frío | 30,43 GiB |

El autor advierte que la medición de velocidad se tomó en días distintos y con otra carga de CPU en ejecución, por lo que la ratio de 4,01x debe tratarse como indicativa. Además, la puerta de cualificación estricta exigía cero respuestas cortadas por longitud y se registra como FAIL, aunque las tres puertas de precisión sí pasaron. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada: 48 GB o más recomendados; el autor midió 21,8 GiB de RSS estable y 33,3 GiB de pico en carga en frío sobre un M5 Max de 128 GB.
- GPU: exclusivamente Apple Silicon. Solo se ha medido en un Apple M5 Max de 128 GB; no hay datos para M1, M2, M3 ni M4.
- No cabe en GPU de consumo con VRAM dedicada (RTX 4090, etc.): el formato es MLX y el tamaño del repositorio es de 34,8 GB.
- Despliegue: runtime Nonian 1.0 (`nonian_cli.py mlx-serve`) sobre MLX; cliente opcional MetalBar.app para macOS 15 o posterior. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12,8 s por respuesta correcta en IFEval con decodificación voraz; TTFT con caché de prefijo entre 19,18x y 30,47x más rápido en prompts repetidos; verificación de runtime con delta de swap de 0,0 MiB y puerta ABBA de 710,1 ms en cold-4k con oMLX v0.8.6rc2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval (541) | Licencia | Formato |
|---|---|---|---|---|---|
| Nonian 1.0 Studio (MLX) | 35B totales / 3B activos | No disponible | 440/541 (81,3%) | Apache-2.0 | MLX safetensors 8-bit |
| Nonian 1.0 Turbo (MLX) | 35B totales / 3B activos | No disponible | No disponible (9/31 en restricción de idioma) | Apache-2.0 | MLX safetensors |
| Stock Qwen4-35B-A3B 4-bit | 35B totales / 3B activos | No disponible | 389/541 (71,9%) | Apache-2.0 | MLX safetensors 4-bit |

La comparativa se limita a las tres variantes documentadas en la información disponible. Turbo prioriza inglés y código con vocabulario podado y decodificación especulativa DFlash2, mientras que Studio prioriza fidelidad multilingüe con vocabulario completo a costa de velocidad.

## Limitaciones y advertencias

- Las métricas de IFEval y velocidad son autoinformadas por el autor y no han sido replicadas de forma independiente.
- La comparativa de velocidad se realizó en días distintos y con carga de CPU concurrente; la ratio de 4,01x es indicativa.
- La puerta estricta de cero respuestas cortadas por longitud se registra como FAIL (9 respuestas cortadas de 541).
- No hay decodificación especulativa activa por defecto en esta build; el soporte completo de DFlash2 para 248K está pendiente de una futura actualización del runtime.
- La variante Turbo no debe usarse para idiomas distintos del inglés: obtiene 9/31 en restricciones de idioma.
- Solo se ha medido en un Apple M5 Max de 128 GB; el rendimiento en máquinas con menos memoria unificada es desconocido.
- El lanzamiento de un servidor real desde la interfaz de MetalBar.app no ha sido verificado.
- No se documentan sesgos, tasas de alucinación ni límites de contexto en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `Qwen/Qwen4-35B-A3B`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Nonian-1.0-Studio-MLX
- Colección Nonian 1.0: https://huggingface.co/collections/philipjohnbasile/nonian-10-6b1ea8660a6b14db7ff8f91f
- Variante Turbo: https://huggingface.co/philipjohnbasile/Nonian-1.0-Turbo-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia stock 4-bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Recibo de evaluación IFEval: https://huggingface.co/philipjohnbasile/Nonian-1.0/blob/main/receipts/studio_248k_ifeval.json
- Wisp Science Lab: https://wisp.science/
