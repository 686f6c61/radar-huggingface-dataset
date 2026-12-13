# reaperdoesntknow/Symbiotic-1B

## Resumen

Symbiotic-1B es un modelo de generacion de texto publicado por el usuario reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC (Research Division). Se presenta como un fine-tune del modelo base Qwen/Qwen3-0.6B, al que el autor anade una capa de modulos simbolicos propios (procesadores tipo GNN, memoria episodica persistente y un modo de simulacion simbolica denominado "Dream Mode"). El objetivo declarado es el razonamiento simbolico ligero en entornos con recursos limitados, incluyendo inferencia en CPU.

A pesar del nombre comercial "1B", el recuento real de parametros en los pesos safetensors es de 596.049.920 (aproximadamente 0,6 mil millones), coherente con su base Qwen3-0.6B. El repositorio ocupa 3,5 GB e incluye pesos en safetensors y PyTorch, un fichero de memoria serializada (`memory.pt`), tokenizer con etiquetas simbolicas personalizadas y configuracion de generacion.

El modelo esta entrenado sobre el dataset `0xZee/dataset-CoT-Advanced-Calculus-268`, orientado a cadenas de razonamiento de calculo avanzado. Su relevancia actual es limitada pero concreta: propone una arquitectura hibrida simbolico-transformer sobre una base pequena, con licencia AFL-3.0 y soporte para text-generation-inference, lo que facilita su experimentacion en pipelines de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer rotary (base Qwen3-0.6B) con modulos simbolicos adicionales (ThoughtDynamicsLNN, CrystallineProcessor DNAConv GNN, LiquidThoughtProcessor, HelicalDNAProcessor) |
| Parametros totales | 596.049.920 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica safetensors y PyTorch; no se listan GGUF ni otras) |
| Idiomas soportados | en (ingles) |
| Licencia | afl-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors, PyTorch (`model.bin`), memoria simbolica en `memory.pt` |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3-0.6B, un transformer con atencion rotary, y le superpone lo que el autor denomina "motor cognitivo": un modulo de dimension simbolica 1024 con cuatro procesadores especializados (ThoughtDynamicsLNN, CrystallineProcessor basado en DNAConv GNN, LiquidThoughtProcessor y HelicalDNAProcessor). Ademas incorpora una memoria episodica persistente de 2048 vectores simbolicos con recuperacion entropica y contextual, y un "Dream Mode" que ejecuta simulacion simbolica mediante un ThoughtGenerator. El tokenizer incluye etiquetas especiales como `<THM>`, `<LEM>` y `<D_IF>` mapeadas a conceptos logicos.

El entrenamiento se realiza sobre el dataset `0xZee/dataset-CoT-Advanced-Calculus-268`, centrado en cadenas de razonamiento de calculo avanzado. No se especifican en la informacion disponible el numero de tokens, la composicion completa del dataset, ni si hubo fases de RLHF o DPO. El autor enmarca el desarrollo en el marco teorico "Discrepancy Calculus" (DISC), que trata las singularidades de entrenamiento (plateaus de loss, colapso de modos, olvido catastrofico) como senales estructurales, e introduce conceptos como el operador de discrepancia, los jump sets y el "ghost imprinting". No se aportan detalles verificables sobre la implementacion efectiva de estos modulos ni sobre su impacto medido en el rendimiento.

## Capacidades

