# zerocopyeng/gemma-4-26b-a4b-mast-planning-merged

## Resumen

Gemma 4 26B-A4B Mast Planning Merged es un ajuste fino del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, publicado por el usuario zerocopyeng (equipo liderado por @RaulMalik) para la competicion White Circle Halo, en la pista `ft-gemma`. El modelo está especializado en la planificación de emplazamientos de antenas 5G sobre un campus universitario modelado con trazado de rayos: recibe un brief de planificación, prueba distintas disposiciones mediante una herramienta `simulate` (hasta seis ejecuciones) y entrega un plano final mediante una herramienta `submit`.

Técnicamente es un transformer de arquitectura Mixture of Experts (MoE) con 25.805.936.206 parámetros totales según los pesos en safetensors, heredado directamente del modelo base de Google. La innovación principal no reside en la arquitectura, sino en el proceso de ajuste: se empleó aprendizaje por refuerzo con GRPO sobre tareas de uso de herramientas y telecomunicaciones, y posteriormente se fusionó el adaptador LoRA en los pesos base para ofrecer un checkpoint único que un servidor puede cargar sin flags adicionales.

Su relevancia radica en que demuestra una mejora sustancial y medible frente al modelo base en una tarea de dominio muy concreta: la puntuación normalizada de plan pasa de 0,586 (base) a 0,838 (ajustado) en el split held-out, con una reducción notable de violaciones de restricciones de cliente (5 frente a 72 en 3.600 episodios). El modelo se distribuye con licencia Apache 2.0 y está pensado para servirse con vLLM en la imagen específica de Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), derivado de Gemma 4 |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el comando de servicio usa `--dtype auto`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer multimodal de tipo MoE con capacidad image-text-to-text, y conserva íntegramente su arquitectura. El ajuste se realizó mediante un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo que optimiza directamente la recompensa del simulador en lugar de imitar trayectorias etiquetadas. La recompensa proviene de la puntuación del simulador de planificación de antenas, no de mediciones de campo reales.

El adaptador original se publica por separado en `zerocopyeng/gemma-4-26b-a4b-mast-planning`; este repositorio contiene la fusión del adaptador en los pesos base, de modo que el checkpoint resultante se carga como un modelo único. El entrenamiento se orientó explícitamente a uso de herramientas (`simulate` y `submit`) en el dominio de telecomunicaciones, y el modelo se evaluó con razonamiento desactivado, temperatura 1.0 y seis ejecuciones del simulador por episodio, que es el régimen para el que fue entrenado.

## Capacidades

- Planificación de emplazamientos de antenas 5G: interpreta un brief, propone disposiciones, las evalúa con la herramienta `simulate` y entrega un plano con `submit`.
- Uso de herramientas (tool calling / function calling) con parsers específicos de Gemma 4 en vLLM (`--tool-call-parser gemma4`).
- Razonamiento multi-paso dentro de un episodio: hasta seis simulaciones antes de la sumisión final.
- Generación de texto conversacional y respuesta a instrucciones generales (20 de 20 instrucciones en la evaluación reportada).
- Razonamiento matemático básico (97 de 100 en GSM8K con razonamiento desactivado).
- Conocimiento general (162 de 200 en MMLU con razonamiento desactivado).
- Capacidad multimodal image-text-to-text heredada del modelo base (según los tags del repositorio).
- Modo de razonamiento (thinking) disponible mediante el parser `gemma4` y la plantilla `gemma4-reasoning-effort.jinja`, aunque con limitaciones documentadas.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Planificación automatizada de despliegues 5G en entornos controlados: el modelo recibe el brief de un campus y genera una disposición de antenas que maximiza la puntuación del simulador, reduciendo el trabajo manual de exploración inicial de alternativas.
- Asistente de ingeniería de radiofrecuencia: dado un conjunto de restricciones de cliente (cobertura, interferencia, ubicaciones prohibidas), el modelo propone y valida candidatos mediante la herramienta `simulate`, lo que permite iterar sobre restricciones sin que un ingeniero escriba cada configuración.
- Punto de partida para búsquedas greedy o metaheurísticas: dado que una búsqueda greedy con 60 ejecuciones alcanza 0,908 frente a 0,838 del modelo, este puede usarse para generar la solución semilla que después refine un optimizador clásico con menos ejecuciones totales.
- Evaluación de escenarios "novel site": el modelo mantiene 0,828 de media en emplazamientos no vistos durante el entrenamiento, por lo que sirve para predecir planes razonables en ubicaciones nuevas del mismo campus antes de lanzar el simulador en producción.
- Automatización de pipelines de validación de cumplimiento: con solo 5 violaciones de restricciones en 3.600 episodios frente a 72 del base, puede integrarse como primer filtro que descarta planes inviables antes de la revisión humana.
- Docencia e investigación en RL para planificación: al publicarse el adaptador, el checkpoint fusionado y los escenarios (`zerocopyeng/mast-planning-scenarios`), sirve como referencia reproducible de un pipeline GRPO con recompensa de simulador.
- Integración en servicios vLLM: el comando de servicio documentado permite desplegarlo como endpoint compatible con OpenAI (`--enable-auto-tool-choice`, `--served-model-name mast-planning`) para aplicaciones que consuman tool calling.

