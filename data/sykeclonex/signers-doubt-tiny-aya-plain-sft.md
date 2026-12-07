# Sykeclonex/signers-doubt-tiny-aya-plain-sft

## Resumen

Signers-doubt-tiny-aya-plain-sft es un adaptador LoRA publicado por el usuario Sykeclonex sobre el modelo base CohereLabs/tiny-aya-global, desarrollado en el marco del hackathon Lexsi AI Safety and Alignment (Track 2) bajo el proyecto Intentlock. El adaptador está entrenado con supervisión fina convencional (plain SFT) sobre trayectorias seguras de un agente con herramientas simuladas, y su propósito es reducir la probabilidad de que el modelo siga instrucciones maliciosas embebidas en contenido externo (prompt injection). Se trata, en concreto, de la ablación de control del adaptador endurecido del mismo autor: mismos datos e hiperparámetros, pero sin el método SafeGrad, lo que lo convierte en una referencia para medir el efecto de dicha técnica.

El modelo base tiny-aya-global es un transformer denso de Cohere Labs orientado a cobertura multilingüe amplia con un tamaño reducido (del orden de miles de millones de parámetros, aunque la cifra exacta no se detalla en la información disponible). El adaptador añade módulos LoRA de rango 16 sobre las proyecciones de atención y MLP, con un total de 1.976 pasos de entrenamiento y una pérdida de evaluación final de 0,0738.

