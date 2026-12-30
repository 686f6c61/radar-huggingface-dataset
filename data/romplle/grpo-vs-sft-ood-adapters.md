# romplle/grpo-vs-sft-ood-adapters

## Resumen

`romplle/grpo-vs-sft-ood-adapters` es una coleccion de adaptadores LoRA publicados en Hugging Face que acompanan al proyecto de investigacion `grpo-vs-sft-ood`, orientado a comparar ajuste supervisado (SFT) frente a aprendizaje por refuerzo con GRPO en tareas de generalizacion fuera de distribucion (OOD). Los adaptadores se aplican sobre el modelo base `lusxvr/nanoVLM-222M`, un modelo vision-lenguaje de 222 millones de parametros, y ensenan a dicho modelo a seleccionar una de tres acciones discretas (`left`, `right`, `forward`) en entornos MiniGrid Empty a partir de un fotograma en primera persona.

El interes del repositorio no reside en un modelo conversacional, sino en su valor metodologico: expone checkpoints intermedios de SFT (epocas 1, 3, 5, 8 y 9), adaptadores GRPO entrenados a partir de distintos puntos de partida y varias semillas, y variantes con condiciones de entrenamiento alteradas (color de objetivo mezclado, reinicio lejano, horizontes de 12 y 40 pasos). Todo ello permite reproducir el protocolo de evaluacion del proyecto y analizar el signo de la diferencia entre SFT y GRPO segun la epoca de partida.

