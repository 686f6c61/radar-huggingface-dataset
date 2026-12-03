# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF

## Resumen

Qwen3-1.7B-Coder-Distilled-SFT-GGUF es la version cuantizada en formato GGUF del modelo reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT, desarrollado por Reaperdoesntrun / Convergent Intelligence LLC (Research Division). Se trata de un modelo de 1.700 millones de parametros (2.031.739.904 reales segun safetensors) construido en dos etapas sobre la base Qwen/Qwen3-1.7B: primero una destilacion de conocimiento desde Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras STEM con chain-of-thought, y despues un ajuste supervisado (SFT) sobre aproximadamente 54.607 pares de inferencia logica proposicional derivados del dataset KonstantinDob/logic_inference_dataset.

El objetivo declarado es ofrecer razonamiento estructurado (logica proposicional, derivaciones STEM, seguimiento de estado en cadenas de inferencia) en un paquete de aproximadamente 1,2 GB en cuantizacion Q4_K_M, apto para despliegue en edge y dispositivos moviles mediante llama.cpp. No es un generador de codigo pese al profesor Coder utilizado en la destilacion; el autor lo posiciona explicitamente como un razonador logico compacto, no como un verificador formal de demostraciones.

La relevancia actual radica en la combinacion de un modelo base moderno (familia Qwen3), una tecnica de destilacion con ponderacion de tokens de derivacion (proof-weighted cross-entropy de 2,5x a 1,5x mas divergencia KL a T=2,0) y un formato de prompt simple, todo bajo licencia Apache 2.0 y con pesos ya cuantizados listos para consumir. El repositorio acumula 4.751 descargas y 4 likes, con actualizacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B), sin datos adicionales sobre modificaciones estructurales |
| Parametros totales | 2.031.739.904 (segun safetensors); el nombre comercial indica 1.7B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de uso emplean n_ctx=1024) |
| Tipos de cuantizacion | F16 (~3,8 GB), Q8_0 (~2,1 GB), Q5_K_M (~1,4 GB), Q4_K_M (~1,2 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y runtimes compatibles) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen/Qwen3-1.7B, un transformer decoder-only denso de la familia Qwen3. Sobre esa base se aplica un pipeline de dos etapas documentado por el autor. La primera etapa consiste en destilacion de conocimiento desde Qwen3-Coder-30B-A3B-Instruct (un modelo MoE de 30B totales y 3B activos) sobre 6.122 muestras STEM con chain-of-thought, empleando cross-entropy ponderada por proof (peso de 2,5x decreciente a 1,5x sobre los tokens de derivacion) combinada con divergencia KL a temperatura 2,0. El objetivo declarado es transferir patrones de descomposicion estructurada (logica secuencial, seguimiento de estado, razonamiento composicional) a traves del paisaje softmax del profesor.

La segunda etapa es un ajuste supervisado sobre KonstantinDob/logic_inference_dataset, con aproximadamente 54.607 pares de logica proposicional en formato LOGICINFERENCE, inspirado en el paper LogicInference de Santiago Ontanon (Google Research). El modelo aprende a realizar la inferencia primero y concluir despues. El autor menciona marcos matematicos propios (Discrepancy Calculus, Topological Knowledge Distillation, operador de discrepancia Df(x) y descomposicion BV) que supuestamente informan el pipeline de entrenamiento y que, segun afirma, se preservan tras la cuantizacion porque los limites estructurales quedan fijados en los pesos. No se aportan detalles verificables ni resultados empiricos de dichos marcos en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles con formato de instruccion simple (`### Instruction:` / `### Response:`).
- Razonamiento logico proposicional: inferencia a partir de premisas, evaluacion de validez de argumentos, deduccion encadenada.
- Derivacion STEM con chain-of-thought: problemas de matematicas, fisica y logica con pasos intermedios explicitos.
- Razonamiento multi-paso estructurado (descomposicion secuencial y seguimiento de estado), heredado de la destilacion del profesor Coder.
- Seguimiento de instrucciones en el formato documentado por el autor.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes: no documentado en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no documentado como tal; el razonamiento se elicita mediante prompts de derivacion.

## Casos de uso

