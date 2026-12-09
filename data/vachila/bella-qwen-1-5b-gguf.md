# Vachila/bella-qwen-1.5b-gguf

## Resumen

bella-qwen-1.5b-gguf es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario Vachila en Hugging Face y distribuido exclusivamente en formato GGUF para su uso con llama.cpp y Ollama. El modelo parte de la arquitectura transformer densa de Qwen2.5 con 1.543.714.304 parametros totales (aproximadamente 1,5 mil millones), lo que lo situa en la categoria de modelos pequenos optimizados para inferencia en hardware de consumo.

El autor indica que el entrenamiento y la conversion a GGUF se realizaron con Unsloth, una libreria que acelera el fine-tuning de modelos abiertos mediante kernels optimizados y reduce el consumo de memoria. El repositorio incluye un unico archivo de pesos cuantizado en Q4_K_M y un Modelfile de Ollama para facilitar el despliegue. El nombre "bella" sugiere un ajuste orientado a un caso de uso conversacional concreto, aunque la model card no documenta el dataset de entrenamiento ni el proposito especifico.

La relevancia de este modelo es limitada pero practica: ofrece una variante conversacional de Qwen2.5-1.5B lista para ejecutarse en CPU o GPU de gama baja mediante llama.cpp, con un tamano de repositorio de 3,0 GB. No obstante, la ausencia de documentacion sobre licencia, idiomas, datos de entrenamiento y evaluacion hace que sea un artefacto de proposito experimental mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, segun tags) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors como origen del fine-tuning) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atencion por causalidad, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Qwen2.5-1.5B-Instruct incorpora tecnicas como Grouped Query Attention (GQA) para reducir el coste de memoria del KV cache, aunque la model card de este ajuste no detalla la configuracion exacta de cabezas ni dimensiones internas.

El proceso de entrenamiento documentado se limita a indicar que el fine-tuning y la conversion a GGUF se hicieron con Unsloth. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF, DPO o SFT, ni si se realizo una evaluacion posterior. Tampoco se documenta si el ajuste modifica el tokenizer o el chat template original de Qwen2.5, aunque el uso de `--jinja` en los ejemplos sugiere que se emplea una plantilla de chat compatible con llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de la base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en el rango de capacidad de un modelo de 1,5B parametros.
- Generacion de codigo sencillo y explicaciones tecnicas breves, limitado por el tamano del modelo.
- Soporte de plantilla de chat mediante `--jinja` en llama.cpp, lo que permite estructurar turnos de usuario/asistente.
- Despliegue local en CPU y GPU mediante llama.cpp y Ollama.
- Capacidades multilingues: no documentadas en la model card; se desconoce si el fine-tuning preserva el multilingusmo de Qwen2.5.
- Tool calling / function calling: no documentado; no se puede asumir su soporte tras el ajuste.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: el archivo Q4_K_M permite ejecutar un chatbot en un portatil sin GPU dedicada mediante `llama-cli` u Ollama, ideal para validar flujos de conversacion antes de invertir en modelos mayores.
- Pruebas de integracion con llama.cpp: sirve como banco de pruebas para verificar plantillas Jinja, gestion de contexto y formato de chat en pipelines que luego usaran modelos mas grandes.
- Educacion y experimentacion con fine-tuning: al estar entrenado con Unsloth y publicado en GGUF, es util como ejemplo de flujo completo (ajuste + cuantizacion + despliegue) para quienes aprenden el ciclo de vida de un modelo abierto.
- Asistencia offline en entornos con recursos limitados: puede desplegarse en dispositivos edge o contenedores pequenos donde no cabe un modelo de 7B o superior, ofreciendo respuestas conversacionales basicas.
- Generacion de texto auxiliar de baja latencia: para tareas como resumen de fragmentos cortos, reformulacion o clasificacion simple en las que un modelo de 1,5B es suficiente y se prioriza el coste.
- Base para ajustes especificos de dominio: al ser un checkpoint pequeno y ya cuantizado, puede servir como punto de partida para experimentos de personalizacion con LoRA sobre la version safetensors de Qwen2.5-1.5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB con la cuantizacion Q4_K_M, incluyendo overhead del contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Vachila/bella-qwen-1.5b-gguf --jinja`), Ollama mediante el Modelfile incluido, y potencialmente otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles; dependeran del hardware, pero en un modelo de 1,5B en Q4_K_M se espera una generacion interactiva incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| bella-qwen-1.5b-gguf | 1,54B | No disponible | No disponible | Solo GGUF Q4_K_M |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun documentacion oficial de Qwen) | Apache 2.0 (segun Qwen) | Safetensors y multiples cuantizaciones |
| Llama 3.2 1B Instruct | 1,24B | 128K tokens (segun Meta) | Llama 3.2 Community License | Safetensors y GGUF |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 tokens (segun HuggingFace) | Apache 2.0 | Safetensors y GGUF |

La comparativa se basa en datos publicos de los modelos base; no hay informacion de rendimiento especifica de bella-qwen-1.5b-gguf que permita una comparacion cuantitativa. La principal diferencia frente a Qwen2.5-1.5B-Instruct es la falta de documentacion sobre licencia y cambios de comportamiento introducidos por el fine-tuning.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; la licencia del modelo base Qwen2.5 es Apache 2.0, pero el ajuste no la explicita y el autor no la documenta.
- Idiomas no documentados: se desconoce si el fine-tuning degrada el soporte multilingue original de Qwen2.5.
- Riesgo de alucinacion: inherente a modelos de 1,5B parametros; la capacidad de razonamiento y verificacion factica es limitada.
- Dataset de entrenamiento desconocido: sin informacion sobre datos, sesgos o dominio del ajuste, no es posible evaluar sesgos conocidos.
- Unico formato publicado: solo existe Q4_K_M en GGUF; no hay safetensors del ajuste ni otras cuantizaciones, lo que limita la experimentacion.
- Sin benchmarks: no hay evidencia publicada de calidad o regresiones frente al modelo base.
- Contexto no documentado: se desconoce si el ajuste preserva la ventana de contexto de Qwen2.5-1.5B-Instruct.
- Proyecto de autor individual con muy baja traccion (34 descargas, 1 like): sin garantias de mantenimiento ni soporte.
- No apto para produccion critica sin evaluacion previa: la falta de documentacion y evaluacion desaconseja su uso en entornos donde la fiabilidad sea requisito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vachila/bella-qwen-1.5b-gguf
- Unsloth (libreria usada para el fine-tuning): https://github.com/unslothai/unsloth
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
- Qwen2.5-1.5B-Instruct (modelo base): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
