# Sen-illion/Evofig-Judge-9B

## Resumen

Evofig-Judge-9B es un adaptador LoRA (PEFT) entrenado por Sen-illion sobre el modelo vision-lenguaje Qwen/Qwen3.5-9B, diseñado específicamente como juez para evaluar figuras de marco científico (scientific framework figures) dentro del pipeline EvoFig. No es un modelo independiente: el repositorio distribuye únicamente los pesos del adaptador (unos 111 MB en `adapter_model.safetensors`), y requiere cargar el modelo base Qwen3.5-9B por separado.

El adaptador se emplea en dos asientos del sistema EvoFig con los mismos pesos: el asiento advisory, que propone reparaciones acotadas de una figura, y el asiento acceptance, que decide si una figura reparada se acepta o se revierte. La tarea concreta es comparar pares de figuras, identificar la peor y clasificar su defecto, verificando si la figura contiene los módulos, etapas, relaciones, terminología y evidencia del artículo científico.

Su relevancia es acotada pero específica: cubre una necesidad poco común (evaluación automática de figuras en artículos científicos) con un adaptador ligero y reutilizable sobre un backbone multimodal, bajo licencia Apache-2.0. El checkpoint publicado corresponde al paso 3174 de un entrenamiento reanudado tras 10.000 registros iniciales, con rango LoRA 16 y alpha 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre backbone vision-lenguaje Qwen3.5-9B (transformer multimodal) |
| Parametros totales | No disponible (adaptador LoRA de ~111 MB; el modelo base Qwen3.5-9B no se distribuye en este repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El ejemplo de la model card usa cuantizacion 4-bit NF4 con bitsandbytes (`load_in_4bit=True`, `bnb_4bit_quant_type="nf4"`, doble cuantizacion) sobre el modelo base |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (siguiendo la licencia del modelo base Qwen3.5-9B) |
| Formato de pesos | Safetensors (`adapter_model.safetensors`) con configuracion PEFT (`adapter_config.json`); el modelo base debe obtenerse aparte |

Detalles adicionales del adaptador: rango LoRA 16, alpha 32, modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`. Checkpoint `choice9b-sft-aesthetic`, paso 3174, epoca 0. El repositorio incluye `tokenizer.json`, `tokenizer_config.json`, `processor_config.json`, `chat_template.jinja`, `training_state.json`, `adapter_key_check.json` y `SHA256SUMS`.

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un backbone vision-lenguaje de 9B de parametros, mediante LoRA con rango 16 y alpha 32 sobre los modulos de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Se entrenó con PEFT 0.21.0, torch 2.11.0+cu128 y el commit `c202236235762e1c871ad0ccb60c8ee5ba337b9a` del modelo base. El adaptador consta de 256 tensores, todos verificados contra el indice de parametros de Qwen3.5-9B mediante `adapter_key_check.json`.

La etapa 1 de entrenamiento utilizó 6.543 pares de figuras distribuidos en 13.174 registros de entrenamiento, con la clave de referencia `sft-no-reference`. La tarea de la etapa 1 fue enseñar al juez a identificar la peor figura de cada par y clasificar su defecto; un mismo par puede aparecer en varios registros, incluso con las figuras en orden invertido. La ejecución inicial procesó 10.000 registros y se reanudó desde ese checkpoint para los 3.174 restantes, de ahí el nombre `step-003174`. La model card indica que la corrección de los recuentos documentados no modifica los pesos del adaptador.

No se especifica en la información disponible si hubo RLHF, DPO u otras fases de alineamiento posteriores al SFT, ni la composición detallada del dataset más allá de los pares de figuras científicas.

## Capacidades

- Evaluación de figuras de marco científico: compara pares de figuras e identifica la peor, clasificando el defecto.
- Verificación de contenido frente al artículo: comprueba presencia de módulos, etapas, relaciones, terminología y evidencia.
- Emisión de juicios en JSON: el prompt de ejemplo solicita una respuesta JSON de juicio, con generación determinista (`do_sample=False`, `max_new_tokens=256`).
- Asiento advisory: propone reparaciones acotadas de la figura.
- Asiento acceptance: decide si una figura reparada se acepta o se revierte.
- Entrada multimodal imagen-texto: procesa una imagen de figura junto con texto de instrucción mediante el procesador del modelo base.
- Soporte multilingüe: no disponible.
- Tool calling / function calling: no disponible.
- Modo thinking o capacidades de agente multi-paso: no disponible.

## Casos de uso

- Evaluación automática de figuras en revisión de artículos científicos: el juez compara la figura de marco con el texto del artículo y emite un juicio JSON sobre módulos, etapas y relaciones faltantes, lo que permite filtrar figuras defectuosas antes de la revisión humana.
- Bucle de reparación de figuras en el pipeline EvoFig: el asiento advisory propone una reparación acotada y el asiento acceptance, con los mismos pesos, decide si se acepta o se revierte, cerrando un ciclo iterativo de mejora con control de regresión.
- Control de calidad de figuras en flujos editoriales: integrado como paso previo a la publicación, detecta figuras que no reflejan la terminología o la evidencia del artículo y las marca para corrección.
- Selección entre dos versiones de una figura: dado un par de figuras candidatas, el adaptador identifica la peor y su defecto, útil para elegir automáticamente la versión a publicar o a mantener en el repositorio.
- Generación de datos de evaluación para investigación en figuras científicas: el juez puede etiquetar pares de figuras con defectos clasificados, alimentando conjuntos de datos de evaluación o entrenamiento de otros modelos.
- Auditoría de figuras en repositorios de preprints: al ejecutarse sobre un backbone multimodal cuantizado en 4-bit, puede desplegarse en una GPU de consumo para revisar lotes de figuras de forma económica.
- Verificación previa a la aceptación en pipelines de CI editorial: el asiento acceptance actúa como puerta determinista (generación sin muestreo) que bloquea la publicación de figuras reparadas que no superan el juicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ejemplo de la model card carga el modelo base Qwen3.5-9B en 4-bit NF4 con doble cuantizacion y `device_map="auto"`, lo que reduce el requisito respecto a la carga en precisión completa.
- GPU recomendadas: no disponible. El adaptador en sí ocupa ~111 MB; el requisito real lo marca el modelo base Qwen3.5-9B.
- Cabe en GPU de consumo: el ejemplo oficial usa cuantizacion 4-bit con bitsandbytes, orientada a reducir memoria, pero no se especifica una GPU concreta ni el consumo exacto.
- Opciones de despliegue: el ejemplo oficial usa `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`) junto con `peft` (`PeftModel`) y `bitsandbytes` para cuantizacion. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Fusion de pesos completos: la model card indica que, para obtener pesos completos, se cargue Qwen3.5-9B y se ejecute `merge_and_unload()` de PEFT en una maquina con memoria de host suficiente, y luego `save_pretrained`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de información sobre modelos comparables en la información proporcionada. Como referencia estructural, el adaptador depende del modelo base Qwen/Qwen3.5-9B (9B de parámetros, licencia Apache-2.0), que es la alternativa directa para tareas generales de visión-lenguaje; Evofig-Judge-9B añade la especialización en juicio de figuras científicas. No se han encontrado en la información disponible otros adaptadores o modelos de juicio de figuras científicas con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de recompensa general ni un modelo general de calidad de imagen; su uso está restringido al juicio de figuras de marco científico.
- Entrenado y evaluado solo con figuras de marco científico, no con fotografías arbitrarias, gráficos genéricos ni imágenes naturales.
- No debe usarse como única autoridad sobre corrección científica: la evidencia del artículo, las comprobaciones deterministas de grounding y las puertas de aceptación de EvoFig siguen siendo la referencia.
- El modelo base Qwen3.5-9B no se redistribuye en este repositorio; el usuario debe obtenerlo por separado y cumplir su licencia Apache-2.0.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; el uso recomendado es con generación determinista y salida JSON acotada.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia para uso comercial: Apache-2.0, permisiva, pero sujeta a las condiciones del modelo base Qwen3.5-9B.
- Caveat para producción: el código completo de EvoFig y los prompts exactos del juez no están enlazados (el enlace se omite por revisión anónima), por lo que la reproducibilidad del pipeline completo depende de obtener ese código.
- El checkpoint publicado corresponde a un entrenamiento reanudado (paso 3174 tras 10.000 registros iniciales); la model card advierte de una corrección documental de recuentos que no altera los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sen-illion/Evofig-Judge-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Codigo de EvoFig: no disponible (enlace omitido en la model card por revisión anónima)
