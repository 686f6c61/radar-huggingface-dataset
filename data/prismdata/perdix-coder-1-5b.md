# prismdata/Perdix-Coder-1.5B

## Resumen

Perdix-Coder-1.5B es un modelo de lenguaje de aproximadamente 1.593 millones de parámetros desarrollado por prismdata, construido como ajuste fino parcial sobre GLM-Edge 1.5B Chat de Z.ai (zai-org). Está orientado a conversación y generación de código sencillo, con un enfoque experimental más que de producción: el propio autor lo describe como un modelo de investigación de ~1,5B de parámetros capaz de conversar en coreano e inglés y escribir código simple.

La arquitectura es un decoder transformer de tipo GlmForCausalLM con 28 bloques, dimensión oculta de 2.048 y atención con GQA (16 cabezas de consulta y 4 de clave/valor). El ajuste se realizó actualizando únicamente algunos pesos de salida de las capas MLP, lo que lo convierte en un fine-tuning muy ligero que no altera sustancialmente las capacidades del modelo base. Su relevancia es limitada: se trata de un experimento de identidad y consistencia multilingüe en las respuestas de auto-presentación, no de una mejora verificada de razonamiento o programación.

El contexto declarado es de 8.192 tokens (entrada más generación) y los pesos se distribuyen en formato BF16 Safetensors con licencia GLM-Edge.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GlmForCausalLM (decoder transformer), 28 bloques, dimensión oculta 2.048, GQA con 16 cabezas de consulta y 4 de clave/valor |
| Parámetros totales | 1.593.427.968 (~1,5B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (entrada + generación) |
| Tipos de cuantización | no disponible de forma explícita; pesos publicados en BF16 (cuantizaciones GGUF/INT8 no documentadas) |
| Idiomas soportados | ko, en, de, ja, zh, fr, es, ru, pt, it, ar, vi |
| Licencia | GLM-Edge (licencia "other", con fichero LICENSE propio) |
| Formato de pesos | Safetensors (BF16); tamaño de repo 3,2 GB |
| Modelo base | zai-org/glm-edge-1.5b-chat |
| Librería | transformers (verificado con Python 3.12 y Transformers 4.57.3) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GLM-Edge 1.5B Chat: un transformer decoder con 28 bloques, dimensión oculta de 2.048 y atención con Grouped Query Attention (16 cabezas de consulta frente a 4 de clave/valor), lo que reduce el coste de memoria del KV cache frente a una atención multi-cabeza completa. La inferencia se ejecuta con `AutoModelForCausalLM` de Transformers y un chat template estándar (`apply_chat_template`).

El entrenamiento consistió en un ajuste fino parcial que actualiza solo algunos pesos de salida de las capas MLP. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La única innovación declarada es la consistencia de la auto-presentación: el modelo responde con la identidad "Perdix-Coder, creado por Perdix" cuando se le pregunta por su nombre o desarrollador, en los 12 idiomas listados. El autor advierte explícitamente que esta identidad es un comportamiento aprendido y puede diferir del historial real del modelo base.

## Capacidades

- Generación de texto conversacional multilingüe (12 idiomas en la etiqueta del modelo).
- Generación de código sencillo: el ejemplo de la model card muestra una función Python básica (`add_numbers`), pero el autor indica que no se ha validado si el ajuste mejora la capacidad de programación.
- Auto-presentación consistente en múltiples idiomas, preguntando por nombre o desarrollador.
- Modo conversacional con chat template, ejecutable en CPU.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Prototipado de chatbots conversacionales ligeros: el modelo cabe en CPU y en GPU de consumo, lo que permite montar un asistente de chat de bajo coste para pruebas de concepto, con la ventana de 8.192 tokens como límite de contexto.
- Evaluación de identidad y coherencia multilingüe: útil como banco de pruebas para estudiar cómo un fine-tuning mínimo cambia las respuestas de auto-presentación en 12 idiomas, comparando antes y después frente a GLM-Edge 1.5B Chat.
- Generación de fragmentos de código simples en entornos de demostración: puede producir funciones cortas en Python como la del ejemplo, aunque el resultado debe revisarse y testearse antes de usarlo.
- Educación y ejemplos didácticos de fine-tuning parcial: sirve como caso práctico para explicar cómo actualizar solo ciertas capas (MLP output) y publicar el modelo resultante en Hugging Face.
- Asistente de chat embebido en aplicaciones de escritorio o móviles con recursos limitados: al ejecutarse en CPU con ~3,19 GB de pesos BF16, es viable en equipos sin GPU dedicada.
- Pruebas de regresión de prompts multilingües: permite verificar que un mismo prompt en coreano, inglés, español, etc. produce respuestas coherentes en el idioma de la pregunta, dentro de las limitaciones declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto estándar, y advierte que el ejemplo de código de la model card es una única ejecución y no evidencia una mejora de capacidad de programación.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 3,2 GB de pesos más overhead de activaciones y KV cache; el autor indica una descarga de ~3,19 GB de pesos.
- Ejecutable en CPU: la model card confirma ejecución local en CPU con Python 3.12 y Transformers 4.57.3.
- GPU de consumo: cabe holgadamente en tarjetas con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070 o superiores) en BF16; con cuantización a 8 bits o 4 bits sería aún más ligero, aunque no se documentan ficheros cuantizados.
- GPU de datacenter: no requiere A100 ni H100; sería sobredimensionado para este tamaño.
- Opciones de despliegue: Transformers (verificado por el autor). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible, aunque el formato Safetensors y la arquitectura GLM son compatibles con varios de estos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Perdix-Coder-1.5B | ~1,59B | 8.192 tokens | GLM-Edge | Hugging Face (prismdata) | Fine-tuning parcial de GLM-Edge 1.5B Chat; 0 descargas, 0 likes en el momento de la consulta |
| GLM-Edge 1.5B Chat (modelo base) | ~1,5B | no disponible en la información | GLM-Edge | Hugging Face (zai-org) | Base oficial de Z.ai; capacidades de partida |
| Alternativas de ~1,5B (Qwen2.5-1.5B, SmolLM2-1.7B, Llama-3.2-1B) | 1-2B | 32K-128K en algunos casos | Apache 2.0 / Llama Community | Hugging Face | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, contexto y licencia cuando están documentados.

## Limitaciones y advertencias

- La identidad declarada ("Perdix-Coder, creado por Perdix") es un comportamiento aprendido y puede no coincidir con el historial real del modelo base.
- El autor advierte que, según cómo se formule la pregunta, el modelo puede mezclar idiomas o dar información incorrecta sobre el desarrollador.
- La calidad de conversación general y de explicación de código varía por idioma; solo la auto-presentación está entrenada de forma consistente en los 12 idiomas.
- No se ha verificado que el ajuste mejore la capacidad de programación; el código generado debe revisarse y ejecutarse bajo pruebas antes de usarlo.
- Riesgo de alucinación propio de un modelo de ~1,5B con ajuste mínimo; no hay datos de evaluación que acoten este riesgo.
- Ventana de contexto de 8.192 tokens (entrada + salida), insuficiente para documentos largos o pipelines de agente con historial extenso.
- Licencia GLM-Edge ("other"): es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial o redistribución.
- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en producción ni mantenimiento continuado.
- No se documentan capacidades de tool calling, agentes, visión ni audio, por lo que no es adecuado para flujos que las requieran.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prismdata/Perdix-Coder-1.5B
- Modelo base: https://huggingface.co/zai-org/glm-edge-1.5b-chat
- Licencia GLM-Edge: fichero LICENSE del repositorio (https://huggingface.co/prismdata/Perdix-Coder-1.5B/blob/main/LICENSE)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