## Benchmarks y rendimiento

Puntuación normalizada de plan (0 = plan aleatorio, 1 = búsqueda de referencia), 600 episodios por evaluación (200 escenarios × 3), razonamiento desactivado, temperatura 1.0, seis ejecuciones del simulador, restricciones aplicadas. Tres repeticiones con semillas 0, 1 y 2.

| Split | Modelo | Semilla 0 | Semilla 1 | Semilla 2 | Media |
|---|---|---|---|---|---|
| Held-out | google/gemma-4-26B-A4B-it | 0,597 | 0,588 | 0,574 | 0,586 |
| Held-out | Este modelo | 0,837 | 0,840 | 0,836 | 0,838 |
| Novel sites | google/gemma-4-26B-A4B-it | 0,578 | 0,584 | 0,573 | 0,579 |
| Novel sites | Este modelo | 0,831 | 0,826 | 0,825 | 0,828 |

Violaciones de restricciones de cliente en 3.600 episodios (tres evaluaciones): 5 para el modelo ajustado frente a 72 para el base.

Comprobación general fuera de planificación de antenas, con razonamiento desactivado:

| Prueba | Modelo base | Este modelo |
|---|---|---|
| GSM8K (de 100) | 98 | 97 |
| MMLU (de 200) | 160 | 162 |
| Instrucciones (de 20) | 20 | 20 |
| Tool use (de 22) | 22 | 22 |

Referencia externa: una búsqueda greedy con 60 ejecuciones del simulador alcanza 0,908, por encima del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 25,8 mil millones de parámetros en safetensors y un repositorio de 51,6 GB, la inferencia en precisión de 16 bits requiere del orden de 52 GB solo para pesos, más caché KV y overhead; no cabe en GPUs de consumo de 24 GB sin cuantización.
- GPU recomendadas: no se documentan en la información disponible. Por tamaño, un despliegue en BF16 encajaría en A100 80 GB, H100 80 GB o configuraciones multi-GPU; el comando de servicio oficial usa `--dtype auto` y backend MoE Triton.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16 sin cuantización, y no se publican pesos GGUF ni cuantizaciones alternativas.
- Opciones de despliegue: vLLM en la imagen `halo:vllm-0.32.0-1.3.0`, con flags `--moe-backend triton`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser gemma4`, `--reasoning-parser gemma4` y plantilla `gemma4-reasoning-effort.jinja`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en planificación (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (mast-planning-merged) | 25,8 B (MoE) | no disponible | 0,838 | Apache 2.0 | Hugging Face, pesos safetensors |
| google/gemma-4-26B-A4B-it (base) | 25,8 B (MoE) | no disponible | 0,586 | Apache 2.0 / licencia Gemma 4 | Hugging Face |
| Adaptador LoRA original (gemma-4-26b-a4b-mast-planning) | adaptador sobre 25,8 B | no disponible | no disponible (misma receta, requiere carga con LoRA) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: un único campus y un único formato de brief. El split "novel sites" cambia los emplazamientos, pero no los edificios.
- La recompensa proviene de un simulador; ningún plan fue construido ni medido en campo real.
- Una búsqueda greedy con 60 ejecuciones del simulador (0,908) supera al modelo (0,838); el modelo debe usarse como punto de partida, no como solución final.
- Con razonamiento activado y un límite de 2.048 tokens, tanto este modelo como el base a menudo agotan el presupuesto sin devolver respuesta.
- El modelo está entrenado y evaluado con razonamiento desactivado; usarlo con thinking activado puede degradar el comportamiento esperado.
- Riesgo de alucinación en dominios fuera de la planificación de antenas: las pruebas generales muestran un rendimiento correcto pero no exento de errores (97/100 en GSM8K, 162/200 en MMLU).
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 con enlace a la licencia de Gemma 4 de Google; conviene revisar los términos de uso de Gemma 4 para uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe más allá del heredado del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning-merged
- Adaptador LoRA original: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de escenarios: https://huggingface.co/zerocopyeng/mast-planning-scenarios
- Repositorio de la competición: https://github.com/RaulMalik/halo (rama `work`)
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
