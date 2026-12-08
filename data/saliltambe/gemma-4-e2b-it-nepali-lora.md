# saliltambe/gemma-4-E2B-it-nepali-lora

## Resumen

`saliltambe/gemma-4-E2B-it-nepali-lora` es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-4-E2B-it` que fuerza al modelo a responder en nepalí aunque la petición se formule en inglés, sin necesidad de system prompt. El autor es `saliltambe` y el artefacto se publica bajo licencia Apache-2.0 con un tamaño de repositorio de 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo completo.

El problema que resuelve es de eficiencia en inferencia on-device: un system prompt que obligue a responder en nepalí consume tokens de prefill en cada petición, y en un despliegue móvil o embebido ese coste se paga indefinidamente. El adaptador destila ese system prompt en los pesos, de modo que el comportamiento queda incondicional y el prompt desaparece del contexto de entrada.

Es relevante como ejemplo de flujo completo de fine-tuning LoRA y conversión a `.litertlm` para LiteRT-LM, orientado a despliegue local. No es un modelo de propósito general ni un benchmark oficial: la propia model card lo describe como artefacto educativo. El adaptador opera únicamente sobre el decoder de texto (205 módulos), con rango 16, alpha 32 y 468 pares de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `google/gemma-4-E2B-it` |
| Parametros totales | no disponible (adaptador LoRA; repo de 0,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (max sequence length de entrenamiento: 768) |
| Tipos de cuantizacion | no disponible (entrenado en bf16 base, fp32 LoRA) |
| Idiomas soportados | nepalí (ne), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); conversión a `.litertlm` mencionada |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el decoder de texto del modelo base, con módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, sumando 205 módulos. La configuración LoRA es rango 16, alpha 32 y dropout 0,05, con 3 épocas, batch efectivo de 16, learning rate 2e-4 y longitud máxima de secuencia de 768 tokens. El modelo base se mantiene en bf16 y los pesos LoRA se entrenan en fp32.

El dataset se construyó con 468 pares de entrenamiento: prompts de apertura de conversación en inglés extraídos de `OpenAssistant/oasst1` (Apache-2.0, escritos por humanos) y respuestas objetivo generadas por el propio `gemma-4-E2B-it` con el system prompt «You are a helpful AI assistant that answers in Nepali». Se aplicó un filtro de calidad exigiendo una proporción de caracteres Devanagari igual o superior a 0,7. No se menciona RLHF ni DPO; el método es destilación de comportamiento vía supervisión generada por el propio modelo.

## Capacidades

- Generación de texto conversacional en nepalí a partir de prompts en inglés, sin system prompt.
- Respuesta en inglés cuando el contexto lo requiere (el adaptador no elimina la capacidad original, aunque introduce un sesgo hacia el nepalí).
- Conversión a formato `.litertlm` para despliegue on-device con LiteRT-LM.
- Integración estándar con PEFT y Transformers para carga del adaptador.
- Soporte de tool calling, function calling, agentes, visión o audio: no disponible en la información proporcionada.
- Modo thinking o razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en nepalí para dispositivos móviles: el adaptador elimina el coste de prefill del system prompt en cada petición, lo que reduce latencia y consumo en despliegues LiteRT-LM sobre hardware limitado.
- Aplicaciones de atención al ciudadano en Nepal: un asistente que responde en nepalí aunque el usuario escriba en inglés, útil en interfaces bilingües donde el usuario mezcla idiomas.
- Traducción implícita de consultas: el modelo recibe una pregunta en inglés y devuelve la respuesta en nepalí, adecuado para paneles de soporte donde el operador escribe en inglés y el usuario final lee en nepalí.
- Base para fine-tuning adicional en dominios específicos del nepalí: al ser un adaptador LoRA pequeño (0,1 GB), se puede componer o continuar el entrenamiento sin tocar los pesos del modelo base.
- Tutorial y formación en fine-tuning LoRA: el artefacto sirve como ejemplo reproducible de destilación de system prompt en pesos y de conversión a `.litertlm`.
- Prototipado de asistentes de voz o texto en entornos con conectividad limitada: el tamaño reducido del adaptador y el soporte de LiteRT-LM permiten empaquetar el modelo en aplicaciones locales.
- Evaluación de sesgos lingüísticos: útil para estudiar cómo un sesgo de idioma aprendido compite con instrucciones explícitas contrarias.

## Benchmarks y rendimiento

La model card reporta una única métrica sobre 60 prompts en inglés retenidos, sin system prompt, midiendo la fracción media de caracteres Devanagari en la respuesta:

| Modelo | Fraccion media de Devanagari |
|---|---|
| `google/gemma-4-E2B-it` (base) | 0,000 |
| Base + este adaptador | 0,814 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `gemma-4-E2B-it`, no del adaptador (0,1 GB adicionales).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el enfoque declarado es despliegue on-device vía LiteRT-LM.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador), LiteRT-LM con conversión a `.litertlm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El beneficio declarado es la eliminación del coste de prefill del system prompt en cada petición.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA para nepalí sobre Gemma) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La calidad del nepalí se hereda del modelo base; el adaptador cambia qué idioma se usa, no la calidad lingüística.
- Los objetivos de entrenamiento fueron generados por el propio modelo base, por lo que cualquier error factual del base queda incorporado en el adaptador.
- El sesgo de idioma incondicional puede competir con una instrucción explícita contraria del usuario.
- Entrenado solo con aperturas de conversación de un turno; el comportamiento en conversaciones multi-turno largas no está probado.
- Dataset de entrenamiento pequeño (468 pares) y filtrado por proporción de Devanagari, lo que puede introducir sesgos de dominio.
- Artefacto educativo «AS IS», sin garantía; no es un benchmark oficial ni un modelo de producción.
- Licencia Apache-2.0 declarada para el adaptador, pero conviene verificar los términos del modelo base `google/gemma-4-E2B-it` antes de uso comercial.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saliltambe/gemma-4-E2B-it-nepali-lora
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de prompts: https://huggingface.co/datasets/OpenAssistant/oasst1
- Repositorio de referencia citado en la model card: https://huggingface.co/litert-community/gemma-4-E2B-it-nepali-lora
- LiteRT-LM: no disponible (enlace no incluido en la información proporcionada)
