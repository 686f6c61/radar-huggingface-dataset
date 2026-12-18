# reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF

## Resumen

DualMinded-Qwen3-1.7B-GGUF es la version cuantizada en formato GGUF del modelo DualMinded-Qwen3-1.7B, desarrollado por Convergent Intelligence LLC (Research Division) y publicado por el usuario `reaperdoesntknow`. Se trata de un modelo de 1,7 mil millones de parametros (2.031.739.904 parametros segun los metadatos del Hub) derivado de Qwen3-1.7B mediante una cadena de destilacion de conocimiento y un ajuste supervisado sobre trazas de razonamiento de Claude Opus 4.6.

Su rasgo distintivo es la arquitectura DualMind, un esquema de cognicion en tres fases —etiquetas explore, examine y response— en el que el modelo primero razona de forma no restringida, despues se somete a una autocrítica adversarial y finalmente sintetiza una respuesta limpia. El modelo esta pensado para despliegue en local y en el borde (edge), con cuantizaciones desde 1,1 GB (Q4_K_M) hasta 3,4 GB (F16), lo que permite ejecutarlo en CPU o en GPU de consumo.

Es relevante ahora porque propone una via alternativa al escalado de parametros: mejorar la calidad del razonamiento en modelos pequenos mediante estructura cognitiva y datos de destilacion de alta calidad, en lugar de aumentar el tamano. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-1.7B) con esquema cognitivo DualMind en tres fases (explore, examine, response) |
| Parametros totales | 2.031.739.904 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base DualMinded-Qwen3-1.7B se distribuye en SafeTensors/BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y sigue una cadena de entrenamiento documentada por el autor: Qwen3-1.7B, DistilQwen3, Disctil, checkpoint-512 de TKD (Topological Knowledge Distillation) y finalmente un ajuste supervisado (SFT) sobre el dataset Opus-4.6-Reasoning-3000x-filtered. La fase TKD realiza una destilacion consciente de la topologia desde Qwen3-30B-A3B-Thinking sobre datos de cadenas de pensamiento de fisica. El ajuste SFT se hizo sobre trazas de razonamiento de Claude Opus 4.6, lo que segun el autor produce cadenas de razonamiento mas largas y estructuradas que la variante DualMind entrenada con LogicInference_OA.

La innovacion principal es la estructura cognitiva en tres fases: la etiqueta explore corresponde al razonamiento sin restricciones (mapeada directamente desde la columna de pensamiento de Opus, sin division heuristica), la etiqueta examine realiza una autocrítica adversarial y la etiqueta response produce la sintesis final. El autor documenta fundamentos matematicos asociados (calculo de discrepancia y descomposicion BV) que, segun afirma, quedan integrados en los pesos y se preservan tras la cuantizacion. No se dispone de datos sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con cadenas de razonamiento extendidas.
- Razonamiento estructurado en tres fases: exploracion, autocrítica adversarial y sintesis de respuesta.
- Razonamiento matematico y fisico, con enfasis en derivaciones y demostraciones formales (la destilacion TKD se hizo sobre cadenas de pensamiento de fisica).
- Autocorreccion mediante la fase de crítica adversarial.
- Capacidad de deliberacion extendida en el modo de pensamiento del modelo base Qwen3.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente, a traves de la estructura explore-examine-response, sin documentacion especifica de agentes.
- Capacidades multilingues: solo ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Razonamiento matematico y fisico en local: el modelo puede generar derivaciones paso a paso con autocorrección en la fase examine, adecuado para entornos educativos o de investigacion sin conexion a la nube.
- Asistente de resolucion de problemas en el borde: con la cuantizacion Q4_K_M (1,1 GB) cabe en dispositivos con poca memoria y puede ejecutarse en CPU mediante llama.cpp u Ollama para tareas de razonamiento offline.
- Prototipado rapido de aplicaciones conversacionales: el formato GGUF y la compatibilidad con Ollama y LM Studio permiten integrar un asistente conversacional en ingles con un solo comando.
- Generacion y revision de demostraciones formales: la combinacion de fase de exploracion y critica adversarial es util para producir y revisar argumentos logicos o pruebas estructuradas.
- Evaluacion de tecnicas de destilacion y estructura cognitiva: investigadores pueden reproducir y comparar el comportamiento de las variantes DualMind y DualMinded sobre los mismos pesos base.
- Despliegue en pipelines de CI/CD para generacion de texto: al ser un modelo pequeno con licencia Apache 2.0, puede incorporarse en flujos automatizados de generacion de documentacion o resumenes en ingles sin coste de licencia.
- Experimentacion con decodificacion controlada: los parametros recomendados (temperatura 0,6, top_p 0,9, repeat_penalty 1,3) permiten ajustar el equilibrio entre exploracion y coherencia en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: F16 aproximadamente 3,4 GB; Q8_0 aproximadamente 1,8 GB; Q5_K_M aproximadamente 1,3 GB; Q4_K_M aproximadamente 1,1 GB (tamanos de archivo indicados por el autor; la VRAM real anade el overhead de contexto y del runtime).
- GPU recomendadas: no disponible de forma especifica; por tamano, cabe en GPUs de consumo con 4 GB o mas de VRAM, como RTX 3050, RTX 3060, RTX 4060 o superiores. El autor recomienda Q8_0 para GPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El autor indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.
- Parametros de generacion recomendados por el autor: temperatura 0,6, top_p 0,9, repeat_penalty 1,3 (importante para evitar bucles de enumeracion), num_predict entre 512 y 1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| DualMinded-Qwen3-1.7B-GGUF | 2.031.739.904 | No disponible | Razonamiento en tres fases (explore, examine, response) con destilacion TKD y SFT sobre Opus 4.6 | Apache 2.0 | GGUF |
| DualMind-GGUF | No disponible | No disponible | Variante LogicInference_OA del mismo esquema DualMind | Apache 2.0 | GGUF |
| Qwen3-1.7B (base) | 1,7B (aproximado) | No disponible | Modelo base de Qwen con modo de pensamiento | No disponible en esta ficha | SafeTensors, GGUF |
| Dualmind-Qwen-1.7B-Thinking | No disponible | No disponible | Variante con profesor de pensamiento y deliberacion extendida | Apache 2.0 | BF16 |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre trazas de razonamiento de Opus 4.6 y datos de fisica, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: inherente a modelos de 1,7B; la fase de autocrítica puede mitigarlo pero no eliminarlo.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Caveats para produccion: el autor advierte de bucles de enumeracion y recomienda repeat_penalty de 1,3; el prompt debe iniciarse con la etiqueta explore para activar el esquema cognitivo; el modelo es un experimento de investigacion de Convergent Intelligence LLC y no cuenta con benchmarks publicados que respalden su rendimiento frente a alternativas.
- La cuantizacion puede degradar la calidad del razonamiento; el autor recomienda Q8_0 para GPU y Q4_K_M para CPU/edge.
- La model card menciona fundamentos matematicos propios (calculo de discrepancia, descomposicion BV) sin validacion externa disponible en la informacion proporcionada.

## Enlaces

- Modelo GGUF: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Modelo base (SafeTensors): https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- DualMind-GGUF: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Dualmind-Qwen-1.7B-Thinking: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Metodologia DualMind: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- DOI metodologia: https://doi.org/10.57967/hf/8184
- Paper Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
