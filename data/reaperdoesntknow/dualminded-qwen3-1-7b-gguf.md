# reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF

## Resumen

DualMinded-Qwen3-1.7B-GGUF es la distribucion en formato GGUF del modelo DualMinded-Qwen3-1.7B, desarrollado por Convergent Intelligence LLC (Research Division) y publicado por el usuario reaperdoesntknow. Se trata de un modelo de 1.700 millones de parametros (2.031.739.904 parametros segun los metadatos del Hub) derivado de Qwen3-1.7B mediante una cadena de destilacion de conocimiento y un ajuste supervisado (SFT) sobre trazas de razonamiento de Claude Opus 4.6 filtradas.

Su rasgo diferencial es la arquitectura de "doble mente" (DualMind), que estructura la generacion en tres fases explicitas: `<explore>` para razonamiento no restringido, `<examine>` para autocrtica adversarial y `<response>` para la sintesis final. El modelo esta pensado para despliegue local y en el borde (edge), con cuantizaciones que van de 1,1 GB a 3,4 GB, y se distribuye bajo licencia Apache 2.0.

La relevancia actual del modelo radica en que demuestra que un modelo pequeno (1,7B) puede incorporar patrones de razonamiento estructurado y autocritica mediante destilacion desde modelos mucho mayores, manteniendo un coste de inferencia compatible con GPU de consumo y CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-1.7B) con esquema de generacion DualMind en tres fases (explore, examine, response) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base se distribuye en SafeTensors/BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y sigue una cadena de destilacion documentada por el autor: Qwen3-1.7B, DistilQwen3, Disctil, checkpoint TKD-512 y finalmente DualMind SFT v2 sobre Opus-4.6-Reasoning-3000x. La base TKD (Topological Knowledge Distillation) proviene de una destilacion con conciencia topologica desde Qwen3-30B-A3B-Thinking sobre datos de cadena de pensamiento de fisica. La etapa de SFT utiliza el conjunto Opus-4.6-Reasoning-3000x-filtered, con trazas de razonamiento largas y estructuradas de Claude Opus 4.6.

La innovacion tecnica principal es el esquema DualMind, que separa el proceso cognitivo en tres fases: `<explore>` (razonamiento sin restricciones, mapeado directamente desde la columna `thinking` de los datos de Opus sin division heuristica), `<examine>` (autocritica adversarial) y `<response>` (sintesis limpia). El autor documenta que las fronteras estructurales detectadas durante el entrenamiento (operador de discrepancia y descomposicion BV) quedan fijadas en los pesos y se preservan tras la cuantizacion. No se especifican el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento estructurado en tres fases explicitas (exploracion, autocritica, respuesta).
- Razonamiento extendido y derivacion creativa, segun el autor, gracias a las trazas largas de Opus 4.6.
- Autocritica adversarial integrada en la fase `<examine>`.
- Razonamiento matemático y fisico (la base TKD se entreno sobre cadenas de pensamiento de fisica).
- Capacidad conversacional (etiqueta `conversational` y `endpoints_compatible` en el Hub).
- Despliegue en entornos locales y de borde mediante llama.cpp, Ollama y LM Studio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Razonamiento matematico y fisico asistido en local: el modelo puede resolver problemas que requieren cadenas de derivacion largas, aprovechando la fase `<explore>` para desplegar el razonamiento y `<examine>` para detectar errores antes de sintetizar la respuesta final.
- Generacion de codigo con verificacion interna: la fase de autocritica permite revisar el codigo generado antes de entregarlo, reduciendo errores sintacticos o logicos en un modelo pequeno.
- Educacion y tutoria tecnica: el esquema de tres fases hace visible el proceso de razonamiento, lo que resulta util para explicar paso a paso conceptos de fisica, matematicas o logica a estudiantes.
- Prototipado en entornos sin GPU dedicada: las cuantizaciones Q4_K_M (1,1 GB) y Q5_K_M (1,3 GB) permiten ejecutar el modelo en CPU o en GPU de consumo, ideal para pruebas de concepto y demos offline.
- Procesamiento de documentos tecnicos con derivacion: el modelo puede analizar enunciados complejos y producir explicaciones estructuradas, util en pipelines de documentacion tecnica o generacion de informes.
- Agentes locales de bajo coste: al caber en 6 GB de VRAM o en CPU, puede integrarse como componente de razonamiento en sistemas embebidos o aplicaciones de escritorio que requieran privacidad y funcionamiento sin conexion.
- Investigacion sobre destilacion y autocritica: el modelo sirve como referencia reproducible para estudiar como se transfieren patrones de razonamiento desde modelos grandes a modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB (Q4_K_M), 1,3 GB (Q5_K_M), 1,8 GB (Q8_0) y 3,4 GB (F16), segun los tamanos de fichero indicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones bajas; el autor menciona explicitamente "CPU/6GB GPU" para la variante GGUF de la familia.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run reaperdoesntrun/DualMinded-1.7B`), LM Studio y otros runtimes compatibles con GGUF.
- Parametros de inferencia recomendados por el autor: temperature 0.6, top_p 0.9, repeat_penalty 1.3 (importante para evitar bucles de enumeracion), num_predict 512-1024.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DualMinded-Qwen3-1.7B-GGUF | 1,7B | No disponible | Apache 2.0 | GGUF | Esquema DualMind con trazas de Opus 4.6 |
| DualMind (LogicInference) | 1,7B | No disponible | Apache 2.0 | BF16 / GGUF | Misma base TKD, SFT sobre LogicInference_OA; orientado a logica formal |
| Dualmind-Qwen-1.7B-Thinking | 1,7B | No disponible | Apache 2.0 | BF16 | Variante con deliberacion extendida |
| Qwen3-1.7B (base) | 1,7B | No disponible | Apache 2.0 | SafeTensors / GGUF | Modelo original sin destilacion DualMind |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3 y de trazas de Opus 4.6, hereda los sesgos de ambos.
- Riesgo de alucinacion: presente como en cualquier modelo de 1,7B; la fase `<examine>` mitiga pero no elimina el riesgo.
- Limitacion de idioma: el modelo solo declara soporte de ingles (`en`), por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto: no disponible; no debe asumirse una ventana larga sin verificar en el modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento (Opus-4.6-Reasoning-3000x-filtered) y del modelo base Qwen3.
- Caveat de produccion: el autor advierte que `repeat_penalty` 1.3 es importante para evitar bucles de enumeracion; sin este ajuste el modelo puede degradarse.
- El esquema de etiquetas think requiere que el prompt y el parser del runtime respeten las fases `<explore>`, `<examine>` y `<response>`; un uso generico sin este formato puede reducir la calidad.
- El modelo es una cuantizacion GGUF de un modelo base; para maxima fidelidad debe usarse F16 o Q8_0.

## Enlaces

- Modelo GGUF: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Modelo base (SafeTensors): https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante DualMind (LogicInference): https://huggingface.co/reaperdoesntknow/DualMind
- DualMind-GGUF: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Dualmind-Qwen-1.7B-Thinking: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Metodologia (paper): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Paper "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Paper "Discrepancy Calculus": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Dataset de entrenamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