- Generacion de texto conversacional en ingles sobre la base Qwen3-0.6B.
- Razonamiento simbolico y matematico orientado a calculo avanzado, apoyado en el dataset CoT de entrenamiento.
- Generacion de explicaciones de tipo grafo mediante el CrystallineProcessor (GNN).
- Planificacion procedural y modelado matematico de alcance limitado.
- Generacion de codigo pequeno (small-code generation), segun usos previstos declarados.
- Memoria episodica persistente con recuperacion contextual y entropica (2048 vectores).
- Etiquetas simbolicas especiales (`<THM>`, `<LEM>`, `<D_IF>`) para estructurar el razonamiento.
- Modo "Dream" de simulacion simbolica con ThoughtGenerator (requiere warm-up o seeding para consultas complejas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible de forma explicita; el autor menciona "research agents" como caso de uso, sin detallar integracion.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio o thinking mode: no disponibles.

## Casos de uso

- Inferencia simbolica en CPU: el modelo esta disenado explicitamente para entornos con recursos limitados, de modo que puede ejecutarse en portatiles o servidores sin GPU para tareas de razonamiento logico acotado.
- Agentes educativos con memoria: la memoria episodica de 2048 vectores permite mantener contexto entre interacciones en tutores de matematicas o calculo, recuperando explicaciones previas de forma contextual.
- Generacion de explicaciones basadas en grafos: el CrystallineProcessor (DNAConv GNN) esta orientado a producir explicaciones estructuradas, util en herramientas de ensenanza o documentacion tecnica de conceptos matematicos.
- Modelado matematico y resolucion de problemas de calculo: entrenado sobre CoT de calculo avanzado, puede asistir en la resolucion paso a paso de integrales, derivadas o limites en entornos de investigacion.
- Planificacion procedural ligera: util para descomponer tareas en pasos dentro de asistentes de investigacion o prototipos de agentes, aprovechando el modo simbolico.
- Generacion de codigo de pequeno alcance: puede producir snippets simples en pipelines de prototipado rapido donde no se requiera un modelo coder dedicado.
- Experimentacion en investigacion sobre arquitecturas hibridas: sirve como banco de pruebas para estudiar la fusion de modulos simbolicos con transformers pequenos y para reproducir el marco DISC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 596 millones de parametros, en FP16 requiere aproximadamente 1,2 GB de pesos; en FP32 unos 2,4 GB. No se publican cuantizaciones GGUF, por lo que no hay cifras oficiales para 4-bit u 8-bit.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente en FP16 (GTX 1650, RTX 3050, RTX 4060, etc.). En A100 o H100 el modelo queda enormemente infrautilizado.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas; el autor lo orienta incluso a CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se confirma soporte de vLLM, llama.cpp u Ollama, y al no haber GGUF no es desplegable directamente en llama.cpp u Ollama sin conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Symbiotic-1B | 596 M | no disponible | AFL-3.0 | Hugging Face | Fine-tune de Qwen3-0.6B con modulos simbolicos |
| Qwen3-0.6B (base) | 596 M | no disponible en esta ficha | Apache-2.0 (segun el modelo original) | Hugging Face | Modelo base oficial, sin capa simbolica |
| Symbiotic-8B (mismo autor) | no disponible | no disponible | no disponible | Hugging Face | Version mayor de la misma familia |
| Symiotic-14B (mismo autor) | no disponible | no disponible | no disponible | Hugging Face | Version mayor de la misma familia |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Menor fluidez en lenguaje libre que variantes mayores, segun reconoce el propio autor.
- La precision simbolica depende de la curacion de la memoria; sin mantenimiento adecuado, el rendimiento decae.
- El modo "Dream" requiere warm-up o seeding simbolico para consultas complejas, lo que anade complejidad operativa.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion inherente a un modelo de 0,6 B, especialmente en razonamiento abierto fuera del dominio de calculo.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a la base Qwen3-0.6B.
- La licencia AFL-3.0 permite uso comercial pero impone obligaciones de atribucion y comparticion de modificaciones; conviene revisar los terminos antes de integrarlo en producto.
- La model card mezcla terminologia teorica (DISC, ghost imprinting) sin validacion externa; tratar las afirmaciones arquitectonicas con cautela.
- El nombre "1B" no coincide con el recuento real de parametros (596 M), lo que puede inducir a error en estimaciones de recursos.
- No hay cuantizaciones GGUF publicadas, lo que limita el despliegue en llama.cpp u Ollama.
- El fichero `memory.pt` es necesario para el funcionamiento completo; desplegarlo sin el memoria degrada las capacidades simbolicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Symbiotic-8B: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Symiotic-14B: https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Perfil del autor: https://huggingface.co/reaperdoesntknow
