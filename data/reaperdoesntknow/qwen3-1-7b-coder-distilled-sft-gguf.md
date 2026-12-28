# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF

## Resumen
Qwen3-1.7B-Coder-Distilled-SFT-GGUF es la version cuantizada en formato GGUF del modelo ajustado `reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT`, publicado por el usuario `reaperdoesntknow` (Convergent Intelligence LLC: Research Division). Se trata de un modelo de lenguaje de 2.031.739.904 parametros (segun los metadatos del Hub, aproximadamente 1,7 B nominales) derivado de Qwen/Qwen3-1.7B, pensado para ejecucion local y en dispositivos de borde mediante llama.cpp y runtimes compatibles.

El modelo se construye en dos etapas: primero una destilacion desde Qwen3-Coder-30B-A3B-Instruct (un MoE de 30 B en total y 3 B activos) sobre 6.122 muestras STEM con cadenas de razonamiento, y despues un ajuste supervisado sobre el dataset `KonstantinDob/logic_inference_dataset`, compuesto por aproximadamente 54.607 pares de inferencia logica proposicional. El resultado es un modelo pequeno orientado a razonamiento estructurado en dominios STEM y logica, empaquetado en cuantizaciones de entre 1,2 GB y 3,8 GB.

La relevancia actual reside en su tamano extremadamente reducido combinado con un proceso explicito de destilacion de conocimiento y SFT de inferencia logica, lo que permite desplegar razonamiento paso a paso en hardware de consumo o entornos embebidos sin depender de API externas. No obstante, la propia model card advierte de que no es un generador de codigo pese al profesor Coder, ni un verificador formal de demostraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3-1.7B (detalles de capas, atencion y dimensiones no disponibles en la informacion proporcionada) |
| Parametros totales | 2.031.739.904 (metadatos del Hub); nominalmente 1,7 B |
| Parametros activos | No aplica (no es un modelo MoE; el profesor Qwen3-Coder-30B-A3B-Instruct si lo es, con 30 B totales y 3 B activos) |
| Longitud de contexto | No disponible en la model card; los ejemplos de uso emplean `n_ctx` reducidos (1024 tokens en Python), no se declara un maximo |
| Tipos de cuantizacion | F16 (~3,8 GB), Q8_0 (~2,1 GB), Q5_K_M (~1,4 GB), Q4_K_M (~1,2 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en precision completa en el repositorio fuente `Qwen3-1.7B-Coder-Distilled-SFT` |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de aproximadamente 1,7 B de parametros. Sobre esa base se aplica una destilacion de conocimiento en dos fases documentadas por el autor. La Fase 1 (distilacion desde Coder Teacher) usa Qwen/Qwen3-Coder-30B-A3B-Instruct como profesor sobre 6.122 muestras STEM con cadenas de pensamiento. La funcion de perdida combina cross-entropy ponderada por demostracion (factor de 2,5x a 1,5x sobre tokens de derivacion) con divergencia KL a temperatura T=2,0, de modo que el modelo estudiante aprende patrones de descomposicion secuencial, seguimiento de estado y razonamiento composicional desde el paisaje softmax del profesor.

La Fase 2 (SFT de inferencia logica) ajusta el estudiante sobre `KonstantinDob/logic_inference_dataset`, con aproximadamente 54.607 pares de logica proposicional en formato LOGICINFERENCE, segun el trabajo "LogicInference" de Santiago Ontanon (Google Research). El objetivo es que el modelo realice la inferencia primero y emita la conclusion despues. La model card menciona asimismo un marco matematico propio del autor ("Discrepancy Calculus" y "Topological Knowledge Distillation") cuyos detalles no se reproducen en el repositorio GGUF: se remite a la model card del modelo fuente.

La cuantizacion GGUF no modifica la arquitectura; segun el autor, los patrones estructurales aprendidos durante el entrenamiento estan codificados en los pesos y no dependen de la precision. No se documentan en la informacion disponible el numero exacto de tokens de entrenamiento en corpus general, el uso de RLHF o DPO, ni las innovaciones de inferencia (decodificacion especulativa, atencion lineal, etc.).

## Capacidades
- Generacion de texto en ingles con razonamiento paso a paso (chain-of-thought) para problemas STEM (matematicas, fisica, logica).
- Inferencia logica proposicional en formato instruccion/respuesta, con el patron "inferir primero, concluir despues".
- Derivacion matematica estructurada mediante la plantilla "Problem / Proof" de la Fase 1.
- Seguimiento de instrucciones conversacionales (el repo se marca como `conversational`).
- Soporte de `endpoints_compatible` para servir el modelo detras de endpoints compatibles con llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades de codigo (explicitamente desaconsejado).
- Capacidad multilingue limitada al ingles segun el campo `language`.

## Casos de uso
- Tutor de logica proposicional en local: el modelo puede responder a problemas como silogismos o inferencias condicionales en el formato `### Instruction:/### Response:` documentado, ejecutandose en un portatil con GPU de consumo gracias a las cuantizaciones Q4_K_M y Q5_K_M.
- Generacion de explicaciones STEM en aplicaciones educativas offline: permite mostrar derivaciones paso a paso en entornos sin conectividad, usando la plantilla "Problem / Proof".
- Asistente de estudio en dispositivos moviles o Raspberry Pi: con Q4_K_M (~1,2 GB), es viable integrarlo en apps de notas o flashcards que necesiten justificaciones logicas.
- Preprocesado de ejercicios con LLM en pipelines de datos: util para validar o normalizar problemas de logica y matematicas antes de un sistema mayor, siempre con verificacion posterior.
- Evaluacion comparativa de tecnicas de destilacion: el modelo sirve como referencia reproducible para estudiar el efecto de la destilacion de un profesor MoE de 30 B/3 B activos sobre un estudiante de 1,7 B.
- Prototipos de agentes locales con warm-up de razonamiento: aunque no hay soporte explicito de tool calling, puede integrarse en flujos de estudio o documentacion que requieran generar pasos intermedios razonados en ingles antes de invocar una herramienta externa.
- Generacion de conjuntos sinteticos de problemas logicos: el modelo puede producir variantes de inferencias proposicionales para aumentar datasets de entrenamiento o evaluacion, con revision humana.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta cifras de MMLU, HumanEval, GSM8K ni de otros conjuntos, ni comparativas numericas con modelos de tamano similar. Los unicos datos cuantitativos publicados son los tamanos de fichero de cada cuantizacion y los volumenes de datos de entrenamiento (6.122 muestras STEM CoT y ~54.607 pares logicos).

## Requisitos de hardware
- VRAM estimada para inferencia: F16 ~3,8 GB; Q8_0 ~2,1 GB; Q5_K_M ~1,4 GB; Q4_K_M ~1,2 GB. Hay que anadir memoria para la context window (la documentacion usa `n_ctx=1024` en el ejemplo de Python).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650 4 GB, RTX 3050, RTX 4060, RTX 4090) puede cargar Q4_K_M o Q5_K_M con contexto moderado. Para F16 se recomienda 6 GB o mas. No hay datos de despliegue en A100/H100 en la informacion proporcionada.
- Cabe en consumer GPU: si, en cuantizaciones Q4_K_M y Q5_K_M con 4-6 GB de VRAM; el ejemplo de Ollama y LM Studio sugiere tambien ejecucion en CPU.
- Opciones de despliegue: llama.cpp (CLI y binding `llama_cpp`), Ollama (creando un Modelfile a partir del GGUF), LM Studio; no se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT-GGUF (este modelo) | ~1,7 B (2.031.739.904 en metadatos) | No disponible | No disponible | Apache 2.0 | GGUF en Hugging Face; fuente en FP en repo hermano |
| Qwen/Qwen3-1.7B | ~1,7 B | No disponible en la informacion proporcionada | No disponible | Apache 2.0 | Hugging Face (modelo oficial) |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (profesor) | 30 B totales, 3 B activos | No disponible en la informacion proporcionada | No disponible | Apache 2.0 | Hugging Face |
| reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF (modelo hermano) | ~1,7 B | No disponible | No disponible | Apache 2.0 | GGUF en Hugging Face |