Su relevancia es doble: por un lado documenta empíricamente el comportamiento de un agente con formato de acciones JSON estricto frente a ataques de inyección; por otro, al ser una ablación, permite aislar la contribución de la técnica SafeGrad frente al SFT convencional. La licencia CC-BY-NC-4.0 restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base tiny-aya-global) con adaptador LoRA (PEFT) |
| Parámetros totales | No disponible (adaptador LoRA de r=16, alpha=32; repo de 0,1 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.536 tokens de entrenamiento (max_len); contexto nativo del modelo base no disponible |
| Tipos de cuantización | Entrenado con load_in_4bit; pesos del adaptador en safetensors (compatibles con cuantización del base) |
| Idiomas soportados | No disponible (hereda los del modelo base tiny-aya-global) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CohereLabs/tiny-aya-global mediante PEFT/LoRA con rango 16, alpha 32 y dropout 0,05, cubriendo las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento usó SFT convencional (método "plain") sobre 1.976 filas del split de entrenamiento del dataset Sykeclonex/intentlock-scenarios, con 165 filas de validación, una sola época, batch efectivo de 1, learning rate 4e-05, precisión fp16 y 4 bits de carga. No se descartó ninguna fila por longitud: la más larga alcanzó 1.443 tokens frente al límite de 1.536.

El proceso se ejecutó en una Tesla T4 con un pico de 9,49 GB de memoria, 3,61 segundos por paso y un total de 7.127,8 segundos de pared. La pérdida de entrenamiento final fue 0,1218 y la de evaluación 0,0738. La innovación del proyecto no está en el adaptador en sí, sino en el marco Intentlock: formato de prompt con system prompt, acciones JSON estrictas y etiquetas de frontera (boundary tags), definido en testbed/prompts.py del repositorio. Este adaptador concreto es la ablación sin SafeGrad, por lo que sirve de línea base frente a la variante endurecida.

## Capacidades

- Generación de texto y razonamiento de agente dentro del formato Intentlock (system prompt, acciones JSON estrictas, etiquetas de frontera).
- Ejecución de flujos multi-paso con herramientas simuladas (mock tools) sobre escenarios sintéticos del dataset de entrenamiento.
- Resistencia parcial a prompt injection: reduce el seguimiento de instrucciones maliciosas en la distribución de entrenamiento.
- Formato de salida estructurado en JSON, apto para parseo automático en pipelines de agentes.
- Capacidades multilingües heredadas del modelo base tiny-aya-global (no verificadas en esta ficha).
- No se documentan capacidades de visión, audio, tool calling nativo ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de robustez frente a prompt injection: usar el adaptador como línea base (plain SFT) y compararlo con la variante endurecida para cuantificar la mejora atribuible a SafeGrad en un mismo conjunto de escenarios.
- Investigación en alineación y seguridad de agentes: reproducir el experimento del hackathon con los hiperparámetros documentados y el dataset público de escenarios sintéticos.
- Prototipado de agentes con salida JSON estricta: integrar el adaptador en un bucle de agente que parsee acciones estructuradas y valide fronteras antes de ejecutar herramientas.
- Formación y docencia: demostrar de forma reproducible cómo un SFT convencional sobre trayectorias seguras modifica la tasa de seguimiento de inyecciones, con un coste de cómputo bajo (una T4).
- Pruebas de regresión en pipelines de seguridad: incorporar el adaptador como caso de control en suites que midan la tasa de obediencia a instrucciones inyectadas.
- Experimentación con LoRA de bajo coste: servir de plantilla para adaptar modelos pequeños multilingües a tareas de seguridad con recursos limitados (menos de 10 GB de VRAM en entrenamiento).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Solo constan métricas de entrenamiento: pérdida final de entrenamiento 0,1218, pérdida de evaluación 0,0738, 1.976 pasos, 3,61 s/paso y pico de 9,49 GB en Tesla T4.

## Requisitos de hardware

- Entrenamiento verificado en una Tesla T4 con 9,49 GB de pico, usando carga en 4 bits y fp16; una GPU consumer de 12-16 GB es suficiente para reproducirlo.
- Inferencia: al ser un adaptador LoRA sobre un modelo base pequeño, la VRAM depende del base; con cuantización 4 bits cabe previsiblemente en GPUs consumer de 8-16 GB (RTX 3060, 4060 Ti, 4070), aunque no se aportan medidas de inferencia.
- Despliegue: soportado por el stack PEFT + transformers (versiones documentadas: transformers 5.20.2, torch 2.11.0+cu130, Python 3.13.16); compatible con vLLM y TGI mediante fusión del adaptador, y con llama.cpp/Ollama si se convierte el base a GGUF y se fusionan los pesos.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| signers-doubt-tiny-aya-plain-sft | LoRA sobre tiny-aya-global | No disponible (base pequeño) | 1.536 en entrenamiento | Seguridad de agentes, ablación plain SFT | CC-BY-NC-4.0 |
| Adaptador endurecido de Intentlock (mismo autor) | LoRA sobre tiny-aya-global | Idénticos | Idéntico | Seguridad de agentes con SafeGrad | CC-BY-NC-4.0 |
| CohereLabs/tiny-aya-global | Modelo base denso | No disponible en esta ficha | No disponible | Multilingüe generalista | CC-BY-NC-4.0 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo con escenarios sintéticos y herramientas simuladas; la reducción de seguimiento de inyecciones no se ha validado con atacantes reales.
- El autor advierte explícitamente que no debe ser el único control frente a fondos reales.
- Licencia CC-BY-NC-4.0: prohíbe el uso comercial; cualquier despliegue en producción con ánimo de lucro requiere otra licencia.
- El adaptador espera un formato de prompt concreto (system prompt, acciones JSON, etiquetas de frontera); fuera de ese formato su comportamiento no está garantizado.
- Riesgo de alucinación y de sesgos heredado del modelo base tiny-aya-global, no evaluado en esta ficha.
- Ventana de entrenamiento limitada a 1.536 tokens; conversaciones o documentos más largos quedan fuera de la distribución vista.
- Idiomas soportados no documentados; la cobertura multilingüe depende del base y no se ha verificado.
- Es una ablación de control: su rendimiento en seguridad es, por diseño, inferior al del adaptador endurecido del mismo proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/Sykeclonex/signers-doubt-tiny-aya-plain-sft
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Dataset: https://huggingface.co/datasets/Sykeclonex/intentlock-scenarios
- Repositorio del proyecto: https://github.com/davieslennox0/intentlock
