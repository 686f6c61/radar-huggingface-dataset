# Thox-ai/ThoxLlama-3B

## Resumen

ThoxLlama-3B es un ajuste fino mediante LoRA (rango 16) del modelo base meta-llama/Llama-3.2-3B-Instruct, desarrollado por THOX.ai para su gama de dispositivos ThoxMini. El modelo se publica como adaptador PEFT en safetensors junto con un GGUF cuantizado en Q4_K_M empaquetado en el mismo repositorio, de modo que la build ejecutable se distribuye en un único artefacto. El corpus de entrenamiento es de autoría propia de THOX y consta de 1.565 ejemplos de instrucción, orientados al asistente de la gama ThoxMini.

La relevancia del modelo reside en su enfoque local-first y on-device: al partir de un transformer de 3B parámetros y ofrecer un GGUF de 2,02 GB, está pensado para ejecutarse en hardware de consumo y en entornos sin conexión. No introduce innovaciones arquitectónicas sobre el modelo base; su valor está en el ajuste de comportamiento y en la distribución conjunta de adaptador y pesos cuantizados.

Se trata además de un modelo de nicho dentro del ecosistema THOX, distinto de ThoxMini-Phi4Mini, que la compañía presenta como su modelo insignia para la misma gama. La licencia Llama 3.2 de Meta viaja con el modelo y rige su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado mediante LoRA |
| Parametros totales | 3B (modelo base); adaptador LoRA de 97.307.544 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (incluido); safetensors en precision del adaptador |
| Idiomas soportados | en (ingles) |
| Licencia | Llama 3.2 Community License (Meta Platforms, Inc.) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF Q4_K_M, tokenizer.json, chat_template.jinja |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA de rango 16 sobre Llama-3.2-3B-Instruct, un transformer decoder-only de Meta. No se modifican los pesos del modelo base: el repositorio contiene únicamente el adaptador (`adapter_model.safetensors`, 97,3 MB) más los ficheros de configuración y plantilla de chat. El entrenamiento se realizó mediante SFT (supervised fine-tuning) sobre un corpus de autoría propia de THOX compuesto por 1.565 ejemplos de instrucción, orientado al comportamiento de asistente de la gama ThoxMini.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). La conversión a GGUF Q4_K_M fue producida por THOX y se incluye empaquetada junto al adaptador.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Llama-3.2-3B-Instruct.
- Instrucciones y diálogo multi-turno, con plantilla de chat incluida (`chat_template.jinja`).
- Ejecución on-device y local-first: el GGUF Q4_K_M permite inferencia sin conexión en hardware de consumo.
- Dos rutas de carga: adaptador PEFT con Transformers o GGUF con Ollama, llama.cpp o Llama.
- Tool calling y function calling: no documentado en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking: no disponible.
- Multilingüismo: limitado al inglés según la model card.

## Casos de uso

- Asistente local en dispositivos ThoxMini: el modelo es el asistente de referencia de esa gama y su GGUF Q4_K_M de 2,02 GB permite ejecutarlo en el propio dispositivo sin depender de la nube.
- Prototipado rápido de asistentes conversacionales: al publicarse como adaptador PEFT más GGUF en un único repositorio, se puede cargar con Transformers + PEFT o directamente con Ollama sin pasos de conversión adicionales.
- Despliegue en entornos sin conectividad: el formato GGUF y su tamaño permiten inferencia offline en estaciones de trabajo o equipos embebidos con recursos limitados.
- Experimentación con ajuste fino sobre Llama 3.2: el adaptador de rango 16 sirve como ejemplo reproducible de SFT sobre un corpus pequeño (1.565 ejemplos) para equipos que quieran replicar el flujo.
- Integración en aplicaciones de escritorio o CLI: la disponibilidad en Ollama (`Thox-ai/thoxllama-3b`) facilita incorporar el modelo como backend conversacional en herramientas locales.
- Base para personalización adicional: el adaptador puede combinarse con otros adaptadores o servir de punto de partida para ajustes específicos de dominio, respetando la licencia Llama 3.2.
- Evaluación comparativa de modelos pequeños en inglés: útil para medir el efecto de un SFT ligero frente al modelo base en tareas de instrucción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa 2,02 GB en disco; la inferencia requiere aproximadamente esa cantidad más el overhead de contexto (no cuantificado en la información disponible).
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer con al menos 4 GB de VRAM libre debería poder ejecutar el GGUF Q4_K_M.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas tipo RTX 3060, RTX 4060 o superiores; el adaptador PEFT en precisión completa requiere más memoria (no disponible).
- Opciones de despliegue: Ollama (`ollama pull Thox-ai/thoxllama-3b`), llama.cpp, Llama, y Transformers + PEFT para el adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxLlama-3B | 3B (LoRA r16) | no disponible | Llama 3.2 | safetensors + GGUF Q4_K_M | Asistente ThoxMini, corpus de 1.565 ejemplos |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K (según model card de Meta) | Llama 3.2 | safetensors, GGUF (comunitario) | Modelo base sin ajuste específico |
| ThoxMini-Phi4Mini | no disponible | no disponible | no disponible | no disponible | Modelo insignia de la misma gama según THOX |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Corpus de ajuste muy reducido (1.565 ejemplos), lo que limita la cobertura de dominios y aumenta el riesgo de sobreajuste al estilo del corpus THOX.
- Riesgo de alucinación inherente al modelo base de 3B; no se documentan mitigaciones específicas.
- Licencia Llama 3.2 Community License: el uso comercial está sujeto a sus términos y a la Acceptable Use Policy de Meta; debe revisarse antes de producción.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no asumirlas.
- No se publican benchmarks ni evaluaciones de seguridad; la model card incluye notas del fundador sobre libertad creativa que implican ausencia de restricciones adicionales más allá de la licencia y la ley.
- El repositorio mezcla adaptador y GGUF; verificar los hashes SHA-256 publicados antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxLlama-3B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Ollama: `ollama pull Thox-ai/thoxllama-3b`
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
