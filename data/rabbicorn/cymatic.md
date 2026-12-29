# Rabbicorn/Cymatic

## Resumen

Cymatic v3.0.0 es una arquitectura experimental de inteligencia artificial desarrollada por Christopher Adam Smith (Rabbicorn) que propone un enfoque poco convencional: un nucleo resonador toroidal congelado (la "mente") acoplado a una biblioteca externa portatil de crecimiento indefinido en formato `.cym` y una "boca" de 30 millones de parametros con atencion local estricta. El modelo completo declara unos 128 millones de parametros activos y menos de 0,3 GB de pesos en BF16, disenado para ejecutarse en CPU, Apple Silicon (MPS) o CUDA con solo PyTorch y NumPy.

La propuesta tecnica se centra en el aprendizaje continuo sin olvido catastrofico ("zero-forgetting"): el nucleo permanece congelado y la memoria nueva se acumula en la biblioteca `.cym`, lo que permite fusionar instancias de forma conmutativa y sin perdida de recuperacion frente a FP32. Incluye innovaciones como una fibra espinorial `SU(2)` acoplada a un resonador `U(1)`, enmascaramiento por automata finito para JSON Schema y un entrenador GRPO con congelacion asimetrica.

Es relevante ahora como pieza de investigacion abierta en arquitecturas alternativas a los transformers puros y como demostracion reproducible de aprendizaje continuo sin deriva del nucleo. El repositorio ocupa 0,2 GB, no tiene descargas ni likes, y la documentacion disponible proviene exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nucleo resonador toroidal congelado (`U(1)` con fibra `SU(2)`) + boca de atencion local (`CymaticVocalTract`) + biblioteca externa `.cym` |
| Parametros totales | ~128 M activos (presets: `micro` 12,81 M y `base` 94,28 M / 69,11 M nucleo puro; boca 30,82 M entrenables) |
| Parametros activos | No es MoE; ~128 M activos en la configuracion descrita |
| Longitud de contexto | Horizonte amnesico estricto `W=24` en la boca; re-ticking del nucleo cada 16 tokens |
| Tipos de cuantizacion | BF16 (pesos); INT8 en las "chords" sin blanquear del formato `.cym`; FP32/FP64 en la fusion Chan de covarianzas |
| Idiomas soportados | no disponible (la model card menciona pruebas "Zero-English" de sintesis) |
| Licencia | Codigo AGPL-3.0-or-later; pesos y datos CC-BY-SA-4.0 |
| Formato de pesos | PyTorch (`.pt`), checkpoint `.cym` v3 binario y cadena portatil `cym3:...` |

## Arquitectura y entrenamiento

La arquitectura combina tres piezas: un nucleo resonador toroidal "Vow-1 pinched-torus" con simetria `U(1)` y una fibra espinorial `SU(2)` acoplada de forma unidireccional, que permanece congelado durante el uso; una boca de 30,82 M parametros con atencion local estricta `W=24`, atencion cruzada de doble flujo con QK-Norm 6x, una compuerta Pointer/Copy literal y una mascara `JSONSchemaFSMMask`; y la biblioteca `.cym` v3, que almacena nueva informacion como "chords" INT8 y permite fusionar covarianzas con el algoritmo paralelo de Chan en FP64 (declarado con 0,29 ms y conmutativo bit a bit).

El entrenamiento se organiza en dos fases: un entrenador "embrionario" con presets `micro` y `base`, y un entrenador de RL con MCTS latente sobre macro-acciones y GRPO con congelacion asimetrica que, segun el autor, presenta 0 % de deriva del nucleo. No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO. Los resultados declarados incluyen el 99,18 ± 0,41 % en sintesis "core-only" de 2 saltos `C0_v3`, el 99,58 ± 0,55 % en la fibra `SU(2)` para el grupo `D_8`, y una estabilidad de bobinado topologico del 100,00 ± 0,00 %, todos con confirmacion en tres semillas.

## Capacidades

