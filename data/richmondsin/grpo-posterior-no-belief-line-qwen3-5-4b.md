# richmondsin/grpo-posterior-no-belief-line-qwen3.5-4b

## Resumen

grpo-posterior-no-belief-line-qwen3.5-4b es un modelo multimodal image-text-to-text obtenido al fusionar (merge) un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B. Lo publica richmondsin (Richmond Sin Jing Xuan) como parte del trabajo de investigacion "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe" (arXiv:2611.32884), desarrollado con el grupo DECLARE Lab de Soujanya Poria. El modelo es una variante experimental de un estudio sobre aprendizaje por refuerzo con recompensas verificables (RLVB) y no un modelo de proposito general pensado para produccion.

La arquitectura subyacente es la del Qwen3.5-4B, un transformer multimodal de aproximadamente 4.660 millones de parametros (4.659.865.088 segun los pesos en safetensors). El ajuste se realizo con GRPO (Group Relative Policy Optimization) en una configuracion concreta: sin "belief line" (--no_belief_line 1) y sin recompensa de creencia, fase 5 (phase_set 240, set_keep 160), sin termino de longitud y update 50. El adaptador LoRA tiene rango 16 y alpha 32, y se fusiono en bf16 con la regla W <- W + (alpha/r)·B@A (escala 2.0), afectando a 200 modulos.

Su relevancia es fundamentalmente academica: sirve como artefacto reproducible de un experimento sobre como el RL con senales verificables modifica el comportamiento de agentes que razonan sobre sus propias creencias. No hay informacion publica sobre licencia, idiomas soportados ni evaluaciones de rendimiento, por lo que debe tratarse como un checkpoint de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-4B |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B, no confirmada) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el repo no incluye GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |
| Tamano del repo | 18,7 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Tipo de ajuste | LoRA fusionado (r 16, alpha 32), GRPO/RLVB |
| Modulos fusionados | 200 |
| Bytes totales de tensores | 9.319.737.856 (identico al base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal que procesa entradas de imagen y texto y genera texto; el repositorio incluye processor configs y chat template del base sin modificaciones. Sobre esa base se entreno un adaptador LoRA de rango 16 y alpha 32 mediante GRPO, una variante de RL con recompensas verificables (RLVB) descrita en el paper arXiv:2611.32884. La configuracion concreta del run es "no belief line": el agente no recibe una linea explicita de creencia ni una recompensa asociada a la coherencia de sus creencias, con fase 5 (phase_set 240, set_keep 160), sin termino de longitud y update 50.

La fusion se realizo en fp32 y se almaceno en bf16 aplicando W <- W + (lora_alpha/r)·B@A (escala 2.0) a 200 modulos. Segun el informe de merge (MERGE-REPORT.json), 3 modulos aleatorios quedaron dentro del redondeo bf16 de la operacion y los 538 tensores restantes son identicos byte a byte al base; el total de bytes de tensores coincide con el del modelo original (9.319.737.856). El autor advierte que, al estar fusionado en bf16, las salidas pueden diferir ligeramente respecto a ejecutar base + adaptador por separado.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline image-text-to-text).
- Procesamiento de entradas de imagen y texto combinadas, heredado de la arquitectura multimodal del base.
- Razonamiento de agente multi-paso en el contexto del experimento RLVB (respuestas condicionadas por creencias verificables).
- Tool calling / function calling: no confirmado en la informacion disponible; depende de las capacidades del base Qwen3.5-4B, no documentadas aqui.
- Capacidades multilingues: no disponibles.
- Modo "thinking" u otras capacidades especiales: no documentadas para este checkpoint.

## Casos de uso

- Reproduccion de experimentos de RL: sirve como checkpoint de referencia para comparar el efecto de eliminar la "belief line" frente a otras variantes del estudio RLVB, cargandolo con transformers y evaluandolo sobre las mismas tareas.
- Investigacion sobre agentes y creencias: permite analizar si un agente entrenaado sin senal explicita de creencia actua de forma coherente con lo que "cree", usando el modelo como sujeto de estudio en experimentos controlados.
- Estudio de fusion de LoRA: el MERGE-REPORT.json y la regla de merge documentada lo convierten en un caso practico para validar pipelines de merge en bf16 y comprobar diferencias frente a base + adaptador.
- Evaluacion multimodal de laboratorio: al heredar el pipeline image-text-to-text, puede usarse en pruebas internas de descripcion de imagenes o VQA, siempre validando antes el comportamiento del base.
- Base para ablaciones academicas: punto de partida para comparar configuraciones de GRPO (con y sin recompensa de creencia, con y sin termino de longitud) sobre el mismo Qwen3.5-4B.
- Docencia y divulgacion: ejemplo tangible de como se publica un modelo fusionado con trazabilidad de hashes y verificacion byte a byte, util en cursos de IA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bf16 los pesos ocupan aproximadamente 9,3 GB (9.319.737.856 bytes); con overhead de activaciones y cache KV conviene prever 14-20 GB en funcion de la longitud de contexto.
- Cuantizacion: el repo solo publica safetensors en bf16; no incluye GGUF ni cuantizaciones de 8 o 4 bits. Habria que generarlas a partir del base o del modelo fusionado.
- GPU recomendadas: A100 40 GB, H100 o L40S para inferencia comoda en bf16; una RTX 4090 (24 GB) o RTX 3090 (24 GB) deberia poder cargarlo en bf16 con contexto moderado.
- Consumer GPU: si, en tarjetas de 24 GB en bf16; en 16 GB haria falta cuantizar, lo que no esta disponible de serie.
- Despliegue: transformers es la via documentada; vLLM, TGI, llama.cpp u Ollama no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-posterior-no-belief-line-qwen3.5-4b | ~4,66 B | no disponible | Multimodal, LoRA fusionado con GRPO | no disponible | Hugging Face (60 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4,66 B | no disponible | Multimodal | la del base (no confirmada aqui) | Hugging Face |
| Otras variantes RLVB del mismo estudio | no disponible | no disponible | LoRA fusionado | no disponible | Project page declare-lab |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- Checkpoint de investigacion: no hay benchmarks publicados ni evaluacion de calidad; no se recomienda su uso en produccion sin validacion propia.
- Licencia no disponible: no se puede confirmar si permite uso comercial; hay que consultar la licencia del base Qwen3.5-4B y del autor antes de cualquier despliegue.
- Idiomas no documentados: no se puede asumir cobertura multilingue mas alla de la del base.
- Riesgo de alucinacion: inherente a los modelos generativos; sin evaluaciones publicadas no hay estimacion de su magnitud.
- Diferencias por el merge en bf16: las salidas pueden no coincidir exactamente con base + adaptador en tiempo de ejecucion.
- Sesgos: no documentados; hereda los del corpus de entrenamiento del base y del ajuste GRPO.
- Contexto maximo no confirmado: no se especifica en la model card, por lo que debe verificarse en la configuracion del base.
- Trazabilidad limitada: solo se publica el hash sha256 del adaptador y el informe de merge; no hay detalles del dataset de RL ni de las tareas de recompensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/grpo-posterior-no-belief-line-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: https://arxiv.org/abs/2611.32884
- Project page: https://declare-lab.github.io/RLVB/
