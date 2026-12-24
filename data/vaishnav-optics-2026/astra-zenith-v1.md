# Vaishnav-Optics-2026/astra-zenith-v1

## Resumen

Astra Zenith v1 es un ajuste fino (finetune) del modelo Qwen2.5-7B-Instruct en su variante cuantizada a 4 bits (bnb-4bit) de Unsloth, publicado por el usuario Vaishnav-Optics-2026 en Hugging Face. Se trata de un modelo de generacion de texto en ingles, orientado a instrucciones, derivado de la familia Qwen2 de Alibaba, con licencia Apache 2.0 y distribuido en formato safetensors.

El modelo hereda la arquitectura transformer densa de Qwen2.5-7B y el contexto extendido de la familia Qwen2.5, pero el autor no documenta en la model card el proceso de ajuste, el dataset utilizado ni evaluaciones de rendimiento. El repositorio ocupa 0,2 GB, lo que sugiere pesos cuantizados o un subconjunto del modelo base (como adaptadores LoRA fusionados o pesos de precision reducida), aunque no se especifica la naturaleza exacta del artefacto.

Su relevancia actual es limitada: se publica como un ejemplo de finetune rapido con Unsloth sobre una base cuantizada de 7B, una practica habitual para prototipado en GPU de consumo. Al carecer de benchmarks, documentacion de entrenamiento y uso demostrado, debe tratarse como un modelo experimental sin validacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2), modelo denso |
| Parametros totales | 7B (segun el modelo base Qwen2.5-7B; no confirmado en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la model card no lo indica; Qwen2.5-7B soporta hasta 128K tokens en la variante oficial, pero el finetune no lo documenta) |
| Tipos de cuantizacion | Base cuantizada a 4 bits (bnb-4bit); el repo contiene safetensors de 0,2 GB, cuantizacion final no especificada |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-7B-Instruct, un transformer denso de la familia Qwen2 con 7.000 millones de parametros, entrenado originalmente por Alibaba con tecnicas de ajuste por instrucciones (RLHF/DPO segun la documentacion oficial de Qwen2.5, no verificable en esta model card). El punto de partida concreto es la version `unsloth/Qwen2.5-7B-Instruct-bnb-4bit`, una reedicion cuantizada a 4 bits mediante bitsandbytes publicada por Unsloth para reducir requisitos de memoria en el ajuste fino.

El autor indica unicamente que el entrenamiento se realizo con Unsloth ("trained 2x faster with Unsloth"), lo que implica un pipeline de finetune eficiente en memoria, probablemente con LoRA o QLoRA. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, la duracion del ajuste, el metodo de optimizacion ni si hubo etapas de RLHF o DPO adicionales. Tampoco se documenta ninguna innovacion tecnica propia del autor. La etiqueta `trl` sugiere el uso de la libreria TRL de Hugging Face para el ajuste supervisado, pero no hay mas detalle.

## Capacidades

- Generacion de texto en ingles a partir de instrucciones, heredada de Qwen2.5-7B-Instruct.
- Razonamiento basico y respuesta a preguntas, sujeto a la calidad del finetune no documentado.
- Generacion de codigo y matematicas: capacidades presentes en la base Qwen2.5-7B-Instruct, aunque no verificadas tras el ajuste.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`) y `text-generation-inference`.
- Soporte multilingue: limitado al ingles segun el tag `language: en`; no se documentan otros idiomas.
- Tool calling y function calling: no documentado en esta model card (la base Qwen2.5-7B-Instruct los soporta, pero el finetune no lo confirma).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking o capacidades especiales: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede servir como base para experimentar con respuestas a instrucciones en un entorno de desarrollo, aunque su falta de documentacion y evaluacion lo hace inadecuado para produccion sin validacion previa.
- Pruebas de pipelines de ajuste fino con Unsloth: sirve como referencia del resultado de un finetune rapido sobre una base cuantizada de 7B, util para investigadores que quieran medir el coste y calidad de este flujo de trabajo.
- Generacion de texto para tareas internas de baja criticidad: redaccion de borradores o resumenes en ingles donde el riesgo de alucinacion sea tolerable y exista revision humana.
- Benchmarking comparativo de finetunes: al estar publicado en Hugging Face con licencia Apache 2.0, puede usarse como punto de comparacion frente a otros finetunes de Qwen2.5-7B en experimentos academicos.
- Educacion y demostraciones: ejemplo de como se publica un modelo ajustado con Unsloth, util en talleres y tutoriales sobre finetuning de LLM.
- Integracion en entornos de investigacion con `text-generation-inference`: el tag `endpoints_compatible` permite desplegarlo en infraestructura TGI para pruebas de inferencia, siempre que se valide su comportamiento antes de exponerlo a usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al derivar de un modelo de 7B en 4 bits, el modelo deberia caber en torno a 5-6 GB de VRAM en cuantizacion de 4 bits, aunque la model card no lo confirma y el repo de 0,2 GB sugiere un artefacto incompleto o parcialmente cuantizado.
- GPU recomendadas: RTX 3090, RTX 4090, A10G, L4 o superiores para inferencia en 4 bits; A100 40/80 GB o H100 para despliegue con mayor throughput o precision completa.
- Compatibilidad con GPU de consumo: previsiblemente si en GPUs con 8 GB o mas en cuantizacion de 4 bits (p. ej. RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070), aunque no esta verificado por el autor.
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference`), Unsloth para ajuste; llama.cpp/Ollama no estan documentados para este artefacto y requeririan conversion a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astra Zenith v1 | 7B (base Qwen2.5-7B) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | Hasta 128K tokens (segun documentacion oficial de Qwen) | Benchmarks publicados por Alibaba (MMLU, HumanEval, GSM8K, etc.) | Apache 2.0 | Hugging Face, ModelScope |
| unsloth/Qwen2.5-7B-Instruct-bnb-4bit | 7B | Igual que el base | Benchmarks del base, sin evaluacion especifica de la version 4 bits | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128K tokens | Benchmarks publicados por Meta | Llama 3.1 Community License | Hugging Face |

Astra Zenith v1 es, en la practica, un derivado sin documentar de Qwen2.5-7B-Instruct; frente al original no aporta datos que justifiquen su eleccion, y frente a Llama 3.1 8B Instruct carece de evaluaciones comparables.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset, el proceso de entrenamiento y las evaluaciones: no hay evidencia de que el finetune mejore al modelo base.
- Riesgo de alucinacion estandar de un LLM de 7B, sin mitigaciones documentadas.
- Sesgos desconocidos: no se documenta la composicion del dataset de ajuste, por lo que no se pueden evaluar sesgos.
- Idioma: solo ingles segun el tag; no se garantiza comportamiento en castellano ni en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero la base Qwen2.5-7B-Instruct tambien es Apache 2.0, por lo que la cadena de licencias es compatible; aun asi, el autor no detalla si el dataset de ajuste impone restricciones adicionales.
- El tamano del repo (0,2 GB) es anormalmente pequeno para un modelo de 7B incluso en 4 bits (que ocuparia del orden de 4 GB); conviene verificar que los pesos esten completos antes de usarlo.
- No apto para produccion sin validacion exhaustiva propia.
- No se documenta soporte de tool calling, agentes ni contexto largo en este finetune concreto.
- Fecha de creacion y actualizacion: 24 de diciembre de 2026, sin historial de versiones ni mantenimiento conocido.

## Enlaces

- Hugging Face: https://huggingface.co/Vaishnav-Optics-2026/astra-zenith-v1
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Familia Qwen2.5 (Alibaba): no disponible en la informacion proporcionada.