- Motor de inferencia logica en local: integrar el GGUF Q4_K_M en una aplicacion de escritorio o movil para evaluar silogismos y argumentos proposicionales, aprovechando el ajuste SFT sobre logica y el formato de prompt estable.
- Asistente educativo de logica y matematicas: generar derivaciones paso a paso para estudiantes, con la ventaja de que el modelo fue entrenado para mostrar el procedimiento antes de la conclusion.
- Preprocesado de razonamiento en pipelines RAG: usar el modelo como primer eslabon para estructurar y descomponer una consulta logica antes de pasarla a un modelo mayor, gracias a su bajo coste de inferencia (~1,2 GB en Q4_K_M).
- Filtrado y validacion de argumentos en ingesta de datos: clasificar si un texto contiene una inferencia valida o una falacia formal en flujos de curacion de datasets, con temperatura 0,0 para maximizar determinismo.
- Despliegue en dispositivos con recursos limitados: prototipos en Raspberry Pi, portatiles sin GPU dedicada o entornos air-gapped mediante llama.cpp u Ollama, donde un modelo de 1,7B cuantizado a Q4_K_M es viable.
- Generacion de explicaciones de codigo a nivel conceptual: aunque no es un generador de codigo, puede explicar la logica de un fragmento o razonar sobre condiciones y flujos de control, apoyandose en los patrones de descomposicion heredados del profesor Coder.
- Experimentacion en investigacion sobre destilacion: servir como referencia reproducible de un pipeline de destilacion profesor-alumno con ponderacion de tokens de derivacion y SFT posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; unicamente describe el proceso de entrenamiento y las limitaciones cualitativas del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en Q4_K_M, 1,4 GB en Q5_K_M, 2,1 GB en Q8_0 y 3,8 GB en F16 (tamanos de fichero indicados por el autor; el consumo real anade overhead de contexto KV).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M; Q8_0 requiere unos 3 GB; F16 requiere unos 5 GB. Para despliegue en servidor, A100 o H100 son sobredimensionadas para este tamano, pero validas para lotes grandes.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas (GTX 1650 4 GB en adelante) con Q4_K_M; tambien en CPU pura.
- Opciones de despliegue: llama.cpp (CLI y binding Python `llama_cpp`), Ollama (via Modelfile), LM Studio. No se documenta soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor recomienda Q5_K_M para escritorio y Q4_K_M para movil/edge por velocidad de inferencia, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT-GGUF (este) | 2,03B | No disponible | Apache 2.0 | GGUF | Razonamiento logico/STEM via destilacion + SFT |
| Qwen/Qwen3-1.7B | 1,7B | No disponible en esta ficha | Apache 2.0 | Safetensors, GGUF (comunidad) | Modelo base generalista de la familia Qwen3 |
| Qwen3-1.7B-Coder-Distilled | 1,7B | No disponible | Apache 2.0 | No disponible | Etapa 1 unicamente, sin SFT de logica |
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF | 1,7B | No disponible | No disponible | GGUF | Variante con profesor instruct y SFT legal, del mismo autor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Capacidad limitada por el tamano: 1,7B parametros impone un techo estructural al razonamiento; inferencias multi-paso con muchos cuantificadores pueden exceder la capacidad del modelo, segun el propio autor.
- No es un generador de codigo: pese al profesor Coder, el autor advierte explicitamente que no debe usarse como tal.
- No es un verificador formal de demostraciones: no sustituye a un comprobador de teoremas.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; el autor recomienda verificar siempre las salidas criticas.
- Idioma: solo ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Contexto: la longitud de contexto no se especifica en la model card y los ejemplos usan n_ctx=1024, lo que sugiere un uso previsto de ventanas cortas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B y el profesor Qwen3-Coder-30B-A3B-Instruct tienen sus propias condiciones que conviene revisar.
- Marcos matematicos propios (Discrepancy Calculus, Topological Knowledge Distillation): mencionados sin validacion empirica ni resultados publicados en la informacion disponible; tratar como afirmaciones del autor no verificadas.
- Dataset de SFT: derivado de un unico dataset de logica proposicional, lo que puede sesgar el estilo de respuesta hacia ese formato concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF
- Modelo fuente (full precision): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Etapa 1 (solo destilacion): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled
- Variante con profesor instruct y SFT legal: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor Coder: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia logica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Paper LogicInference (Ontanon, Google Research): https://openreview.net/pdf?id=HAGeIS_Lcg9
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Convergent Intelligence LLC: https://convergentintel.com