La comparativa directa con otros modelos de 1,7 B cuantizados en GGUF (por ejemplo, variantes de Llama 3.2 1B o Gemma 2 2B) no puede realizarse con datos de la informacion proporcionada.

## Limitaciones y advertencias
- El propio autor indica que, pese al nombre "Coder", el modelo no es un generador de codigo; no debe usarse para tareas de programacion en produccion.
- No es un verificador formal de demostraciones; las salidas en logica o matematicas requieren revision humana.
- Con 1,7 B de parametros existen limites duros de capacidad: inferencias con muchos cuantificadores o cadenas de razonamiento largas pueden exceder la capacidad del modelo y producir conclusiones erroneas.
- Riesgo de alucinacion: como todo modelo generativo de este tamano, puede producir premisas o conclusiones plausibles pero incorrectas; la model card recomienda verificar siempre las salidas criticas.
- Idioma: solo se declara ingles. El uso en castellano no esta soportado ni validado.
- Longitud de contexto: no se documenta un maximo declarado; los ejemplos usan `n_ctx=1024`. Ejecuciones con contextos mayores no han sido validadas por el autor.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base Qwen3-1.7B tambien es Apache 2.0; deben revisarse las condiciones de cualquier dependencia adicional del dataset de SFT (`KonstantinDob/logic_inference_dataset`), no detalladas en la informacion proporcionada.
- El marco matematico autodeclarado ("Discrepancy Calculus", "Topological Knowledge Distillation") no viene acompanado de evaluacion empirica publica en el repositorio; debe considerarse una afirmacion del autor, no un resultado verificado.
- La cuantizacion introduce perdida de precision adicional; para usos criticos se recomienda Q8_0 o F16 antes que Q4_K_M.

## Enlaces
- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF
- Modelo fuente (precision completa): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia logica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Paper LogicInference (Ontanon): https://openreview.net/pdf?id=HAGeIS_Lcg9
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Modelo hermano (Stage 1): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled
- Modelo hermano (Instruct + legal SFT GGUF): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Portfolio del autor: https://huggingface.co/reaperdoesntknow
- Sitio del desarrollador: https://convergentintel.com
