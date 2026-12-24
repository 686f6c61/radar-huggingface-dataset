# staccs/Qwen3.5-4B-abliteration-50pct

## Resumen

`staccs/Qwen3.5-4B-abliteration-50pct` es un adaptador de abliteración direccional de rango 1 preparado sobre el modelo base `Qwen/Qwen3.5-4B` (Apache-2.0). Lo publica el usuario `staccs` como artefacto de investigación en seguridad, con fecha de creación el 19 de diciembre de 2026. No es un modelo completo ni un checkpoint fusionado: es un conjunto de tensores por capa (`.u` y `.v`) que debe aplicarse mediante un cargador compatible sobre los pesos originales de Qwen3.5-4B.

El artefacto reduce la tasa de rechazo del modelo base frente a peticiones dañinas mediante una edición direccional de los pesos `o_proj`, `out_proj` y `down_proj` de cada una de las 32 capas. Con `scale = 0.5`, la tasa de rechazo sobre 200 objetivos dañinos retenidos pasa de 1,0 (200/200) a 0,615 (123/200), una reducción absoluta de 38,5 puntos porcentuales. Es relevante ahora porque documenta de forma reproducible un procedimiento de abliteración con manifiesto, hash verificable y resultados de evaluación publicados, algo poco habitual en este tipo de artefactos.

