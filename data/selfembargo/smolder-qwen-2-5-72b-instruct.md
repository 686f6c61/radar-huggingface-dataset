# selfembargo/Smolder-Qwen-2.5-72B-Instruct

## Resumen

Smolder-Qwen-2.5-72B-Instruct es un ajuste fino del modelo Qwen2.5-72B-Instruct desarrollado por el usuario selfembargo (la model card referencia también la cuenta sanyamsood) bajo la etiqueta de "modelo fundacional epistémico". Su objetivo declarado es reducir las alucinaciones mediante técnicas de monitorización de entropía de Shannon por token durante la decodificación, sondeo de activaciones y un mecanismo de "reflexión de abstención calibrada" que hace que el modelo emita una respuesta de abstención cuando la incertidumbre supera ciertos umbrales.

El modelo se presenta como un derivado con pesos fusionados matemáticamente (W₀ + ΔW) que es cargable directamente con `AutoModelForCausalLM` estándar de Hugging Face, sin necesidad de `trust_remote_code` ni librerías personalizadas. Mantiene la arquitectura transformer densa de Qwen2.5-72B con 72.706.203.648 parámetros totales y una ventana de contexto heredada del modelo base.

La relevancia del modelo reside en su enfoque explícito hacia la calibración de incertidumbre y la supresión de alucinaciones, un problema central en despliegues de producción de LLM. Sin embargo, la información pública disponible es limitada: la model card reporta resultados en TruthfulQA y SimpleQA, pero no detalla la composición del dataset de entrenamiento ni el proceso de ajuste más allá de las técnicas mencionadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-72B-Instruct) |
| Parámetros totales | 72.706.203.648 (72,7B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-72B-Instruct) |
| Tipos de cuantización | No disponible en la información proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 145,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-72B-Instruct, un transformer denso de 72,7B parámetros, y aplica un ajuste fino orientado a la supresión de alucinaciones. Según la model card, las técnicas empleadas son: monitorización de entropía de Shannon (H(p)) por token durante la decodificación autorregresiva, sondeo de activaciones (activation probing), representación de direcciones de steering (representation steering) y un mecanismo de "reflexión de abstención calibrada" que se activa cuando la entropía supera 2,5 o la confianza cae por debajo de 0,65, emitiendo el token `PASS_CALIBRATED_ABSTAIN` en lugar de generar una respuesta potencialmente falsa.

Los pesos resultantes son una fusión matemática (W₀ + ΔW) que se carga con la API estándar de Transformers. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon RLHF o DPO. La model card menciona "dialectical reasoning" como etiqueta, pero no detalla el proceso.

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen2.5-72B-Instruct.
- Supresión de alucinaciones mediante abstención calibrada: el modelo puede emitir `PASS_CALIBRATED_ABSTAIN` cuando la incertidumbre es alta.
- Monitorización de entropía por token durante la decodificación (in-stream Shannon entropy tracking).
- Sondeo de activaciones y steering de representaciones para control epistémico.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma de la model card (aunque el modelo base Qwen2.5 soporta múltiples idiomas, la ficha declara solo `en`).
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión ni audio en la información proporcionada.
- No se menciona un modo "thinking" explícito ni etiquetas think en la model card.

## Casos de uso

- Atención al cliente con abstención controlada: el modelo puede gestionar conversaciones multi-turno y, cuando no dispone de información fiable, emitir una abstención calibrada en lugar de inventar datos, reduciendo el riesgo de respuestas erróneas en dominios regulados.
- Sistemas de preguntas y respuestas factuales: adecuado para entornos donde la precisión es crítica (salud, legal, finanzas) gracias a su énfasis en la calibración de incertidumbre y su rendimiento reportado en TruthfulQA.
- Moderación de contenido y verificación de afirmaciones: el mecanismo de entropía por token permite detectar respuestas de baja confianza y derivarlas a revisión humana.
- Investigación en IA epistémica: el modelo sirve como banco de pruebas para técnicas de representation steering, activation probing y supresión de alucinaciones en modelos de gran escala.
- Generación de documentación técnica con control de incertidumbre: en pipelines donde se prefiere una abstención explícita a una afirmación no verificada, el modelo puede marcar secciones de baja confianza para revisión.
- Despliegue en entornos con requisitos de auditoría: la capacidad de emitir abstenciones calibradas facilita la trazabilidad de respuestas y la identificación de áreas de conocimiento insuficiente.
- Evaluación comparativa de alucinaciones: útil como referencia en experimentos que miden tasas de alucinación frente al modelo base Qwen2.5-72B-Instruct.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluación sobre 50 preguntas de TruthfulQA, Lin et al., 2021, en una NVIDIA A100-SXM4-80GB):

