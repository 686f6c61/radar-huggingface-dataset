# occurra/Qwen4-35B-A3B-REAP192-int4-FP8

## Resumen

`occurra/Qwen4-35B-A3B-REAP192-int4-FP8` es un checkpoint derivado de Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por Qwen. El modelo original se compone de una arquitectura de mezcla de expertos del orden de 35B parametros totales con 3B activos por token. La version de occurra aplica dos modificaciones: por un lado un recorte de expertos enrutados hasta 192 por capa MoE (REAP, sin que la model card aclare la expansion del acronimo), y por otro una cuantizacion mixta que almacena los expertos enrutados en `int4` mientras que las proyecciones de atencion y los expertos compartidos permanecen en `fp8`.

La ficha corresponde a un repositorio recien publicado (0 descargas, 0 likes en el momento de la consulta), con un peso total aproximado de 39.2 GB en formato safetensors y generado por el script `build_reap_model.py` de Occurra VMS, cuyo proposito explicito es que el checkpoint pueda cargarse con vLLM. El interes practico de este tipo de artefacto es reducir la huella de memoria de un MoE grande manteniendo un rendimiento de inferencia competitivo en GPUs de gama alta.

No obstante, la documentacion disponible es muy escasa: no se proporciona informacion sobre cantidades exactas de parametros tras el recorte, contexto efectivo, datos de entrenamiento, benchmark ni licencia de redistribucion, por lo que estos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base `qwen4_moe`), con expertos enrutados en `int4` y proyecciones de atencion + expertos compartidos en `fp8` |
| Parametros totales | No disponible (el modelo base se denomina Qwen4-35B-A3B; el recorte REAP a 192 expertos enrutados por capa modifica el conteo, que no se publica) |
| Parametros activos | No disponible (el nombre base sugiere 3B activos, pero no se verifica tras el recorte) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: `int4` en expertos enrutados, `fp8` en proyecciones de atencion y expertos compartidos; repo en `compressed-tensors` |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`compressed-tensors`) |
| Tamano del repositorio | 39.2 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (commit `c93e56b`) y Qwen/Qwen4-35B-A3B-FP8 (commit `96ea0a8`) |
| Herramienta de conversion | `build_reap_model.py` (Occurra VMS) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen4-35B-A3B, un transformer con capas MoE (tipo `qwen4_moe`). Sobre esa base, occurra aplica el metodo REAP, que reduce el numero de expertos enrutados por capa a 192, y construye pesos cuantizados con una politica heterogenea: los expertos enrutados se codifican en `int4` y el resto de los componentes sensibles (proyecciones de atencion y expertos compartidos) se mantienen en `fp8`. La carga se realiza a traves de `compressed-tensors`, un formato tambien soportado por vLLM, lo que sugiere que el checkpoint esta pensado para despliegue con este motor.

No hay informacion disponible sobre datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO), ni sobre la tecnica de compresion adicional, ni sobre si el modelo conserva las capacidades del base tras el recorte. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen4-35B-A3B, no cuantificadas en el repositorio.
- Generacion de codigo y matematicas: no verificadas en la documentacion disponible.
- Tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales: la model card no las detalla. Se asume, por herencia del base, que existe modo de razonamiento con etiquetas think, pero no se confirma.

## Casos de uso

- Inferencia de un MoE grande en una unica GPU con vLLM: el checkpoint esta disenado explicitamente para cargarse en vLLM, y la combinacion `int4`/`fp8` reduce la huella de memoria respecto al modelo en BF16.
- Servicio de chat de largo contexto: si el base conserva su ventana de contexto original, el checkpoint sirve como backend eficiente para agregadores conversacionales.
- Razonamiento asistido en agentes: pese a no estar documentado, un MoE de esta naturaleza puede emplearse en pipelines multi-turno con herramientas.
- Generacion de codigo en entornos de desarrollo: estandar en modelos Qwen, aunque no se verifican cifras en este repositorio.
- Evaluacion comparativa de tecnicas de compresion: util como referencia practica para medir perdida por REAP + cuantizacion mixta frente al base.
- Prototipado en investigacion academica: su tamano en disco (39.2 GB) permite cargarlo en estaciones con 48-80 GB de VRAM.
- Despliegue en produccion de bajo coste: la combinacion de activaciones dispersas (3B activos nominales) y cuantizacion permite throughput alto por GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye mediciones de MMLU, HumanEval, GSM8K ni comparativas con el modelo base.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 39.2 GB en safetensors; para carga en vLLM con overhead de activaciones y KV cache se recomienda al menos 48 GB de VRAM.
- GPUs recomendadas: NVIDIA A6000 48 GB, L40S 48 GB, A100 80 GB, H100 80 GB. El modelo cabe holgadamente en estas.
- GPU de consumo: no es probable que quepa en una RTX 4090 (24 GB) sin cuantizacion adicional; se necesita al menos un par de 4090 o una GPU con 48 GB.
- Despliegue: vLLM (motor objetivo explicito, soporte para `compressed-tensors`). llama.cpp u Ollama no estan documentados para este checkpoint; TGI no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| occurra/Qwen4-35B-A3B-REAP192-int4-FP8 | No disponible | MoE cuantizado (int4+fp8) | No disponible | No disponible | safetensors | HF |
| Qwen/Qwen4-35B-A3B | ~35B / 3B activos | MoE BF16 | No disponible | Licencia del autor no disponible | safetensors | HF |
| Qwen/Qwen4-35B-A3B-FP8 | ~35B / 3B activos | MoE FP8 | No disponible | Licencia del autor no disponible | safetensors | HF |

Ambos modelos base figuran como origen de este checkpoint; el REAP192 busca reducir expertos y VRAM frente a `Qwen4-35B-A3B-FP8` manteniendo una ruta de carga en vLLM.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al derivar de Qwen4, hereda potencialmente los sesgos del modelo base, pero no hay analisis publicado en este repositorio.
- Riesgo de alucinacion: no cuantificado; sin evidencia de evaluacion tras REAP.
- Recorte de expertos: REAP elimina rutas del MoE, lo que puede degradar la calidad en dominios poco representados por el base.
- Cuantizacion int4: los expertos enrutados pierden precision respecto a BF16; no hay medicion publicada del impacto.
- Contexto e idiomas: no disponibles.
- Licencia: no especificada en el repositorio; el uso comercial depende de la licencia del modelo base Qwen4-35B-A3B, que no se detalla aqui.
- Advertencia de licencia: no se puede asumir uso comercial libre sin consultar la licencia original del base.
- Estado del repositorio: 0 descargas y 0 likes; sin validacion comunitaria ni issues.
- Script de conversion: no se detalla ni se distribuye; la reproducibilidad no esta garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/occurra/Qwen4-35B-A3B-REAP192-int4-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio del metodo REAP (Occurra VMS): no disponible
- Paper o blog de REAP: no disponible
