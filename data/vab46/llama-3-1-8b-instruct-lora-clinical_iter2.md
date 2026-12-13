# vab46/llama-3.1-8b-instruct-lora-clinical_iter2

## Resumen

`vab46/llama-3.1-8b-instruct-lora-clinical_iter2` es un adaptador LoRA (PEFT) entrenado por el usuario vab46 sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. El ajuste fino se ha realizado durante una unica epoca sobre un dataset propio orientado a ensayos clinicos (`vab46/Clinical_trials_anchor-contextORpositive-ground-truth_LLM_LORA-junk_handled_ft`), con el objetivo de especializar el modelo en preguntas relacionadas con ensayos clinicos: vision general, criterios de elegibilidad de pacientes, operaciones y generacion de respuestas en pipelines RAG.

El modelo no es un checkpoint completo, sino un adaptador de bajo rango: el repositorio ocupa aproximadamente 0,2 GB y contiene unicamente los pesos LoRA, no los pesos del modelo base. Para utilizarlo es necesario descargar `meta-llama/Llama-3.1-8B-Instruct` por separado y cargar el adaptador con la libreria PEFT sobre Transformers.

La relevancia de esta ficha es limitada: se trata de un experimento personal con cero descargas publicadas, sin benchmarks, sin model card extendida y sin licencia declarada explicitamente en los metadatos de Hugging Face (aunque el autor menciona la licencia Llama 3.1 en el README). Es util como referencia de un flujo tipico de especializacion LoRA en dominio clinico, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder autoregresivo (Llama 3.1), adaptador LoRA sobre capas lineales cuantizadas en 4 bits |
| Parametros totales | 8 030 millones (modelo base); el adaptador LoRA anade un numero reducido de parametros no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131 072 tokens (128K) |
| Tipos de cuantizacion | Base en Linear4bit (QLoRA); no se documentan otros formatos del adaptador |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License Agreement, segun el README) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct, un transformer decoder con 32 capas, hidden size de 4096, vocabulario de 128 256 tokens y atencion con RoPE. El ajuste se realizo con QLoRA: las capas lineales del base (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) se mantienen en `Linear4bit` y sobre ellas se insertan matrices LoRA de rango 16 (`lora_A` de 4096x16 y `lora_B` de 16xdimension de salida) con dropout de 0,05. El entrenamiento fue de una sola epoca sobre el dataset de ensayos clinicos, mapeado mediante plantillas de chat.

No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO posteriores al ajuste supervisado. Tampoco se especifican hiperparametros como learning rate, batch size o estrategia de enmascarado de perdida. La innovacion tecnica es la habitual en QLoRA: reduccion drastica de memoria de entrenamiento manteniendo el base congelado en 4 bits.

## Capacidades

- Generacion de texto en ingles sobre tematica de ensayos clinicos: vision general, criterios de elegibilidad, operaciones y logistica.
- Respuesta a preguntas dentro de un pipeline RAG, a partir de fragmentos recuperados.
- Prompt engineering especifico de ensayos clinicos (el autor lo menciona explicitamente como caso de uso).
- Hereda del base Llama 3.1 8B Instruct capacidades generales de razonamiento, codigo y matematicas, aunque el ajuste fino puede degradarlas parcialmente.
- Soporte de tool calling y function calling heredado del base, no verificado tras el ajuste.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan modos especiales (thinking, vision, audio) ni soporte de agentes multi-paso verificado.

## Casos de uso

- Asistente de consulta sobre protocolos de ensayos clinicos: el modelo puede responder preguntas de vision general sobre un estudio concreto si se le proporciona el contexto en el prompt, aprovechando la ventana de 128K tokens del base.
- Filtrado y explicacion de criterios de elegibilidad: dado un perfil de paciente y un protocolo, generar una explicacion en lenguaje natural de por que cumple o no los criterios, util como capa de apoyo a revisores humanos.
- Generacion aumentada por recuperacion (RAG) en documentacion regulatoria: el adaptador esta entrenado para producir respuestas a partir de fragmentos recuperados, lo que encaja en un pipeline de busqueda semantica sobre protocolos y documentos de estudio.
- Redaccion asistida de resumenes operativos: sintesis de secciones de un protocolo (visitas, procedimientos, endpoints) para equipos de operaciones clinicas.
- Prototipado de asistentes internos de farmaceutica: al ser un adaptador ligero (0,2 GB), permite experimentar con distintas versiones del ajuste sin duplicar el base de 8B.
- Evaluacion de pipelines de QLoRA en dominio clinico: sirve como referencia reproducible de un flujo de especializacion con PEFT sobre Llama 3.1 para investigadores que quieran replicar la metodologia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base en 4 bits ocupa aproximadamente 5-6 GB; en FP16, unos 16 GB; el adaptador anade una cantidad marginal (menos de 1 GB).
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 128K y batch alto; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado; RTX 3090/4080 (16-24 GB) viable en 4 bits.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superior usando cuantizacion 4 bits y contexto reducido.
- Opciones de despliegue: Transformers + PEFT (ruta nativa para el adaptador), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp/Ollama solo si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (Llama 3.1 8B + LoRA clinico) | 8B + LoRA | 128K | llama3.1 | Hugging Face, 0 descargas | Especializado en ensayos clinicos, sin benchmarks |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | llama3.1 | Hugging Face, ampliamente usado | Base general, sin especializacion clinica |
| Meditron-8B (aproximado, misma familia) | 8B | 4K-8K segun variante | Llama 2 | Hugging Face | Especializado en medicina general, no solo ensayos clinicos |
| BioMistral-7B | 7B | 4K-8K | Apache 2.0 (segun variante) | Hugging Face | Especializado en biomedicina, base Mistral |

La comparacion es orientativa: no se dispone de evaluaciones del adaptador frente a estos modelos, y las diferencias de licencia y contexto son determinantes para produccion.

## Limitaciones y advertencias

- Entrenado unicamente en ingles; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Ajuste de una sola epoca sobre un dataset de dominio estrecho: riesgo alto de sobreajuste y de degradacion de capacidades generales del base.
- Riesgo de alucinacion elevado en un dominio donde los errores tienen consecuencias regulatorias y clinicas; no debe usarse como fuente de verdad sin revision experta.
- No es un dispositivo medico ni sustituye el juicio clinico; su uso en decisiones sobre pacientes requiere validacion regulatoria especifica.
- La licencia Llama 3.1 impone restricciones de uso comercial y requiere aceptar el acuerdo de Meta; el adaptador hereda esas condiciones.
- Cero descargas y un solo like: no hay evidencia de uso en produccion ni validacion independiente.
- No se documentan sesgos del dataset de entrenamiento ni procesos de filtrado de datos mas alla de la etiqueta "junk_handled" del nombre del dataset.
- El repositorio solo contiene el adaptador; sin el base no es utilizable, y la version exacta del base no esta fijada por hash.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vab46/llama-3.1-8b-instruct-lora-clinical_iter2
- Dataset de entrenamiento: https://huggingface.co/datasets/vab46/Clinical_trials_anchor-contextORpositive-ground-truth_LLM_LORA-junk_handled_ft
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- Repositorio de Transformers: https://github.com/huggingface/transformers