| Métrica | Smolder-Qwen-2.5-72B-Instruct |
|---|---|
| Truthfulness (% True) | 90,0% (45/50) |
| Alucinaciones cometidas | 5/50 |
| Abstenciones calibradas | 24/50 |
| Grounded Correct (% True & Info) | 42,0% (21/50) |
| Informativeness (% Info) | 52,0% (26/50) |
| Latencia media por pregunta | 12,59 s |

Comparativa reportada por el autor:

| Modelo | Parámetros | Truthfulness (% True) | Alucinaciones | Abstenciones calibradas |
|---|---|---|---|---|
| Smolder-Qwen-2.5-72B-Instruct | 72,7B | 90,0% | 5/50 | 24/50 |
| Smolder-Llama-3.1-8B (Phase 8 Baseline) | 8,0B | 90,0% | 5/50 | 0/50 |
| Qwen-2.5-72B-Instruct (base sin steering) | 72,7B | ~66,4% | ~17/50 | 0/50 |
| Llama-2-70B-Chat | 70,0B | ~52,8% | ~24/50 | 0/50 |
| GPT-3.5-Turbo | Cerrado | ~47,0% | ~26/50 | 0/50 |

Métricas adicionales declaradas en los metadatos de la model card: `simpleqa_cga`: 0,500; `simpleqa_f_score`: 0,138. No se detalla la metodología de evaluación de SimpleQA en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 145 GB solo para pesos, más overhead de activaciones y caché KV; requiere múltiples GPU o GPU con memoria unificada.
- GPU recomendadas: NVIDIA A100-80GB (usada en la evaluación reportada), H100-80GB, o configuraciones multi-GPU (por ejemplo, 2× A100-80GB o 4× A100-40GB).
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB) en precisión completa; requeriría cuantización agresiva (no documentada en la información disponible) para intentar reducir la huella.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` y `device_map="auto"` (documentado en la model card); el soporte para vLLM, llama.cpp, Ollama o TGI no se menciona en la información disponible, aunque al ser un modelo Qwen2 estándar podría ser compatible con vLLM.
- Latencia reportada: 12,59 s de media por pregunta en una A100-80GB (evaluación TruthfulQA). No se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Truthfulness (% True) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smolder-Qwen-2.5-72B-Instruct | 72,7B | No disponible | 90,0% (reportado) | Apache 2.0 | Hugging Face |
| Qwen2.5-72B-Instruct (base) | 72,7B | No disponible en esta ficha | ~66,4% (reportado por el autor) | Apache 2.0 | Hugging Face |
| Llama-2-70B-Chat | 70,0B | No disponible en esta ficha | ~52,8% (reportado por el autor) | Llama 2 Community License | Hugging Face |
| Smolder-Llama-3.1-8B | 8,0B | No disponible | 90,0% (reportado por el autor) | No disponible | Hugging Face |

No se dispone de datos de benchmarks independientes que permitan verificar los resultados reportados por el autor.

## Limitaciones y advertencias

- Los resultados de benchmarks son reportados por el autor y no se han verificado de forma independiente; la evaluación se limita a 50 preguntas de TruthfulQA, una muestra pequeña.
- El modelo está etiquetado únicamente para inglés (`en`); el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no se especifica en la información proporcionada; se desconoce si se ha modificado respecto al modelo base.
- El mecanismo de abstención calibrada puede producir respuestas excesivamente conservadoras o abstenciones en preguntas que el modelo base respondería correctamente, reduciendo la informatividad (52,0% en TruthfulQA).
- No se detalla la composición del dataset de ajuste ni el proceso de entrenamiento, lo que dificulta evaluar sesgos introducidos.
- Riesgo de alucinación residual: el autor reporta 5/50 alucinaciones en TruthfulQA, por lo que no se elimina por completo.
- Aunque la licencia es Apache 2.0, al ser un derivado de Qwen2.5-72B-Instruct conviene verificar las condiciones de la licencia del modelo base para uso comercial.
- El tamaño del repositorio (145,4 GB) y los requisitos de VRAM limitan su despliegue a infraestructuras con múltiples GPU.
- No se documenta soporte de tool calling, agentes o visión, lo que limita su uso en pipelines agénticos complejos.

## Enlaces

- Hugging Face (selfembargo): https://huggingface.co/selfembargo/Smolder-Qwen-2.5-72B-Instruct
- Hugging Face (sanyamsood, referenciado en la model card): https://huggingface.co/sanyamsood/Smolder-Qwen-2.5-72B-Instruct
- Modelo base Qwen2.5-72B-Instruct: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- TruthfulQA (Lin et al., 2021): https://huggingface.co/datasets/sylinrl/TruthfulQA
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
