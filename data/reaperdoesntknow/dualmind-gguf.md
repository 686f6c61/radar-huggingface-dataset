# reaperdoesntknow/DualMind-GGUF

## Resumen

DualMind-GGUF es la version cuantizada en formato GGUF del modelo DualMind, un modelo de lenguaje de 1,7B parametros desarrollado por Convergent Intelligence LLC (Research Division) y publicado por el usuario reaperdoesntknow en Hugging Face. El modelo implementa una arquitectura de razonamiento de doble cognicion: genera primero un razonamiento libre y sin restricciones, despues una autocrítica adversarial y finalmente una respuesta sintetizada a partir de ese dialogo interno. Esta estructura se materializa en etiquetas de control del tipo explore, examine y response.

El modelo deriva de la familia Qwen3-1.7B mediante una cadena de destilacion de conocimiento (knowledge distillation) que incluye una version sin censura de DistilQwen3, un refinamiento DISC y una destilacion desde Qwen3-30B-A3B-Thinking, seguida de un ajuste supervisado (SFT) sobre el dataset LogicInference_OA. Su relevancia actual radica en que ofrece razonamiento estructurado con autocrítica en un tamano apto para inferencia local en CPU o GPU de consumo, bajo licencia Apache 2.0.

Esta ficha cubre específicamente la variante GGUF, orientada a ejecucion local mediante llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF. El repositorio incluye cuatro cuantizaciones (F16, Q8_0, Q5_K_M y Q4_K_M) con tamanos que van de aproximadamente 1,1 GB a 3,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-1.7B con arquitectura de razonamiento de doble cognicion (explore, examine, response) |
| Parametros totales | 2.031.739.904 (segun metadatos del Hub); la model card indica 1,7B |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base DualMind esta en SafeTensors/BF16) |

## Arquitectura y entrenamiento

DualMind se basa en un transformer derivado de Qwen3-1.7B. Su innovacion principal es una arquitectura de doble cognicion que estructura la generacion en tres fases mediante etiquetas de control: una fase de exploracion (razonamiento no restringido, derivacion y especulacion), una fase de examen (autocrítica adversarial y deteccion de errores) y una fase de respuesta (sintesis limpia a partir del dialogo interno). La model card describe este enfoque como "dialectica multi-modelo colapsada en pesos compartidos".

La cadena de entrenamiento documentada es: Qwen3-1.7B, seguido de DistilQwen3 (variante sin censura), Disctil (refinado con DISC), destilacion de conocimiento desde Qwen3-30B-A3B-Thinking y, finalmente, SFT de DualMind sobre el dataset LogicInference_OA. La model card menciona fundamentos matematicos asociados al pipeline (calculo de discrepancias y destilacion topologica de conocimiento) que, segun el autor, se conservan tras la cuantizacion porque los limites estructurales detectados durante el entrenamiento estan integrados en los pesos. No se detallan el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento estructurado en tres fases: exploracion libre, autocrítica adversarial y sintesis final.
- Razonamiento logico y matematico, con entrenamiento especifico sobre LogicInference_OA (el ejemplo de la model card es una demostracion matematica).
- Autocorreccion mediante la fase de examen, pensada para detectar errores en el propio razonamiento.
- Capacidad de seguir etiquetas de control del tipo explore, examine y response para modular el proceso.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Demostraciones y ejercicios de logica formal: el modelo esta entrenado sobre LogicInference_OA y su ciclo explore-examine-response permite generar derivaciones paso a paso y revisarlas antes de dar la respuesta final, util en entornos educativos o de validacion de pruebas.
- Razonamiento asistido en local sin conexion: con cuantizaciones Q4_K_M (aproximadamente 1,1 GB) puede ejecutarse en CPU o en GPU de consumo, lo que lo hace adecuado para entornos con requisitos de privacidad o sin acceso a la nube.
- Prototipado de pipelines de autocrítica: los desarrolladores pueden estudiar o reutilizar el patron de etiquetas explore, examine y response para disenar sus propios flujos de razonamiento en dos etapas.
- Investigacion sobre destilacion de conocimiento: al estar documentada la cadena completa (DistilQwen3, DISC, TKD desde Qwen3-30B-A3B-Thinking), sirve como caso de estudio reproducible de destilacion en modelos pequenos.
- Generacion de explicaciones razonadas en ingles: para tareas donde se requiere justificar una respuesta (por ejemplo, analisis de argumentos o resolucion de problemas logicos), la fase de examen aporta una capa de verificacion interna.
- Despliegue en edge con Ollama o LM Studio: la model card incluye un comando de Ollama ya publicado (reaperdoesntrun/DualMinded-1.7B) y parametros recomendados (temperature 0.6, top_p 0.9, repeat_penalty 1.3, num_predict 512-1024), lo que facilita su integracion en prototipos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: F16 aproximadamente 3,4 GB; Q8_0 aproximadamente 1,8 GB; Q5_K_M aproximadamente 1,3 GB; Q4_K_M aproximadamente 1,1 GB (tamanos de archivo indicados en la model card).
- GPU recomendadas: la model card indica "CPU/6GB GPU" como destino del modelo; no se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: si, con las cuantizaciones Q4_K_M y Q5_K_M es viable en GPUs con 4-6 GB de VRAM; Q8_0 requiere aproximadamente 2-3 GB de VRAM adicional para el contexto.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, LM Studio y otros runtimes compatibles con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DualMind-GGUF | 2.031.739.904 (metadatos Hub); 1,7B segun model card | No disponible | GGUF | Apache 2.0 | Razonamiento explore-examine-response, solo ingles |
| Qwen3-1.7B (modelo base de la cadena) | 1,7B | No disponible en esta ficha | SafeTensors/GGUF | Apache 2.0 | Modelo generalista multilingue; DualMind deriva de el |
| Qwen3-30B-A3B-Thinking (profesor de destilacion) | 30B totales (MoE) | No disponible en esta ficha | SafeTensors/GGUF | Apache 2.0 | Mucho mayor; usado como profesor TKD, no como alternativa directa en edge |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de DualMind-GGUF frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3 y de una variante "uncensored" de DistilQwen3, el filtrado de contenido puede ser laxo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; la fase de autocrítica reduce pero no elimina el riesgo de errores.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los modelos base de la cadena (Qwen3) y del dataset LogicInference_OA.
- Caveats para produccion: la model card advierte de que el parametro repeat_penalty 1.3 es importante para evitar bucles de enumeracion; el modelo tiene 0 likes y 3.802 descargas, por lo que su validacion comunitaria es limitada; la discrepancia entre los 1,7B declarados y los 2.031.739.904 parametros de los metadatos del Hub debe verificarse antes de dimensionar infraestructura; no hay benchmarks publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Modelo base (SafeTensors): https://huggingface.co/reaperdoesntknow/DualMind
- Variante Opus: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante Thinking: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Metodologia (paper): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: https://doi.org/10.57967/hf/8184)
- Paper "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Paper "Discrepancy Calculus": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