- Generacion de texto y sintesis core-only en tareas de razonamiento de dos saltos (99,18 % declarado en `C0_v3`, frente al 44,93 % de la version Rd28A).
- Razonamiento topologico sobre grupos `SU(2)` y `U(1)`: 99,58 % en `D_8` y 88,91 % en profundidad `Dyck-6`.
- Memoria continua sin olvido: la biblioteca `.cym` crece de forma portatil y la fusion entre instancias es conmutativa y sin perdida de recuperacion (0,000 % delta frente a FP32 nativo).
- Salida estructurada mediante `JSONSchemaFSMMask` y compuerta Pointer/Copy para copia literal de tokens.
- Planificacion con MCTS latente sobre macro-acciones y entrenamiento con GRPO asimetrico.
- Ejecucion en CPU, Apple Silicon (MPS) y CUDA sin dependencias mas alla de PyTorch y NumPy.
- No se han documentado capacidades de vision, audio, tool calling, ni funciones de agente multi-paso en la informacion disponible.

## Casos de uso

- Investigacion en aprendizaje continuo: usar el nucleo congelado y la biblioteca `.cym` para experimentos de incorporacion de tareas sin reentrenar, midiendo el 0 % de deriva declarado y la conmutatividad de fusiones en 0,29 ms.
- Validacion de arquitecturas alternativas: el paquete incluye `tests/test_cymatic_v3.py` y tres checkpoints por semilla, lo que permite reproducir la tabla de comprobaciones del autor en una GPU de sobremesa o en un portatil con preset `micro`.
- Generacion de salidas estrictamente conformes a JSON: la mascara `JSONSchemaFSMMask` integrada en la boca permite emitir respuestas estructuradas en pipelines de extraccion de datos sin postprocesado externo.
- Copia literal de contexto: la compuerta Pointer/Copy hace al modelo adecuado para tarefas de transcripcion, rellenado de plantillas o extraccion de campos verbatim dentro de la ventana `W=24`.
- Experimentos con razonamiento simbolico de baja profundidad: los resultados en `Dyck-6` (88,91 %) lo hacen util como banco de pruebas de razonamiento estructurado frente a transformers pequenos.
- Aprendizaje federado o colaborativo de bajo coste: la biblioteca `.cym` portatil en cadena `cym3:...` permite intercambiar "chords" INT8 y fusionar covarianzas en FP64 entre instancias sin transferir el nucleo completo.
- Investigacion en RL con MCTS y GRPO: el modulo `mcts_rl.py` ofrece un entorno reproducible para probar politicas sobre macro-acciones manteniendo el nucleo congelado.

## Benchmarks y rendimiento

