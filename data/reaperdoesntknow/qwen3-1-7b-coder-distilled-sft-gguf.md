# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF

## Resumen

Qwen3-1.7B-Coder-Distilled-SFT-GGUF es la version cuantizada en formato GGUF del modelo Qwen3-1.7B-Coder-Distilled-SFT, desarrollado por reaperdoesntknow (Convergent Intelligence LLC, division de investigacion). Se trata de un modelo de lenguaje de 2.031.739.904 parametros disenado para razonamiento estructurado en tareas STEM, con enfasis en inferencia logica proposicional, derivaciones matematicas y fisicas, y generacion de codigo, todo en un paquete de ~1,2 GB en cuantizacion Q4_K_M.

El modelo se construye en dos etapas sobre Qwen/Qwen3-1.7B: primero una destilacion desde el teacher Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras de chain-of-thought STEM, y despues un SFT sobre unos 54.607 pares de inferencia logica proposicional del dataset KonstantinDob/logic_inference_dataset (formato LOGICINFERENCEe), siguiendo el paper de Santiago Ontanon (Google Research).

Su relevancia radica en que ofrece razonamiento estructurado y chain-of-thought en un tamano apto para edge, movil y escritorio con GPU consumer, bajo licencia Apache 2.0. El autor advierte explicitamente de que no debe confundirse con un generador de codigo pese al teacher Coder, sino con un razonador de apoyo para demostraciones y seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-1.7B); detalles de atencion no disponibles |
| Parametros totales | 2.031.739.904 (~1,7B nominales) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; los ejemplos de uso emplean `n_ctx=1024` y `-n 512` |
| Tipos de cuantizacion | F16 (~3,8 GB), Q8_0 (~2,1 GB), Q5_K_M (~1,4 GB), Q4_K_M (~1,2 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (via llama.cpp) |

Tamano del repositorio: 9,0 GB (incluye todas las cuantizaciones). Libreria: llama.cpp. Pipeline: text-generation.

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen3-1.7B, un transformer denso de ~1,7B parametros del que no se detallan mas especificaciones en la model card (numero de capas, cabezas o dimension de atencion: no disponible). El proceso de entrenamiento consta de dos fases.

La primera fase es una destilacion de conocimiento desde el teacher Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras de chain-of-thought STEM. Emplea una funcion de perdida combinada: entropia cruzada ponderada por pasos de derivacion (peso 2,5x que decae a 1,5x sobre tokens de derivacion) mas divergencia KL con temperatura T=2,0. Objetivo: transferir patrones de descomposicion estructurada (logica secuencial, seguimiento de estado, razonamiento composicional) a traves del paisaje softmax del teacher.

La segunda fase es un SFT sobre aproximadamente 54.607 pares de inferencia logica proposicional procedentes de KonstantinDob/logic_inference_dataset en formato LOGICINFERENCEe, basado en el paper LogicInference de Santiago Ontanon (Google Research). Esta fase impone un patron de inferencia primero y conclusion despues.

El autor menciona un marco matematico propio (Discrepancy Calculus y Topological Knowledge Distillation, con un operador de discrepancia y descomposicion BV) que informa el pipeline de entrenamiento del modelo fuente y que, afirma, se conserva a traves de la cuantizacion. No se proporciona evidencia verificable de este marco en la informacion disponible.

## Capacidades

- Razonamiento estructurado con cadena de pensamiento: derivaciones paso a paso para problemas STEM.
- Inferencia logica proposicional: sigue un patron de inferencia explicito antes de concluir.
- Matematicas y fisica: resolucion guiada con derivacion detallada (formato `Problem:` / `Proof:`).
- Logica formal con cuantificadores y silogismos: evalucion de argumentos y validez logica.
- Generacion de codigo: limitada; el autor describe el modelo como "no es un generador de codigo" pese al teacher Coder.
- Soporte de conversacion e instrucciones en formato `### Instruction:` / `### Response:`.
- Un solo idioma: ingles.
- No se menciona tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Etiquetas think: la model card no menciona etiquetas think; el formato de prompt es por texto plano.

## Casos de uso

- Apoyo a tareas de logica formal en educacion: el modelo evalua argumentos proposicionales y silogisticos con inferencia explicita antes de concluir; el formato de prompt `### Instruction:` permite integrarlo en plataformas de ejercicios con verificacion humana.
- Derivaciones matematicas y fisicas guiadas: genera pasos intermedios en formato `Problem: / Proof:`, util en herramientas de estudio o generacion de soluciones explicadas para revision docente.
- Asistente local de razonamiento en escritorio: con cuantizacion Q5_K_M (~1,4 GB) o Q4_K_M (~1,2 GB), se ejecuta en llama.cpp, Ollama o LM Studio sin GPU dedicada y con contexto reducido (ej. 1024 tokens).
- Preprocesado de datos logicos en pipelines de investigacion: el modelo produce cadenas de inferencia estructuradas que pueden usarse para enriquecer datasets o como generador de ejemplos en tareas de evaluacion logica.
- Clasificacion/validacion de la validez logica de afirmaciones: con temperatura 0,0 el modelo sigue un patron determinista adecuado para comprobar validez de argumentos en flujos automaticos de revision de contenido.
- Despliegue en dispositivos edge y moviles: Q4_K_M (~1,2 GB) permite razonamiento basico offline en terminos de coste y memoria en entornos con RAM limitada.
- Prototipado de modelos de razonamiento con destilacion: sirve como referencia reproducible (prompts, cuantizaciones, datasets) para quien quiera replicar el pipeline teacher-STF sobre modelos de ~1,7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada (segun tamano del archivo GGUF):
  - Q4_K_M: ~1,2 GB de pesos; ~1,5-2,5 GB con overhead de contexto y KV cache (estimacion propia, no confirmada en la model card).
  - Q5_K_M: ~1,4 GB de pesos.
  - Q8_0: ~2,1 GB de pesos.
  - F16: ~3,8 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con ≥4 GB de VRAM; no se especifican modelos concretos en la informacion disponible. A100, H100 u otras GPU de centro de datos son innecesarias para un modelo de 1,7B.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090, y en sistemas Apple Silicon con memoria unificada (no confirmado explicitamente en la model card).
- Despliegue: llama.cpp (CLI y bindings Python `llama_cpp`), Ollama (mediante Modelfile), LM Studio. No se menciona soporte para vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Distribucion | Notas |
|---|---|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT-GGUF (este) | ~1,7B (2.031.739.904) | No disponible | Inglés | Apache 2.0 | GGUF cuantizado | Destilado de Qwen3-Coder-30B-A3B + SFT de logica proposicional |
| Qwen3-1.7B-Coder-Distilled-SFT (fuente) | ~1,7B | No disponible | Inglés | Apache 2.0 | Pesos completos | Mismo modelo sin cuantizar |
| Qwen3-1.7B (base) | ~1,7B | No disponible en esta ficha | Multilingue | Apache 2.0 | Safetensors | Modelo base original de Alibaba; sin destilacion ni SFT de logica |
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF | ~1,7B | No disponible | No disponible | Apache 2.0 | GGUF | Mismo autor, con teacher instruct y SFT legal en lugar de logica |

Los modelos comparables con datos cuantitativos (contexto nativo, benchmarks) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano de 1,7B: capacidad limitada; el autor advierte explicitamente de que las inferencias multi-paso con muchos cuantificadores pueden exceder su capacidad.
- No es un generador de codigo funcional pese al teacher Coder; usarlo como tal es un error frecuente de interpretacion.
- No es un verificador formal de demostraciones; si el modelo genera una derivacion, no garantiza su correccion formal.
- Riesgo de alucinacion: alta probabilidad en tareas fuera del dominio de entrenamiento (STEM y logica proposicional); el autor recomienda verificar siempre las salidas criticas.
- Un solo idioma (ingles): sin soporte declarado para castellano ni otros idiomas.
- Contexto reducido: los ejemplos de la model card usan 1024 tokens; el contexto maximo de Qwen3-1.7B no se declara en la ficha y conviene comprobarlo antes de usos con historial largo.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar el aviso de atribucion y revisar la licencia del modelo base Qwen3-1.7B y del teacher.
- Las afirmaciones sobre "Discrepancy Calculus" y "Topological Knowledge Distillation" no estan acreditadas en la informacion disponible; tratarlas como descripcion del autor.
- El repositorio incluye multiples cuantizaciones (9,0 GB totales); descargar solo el archivo GGUF necesario.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF
- Modelo fuente (pesos completos): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Etapa 1 del pipeline: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled
- Modelo variante (teacher instruct + SFT legal): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Teacher: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia logica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Paper LogicInference (Ontanon, Google Research): https://openreview.net/pdf?id=HAGeIS_Lcg9
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Convergent Intelligence LLC: https://convergentintel.com
- Perfil del autor: https://huggingface.co/reaperdoesntknow
