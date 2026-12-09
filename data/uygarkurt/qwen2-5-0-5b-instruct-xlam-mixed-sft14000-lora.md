# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-lora es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por Uygar Kurt en el marco de su proyecto Post-Training Lab. Su objetivo es especializar un modelo pequeno (0,49B parametros) en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta, un comportamiento critico en pipelines de agentes que evita invocaciones erroneas de funciones.

El adaptador se entrena sobre el dataset uygarkurt/xlam-tool-calling-mixed durante 14.000 actualizaciones SFT, con un coste de 2,2 horas de entrenamiento en una unica GPU de consumo. El resultado es un incremento notable en las metricas de function calling (exact tool-call accuracy de 63,84% a 81,33% en xLAM ETC, y de 50,28% a 56,19% en BFCL single-turn) a cambio de una ligera perdida en conocimiento general (MMLU baja de 42,04% a 38,04%).

Es relevante ahora porque demuestra que es posible especializar modelos de menos de 1B parametros en tareas de agente con recursos muy limitados, lo que habilita despliegues en entornos con restricciones de VRAM o en el borde. El adaptador es de tipo PEFT/LoRA y debe cargarse sobre el modelo base original de Qwen; no es un modelo autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,49B (modelo base Qwen2.5-0.5B-Instruct); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 con 0,49B parametros. El entrenamiento consiste en SFT (supervised fine-tuning) de 14.000 actualizaciones sobre el dataset mixto uygarkurt/xlam-tool-calling-mixed, que combina ejemplos de tool calling estructurado con casos de abstencion ante herramientas irrelevantes. No se menciona el uso de RLHF ni DPO en la informacion disponible.

La innovacion principal del trabajo no reside en la arquitectura, sino en el enfoque de post-entrenamiento: especializar un modelo sub-1B en una tarea concreta de agente con un coste de 2,2 horas en una GPU de consumo, y evaluar explicitamente tanto la capacidad de invocar herramientas correctamente como la de rechazar herramientas no pertinentes. El repositorio incluye scripts de evaluacion propios del Post-Training Lab para las metricas xLAM y BFCL.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado con alta precision (81,33% exact tool-call accuracy en xLAM ETC).
- Abstencion ante herramientas irrelevantes: capacidad entrenada explicitamente para no invocar funciones cuando ninguna de las ofrecidas es pertinente.
- Razonamiento multi-paso basico dentro de flujos de agente, limitado por el tamano del modelo.
- Capacidades matematicas y de conocimiento general reducidas (MATH-500 18,40%, MMLU 38,04%), inferiores o similares al modelo base.
- Soporte de instrucciones (IFEval 29,02% strict accuracy a nivel de prompt).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Agentes de automatizacion de bajo coste: el adaptador puede desplegarse en entornos con poca VRAM para decidir que herramienta invocar en flujos de automatizacion de tareas, gracias a su alta exactitud en tool calling (81,33% en xLAM ETC) y su bajo requisito de memoria.
- Enrutamiento de consultas con rechazo: en un sistema de atencion al cliente, el modelo puede decidir si una consulta debe resolverse con una herramienta disponible o derivarse a un humano, usando la capacidad de abstencion entrenada (relevance 83,33%).
- Prototipado rapido de pipelines de function calling: investigadores pueden validar disenos de esquemas de herramientas y prompts sobre un modelo de 0,5B antes de escalar a modelos mayores, con un coste de inferencia minimo.
- Educacion y demostraciones: sirve para ilustrar tecnicas de SFT y LoRA en cursos o talleres, dado que el entrenamiento completo cabe en 2,2 horas de GPU de consumo y el codigo esta publicado en Post-Training Lab.
- Filtrado previo en cascada: como primera etapa de un sistema de agentes, descartando consultas que no requieren herramientas antes de invocar un modelo mayor, reduciendo coste y latencia global.
- Despliegue en el borde o en dispositivos con recursos limitados: al ser un adaptador sobre un modelo de 0,49B, puede ejecutarse en GPUs de consumo o incluso CPU con cuantizacion del modelo base, para tareas de clasificacion de intenciones y seleccion de funciones.