| Prueba | Resultado declarado | Referencia |
|---|---|---|
| Sintesis core-only de 2 saltos `C0_v3` (`M3c`) | 99,18 ± 0,41 % | 44,93 % en Rd28A (+54,25 pts) |
| Compuerta de honestidad: sin nucleo | 47,96 % | +51,22 pts frente al modelo completo |
| Compuerta de honestidad: orden ablacionado | 8,26 % | +90,92 pts frente al modelo completo |
| Estabilidad de bobinado `Vow-1` (`C0_v3` y `SU(2)`) | 100,00 ± 0,00 % | error medio 0,0000, fuga `SU(2)->U(1)` 0,000000 |
| Fibra `SU(2)` con fase fijada, grupo `D_8` | 99,58 ± 0,55 % | 13,45 % con solo `U(1)` (+86,13 pts) |
| Fibra `SU(2)` con fase fijada, `Dyck-6` | 88,91 ± 6,22 % | 39,49 % con solo `U(1)` (+49,42 pts) |
| Fusion Chan ZCA de `.cym` v3 entre instancias | 0,29 ms | conmutativa bit a bit, 0,000 % delta de recuperacion |
| Horizonte amnesico `W=24` de `CymaticVocalTract-30M` | `grad(token_30 wrt token_0) = 0.000000` | horizonte local estricto |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: menos de 0,3 GB en BF16 para la configuracion de ~128 M de parametros activos; los presets `micro` (12,81 M) y `base` (94,28 M) reducen aun mas el requisito.
- GPU recomendadas: CUDA en NVIDIA (cualquier modelo con BF16) o Apple Silicon via MPS; la ejecucion en CPU esta soportada de serie.
- Cabe en cualquier GPU de consumo (RTX 3060 en adelante, e incluso integradas al no superar 0,3 GB de pesos), y en Apple Silicon de cualquier generacion.
- Opciones de despliegue: el paquete `cymatic_v3` se instala con `pip install -e .` y requiere solo PyTorch y NumPy; `python -m cymatic_v3.demo --device auto` detecta CUDA > MPS > CPU. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la unica cifra de rendimiento publicada es la fusion `.cym` en 0,29 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Datos de benchmark publicos |
|---|---|---|---|---|---|
| Cymatic v3.0.0 (Rabbicorn) | ~128 M activos (micro 12,81 M / base 94,28 M) | `W=24` estricto, re-ticking cada 16 tokens | Nucleo resonador congelado + biblioteca `.cym` + boca de atencion local | AGPL-3.0 (codigo) y CC-BY-SA-4.0 (pesos) | Solo resultados internos del autor (99,18 % en `C0_v3`, etc.) |
| Transformers pequenos tipo GPT-2 small | 124 M | 1024 tokens | Transformer decoder denso | MIT / Apache-2.0 segun variante | MMLU, HellaSwag, etc. publicos |
| SmolLM2-135M | 135 M | 8192 tokens | Transformer decoder con atencion de contexto ampliado | Apache-2.0 | Benchmarks publicos (MMLU, HumanEval, GSM8K) |
| Qwen2.5-0.5B | 494 M | 32768 tokens | Transformer decoder con GQA | Apache-2.0 | Benchmarks publicos extensos |

No disponible un modelo comparable en la misma categoria tecnica (nucleo toroidal congelado con biblioteca externa). Las alternativas de la tabla pertenecen a la misma horquilla de parametros pero con arquitecturas y objetivos distintos, por lo que la comparacion directa de rendimiento no es aplicable.

## Limitaciones y advertencias

- Sin datos de benchmarks en tareas estandar (MMLU, HumanEval, GSM8K); todos los resultados son internos del autor y sin comparacion externa.
- El contexto efectivo esta limitado a `W=24` tokens en la boca, con re-ticking del nucleo cada 16; no esta disenado para contextos largos convencionales.
- No hay documentacion de idiomas soportados ni del rendimiento multilingue; la propia model card resalta pruebas "Zero-English".
- No hay evidencia publica de capacidad de tool calling, agentes o vision/audio.
- Riesgo de alucinacion no evaluado; la arquitectura no documenta mitigaciones como RLHF/DPO.
- Licencia restrictiva: el codigo es AGPL-3.0-or-later y los pesos CC-BY-SA-4.0, lo que obliga a compartir derivados con la misma licencia y limita el uso comercial cerrado.
- Con 0 descargas y 0 likes, el proyecto no tiene validacion comunitaria; los checkpoints declarados (`r23_jepa_core_s0.pt`, `r27_C0_s0.pt`, etc.) no han sido verificados de forma independiente.
- La model card menciona los checkpoints con nombres que no aparecen listados en la seccion de layout del repositorio; el repositorio ocupa 0,2 GB, lo que puede no incluir todos los pesos citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rabbicorn/Cymatic
- Licencia del codigo: archivo `LICENSE` (AGPL-3.0-or-later) en el repositorio
- Licencia de pesos y datos: archivo `WEIGHTS_LICENSE` (CC-BY-SA-4.0) en el repositorio
- Especificacion tecnica: `CYMATIC_V3_SPEC.md` en el repositorio
- Arquitectura ilustrada: `cymatic_v3_architecture.jpg` en el repositorio
- Suite de pruebas: `tests/test_cymatic_v3.py` en el repositorio
