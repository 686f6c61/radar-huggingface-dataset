# Xylolabs/Unlimited-SVG-Tenstorrent-Tensix

## Resumen

Unlimited-SVG-Tenstorrent-Tensix es una version cuantizada del modelo baidu/Unlimited-SVG, publicada por Xylolabs y optimizada especificamente para el hardware Tensix de Tenstorrent. El modelo base es un transformer de generacion de texto desarrollado por Baidu, y esta variante convierte sus matrices lineales del decodificador a formato de coma flotante en bloque (block-floating-point, BFP) de 8 bits, de modo que las matrices cuantizadas caen de forma bit-exacta en la rejilla `ttnn.bfloat8_b` y pueden cargarse en TT-NN sin perdida adicional de cuantizacion.

La relevancia de esta publicacion es practica: permite ejecutar el modelo en aceleradores Tenstorrent (arquitectura Tensix) mediante las herramientas tensix-bfp-gptq y tensix-runner, evitando el paso de conversion en tiempo de ejecucion. El repositorio ocupa 6,7 GB y contiene pesos en safetensors BF16 cuyas capas lineales ya estan cuantizadas, con normas y embeddings en BF16.

El modelo se distribuye con licencia MIT y esta etiquetado como base_model quantized respecto a baidu/Unlimited-SVG. No hay datos publicados sobre arquitectura detallada, numero de parametros ni longitud de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de baidu/Unlimited-SVG; no se detalla) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (BFP8) en capas lineales del decodificador; BF16 en normas y embeddings |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16 con matrices lineales en rejilla BFP8) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base baidu/Unlimited-SVG mas alla de identificarlo como modelo de generacion de texto. Esta variante no reentrena el modelo: parte del checkpoint base (revision `b6398465`) y aplica cuantizacion post-entrenamiento de las matrices lineales del decodificador al formato block-floating-point de 8 bits usado por TT-NN.

El proceso de calibracion combina el metodo Hessian OBS (Optimal Brain Surgeon) con descenso por coordenadas (coordinate descent), segun indica la model card en la entrada de actualizaciones del 2026-12-03. El objetivo es que los pesos cuantizados coincidan exactamente con la rejilla `ttnn.bfloat8_b`, de forma que el empaquetado en TT-NN no introduzca error adicional. La desviacion respecto al modelo en BF16 se reporta como KL medio de 0,033672 y un Top-1 del 88,99%.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation.
- Inferencia en hardware Tenstorrent Tensix mediante TT-NN y tensix-runner.
- Carga directa con transformers o con TT-NN usando las herramientas del autor.
- Capacidades especificas del modelo base (razonamiento, codigo, matematicas, tool calling, agentes, multilingue): no disponibles en la informacion proporcionada.
- No se documentan modos especiales (thinking, vision, audio) en la model card.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp8/` en TT-NN para ejecutar generacion de texto sobre hardware Tensix sin conversion adicional de pesos.
- Evaluacion de cuantizacion BFP8: usar el KL medio y el Top-1 reportados para comparar la fidelidad de la cuantizacion frente al checkpoint BF16 en tareas propias.
- Prototipado con transformers: cargar los safetensors directamente en transformers para validar el comportamiento del modelo antes de pasar al backend TT-NN.
- Investigacion en formatos block-floating-point: servir como referencia reproducible de calibracion Hessian OBS + coordinate descent sobre un modelo de generacion de texto.
- Benchmarking de hardware: medir latencia y throughput de un modelo cuantizado en Tensix frente a GPU, usando tensix-runner como runner.
- Integracion en pipelines de generacion de texto en entornos con aceleradores Tenstorrent, aprovechando que los pesos ya estan en la rejilla nativa del hardware.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio respecto a BF16 | 0,033672 |
| Top-1 | 88,99% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con arquitectura Tensix (TT-NN con `ttnn.bfloat8_b`).
- Tamano empaquetado de la carpeta `bfp8/`: 4,232 GB; repositorio completo: 6,7 GB.
- VRAM estimada en GPU: no disponible (el modelo esta orientado a Tensix; el checkpoint BF16 con lineales cuantizadas puede cargarse en GPU, pero no se documentan requisitos).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; el peso empaquetado de 4,232 GB sugiere que podria caber en GPUs con 8 GB o mas, pero no hay dato oficial.
- Opciones de despliegue: transformers, TT-NN, tensix-bfp-gptq, tensix-runner.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Unlimited-SVG-Tenstorrent-Tensix | no disponible | no disponible | BFP8 (bfloat8_b) | MIT | Tenstorrent Tensix |
| baidu/Unlimited-SVG (base) | no disponible | no disponible | BF16 | no disponible | GPU/CPU generico |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP8 introduce degradacion medible: KL medio de 0,033672 y Top-1 del 88,99% frente a BF16, por lo que no es equivalente bit a bit al modelo base.
- El modelo esta especializado para TT-NN y hardware Tensix; su uso en GPU o CPU requiere cargar los safetensors con transformers y no aprovecha el empaquetado nativo.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos; deben evaluarse sobre el modelo base baidu/Unlimited-SVG.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base baidu/Unlimited-SVG, no indicada en esta ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.
- No hay informacion sobre longitud de contexto, parametros ni datos de entrenamiento, lo que dificulta estimar su idoneidad para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
