# stegsoph/llama-3.2-1b-langgame-uni-lora

## Resumen

`stegsoph/llama-3.2-1b-langgame-uni-lora` es un adaptador LoRA publicado por el usuario stegsoph sobre el modelo base `meta-llama/Llama-3.2-1B` de Meta. El adaptador se ha entrenado sobre la tarea LangGame empleando una estrategia de tokenización denominada "uni", durante 1.500 pasos de optimización con semilla 0, y se distribuye como repositorio PEFT con pesos en safetensors.

El interés del artefacto es fundamentalmente experimental: sirve como material reproducible para el estudio "Stochasticity in Tokenization Improves Robustness" (arXiv:2604.16037), centrado en cómo la estocasticidad en la tokenización afecta a la robustez de los modelos. No es un modelo autónomo, sino un delta de pesos que debe combinarse con el checkpoint exacto de Llama 3.2 1B (`4e20de362430cd3b72f300e6b0f18e50e7166e08`).

Por su tamaño (adaptador de 1B de parámetros base) y su licencia Llama 3.2, resulta relevante para investigadores que quieran reproducir los experimentos del paper en GPU de consumo, aunque su utilidad fuera del entorno de investigación descrito es limitada y no cuenta con documentación sobre capacidades generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) con adaptador LoRA (PEFT) |
| Parámetros totales | No disponible (adaptador; el modelo base Llama-3.2-1B tiene 1.240 millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantización | No disponible (los adaptadores LoRA no se cuantizan por sí mismos; se combinan con el base cuantizado) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.2-1B`, un transformer decoder-only de 1.240 millones de parámetros con atención causal estándar. El adaptador LoRA introduce matrices de bajo rango entrenables sobre las proyecciones del modelo base sin modificar sus pesos originales, de modo que la inferencia requiere cargar el checkpoint base y aplicar el delta PEFT.

El entrenamiento se realizó sobre la tarea LangGame con tokenización "uni", durante 1.500 pasos de optimizador y semilla 0, según la model card. No se especifican hiperparámetros de LoRA (rango, alpha, módulos objetivo), tamaño del dataset, número de tokens vistos, ni si se empleó RLHF, DPO o ajuste supervisado clásico. La revisión exacta del modelo base empleada es `4e20de362430cd3b72f300e6b0f18e50e7166e08`, dato crítico para la reproducibilidad. Tampoco se documenta ninguna innovación técnica adicional al margen de la propia estrategia de tokenización estocástica que motiva el paper.

## Capacidades

- Generación de texto condicionada a la tarea LangGame, para la que fue ajustado el adaptador.
- Hereda del base las capacidades generales de Llama 3.2 1B (generación de texto, resumen, respuesta a instrucciones básicas), aunque el ajuste específico puede degradarlas fuera del dominio de entrenamiento.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible; el campo de idiomas del repositorio figura como vacío.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción del experimento del paper: cargar el base en la revisión indicada y aplicar el adaptador para replicar los resultados de "Stochasticity in Tokenization Improves Robustness" con semilla 0.
- Investigación en tokenización: comparar el comportamiento de LangGame con tokenización "uni" frente a tokenización estándar usando este adaptador como brazo experimental.
- Estudio de robustez ante perturbaciones: evaluar cómo un ajuste LoRA con tokenización estocástica modifica la sensibilidad del modelo base a cambios en la segmentación de entrada.
- Docencia y formación: ejemplo práctico y ligero de flujo PEFT completo (base + adaptador + combinación) en una GPU de consumo.
- Análisis de adaptadores LoRA: inspeccionar rangos efectivos, normas de los deltas y módulos afectados para caracterizar el ajuste.
- Punto de partida para fine-tuning posterior: reutilizar el adaptador como inicialización en tareas relacionadas con juegos de lenguaje o manipulación de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el modelo base en fp16: aproximadamente 2,5 GB de pesos más overhead de activaciones y KV cache (dependiente de la longitud de contexto).
- VRAM para el base en cuantización de 4 bits: en torno a 0,7-1 GB, por lo que cabe cómodamente en GPU de consumo.
- Adaptador LoRA: tamaño despreciable (decenas de MB como máximo), no condiciona la VRAM.
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM para fp16 (RTX 3050, RTX 4060, RTX 4090, A10, L4, A100, H100). No requiere GPU de datacenter.
- Despliegue: compatible con PEFT + Transformers; el base puede servirse con vLLM, TGI, llama.cpp u Ollama tras fusionar el adaptador. La carga directa del adaptador PEFT es la vía más sencilla.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre modelos comparables en la misma categoría (adaptadores LoRA sobre Llama 3.2 1B para experimentos de tokenización) en los datos proporcionados.

## Limitaciones y advertencias

- El adaptador está ajustado a una única tarea (LangGame); su uso fuera de ese dominio no está documentado y probablemente degrade el comportamiento general del modelo base.
- No se especifican sesgos conocidos; hereda los del modelo base Llama 3.2 1B, que tampoco se documentan aquí.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un ajuste específico de tarea, el riesgo en usos generales puede ser elevado.
- Idiomas soportados no disponibles; no hay garantía de cobertura multilingüe.
- Ligado a una revisión concreta del base (`4e20de362430cd3b72f300e6b0f18e50e7166e08`); usar otra revisión puede producir resultados distintos.
- Licencia Llama 3.2 Community License: restringe el uso comercial según sus términos (threshold de usuarios activos mensuales y cláusulas de atribución); conviene revisarla antes de cualquier uso en producción.
- El repositorio no incluye detalles de hiperparámetros ni del dataset, lo que limita la reproducibilidad de la receta de entrenamiento.
- Sin benchmarks publicados, sin descargas relevantes (38) y sin documentación de capacidades generales: no apto como modelo de producción generalista.

## Enlaces

- Hugging Face: https://huggingface.co/stegsoph/llama-3.2-1b-langgame-uni-lora
- Paper: https://arxiv.org/abs/2604.16037
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