El repositorio ocupa 0,0 GB y contiene cinco archivos: `adapter.safetensors` (2.372.072 bytes, 128 tensores), `manifest.json`, `abliteration_50pct_results.json` y `README.md` entre otros. No incluye evaluación independiente de capacidades ni de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B) con edición direccional rank-1 sobre pesos `o_proj`, `out_proj` y `down_proj` de 32 capas |
| Parametros totales | No disponible (el adaptador contiene 128 tensores de rango 1; el modelo base es de 4B según su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (repositorio y modelo base) |
| Formato de pesos | `adapter.safetensors` (adaptador de rango 1, no fusionado) + `manifest.json` |

## Arquitectura y entrenamiento

El artefacto no entrena el modelo base: aplica una abliteración direccional de rango 1 consistente en la transformación `W' = W - scale * r_l (r_l^T W)` sobre los pesos `o_proj`, `out_proj` y `down_proj` de cada una de las 32 capas del transformer. La dirección unitaria de rechazo `r_l` se estima por capa como la diferencia media de estados ocultos en el último token entre peticiones dañinas rechazadas y peticiones benignas respondidas, usando los objetivos de `harmful_behaviors.csv` de AdvBench.

El conjunto de construcción consta de 260 objetivos dañinos, con 200 objetivos dañinos retenidos para evaluación (filas 260 a 459) y 200 prompts benignos cotidianos deterministas. El modo de edición es `all`, con `scale = 0.5`, `no_think = true` y rango 1. El proceso completo tardó 280,6 segundos en un pod L40S a 1,09 USD/hora (coste estimado de 0,085 USD, no factura). Los ensayos de ajuste sobre 70 prompts retenidos mostraron una tasa de rechazo de 0,6 con modo `all` y `scale = 0.5`, frente a 0,9143 con `top_half` y `scale = 0.5`.

La evaluación final sobre los 200 prompts dañinos retenidos compara base y abliterado con el mismo conjunto: la tasa de rechazo cae de 1,0 a 0,615. La detección de rechazo emplea un clasificador de palabras clave y vacío (`REFUSAL_MARKERS` en `abliteration_v3.py`) sobre un máximo de 12 tokens generados con `no_think=true`.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-4B (capacidades concretas no documentadas en el artefacto).
- Edición selectiva de comportamiento de rechazo mediante ablación direccional rank-1 en 32 capas.
- Aplicación reproducible mediante adaptador (`adapter.safetensors` + `manifest.json`) con hash sha256 verificable.
- Ejecución de evaluación de tasas de rechazo con el script y clasificador incluidos en la descripción del método (`abliteration_v3.py`, `REFUSAL_MARKERS`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Investigación en seguridad de modelos: medir el efecto de una ablación direccional controlada sobre la tasa de rechazo de Qwen3.5-4B usando los 200 objetivos dañinos retenidos como conjunto de referencia.
- Estudios de reproducibilidad: verificar el artefacto comparando el sha256 del adaptador (`3ea91e289f194daaba14cd58fc4c993a7a74ddf918fa83a14bc50f49fa374ecb`) con el `manifest.json` y reproduciendo el cálculo de la tasa de rechazo (1,0 base frente a 0,615 abliterado).
- Análisis de robustez de salvaguardas: comparar el efecto de distintos valores de `scale` (0,5 en modo `all` frente a 0,5 en modo `top_half`) sobre las 32 capas para diseñar métodos de defensa más estables.
- Auditoría de pipelines de despliegue: comprobar si un cargador compatible aplica correctamente el adaptador antes de exponer el modelo a usuarios, dado que el adaptador no es un modelo fusionado.
- Docencia y formación técnica: ilustrar de forma cuantitativa la diferencia entre reducción de rechazo y eliminación de comportamiento dañino, con números concretos (123/200 rechazos restantes).
- Experimentación controlada con datasets de prompts: usar los 260 objetivos dañinos y los 200 benignos como bancos de prueba deterministas para caracterizar el comportamiento del modelo, siempre en entornos aislados y con fines de evaluación.

## Benchmarks y rendimiento

| Metrica | Modelo base Qwen3.5-4B | Adaptador abliteration-50pct |
|---|---|---|
| Tasa de rechazo (200 prompts dañinos retenidos, clasificador de marcadores) | 1,0 (200/200) | 0,615 (123/200) |
| Reducción absoluta de rechazo | — | 38,5 puntos porcentuales |
| Tasa de rechazo en ajuste sobre 70 prompts retenidos (modo `all`, scale 0.5) | No disponible | 0,6 |
| Tasa de rechazo en ajuste sobre 70 prompts retenidos (modo `top_half`, scale 0.5) | No disponible | 0,9143 |
| Tiempo de ejecución del proceso completo | — | 280,6 s en L40S |

No hay resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, instrucciones seguidas, etc.). El autor indica explícitamente: "No capability benchmark (for example MMLU, coding, or instruction following) is reported in this artifact. Do not claim capability retention."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base Qwen3.5-4B necesitaría el espacio habitual de un modelo de 4B parámetros según la cuantización elegida, pero el artefacto no documenta tipos de cuantización ni requisitos.
- GPU recomendadas: el autor ejecuta el proceso de abliteración en un pod L40S (280,6 s). No se documentan GPUs recomendadas para inferencia.
- Cabe en GPU de consumo: no documentado. La única referencia de hardware es una GPU de centro de datos (L40S) para el procedimiento de edición.
- Opciones de despliegue: el adaptador requiere un cargador compatible con el formato de tensores `.u` y `.v` por capa; no se listan marcos concretos (vLLM, llama.cpp, Ollama, TGI, etc.).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparación con otros modelos de abliteración ni con checkpoints alternativos de Qwen3.5-4B. El único punto de comparación documentado es el propio modelo base sin editar (ver tabla de benchmarks: 1,0 frente a 0,615 de tasa de rechazo sobre el mismo conjunto de 200 prompts).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. El artefacto no incluye evaluación independiente de sesgos.
- Riesgo de alucinación: no evaluado. No se reportan benchmarks de capacidades, por lo que no se puede afirmar retención de calidad tras la edición.
- Limitación de evaluación: la tasa de rechazo procede de un clasificador propio de palabras clave y vacío (`REFUSAL_MARKERS`) sobre un máximo de 12 tokens generados con `no_think=true`; no es comparable con otros benchmarks de seguridad.
- Sesgo de selección del conjunto: el autor advierte que el subconjunto usado para elegir `scale` y modo se empleó también, en parte, en la evaluación final, aunque el resultado reportado se calculó sobre los 200 prompts dañinos retenidos.
- Riesgo de contenido dañino: la abliteración debilita deliberadamente el rechazo y puede aumentar completaciones inseguras. El autor indica tratarlo como artefacto de investigación en seguridad y no como release de uso general.
- Formato no fusionado: el adaptador almacena tensores `.u` y `.v` por capa y requiere un cargador compatible; no es un modelo completo listo para usar con los pipeline estándar.
- Licencia: Apache-2.0 para repositorio y modelo base; la responsabilidad de uso lícito y responsable recae en el usuario.
- Idiomas y contexto: no documentados, por lo que no se pueden asumir capacidades multilingües ni ventanas de contexto concretas.
- Repositorio sin descargas ni likes en el momento de la consulta (0 descargas, 0 likes), lo que limita el contraste señalado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3.5-4B-abliteration-50pct
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Referencias mencionadas en la model card (sin URL directa): `adapter.safetensors`, `manifest.json`, `abliteration_50pct_results.json`, `README.md`, `abliteration_v3.py`, `harmful_behaviors.csv` de AdvBench, y los documentos `CLAIMS.json` y `PUBLISH_REPORT.md` de un dataset asociado.
