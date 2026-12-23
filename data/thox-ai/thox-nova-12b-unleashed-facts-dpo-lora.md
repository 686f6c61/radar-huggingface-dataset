# Thox-ai/thox-nova-12b-unleashed-facts-dpo-lora

## Resumen

`thox-nova-12b-unleashed-facts-dpo-lora` es un adaptador LoRA de PEFT publicado por Thox.ai LLC sobre el modelo base `MarinaraSpaghetti/NemoMix-Unleashed-12B`, un modelo de 12.000 millones de parametros orientado a generacion de texto conversacional. El adaptador se ha entrenado mediante DPO (Direct Preference Optimization) con un conjunto denominado "THOX-facts (Nova Unleashed)", cuyo objetivo declarado es ajustar el comportamiento factual del modelo base.

El repositorio ocupa 0,5 GB, lo que corresponde exclusivamente a los pesos del adaptador (rango r=16, alfa=32) y no al modelo completo. Se distribuye bajo licencia Apache 2.0 y esta etiquetado como "not-for-release": la propia model card indica que el adaptador no supera la puerta de evaluacion de hechos de la compania ("THOX company-facts gate") y que no debe publicarse ni promocionarse. A pesar de esa advertencia, el repositorio es publico en Hugging Face Hub desde el 23 de diciembre de 2026.

Su relevancia es limitada: se trata de un adaptador interno con 3 descargas y 0 likes, sin resultados de evaluacion publicados, por lo que debe considerarse un artefacto experimental mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base NemoMix-Unleashed-12B) con adaptador LoRA (PEFT) |
| Parametros totales | 12B en el modelo base; el adaptador LoRA ocupa 0,5 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `MarinaraSpaghetti/NemoMix-Unleashed-12B`, un modelo de 12B parametros de arquitectura transformer de la que no se proporcionan detalles adicionales en la informacion disponible (numero de capas, dimensiones, mecanismo de atencion o longitud de contexto nativa). El adaptador es un LoRA de rango 16 con alfa 32, lo que implica un ajuste de bajo rango sobre las matrices de proyeccion del modelo base.

El entrenamiento se realizo con DPO sobre un dataset denominado "THOX-facts (Nova Unleashed)". No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la funcion de perdida exacta ni hiperparametros como tasa de aprendizaje o numero de pasos. Tampoco se documenta si hubo fases previas de SFT. La unica innovacion tecnica destacable es el uso de DPO para corregir el comportamiento factual, aunque los resultados de esa correccion no se publican.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base.
- Ajuste de preferencias orientado a factualidad mediante DPO (sin metricas publicadas que lo respalden).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas DPO sobre modelos de 12B: el adaptador sirve como referencia para investigar como un LoRA de rango 16 modifica el comportamiento factual de un modelo base, comparando las salidas antes y despues de aplicar el adaptador.
- Investigacion de alineacion factual: permite reproducir el pipeline de carga con PEFT (`PeftModel.from_pretrained`) y analizar que tipo de respuestas favorece el dataset THOX-facts frente al modelo base.
- Pruebas de regresion de calidad: al estar marcado como "not-for-release" y fallar la puerta de hechos de la compania, es util como caso negativo para disenar evaluaciones automatizadas de factualidad.
- Experimentos de bajo coste de almacenamiento: con solo 0,5 GB, el adaptador se puede versionar y comparar facilmente junto a otros adaptadores sobre el mismo modelo base.
- Base para fine-tuning posterior: un investigador puede partir de este adaptador y continuar el entrenamiento con DPO o SFT sobre datos propios en ingles.
- Analisis de deriva de comportamiento: comparar respuestas del modelo base con y sin adaptador para medir el impacto del DPO en tareas conversacionales generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,5 GB, pero requiere cargar el modelo base de 12B. En precision completa (fp16/bf16) se estiman aproximadamente 24 GB de VRAM; en cuantizacion de 8 bits, unos 12-13 GB; en 4 bits, unos 7-8 GB.
- GPU recomendadas: A100 40GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con `device_map="auto"` o cuantizacion 8 bits; RTX 3090/4080 para cuantizacion 4 bits.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas si se cuantiza el modelo base a 4 bits.
- Opciones de despliegue: PEFT + Transformers (metodo documentado en la model card), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, TGI con adaptadores.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thox-nova-12b-unleashed-facts-dpo-lora | 12B (base) + LoRA r16 | No disponible | Sin benchmarks publicados | Apache 2.0 | Publico en HF Hub, marcado not-for-release |
| MarinaraSpaghetti/NemoMix-Unleashed-12B | 12B | No disponible | No disponible | No disponible en la informacion | Modelo base en HF Hub |
| Otros adaptadores LoRA sobre modelos de 12B | Variable | Depende del base | No disponible | Variable | HF Hub |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El propio autor indica que el adaptador no supera la puerta de evaluacion de hechos de la compania y que no debe publicarse ni promocionarse; su uso en produccion no esta respaldado.
- Riesgo de alucinacion: el objetivo declarado del DPO es mejorar la factualidad, pero no hay metricas que confirmen la mejora ni que descarten regresiones.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La licencia Apache 2.0 permite uso comercial, pero la etiqueta "not-for-release" y las notas de la model card advierten contra su promocion publica.
- La longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- El adaptador depende completamente del modelo base; cualquier cambio o retirada de `MarinaraSpaghetti/NemoMix-Unleashed-12B` lo invalida.
- El repositorio tiene 3 descargas y 0 likes, sin comunidad ni soporte documentado.
- La model card contiene una nota de visibilidad que aclara que el texto original describia el repositorio como privado o interno; las restricciones de uso siguen aplicando.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-nova-12b-unleashed-facts-dpo-lora
- Modelo base: https://huggingface.co/MarinaraSpaghetti/NemoMix-Unleashed-12B
- Documentacion de Thox.ai: https://docs.thox.ai
