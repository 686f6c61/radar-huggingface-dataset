# nhuyhoan2004/lab22-dpo

## Resumen

lab22-dpo es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base Qwen2.5-3B, publicado por el usuario nhuyhoan2004. El repositorio no contiene pesos completos, sino únicamente los pesos del adaptador PEFT (0,1 GB), que deben combinarse con Qwen/Qwen2.5-3B en tiempo de carga. El objetivo declarado es experimental: probar la alineación de respuestas mediante pares de preferencia (respuesta elegida frente a rechazada) con un coste de entrenamiento bajo, usando TRL y Unsloth sobre una carga cuantizada en 4 bits del modelo base.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B, con 3.000 millones de parámetros y una ventana de contexto de 32.768 tokens en el modelo original. Se trata de un artefacto de investigación sin evaluación formal: el propio autor advierte que no debe usarse en producción y que no se ha ejecutado ningún benchmark ni comparación cuantitativa con el modelo base o con la variante SFT asociada (nhuyhoan2004/Qwen2.5-3B-sft-mini).

Su relevancia es limitada y de carácter didáctico: sirve como ejemplo reproducible de un pipeline DPO de bajo coste con PEFT 0.19.1 y Unsloth, y como punto de partida para quien quiera replicar el flujo de alineación sobre modelos pequeños. No obstante, la ausencia de datos de entrenamiento, hiperparámetros y evaluación impide tratarlo como un modelo listo para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre el modelo base |
| Parametros totales | 3.000 millones (modelo base Qwen2.5-3B); tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-3B; el autor usa max_seq_length de 2048 en el ejemplo con Unsloth |
| Tipos de cuantizacion | El adaptador se entrena sobre una carga bnb-4bit; el adaptador en si se distribuye en safetensors. Cuantizaciones GGUF/AWQ del conjunto no disponibles |
| Idiomas soportados | No disponible (el modelo base Qwen2.5 soporta multiples idiomas, pero el adaptador no declara idiomas) |
| Licencia | qwen-research (Qwen Research License), heredada del modelo base |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B, un transformer decoder-only con atención por componentes (RoPE, GQA en el modelo base) y entrenado originalmente por el equipo Qwen con un corpus multilingüe de varios billones de tokens. El adaptador en sí es un LoRA de rango no especificado, entrenado con DPOTrainer de TRL sobre la integración de Unsloth, partiendo de una carga del modelo base en 4 bits (unsloth/Qwen2.5-3B-bnb-4bit). La model card indica que el entrenamiento se realizó con PEFT 0.19.1.

No se han publicado los detalles esenciales del entrenamiento: ni el conjunto de datos de preferencias, ni el número de pares elegidos/rechazados, ni el valor de beta, la tasa de aprendizaje, el tamano de batch, las épocas o el rango y alpha del LoRA. Tampoco queda claro si el punto de partida fue el modelo base puro o la variante SFT Qwen2.5-3B-sft-mini del mismo autor; la model card lo deja explícitamente sin confirmar. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en formato de chat, mediante la plantilla de chat de Qwen2.5 (apply_chat_template).
- Alineación de estilo y preferencias: el entrenamiento DPO busca favorecer respuestas del tipo elegido frente al rechazado, aunque el efecto concreto no se ha medido.
- Razonamiento y conocimiento general heredados del modelo base Qwen2.5-3B, sin mejoras verificadas por el adaptador.
- Generación de código y matemáticas a nivel de modelo de 3B, no evaluada en este adaptador.
- Soporte multilingüe heredado del modelo base; el adaptador no declara idiomas ni se ha evaluado fuera del vietnamita del ejemplo de la model card.
- Tool calling y function calling: no documentado para el adaptador; el modelo base Qwen2.5 lo soporta, pero no hay evidencia de que el adaptador lo preserve.
- Modo thinking, visión o audio: no disponible.
- Despliegue como adaptador LoRA en vLLM con --enable-lora, o carga combinada con PEFT/Unsloth.

## Casos de uso

