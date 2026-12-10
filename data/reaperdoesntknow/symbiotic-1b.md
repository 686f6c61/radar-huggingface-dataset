# reaperdoesntknow/Symbiotic-1B

## Resumen

Symbiotic-1B es un modelo de generacion de texto publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC, Research Division) bajo la licencia AFL-3.0. Se presenta como un fine-tune del modelo base Qwen/Qwen3-0.6B, sobre el que el autor afirma haber anadido una capa de "procesamiento simbolico" y una memoria episodica persistente, dando lugar a lo que denomina una arquitectura hibrida "simbolico-transformer". El modelo resuelve, segun su model card, tareas de razonamiento simbolico en entornos con recursos limitados (CPU, embebidos), asi como generacion de explicaciones basadas en grafos, planificacion procedural y modelado matematico sencillo.

A pesar del nombre comercial "1B", el recuento real de parametros en los pesos safetensors es de 596.049.920 (aproximadamente 0,6B), coherente con su base Qwen3-0.6B. El repositorio ocupa 3,5 GB e incluye pesos en safetensors y PyTorch, ademas de un fichero `memory.pt` con vectores de memoria simbolica serializados. El modelo esta etiquetado unicamente para ingles y su pipeline es text-generation.

Es relevante ahora por su enfoque poco convencional: incorpora modulos propietarios (ThoughtDynamicsLNN, CrystallineProcessor, LiquidThoughtProcessor, HelicalDNAProcessor) y un marco teorico propio llamado "Discrepancy Calculus", ademas de un "Dream Mode" de simulacion simbolica. No obstante, la informacion publica disponible es escasa y no se acompana de benchmarks verificables, por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida simbolico-transformer sobre backbone Qwen3-0.6B (rotary transformer) con modulos simbolicos adicionales |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors y PyTorch; sin GGUF publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors, PyTorch (model.bin), memory.pt |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3-0.6B, un transformer con atencion rotary, y le superpone, segun la model card, una dimension simbolica de 1024 y cuatro modulos: ThoughtDynamicsLNN (red neuronal liquida para dinamica de pensamiento), CrystallineProcessor (GNN basada en DNAConv), LiquidThoughtProcessor y HelicalDNAProcessor. Ademas incorpora una memoria episodica de 2048 vectores simbolicos con recuperacion entropica y contextual, y un "Dream Mode" que simula pensamiento mediante un ThoughtGenerator. Los pesos incluyen tokens especiales logicos como THM, LEM y D_IF, mapeados en `special_tokens_map.json`.

El autor no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO. El unico dataset referenciado es `0xZee/dataset-CoT-Advanced-Calculus-268`, orientado a cadenas de pensamiento de calculo avanzado. La innovacion tecnica declarada es el marco "Discrepancy Calculus" (operador de discrepancia, jump sets, ghost imprinting), descrito en documentos tecnicos con DOI, pero sin resultados experimentales publicos que lo respalden. No se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del backbone Qwen3-0.6B.
- Razonamiento simbolico y matematico basico, con soporte declarado para calculo avanzado (dataset CoT de calculo).
- Generacion de explicaciones basadas en grafos (CrystallineProcessor / DNAConv GNN).
- Planificacion procedural y modelado matematico sencillo.
- Generacion de codigo a pequena escala ("small-code generation" segun la model card).
- Memoria episodica persistente de 2048 vectores con recuperacion contextual.
- Modo "Dream" de simulacion simbolica (requiere calentamiento o siembra simbolica en consultas complejas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no documentado explicitamente.
- Capacidades multilingues: limitadas al ingles.
- Vision, audio o modo thinking explicito: no disponible.

## Casos de uso

- Agentes de investigacion en CPU: el modelo esta disenado para inferencia en CPU y entornos embebidos, por lo que puede ejecutar razonamiento simbolico ligero en maquinas sin GPU dedicada.
- Asistentes educativos con memoria: la memoria episodica de 2048 vectores permite recordar contexto de sesiones previas en tutoria de matematicas o logica, aunque requiere curacion manual de la memoria para mantener precision.
- Generacion de explicaciones basadas en grafos: el CrystallineProcessor puede emplearse para producir explicaciones estructuradas de relaciones entre conceptos, util en documentacion tecnica o mapas de conocimiento.
- Modelado matematico y calculo: el fine-tune sobre el dataset de CoT de calculo avanzado lo hace adecuado para resolver y explicar pasos intermedios en problemas de calculo, siempre con verificacion humana.
- Planificacion procedural en automatizacion ligera: puede generar secuencias de pasos para tareas acotadas (scripts, flujos de trabajo) en entornos con recursos restringidos.
- Generacion de codigo a pequena escala: util para snippets y prototipos rapidos en pipelines de CI/CD ligeros, no para codigo de produccion critico.
- Prototipado de investigacion en IA simbolica: sirve como banco de pruebas para el marco Discrepancy Calculus y los modulos simbolicos del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 596M parametros, en fp16 requiere aproximadamente 1,2 GB de pesos; en fp32 unos 2,4 GB. La memoria simbolica adicional (`memory.pt`) anade una cantidad no especificada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es mas que suficiente; tambien cabe en GPUs de 4 GB o menos en fp16.
- CPU: el modelo esta explicitamente orientado a inferencia en CPU, por lo que puede ejecutarse sin GPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No hay GGUF publicado, por lo que llama.cpp u Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Symbiotic-1B | 596M | no disponible | AFL-3.0 | safetensors, PyTorch | Hibrido simbolico-transformer, solo ingles |
| Qwen3-0.6B (base) | 596M | 32K (segun Qwen) | Apache-2.0 | safetensors, GGUF | Transformer estandar, multilingue, ampliamente soportado |
| Qwen3-1.7B | 1,7B | 32K (segun Qwen) | Apache-2.0 | safetensors, GGUF | Mayor capacidad, comunidad amplia |
| SmolLM2-360M | 360M | 8K (segun HF) | Apache-2.0 | safetensors, GGUF | Alternativa ligera para CPU |

La comparativa con Qwen3-0.6B es la mas directa: Symbiotic-1B anade modulos simbolicos y memoria, pero reduce la licencia a AFL-3.0 y limita el idioma al ingles, ademas de carecer de cuantizaciones GGUF publicadas. Frente a Qwen3-1.7B, el modelo del autor tiene menos parametros y menor soporte de comunidad.

## Limitaciones y advertencias

- Menor fluidez en lenguaje libre que variantes mayores, segun la propia model card.
- La precision simbolica depende de la curacion de la memoria; sin mantenimiento, el rendimiento puede degradarse.
- El "Dream Mode" requiere calentamiento o siembra simbolica para consultas complejas, lo que anade complejidad operativa.
- Riesgo de alucinacion: al ser un fine-tune de 0,6B sin benchmarks publicados, la fiabilidad en tareas abiertas es incierta.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Licencia AFL-3.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las clausulas de patentes antes de integrarlo en productos.
- Ausencia de cuantizaciones GGUF oficiales y de benchmarks verificables; el marco "Discrepancy Calculus" no cuenta con validacion externa publicada.
- El nombre "1B" no coincide con el recuento real de parametros (0,6B), lo que puede inducir a error en la planificacion de recursos.
- Fecha de actualizacion del repo (2026-12-09) posterior a la de creacion; conviene verificar la integridad de los pesos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento referenciado: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Documento Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Documento Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Documento Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo relacionado Symbiotic-8B: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