Los adaptadores usan LoRA con rango 64, alpha 64 y modulos `q_proj`, `k_proj`, `v_proj` y `out_proj`, y se distribuyen en formato safetensors bajo licencia MIT. El repositorio ocupa 1,1 GB y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base vision-lenguaje `lusxvr/nanoVLM-222M` |
| Parametros totales | No disponible (el adaptador LoRA tiene r=64, alpha=64; el modelo base tiene 222M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptadores en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo base es `lusxvr/nanoVLM-222M`, un modelo vision-lenguaje de 222 millones de parametros que procesa un fotograma egocentrico y emite una accion discreta. Sobre el se aplican adaptadores LoRA de rango 64 y alpha 64 en los modulos de atencion `q_proj`, `k_proj`, `v_proj` y `out_proj`. El entrenamiento se realiza en dos fases: primero SFT sobre trayectorias generadas por un experto BFS en MiniGrid Empty, y despues GRPO (Group Relative Policy Optimization) partiendo de distintos checkpoints SFT.

El repositorio incluye adaptadores SFT para entornos 8x8 y 16x16 con distintas duraciones (3, 8, 9 y 10 epocas), adaptadores GRPO entrenados a partir de las epocas 1, 3, 5, 8 y 9 del SFT, y variantes con semillas 123 y 456 para medir varianza. Ademas incorpora configuraciones especiales: entrenamiento GRPO con color de objetivo mezclado (`c1train_color`), reinicio desde posicion lejana (`c1far`), y GRPO entrenado directamente sobre 16x16. En diciembre de 2026 se reentrenaron nueve adaptadores GRPO con horizontes de 12 pasos en 8x8 y 40 pasos en 16x16. Los horizontes de evaluacion documentados son 12 pasos en 8x8 y 40 pasos en 16x16, pasados explicitamente mediante `--max-steps`.

## Capacidades

- Seleccion de accion discreta (`left`, `right`, `forward`) en MiniGrid Empty a partir de un fotograma en primera persona.
- Razonamiento visual de bajo nivel para navegacion en rejilla.
- Aprendizaje por refuerzo con GRPO sobre un modelo vision-lenguaje pequeno.
- Evaluacion comparativa SFT frente a GRPO en regimen OOD (entornos y condiciones no vistas durante el entrenamiento).
- Reproducibilidad de experimentos mediante adaptadores con semillas multiples y checkpoints intermedios.
- Soporte de carga combinada SFT + GRPO (`--sft-adapter-path --grpo-adapter-path`).
- No dispone de capacidades de generacion de texto libre, tool calling, agentes generales ni multilingueismo.

## Casos de uso

- Investigacion sobre generalizacion OOD en RL: comparar el rendimiento de SFT y GRPO cuando el agente se evalua en condiciones no vistas, usando los adaptadores de las epocas 1, 5 y 9 como puntos de partida controlados.
- Reproduccion de experimentos de GRPO: cargar los adaptadores con `hf download romplle/grpo-vs-sft-ood-adapters --local-dir checkpoints` y ejecutar `scripts/test_models.py` sin modificaciones para replicar las cifras del README del proyecto.
- Estudio de varianza entre semillas: los adaptadores `_seed123` y `_seed456` permiten medir la dispersion del rendimiento GRPO con la misma configuracion base.
- Analisis de sensibilidad al horizonte: comparar los adaptadores reentrenados con horizontes de 12 (8x8) y 40 (16x16) frente a los originales para evaluar el efecto del horizonte en la politica aprendida.
- Experimentos de curriculum y condiciones de entrenamiento: las variantes `c1train_color` (color de objetivo mezclado) y `c1far` (reinicio lejano) sirven para estudiar como afectan estas perturbaciones a la transferencia OOD.
- Docencia y prototipado de RL para VLM: el modelo base de 222M y los adaptadores LoRA permiten montar un entorno de laboratorio ligero para ensenar SFT, GRPO y evaluacion OOD sin requerir infraestructura grande.
- Benchmark interno de metodos de ajuste: usar los checkpoints SFT de 3, 8, 9 y 10 epocas como linea base para comparar algoritmos de RL alternativos sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al README del repositorio `romplle/grpo-vs-sft-ood` para las cifras y el protocolo de evaluacion, pero dichos numeros no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo base de 222M en precision completa (fp32) ocupa aproximadamente 0,9 GB de pesos, y en fp16/bf16 alrededor de 0,45 GB; los adaptadores LoRA anaden una fraccion minima. Estas cifras son estimaciones genericas y no proceden de la model card.
- GPU recomendadas: no disponible. Por el tamano del modelo base, cabe previsiblemente en GPU consumer de gama media (por ejemplo, RTX 3060 o superiores) y en cualquier GPU de datacenter (A100, H100), pero no hay datos oficiales.
- Cabe en consumer GPU: previsiblemente si, dado el tamano del modelo base, aunque no se documenta en la informacion disponible.
- Opciones de despliegue: carga mediante la libreria `peft` de Hugging Face, combinando adaptador SFT y adaptador GRPO con `--sft-adapter-path` y `--grpo-adapter-path`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo no es un asistente conversacional: su salida se limita a tres acciones discretas en MiniGrid Empty, por lo que no debe emplearse fuera de ese dominio.
- Los adaptadores dependen del modelo base `lusxvr/nanoVLM-222M`; no son autonomos y requieren cargar dicho modelo base junto con los pesos LoRA.
- El adaptador GRPO se entrena sobre un adaptador SFT concreto y debe cargarse junto con el; usar un GRPO con un SFT distinto al indicado en la tabla de composicion invalida la reproducibilidad.
- Los horizontes de evaluacion deben pasarse explicitamente (`--max-steps`); omitirlos produce resultados no comparables con los del proyecto.
- Los adaptadores estan orientados a investigacion y reproduccion experimental; no se documenta su uso en produccion ni su robustez fuera de las condiciones de MiniGrid.
- No hay informacion sobre sesgos, alucinacion ni comportamiento multilingue, dado que el modelo no genera texto libre.
- La licencia MIT permite uso comercial, pero el modelo base `lusxvr/nanoVLM-222M` tiene su propia licencia que debe verificarse por separado.
- El repositorio no registra descargas ni likes, y parte de los adaptadores se reentrenaron en diciembre de 2026 mientras otros no se modificaron, lo que puede introducir heterogeneidad entre checkpoints.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/romplle/grpo-vs-sft-ood-adapters
- Proyecto en GitHub: https://github.com/romplle/grpo-vs-sft-ood
- Modelo base: https://huggingface.co/lusxvr/nanoVLM-222M