- Experimentación académica con DPO: el adaptador sirve para reproducir un pipeline de alineación de bajo coste sobre un modelo de 3B, comparando salidas antes y después del entrenamiento con pares de preferencia propios.
- Docencia y formación en PEFT: permite ilustrar la carga de un adaptador LoRA, la combinación con el modelo base y el uso de DPOTrainer sin necesidad de GPUs de gama alta.
- Prototipado de asistentes conversacionales: con 3.000 millones de parámetros y contexto de hasta 32.768 tokens en el base, puede sostener diálogos multi-turno en entornos de demo, siempre con revisión humana.
- Servicio de inferencia con LoRA intercambiables: mediante vLLM con --enable-lora se puede servir el modelo base y cargar este adaptador como variante, útil para comparar estilos de respuesta en A/B tests internos.
- Generación de texto asistida en local: con la carga en 4 bits de Unsloth cabe en GPUs de consumo, lo que permite probar el adaptador en estaciones de trabajo sin infraestructura dedicada.
- Base para un ciclo iterativo de alineación: el adaptador puede actuar como punto de partida para un posterior SFT o para un nuevo DPO con datos propios, dado que el repositorio es pequeño y fácil de versionar.
- Análisis de sesgos y estilo: al ser un experimento de preferencias, resulta útil para estudiar cómo DPO altera la verbosidad y el tono de un modelo pequeño, un fenómeno documentado en la literatura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo no se ha ejecutado en ningún benchmark ni se ha comparado cuantitativamente con el modelo base o con la variante SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, el modelo base de 3B requiere aproximadamente 6-7 GB de pesos más overhead de activaciones y KV cache; en 4 bits (bnb o GPTQ), alrededor de 2-3 GB.
- El adaptador en sí ocupa 0,1 GB y se suma a los requisitos del modelo base.
- GPU recomendadas: A100 o H100 para servir en bf16 con contexto largo y concurrencia; RTX 4090 o L40S para despliegues de una sola instancia; RTX 3090/4080 para pruebas.
- Cabe en GPU de consumo: sí, en 4 bits en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 3070); en bf16 requiere al menos 12-16 GB.
- Opciones de despliegue: PEFT + Transformers, Unsloth (FastLanguageModel con load_in_4bit), vLLM con --enable-lora, y llama.cpp/Ollama solo si se fusiona el adaptador y se convierte a GGUF (no se proporciona esa conversión).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Evaluacion |
|---|---|---|---|---|---|
| nhuyhoan2004/lab22-dpo | 3B (base) + LoRA | 32.768 (base) | Adaptador DPO | qwen-research | Sin benchmarks |
| Qwen/Qwen2.5-3B | 3B | 32.768 | Modelo completo | qwen-research | Benchmarks publicados por Qwen |
| nhuyhoan2004/Qwen2.5-3B-sft-mini | 3B (base) + LoRA | 32.768 (base) | Adaptador SFT | qwen-research | Sin benchmarks |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 | Modelo completo alineado | qwen-research | Benchmarks publicados por Qwen |

La comparación relevante es con Qwen2.5-3B-Instruct, que ofrece una alineación oficial y evaluada, y con la variante SFT del mismo autor. Este adaptador no aporta métricas que permitan situarlo por encima de ninguno de los dos.

## Limitaciones y advertencias

- Modelo experimental sin evaluación: el autor desaconseja explícitamente su uso en producción.
- Ausencia total de documentación sobre el dataset de preferencias, hiperparámetros y procedimiento, lo que impide reproducir el entrenamiento.
- Riesgo elevado de alucinación inherente a un modelo de 3.000 millones de parámetros, agravado por la falta de evaluación.
- DPO puede aumentar la verbosidad o desplazar el estilo hacia el dataset de preferencias, con degradación fuera de dominio.
- No apto para asesoramiento médico, legal o financiero sin supervisión de un experto.
- Licencia qwen-research: restricciones de uso comercial heredadas del modelo base; es necesario revisar los términos antes de cualquier explotación comercial.
- Idiomas soportados no declarados; el ejemplo de la model card está en vietnamita y no hay evidencia de calidad en castellano.
- El adaptador depende del modelo base: no es un modelo autónomo y requiere descargar Qwen2.5-3B (o su versión bnb-4bit) para funcionar.
- Soporte de tool calling no verificado tras el entrenamiento DPO.
- Trazas de sesgo del modelo base no mitigadas ni evaluadas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/nhuyhoan2004/lab22-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Modelo base cuantizado usado en entrenamiento: https://huggingface.co/unsloth/Qwen2.5-3B-bnb-4bit
- Variante SFT del mismo autor: https://huggingface.co/nhuyhoan2004/Qwen2.5-3B-sft-mini
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Paper de DPO (Rafailov et al., NeurIPS 2023): https://arxiv.org/abs/2305.18290
- TRL (DPOTrainer): https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
