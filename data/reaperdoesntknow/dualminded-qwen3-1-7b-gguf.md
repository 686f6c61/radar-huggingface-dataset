# reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF

## Resumen

DualMinded-Qwen3-1.7B-GGUF es la version cuantizada en formato GGUF de DualMinded-Qwen3-1.7B, un modelo de 1.7 mil millones de parametros desarrollado por Convergent Intelligence LLC (Research Division), autor del repositorio `reaperdoesntknow`. Se trata de un ajuste fino con SFT sobre el checkpoint 512 de una cadena de destilacion (DistilQwen3 → TKD) a partir de Qwen3-1.7B, entrenado con trazas de razonamiento filtradas de Claude Opus 4.6 (`Opus-4.6-Reasoning-3000x-filtered`).

El modelo implementa la arquitectura DualMind, un esquema de cognicion en tres fases —etiquetas explore, examine y response— que separa el razonamiento libre, la autocritica adversarial y la sintesis final. La variante "DualMinded" se distingue de DualMind (entrenada con LogicInference_OA) por usar directamente la columna de razonamiento de Opus como fase explore, sin division heuristica del chain-of-thought.

Su relevancia actual radica en que ofrece un flujo de razonamiento estructurado en un modelo de 1.7B parametros ejecutable en hardware de consumo (desde ~1.1 GB en Q4_K_M), con cuantizaciones listas para llama.cpp, Ollama y LM Studio, bajo licencia Apache 2.0. El repositorio acumula 6.386 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-1.7B) con esquema de cognicion DualMind en tres fases (explore / examine / response) |
| Parametros totales | 2.031.739.904 (~2,03 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (~3,4 GB), Q8_0 (~1,8 GB), Q5_K_M (~1,3 GB), Q4_K_M (~1,1 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y sigue una cadena de linaje documentada: Qwen3-1.7B → DistilQwen3 → Disctil → checkpoint 512 de TKD (Topological Knowledge Distillation, destilacion con conciencia topologica desde Qwen3-30B-A3B-Thinking sobre datos de chain-of-thought de fisica) → SFT DualMind v2 sobre `Opus-4.6-Reasoning-3000x-filtered`. La etapa de SFT utiliza la columna `thinking` del dataset de Opus, que se mapea directamente a la fase explore sin division heuristica.

La innovacion principal es la estructura cognitiva de tres fases: explore (razonamiento sin restricciones), examine (autocritica adversarial) y response (sintesis limpia). El autor documenta fundamentos matematicos asociados —Discrepancy Calculus y Topological Knowledge Distillation, con un operador de discrepancia $Df(x)$ y descomposicion BV— que, segun la model card, quedan fijados en los pesos y se preservan tras la cuantizacion. No se especifican el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con cadenas de razonamiento extendidas y estructuradas.
- Razonamiento en dos etapas con autocritica adversarial: fase explore seguida de fase examine antes de la respuesta final.
- Derivacion creativa y razonamiento matematico-formal (el ejemplo de la model card aborda la demostracion de que los autovalores de una matriz simetrica real son reales).
- Razonamiento multi-paso estructurado, orientado a tareas de logica y fisica segun el linaje de destilacion.
- Compatible con runtimes GGUF: llama.cpp, Ollama y LM Studio (endpoints compatibles).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.
- Capacidades multilingues limitadas al ingles segun los metadatos del Hub.

## Casos de uso

- Tutoria de matematicas y fisica en local: el modelo puede generar explicaciones paso a paso con autocorreccion interna, adecuado para entornos educativos sin conexion que necesitan un modelo de ~1,1 GB en Q4_K_M.
- Asistente de razonamiento en edge computing: su tamano reducido permite desplegarlo en dispositivos con CPU o GPU integrada mediante llama.cpp, gestionando consultas de logica y derivacion sin depender de la nube.
- Generacion de explicaciones tecnicas con control de calidad: la fase examine actua como revision adversaria antes de la sintesis, util en pipelines que requieren justificaciones verificables (por ejemplo, documentacion de decisiones en analisis de datos).
- Prototipado rapido de agentes de razonamiento: aunque no se documenta tool calling nativo, las fases explore y response permiten insertar herramientas en puntos controlados del flujo, sirviendo como banco de pruebas en investigacion de agentes.
- Evaluacion comparativa de tecnicas de destilacion: como punto intermedio de la cadena DistilQwen3 → TKD → DualMind, es util para investigadores que estudian el efecto del SFT con trazas de modelos mayores sobre pesos destilados.
- Despliegue via Ollama para desarrollo local: lista para ejecutar con `ollama run reaperdoesntrun/DualMinded-1.7B`, permite integracion rapida en prototipos de chatbot conversacional en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,1 GB (Q4_K_M), ~1,3 GB (Q5_K_M), ~1,8 GB (Q8_0) y ~3,4 GB (F16), sin contar la cache KV.
- GPU recomendadas: la model card indica que Q8_0 es la opcion recomendada para GPU y Q4_K_M para CPU/edge; no se especifican GPU concretas (A100, H100, RTX 4090).
- Cabe en cualquier GPU de consumo: incluso el formato F16 (~3,4 GB) cabe en tarjetas de 4 GB o superiores; Q4_K_M es apto para equipos con 6 GB de VRAM o solo CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run reaperdoesntrun/DualMinded-1.7B`), LM Studio y otros runtimes compatibles con GGUF. La model card incluye ejemplos con los parametros recomendados: temperature 0.6, top_p 0.9, repeat_penalty 1.3 y num_predict entre 512 y 1024.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Enfoque |
|---|---|---|---|---|
| DualMinded-Qwen3-1.7B-GGUF (este) | ~2,03 B | No disponible | GGUF, Apache 2.0 | Razonamiento en tres fases entrenado con trazas de Opus 4.6 |
| DualMind-GGUF | No disponible | No disponible | GGUF, Apache 2.0 | Variante LogicInference_OA; exploracion por division heuristica del CoT; logica formal y pruebas estructuradas |
| DualMinded-Qwen3-1.7B (BF16) | ~2,03 B | No disponible | SafeTensors, Apache 2.0 | Modelo fuente sin cuantizar |
| Qwen3-1.7B (base) | ~2,03 B | No disponible | SafeTensors/GGUF, licencia Qwen | Base original sin el esquema DualMind ni el SFT con trazas de Opus |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al ser entrenado con trazas de razonamiento de un modelo comercial y datos filtrados, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: presente como en cualquier modelo de 1.7 B sin benchmarks publicados; el autor recomienda `repeat_penalty` 1.3 de forma explicita para evitar bucles de enumeracion, lo que indica una tendencia conocida a repetir contenido.
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto no esta documentada en la ficha.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y estudio de patentes; el modelo base Qwen3-1.7B tiene su propia licencia que conviene verificar.
- Caveat de produccion: el modelo no declara soporte de tool calling ni capacidades agente; la fase examine incrementa el coste de tokens de salida frente a una generacion directa, por lo que num_predict de 512 a 1024 es el rango recomendado.
- Existe un posible error tipografico en el nombre del repositorio de Ollama citado en la model card (`reaperdoesntrun/DualMinded-1.7B` frente al autor `reaperdoesntknow`); conviene comprobar el nombre real al desplegar.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Modelo fuente (SafeTensors): https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante DualMind (LogicInference): https://huggingface.co/reaperdoesntknow/DualMind
- DualMind-GGUF: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Metodologia (DOI 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy y https://doi.org/10.57967/hf/8184
- Dataset de entrenamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Paper Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI 10.57967/hf/8165)
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI 10.57967/hf/8194)
