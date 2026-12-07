# reaperdoesntknow/Symbiotic-1B

## Resumen

Symbiotic-1B es un modelo de lenguaje publicado por el usuario reaperdoesntknow bajo la marca Convergent Intelligence LLC: Research Division. A pesar del nombre comercial "1B", el recuento real de parametros en los pesos safetensors es de 596.049.920, es decir, aproximadamente 0,6 mil millones de parametros. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3-0.6B, por lo que hereda la arquitectura transformer con atención rotatoria de la familia Qwen3, aunque el autor describe una capa adicional de modulos simbolicos propios.

El modelo se presenta como un sistema hibrido "simbolico-transformer" orientado a razonamiento ligero, con memoria episodica persistente y modulos denominados ThoughtDynamicsLNN, CrystallineProcessor, LiquidThoughtProcessor y HelicalDNAProcessor. Segun la model card, el objetivo es ofrecer inferencia en CPU y entornos embebidos con bajo consumo de memoria, apuntando a agentes de investigacion, asistentes ligeros y procesamiento logico eficiente.

Es relevante ahora por su tamano reducido (3,5 GB de repositorio, pesos de ~0,6B), su licencia permisiva AFL-3.0 y su compatibilidad con text-generation-inference y endpoints, lo que facilita su despliegue. No obstante, la documentacion tecnica disponible es escasa y parte de las afirmaciones de arquitectura no son verificables a partir de los artefactos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención rotatoria (base Qwen3-0.6B) mas modulos simbolicos propietarios segun el autor |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors y model.bin) |
| Idiomas soportados | en (ingles) |
| Licencia | afl-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors, model.bin (PyTorch), memory.pt (memoria simbolica serializada) |

## Arquitectura y entrenamiento

La model card describe un "Hybrid Symbolic–Transformer" que combina el backbone transformer rotatorio de Qwen-1B (en realidad Qwen3-0.6B) con un pipeline de procesamiento simbolico y una memoria episodica persistente de 2048 vectores simbolicos con recuperacion entropica y contextual. Los modulos simbolicos citados son ThoughtDynamicsLNN, CrystallineProcessor (DNAConv GNN), LiquidThoughtProcessor y HelicalDNAProcessor, ademas de un "Dream Mode" basado en ThoughtGenerator para simulacion simbolica. La dimension simbolica declarada es 1024.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El unico dataset referenciado en los metadatos es 0xZee/dataset-CoT-Advanced-Calculus-268, lo que sugiere un ajuste orientado a cadenas de razonamiento de calculo avanzado. El autor enmarca el desarrollo en su marco teorico "Discrepancy Calculus" (DISC), con conceptos como operador de discrepancia, conjuntos de salto y "ghost imprinting", pero no se aportan detalles reproducibles del procedimiento de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento simbolico y matematico ligero, segun el autor orientado a modelado matematico y planificacion procedural.
- Generacion de codigo a pequena escala ("small-code generation").
- Memoria episodica persistente mediante el archivo memory.pt y recuperacion contextual de hasta 2048 vectores simbolicos.
- Soporte de tokens especiales logicos como THM, LEM y D_IF (etiquetas de teorema, lema y definicion), segun added_tokens.json.
- "Dream Mode" para simulacion simbolica con ThoughtGenerator.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente; la model card menciona agentes educativos con memoria como uso previsto.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Asistentes educativos con memoria: el modelo puede mantener un registro de interacciones previas mediante su memoria simbolica serializada y recuperar contexto para explicaciones encadenadas, lo que encaja en tutoria de matematicas y calculo.
- Razonamiento matematico en entornos con recursos limitados: al ejecutarse en CPU con ~0,6B de parametros, puede integrarse en notebooks o dispositivos embebidos para resolver problemas de calculo paso a paso con tokens logicos de teorema y lema.
- Generacion de explicaciones basadas en grafos: el modulo CrystallineProcessor (DNAConv GNN) se orienta a producir explicaciones estructuradas, util en documentacion tecnica o analisis de dependencias.
- Planificacion procedural: puede emplearse para descomponer tareas en pasos en asistentes de automatizacion ligeros, siempre que el alcance se limite a dominios acotados y verificables.
- Prototipado de agentes de investigacion: su bajo coste de despliegue y su licencia AFL-3.0 permiten experimentar con pipelines de razonamiento simbolico sin infraestructura GPU dedicada.
- Generacion de codigo auxiliar: para fragmentos pequenos y tareas de scripting sencillas, con validacion humana posterior dado el tamano reducido del modelo.
- Filtrado y clasificacion de contenido logico: los tokens especiales permiten etiquetar enunciados matematicos en pipelines de procesamiento documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2,4 GB para los pesos de 0,6B; en fp16/bf16 alrededor de 1,2 GB.
- VRAM estimada en cuantizacion de 8 bits: ~0,6 GB; en 4 bits: ~0,3-0,4 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente en fp16; en A100 o H100 el modelo queda muy infrautilizado.
- Cabe en GPU consumer y en CPU: la model card lo presenta explicitamente como modelo optimizado para CPU y entornos embebidos.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta oficial), endpoints compatibles. No se confirma soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Symbiotic-1B | ~0,6B | no disponible | AFL-3.0 | Hugging Face (2.750 descargas) |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible en esta ficha | Apache 2.0 (segun el modelo base original) | Hugging Face |
| Symbiotic-8B (mismo autor) | no disponible | no disponible | no disponible | Hugging Face (4 descargas) |
| Symiotic-14B (mismo autor) | no disponible | no disponible | no disponible | Hugging Face (3 descargas) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Menor fluidez en lenguaje libre que variantes mayores, segun reconoce el propio autor.
- La precision simbolica depende de la curacion de la memoria; sin memoria bien construida el rendimiento puede degradarse.
- El "Dream Mode" requiere calentamiento o sembrado simbolico para consultas complejas.
- Riesgo de alucinacion inherente a un modelo de 0,6B, especialmente en razonamiento matematico y generacion de codigo.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Longitud de contexto no documentada, lo que limita la planificacion de cargas con entradas largas.
- Varias afirmaciones de arquitectura (modulos simbolicos, memoria de 2048 vectores, "Dream Mode") no son verificables a partir de los artefactos publicados y deben tratarse con cautela.
- La licencia AFL-3.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones de la licencia del modelo base Qwen3-0.6B.
- El nombre "1B" no coincide con el recuento real de parametros (~0,6B), lo que puede inducir a error en la seleccion de hardware.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset referenciado: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Discrepancy Calculus (paper, DOI 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Three Teachers to Dual Cognition (DOI 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Symbiotic-8B: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Symiotic-14B: https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Perfil del autor: https://huggingface.co/reaperdoesntknow
