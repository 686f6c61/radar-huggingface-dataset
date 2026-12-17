# reaperdoesntknow/qwenredux

## Resumen

`qwenredux` es un checkpoint experimental publicado por el usuario reaperdoesntknow que toma como backbone `Qwen/Qwen3-0.6B` (revision `c1899de289a04d12100db370d81485cdf75e47ca`) y lo envuelve en una arquitectura personalizada denominada `Qwen3Redux`, con tipo de modelo `qwen3_redux`. Segun la configuracion publicada, anade dos capas simbolicas de dimension 256 con 4 cabezas, un modulo de memoria de tamano 256, profundidad de pensamiento 3, 3 pasos de razonamiento, 8 muestras de discrepancia y 6 intenciones. El total de parametros registrado en el Hub asciende a 601.188.367.

El modelo no es un checkpoint estandar de Qwen3 y el propio autor advierte de que no debe tratarse como sustituto directo. La relevancia de esta ficha es fundamentalmente documental: se trata de un artefacto de investigacion que ilustra una extension simbolica sobre un transformer pequeno, pero carece de receta de entrenamiento, evaluacion reproducible y licencia declarada, por lo que su uso en produccion no esta justificado con la informacion disponible.

El repositorio ocupa 2,4 GB, incluye pesos, configuracion, tokenizer y plantilla de chat, pero no incluye la implementacion personalizada `Qwen3Redux` ni una entrada `auto_map` en `config.json`, lo que impide cargarlo con `AutoModelForCausalLM.from_pretrained` sin disponer de las clases correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3Redux` (transformer Qwen3-0.6B con capas simbolicas y memoria) |
| Parametros totales | 601.188.367 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 posiciones maximas configuradas |
| Tipos de cuantizacion | no disponible (dtype configurado: float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (sin licencia declarada en el repositorio) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La configuracion publicada describe un transformer de 28 capas con hidden size 1024, intermediate size 3072, 16 cabezas de atencion y 8 cabezas key/value, heredado de `Qwen3-0.6B`. Sobre esa base se anaden 2 capas simbolicas con dimension 256 y 4 cabezas, un modulo de memoria de tamano 256, profundidad de pensamiento 3, 3 pasos de razonamiento, 8 muestras de discrepancia y 6 intenciones. El vocabulario es de 151.936 tokens y la version de Transformers registrada es 4.57.6, con `use_cache` activado.

No se documenta receta de entrenamiento: no hay numero de tokens, composicion del dataset, licencias de datos, hiperparametros de optimizacion, hardware empleado ni criterio de seleccion de checkpoints. Tampoco se indica si hubo RLHF, DPO u otra fase de alineamiento. La model card insiste en que los nombres de arquitectura y los campos de configuracion describen la implementacion, no una capacidad de razonamiento demostrada.

## Capacidades

- Generacion de texto autoregresiva mediante el backbone Qwen3-0.6B, con la salvedad de que las capas simbolicas y el modulo de memoria modifican el flujo de inferencia.
- Razonamiento iterativo configurado con 3 pasos y profundidad de pensamiento 3, segun los campos de `config.json`; no hay evidencia publicada de su eficacia.
- Mecanismo de discrepancia con 8 muestras y 6 intenciones declaradas en la configuracion, sin documentacion sobre su funcionamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible mas alla de los campos de configuracion.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking estandar): no disponible.

## Casos de uso

- Investigacion de arquitecturas simbolicas sobre transformers pequenos: el checkpoint permite estudiar como se comportan las capas simbolicas de dimension 256 y el modulo de memoria acoplados a un backbone Qwen3-0.6B, siempre que se obtenga la implementacion `Qwen3Redux` ausente del repositorio.
- Analisis de configuraciones de razonamiento iterativo: los campos de 3 pasos de razonamiento, profundidad de pensamiento 3 y 8 muestras de discrepancia permiten experimentar con variantes de decodificacion iterativa en un entorno controlado.
- Reproduccion de artefactos de investigacion: util para auditar como se exporta un checkpoint personalizado con `model_type: qwen3_redux` y que metadatos acompanan al artefacto en el Hub.
- Pruebas de carga de modelos no estandar en pipelines de Transformers: sirve como caso de estudio de por que `AutoModelForCausalLM.from_pretrained` falla cuando no existe `auto_map` y faltan las clases personalizadas.
- Evaluacion de riesgos de modelos sin licencia: el repositorio ejemplifica un artefacto sin terminos declarados, util para disenar politicas internas de aprobacion de modelos.
- Docencia sobre checkpoints derivados: permite ilustrar la diferencia entre compartir un identificador de backbone y compartir pesos, historial de entrenamiento o capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2,4 GB solo de pesos, mas overhead de activaciones y cache KV; el repositorio pesa 2,4 GB, coherente con 601 millones de parametros en precision completa.
- VRAM estimada en cuantizacion de 8 bits: del orden de 0,6-0,8 GB de pesos; en 4 bits, del orden de 0,3-0,5 GB. No hay cuantizaciones publicadas en el repositorio, por lo que habria que generarlas.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia poder alojar los pesos en float32; para mayor throughput, A100, H100 o RTX 4090 son adecuadas pero sobredimensionadas para 0,6B.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, condicionado a disponer de la implementacion `Qwen3Redux`.
- Opciones de despliegue: no disponible. vLLM, llama.cpp, Ollama y TGI no soportan el tipo `qwen3_redux` sin adaptacion, y el repositorio no incluye la implementacion necesaria.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `reaperdoesntknow/qwenredux` | 601 M | 40.960 configurados | no disponible | pesos safetensors, sin implementacion |
| `Qwen/Qwen3-0.6B` | ~600 M | 32.768 (segun Qwen3-0.6B) | Apache 2.0 (segun Qwen3-0.6B) | pesos y codigo en Transformers |
| `Qwen3_Redux-0.6B` | no disponible | no disponible | no disponible | repositorio separado citado por el autor |

La comparativa se limita al backbone de referencia y al repositorio hermano mencionado en la model card; no se dispone de datos de rendimiento ni de evaluaciones para establecer diferencias cualitativas.

## Limitaciones y advertencias

- No se declara licencia en el repositorio; antes de redistribuir o desplegar hay que confirmar los terminos con el propietario.
- No se documenta receta de entrenamiento, datasets ni evaluacion reproducible, por lo que no hay evidencia de calidad.
- El repositorio no incluye la implementacion `Qwen3Redux` ni `auto_map`; la carga con `AutoModelForCausalLM.from_pretrained` no esta soportada y sustituir `model_type` por `qwen3` no reproduce la arquitectura.
- Los campos de contexto (40.960), pasos de razonamiento (3) y profundidad de pensamiento (3) son valores de configuracion, no resultados de pruebas de calidad en contexto largo.
- Riesgo de alucinacion y sesgos: no evaluados; el autor recomienda verificar la salida antes de usarla en decisiones consecuentes.
- Idiomas soportados: no disponibles; no hay garantia de cobertura multilingue.
- No hay soporte documentado de tool calling ni de agentes.
- El checkpoint es un artefacto de investigacion; no debe tratarse como sustituto directo de Qwen3-0.6B.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/qwenredux
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/qwenredux/tree/main
- Configuracion publicada: https://huggingface.co/reaperdoesntknow/qwenredux/blob/main/config.json
- Backbone de referencia: https://huggingface.co/Qwen/Qwen3-0.6B