## Benchmarks y rendimiento

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen2.5-0.5B-Instruct (base) | — | 42,04% | 15,80% | 26,80% | 63,84% | 90,03% | 50,28% | 77,78% | 66,93% | — |
| SFT (este adaptador) | SFT 14.000 | 38,04% | 18,40% | 29,02% | 81,33% | 97,68% | 56,19% | 83,33% | 66,40% | 2,2 |

Notas de la model card: xLAM ETC es exact tool-call accuracy y xLAM FNA es function-name accuracy, medidos sobre el holdout calls-only con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 single-turn; Relevance e Irrelevance corresponden a subconjuntos de relevancia seleccionados. IFEval usa strict accuracy a nivel de prompt. Las evaluaciones xLAM usan scripts propios del Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,49B en FP16 ocupa aproximadamente 1 GB de pesos; en cuantizacion de 4 bits ronda los 0,3-0,4 GB. El adaptador LoRA anade una cantidad marginal de memoria. La VRAM total depende del contexto y del backend.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16 con contexto moderado; tarjetas como RTX 3060, RTX 4060, T4 o superiores son suficientes. Para cuantizacion de 4 bits cabe en GPUs integradas o incluso CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (GTX 1650 en adelante con cuantizacion, RTX 3060/4060 en FP16).
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el modelo base), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertirlo a GGUF, TGI con adaptadores.
- Latencia y throughput: no disponibles en la informacion proporcionada; el tiempo de entrenamiento de 2,2 horas en una GPU de consumo sugiere un modelo muy ligero en inferencia, pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-lora (este) | 0,49B (base) + LoRA | no disponible | xLAM ETC 81,33%, BFCL 56,19% | no disponible | Hugging Face (adaptador) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,49B | no disponible en esta ficha | xLAM ETC 63,84%, BFCL 50,28% | Apache 2.0 (segun el modelo base de Qwen) | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a alternativas de la misma familia o tamano; no se dispone de datos de benchmarks de tool calling para los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa solo es posible frente al modelo base.

## Limitaciones y advertencias

- Requiere cargar el modelo base Qwen/Qwen2.5-0.5B-Instruct: el repositorio solo contiene pesos del adaptador LoRA, no un modelo autonomo.
- Perdida de conocimiento general: MMLU cae de 42,04% a 38,04% tras el SFT, lo que indica olvido catastrofico parcial en tareas fuera del dominio de tool calling.
- Capacidad limitada por el tamano: con 0,49B parametros, el razonamiento multi-paso complejo, las matematicas avanzadas y las tareas de codigo extensas estan fuera de su alcance (MATH-500 18,40%).
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Licencia no disponible: no se especifica la licencia del adaptador, lo que impide confirmar si el uso comercial esta permitido. El modelo base Qwen2.5-0.5B-Instruct se distribuye bajo Apache 2.0, pero la licencia del adaptador debe verificarse con el autor.
- Riesgo de alucinacion: como todo modelo pequeno, puede generar llamadas a funciones con argumentos inventados o mal formados; la metrica de irrelevancia (66,40%) apenas mejora respecto al base (66,93%), lo que sugiere que la abstencion no es perfecta.
- Evaluacion limitada: los benchmarks xLAM y BFCL son agregados propios del estudio, no resultados oficiales de los suites estandar, lo que dificulta la comparacion directa con otros modelos.
- Sin datos de contexto maximo ni de cuantizaciones soportadas en la informacion disponible; conviene consultar la model card del modelo base para esos detalles.
- Fecha de creacion y actualizacion en 2026: verificar la vigencia de los enlaces y del paper citado antes de usarlo en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper citado (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
