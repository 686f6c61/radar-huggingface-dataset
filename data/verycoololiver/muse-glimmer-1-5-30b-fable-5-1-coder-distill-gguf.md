# verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF es una distribucion cuantizada en formato GGUF de un ajuste fino (fine-tune) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario verycoololiver. El ajuste se realizo mediante destilacion de trazas de razonamiento y codigo agentico atribuidas a "Claude Fable 5.1 Max", usando dos datasets publicos: MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x y DSFFGFG456/fable-5-coding-and-debugging-traces. El resultado se fusiono en precision completa (FP32) sobre los pesos BF16 del modelo base antes de cuantizar, eliminando la necesidad de cargar un adaptador LoRA por separado.

El modelo conserva el pipeline image-text-to-text del base, con un proyector de vision (mmproj) incluido en el repositorio en BF16 y Q8_0. El foco del ajuste es mejorar la generacion de codigo y el razonamiento agentico, con cierres de razonamiento mas limpios y trazas mas cortas. Esta orientado a despliegue local con llama.cpp, Ollama y LM Studio, con cuantizaciones calibradas por imatrix desde 3 a 8 bits.

Su relevancia practica radica en que ofrece un paquete listo para usar en equipos de consumo (desde 16 GB de VRAM/RAM) con licencia Apache-2.0, sin dependencias de servidores externos, y con metricas de evaluacion antes/despues publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); backbone de texto de 52 capas segun la model card |
| Parametros totales | 27.854.794.240 (aproximadamente 27,85 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de llama-server usa `-c 32768` |
| Tipos de cuantizacion | IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector mmproj en Q8_0 y BF16; imatrix incluida |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de meta-models/Muse-Glimmer-1.5-30B, un modelo multimodal de 27,85 mil millones de parametros con backbone de texto de 52 capas y un proyector de vision nativo (mmproj) que permite entrada de imagen y video. El ajuste fino se aplico exclusivamente al backbone de texto: la model card indica que la vision y el video permanecen intactos y que el proyector nativo se distribuye aparte en el mismo repositorio.

El proceso de ajuste consistio en un LoRA entrenado sobre trazas de codigo y razonamiento agentico (datasets MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x y DSFFGFG456/fable-5-coding-and-debugging-traces), posteriormente fusionado en FP32 sobre los pesos BF16 del base en las 416 proyecciones lineales de las 52 capas. El autor reporta una fusion limpia: `mean |ΔW| = 6.45e-06`, `max |ΔW| = 0.0002`, sin NaN ni Inf. La version publicada corresponde al paso 84 de la segunda iteracion (v2 Step 84). Tras la fusion se genero una matriz de importancia (imatrix) calibrada con datos de codigo y WikiText-2 para producir las cuantizaciones GGUF. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO.

Una innovacion destacable es el control de profundidad de razonamiento mediante `chat_template_kwargs: {"reasoning_effort": "low" | "medium" | "high" | "xhigh"}`, que permite ajustar el esfuerzo de razonamiento del modelo en tiempo de inferencia.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion de codigo y depuracion (el ajuste se centro en trazas de codigo, con mejoras medidas en EvalPlus).
- Razonamiento agentico multi-paso con cierre de razonamiento limpio (la model card reporta 100% de cierre limpio `to=self`).
- Control de esfuerzo de razonamiento mediante el parametro `reasoning_effort` (low, medium, high, xhigh).
- Capacidades multimodales de vision y video a traves del proyector mmproj incluido (entrada image-text-to-text).
- Soporte de plantilla de chat Jinja para integracion en llama.cpp, Ollama y LM Studio.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Asistente de programacion local en IDE o terminal: el modelo puede integrarse mediante llama-server o Ollama para autocompletar, explicar y depurar codigo en ingles, aprovechando las mejoras de pass@1 en HumanEval+ y MBPP+ y la reduccion de longitud de las trazas de razonamiento.
- Agente de codigo multi-paso en pipelines de CI/CD: con soporte de razonamiento agentico y cierre limpio de razonamiento, puede ejecutar tareas de correccion de errores y generacion de parches en entornos automatizados, siempre que se le proporcione el contexto del repositorio.
- Analisis de capturas de pantalla y diagramas tecnicos: gracias al proyector mmproj (Q8_0 o BF16) y al pipeline image-text-to-text, puede describir interfaces, leer errores en pantalla o interpretar diagramas de arquitectura junto a texto.
- Despliegue en estaciones de trabajo con 16 GB de VRAM: las cuantizaciones IQ3_M (11,94 GiB) e IQ4_XS (14,17 GiB) permiten ejecutar el modelo en GPUs de 16 GB o Macs de 16 GB, habilitando asistentes de codigo sin conexion.
- Prototipado de agentes de razonamiento con presupuesto de tokens controlado: el parametro `reasoning_effort` permite reducir el coste de inferencia en tareas simples y aumentarlo en tareas complejas sin cambiar de modelo.
- Evaluacion y experimentacion academica con modelos destilados: el repositorio incluye `eval_results.json`, la imatrix y los checksums SHA256, lo que facilita reproducir las cuantizaciones y comparar el efecto de la destilacion frente al base.
- Generacion de documentacion tecnica y comentarios de codigo en ingles: el modelo puede redactar explicaciones a partir de fragmentos de codigo o de imagenes de diagramas, con la ventaja de ejecutarse en local y con licencia Apache-2.0.

## Benchmarks y rendimiento

El autor publica resultados de evaluacion determinista con decodificacion greedy en EvalPlus, comparando el modelo base con la version destilada (v2 Step 84):

| Metrica | Base Muse-Glimmer-1.5-30B | Fable 5.1 Coder Distill (v2) | Delta |
|---|---:|---:|---:|
| Loss en trazas de codigo Fable 5.1 (held-out, 64 filas) | 0.6053 | 0.3619 | -0.2434 (-40,2%) |
| HumanEval+ execution pass@1 (subconjunto de 24 tareas) | 22/24 (91,7%) | 22/24 (91,7%) | -12,1% tokens |
| MBPP+ execution pass@1 (subconjunto de 24 tareas) | 20/24 (83,3%) | 21/24 (87,5%) | +4,2 pp, -14,3% tokens |
| EvalPlus combinado pass@1 (48 tareas) | 42/48 (87,5%) | 43/48 (89,6%) | +2,1 pp, -13,1% tokens medios |

La model card tambien menciona pruebas de ejecucion en vivo sobre el GGUF Q4_K_M fusionado, con cierre de razonamiento `to=self` del 100% y trazas de razonamiento un 13,1% mas cortas. No se han publicado resultados de benchmarks adicionales (como MMLU o GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion (tamanos de fichero reportados por el autor):
  - IQ3_M: 11,94 GiB, para equipos de 16 GB de VRAM o Macs Apple Silicon de 16 GB.
  - IQ4_XS: 14,17 GiB, para GPUs de 16 GB y Macs de 24 GB.
  - Q4_K_M: 15,77 GiB, opcion recomendada para GPUs de 24 GB y Macs de 24-32 GB.
  - Q5_K_M: 18,45 GiB, para GPUs de 24 GB y Macs de 32 GB.
  - Q6_K: 21,30 GiB, para Macs de 32-36 GB o GPUs de 32 GB o mas.
  - Q8_0: 27,58 GiB, para Macs de 48 GB o re-cuantizacion personalizada.
- Proyector de vision adicional (si se usa vision): mmproj Q8_0 de 1,91 GiB o BF16 de 3,59 GiB.
- GPU recomendadas: el autor no especifica modelos concretos (A100, H100, RTX 4090); las recomendaciones se expresan en funcion de la VRAM disponible. Una RTX 4090 de 24 GB puede alojar Q4_K_M o Q5_K_M; una GPU de 16 GB puede usar IQ3_M o IQ4_XS.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio (busqueda directa del repositorio). No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no se publican cifras concretas de latencia o tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. La model card solo compara el modelo destilado con su propio base (Muse-Glimmer-1.5-30B) en las metricas de la seccion de benchmarks. Como alternativas de la misma categoria (modelos de codigo de aproximadamente 30B en GGUF con licencia permisiva) podrian considerarse familias como Qwen2.5-Coder-32B o DeepSeek-Coder, pero no hay datos en la informacion disponible para establecer una comparativa rigurosa de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (`en`); el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto: no se documenta de forma explicita; el ejemplo de uso con llama-server emplea 32768 tokens, pero no se confirma cual es el maximo nativo.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar codigo o explicaciones incorrectas; los benchmarks de EvalPlus son sobre subconjuntos reducidos (24 y 48 tareas), por lo que la generalizacion a otros dominios no esta validada.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base y los datasets de destilacion pueden tener sus propias condiciones que conviene revisar antes de produccion.
- Trazas de destilacion: el ajuste se basa en trazas atribuidas a "Claude Fable 5.1 Max"; la procedencia y las condiciones de uso de esos datos no se detallan en la informacion disponible.
- Vision: el ajuste solo modifico el backbone de texto; el comportamiento multimodal depende del proyector mmproj del modelo base y no ha sido re-entrenado.
- Plantilla Jinja: la model card advierte de un problema de compatibilidad en LM Studio con la plantilla oficial de Meta (`is not sameas false` / `is sameas false`), que requiere edicion manual.
- Cuantizaciones de 3 y 4 bits: IQ3_M e IQ4_XS reducen la fidelidad respecto a Q4_K_M o superiores; para tareas de codigo en produccion se recomienda Q4_K_M o superior.
- Popularidad y validacion: el repositorio tiene 373 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio LoRA (PEFT): https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA
- Repositorio LoRA en GGUF: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF
- Dataset de razonamiento: https://huggingface.co/datasets/MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x
- Dataset de codigo y depuracion: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
