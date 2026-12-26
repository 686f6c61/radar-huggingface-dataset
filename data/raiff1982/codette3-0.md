# Raiff1982/Codette3.0

## Resumen

Codette3.0 es un ajuste fino (finetune) del modelo base EleutherAI/pythia-70m, desarrollado por el usuario Raiff1982 y publicado en Hugging Face. Se distribuye como un modelo de generacion de texto orientado a tareas de agente y codigo, con etiquetas que declaran soporte para `agent` y `code`, y con la libreria `transformers` y pesos en `safetensors`. La model card lo vincula tambien a microsoft/DialoGPT-medium como modelo base adicional.

El modelo hereda la arquitectura de Pythia-70m (un transformer decoder-only de 70 millones de parametros) y ha sido entrenado sobre datasets propios del autor, `Raiff1982/coredata` y `Raiff1982/eval`. Su relevancia es limitada: por tamano y origen experimental, no compite con modelos de codigo o agentes de produccion, pero sirve como ejemplo de ajuste fino de bajo coste y como base de pruebas para pipelines de agentes en entornos academicos o personales.

Es importante senalar que el repositorio esta en acceso restringido (gated) y que el tamano del repo (5,1 GB) es muy superior al esperado para 70M de parametros, lo que sugiere la inclusion de artefactos adicionales o checkpoints intermedios. La informacion publica disponible sobre hiperparametros, dataset y benchmarks es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de EleutherAI/pythia-70m) |
| Parametros totales | 70 millones (modelo base pythia-70m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (pythia-70m tiene 2.048 tokens, no confirmado para este finetune) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Codette3.0 es un finetune de EleutherAI/pythia-70m, un transformer decoder-only con atencion causal. Pythia-70m emplea atencion rotatoria (RoPE), normalizacion LayerNorm paralela, embeddings sin ataduras (untied) y un vocabulario de 50.304 tokens (tokenizador GPT-NeoX). No se dispone de informacion sobre si el ajuste fino ha modificado la configuracion arquitectonica base.

Los datos de entrenamiento declarados son `Raiff1982/coredata` y `Raiff1982/eval`, ambos del mismo autor, sin detalle publico sobre numero de tokens, composicion, proceso de filtrado ni uso de tecnicas como RLHF o DPO. No se documenta ninguna innovacion tecnica especifica (decodificacion especulativa, atencion lineal, etc.). El DOI asociado (doi:10.57967/hf/7240) indica que el artefacto esta registrado en Hugging Face, pero no aporta informacion tecnica adicional.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Orientacion declarada a tareas de agente y codigo (tags `agent` y `code`), aunque sin evaluacion publica que lo respalde.
- Soporte de tool calling / function calling: no disponible documentado; los tags no lo garantizan.
- Soporte de agentes y razonamiento multi-paso: no disponible verificado.
- Capacidades multilingues: solo ingles.
- Capacidad especial: no disponible.

## Casos de uso

- Prototipado de agentes de codigo en entornos de investigacion: permite construir un pipeline minimo de generacion de codigo con un modelo de 70M parametros, util para validar infraestructura (prompts, orquestacion) antes de migrar a modelos mayores.
- Experimentos academicos de ajuste fino: sirve como punto de partida para estudiar el efecto del finetune sobre un modelo base pequeno y abierto (Pythia).
- Generacion de texto en ingles de baja latencia en CPU: al ser un modelo de 70M parametros, puede ejecutarse en entornos sin GPU para tareas de completado simples.
- Educacion en LLMs: util para demostrar el ciclo completo de publicacion de un modelo en Hugging Face (dataset, evaluacion, DOI, licencia).
- Generacion asistida de fragmentos de codigo en scripts internos: con contextos cortos y tareas muy acotadas, puede actuar como autocompletado sencillo.
- Evaluacion comparativa de finetunes sobre Pythia-70m: el dataset `Raiff1982/eval` asociado permite medir mejoras frente al modelo base en tareas del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,14 GB solo de pesos (70M x 2 bytes), mas overhead de activaciones y KV cache; en la practica cabe en menos de 1 GB.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (RTX 3060, RTX 4090, incluso integradas) es suficiente.
- Cabe en consumer GPU: si, en practicamente cualquier GPU y tambien en CPU.
- Opciones de despliegue: `transformers` (libreria declarada), y por compatibilidad con Pythia-70m, GGUF/llama.cpp, Ollama y vLLM son tecnicamente viables, aunque no estan oficialmente testeadas para este finetune.
- Latencia y throughput estimados: no disponibles. En CPU, con 70M parametros, cabria esperar decenas de tokens por segundo en hardware moderno, pero no hay mediciones publicadas.

Nota: el repo ocupa 5,1 GB, lo que sugiere que contiene mas artefactos que los pesos en FP16 del modelo de 70M; el espacio en disco debe dimensionarse en consecuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Codette3.0 | 70M | no disponible | Apache 2.0 | gated | Finetune de pythia-70m, sin benchmarks |
| EleutherAI/pythia-70m | 70M | 2.048 tokens | Apache 2.0 | abierto | Modelo base oficial, benchmarks publicados |
| microsoft/DialoGPT-medium | 345M | 1.024 tokens | MIT | abierto | Modelo base adicional declarado, orientado a dialogo |
| TinyStories / SmolLM-135M | 33M-135M | 2.048-8.192 tokens | MIT / Apache 2.0 | abierto | Alternativas pequenas con benchmarks publicados |

## Limitaciones y advertencias

- Sesgos conocidos: heredados de Pythia-70m; no hay evaluacion de sesgo especifica para este finetune.
- Riesgo de alucinacion: alto, como corresponde a un modelo de 70M parametros con contexto corto y entrenamiento limitado.
- Limitaciones de contexto o idioma: solo ingles; no se documenta la longitud de contexto efectiva, y pythia-70m esta limitado a 2.048 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveat de produccion: no se deben asumir capacidades de tool calling o agente pese a los tags; no hay benchmarks ni documentacion tecnica publicada. El tamano del repo (5,1 GB) frente a los 70M parametros debe verificarse antes de desplegar.
- Trazabilidad: el modelo referencia dos bases (pythia-70m y DialoGPT-medium) sin aclarar la relacion entre ambas.

## Enlaces

- Hugging Face: https://huggingface.co/Raiff1982/Codette3.0
- Modelo base principal: https://huggingface.co/EleutherAI/pythia-70m
- Modelo base adicional: https://huggingface.co/microsoft/DialoGPT-medium
- Dataset de entrenamiento: https://huggingface.co/datasets/Raiff1982/coredata
- Dataset de evaluacion: https://huggingface.co/datasets/Raiff1982/eval
- DOI: https://doi.org/10.57967/hf/7240
