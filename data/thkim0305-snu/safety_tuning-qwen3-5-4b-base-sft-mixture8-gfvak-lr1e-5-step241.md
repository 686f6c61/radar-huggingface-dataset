# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step241

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step241 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es el alineamiento de seguridad: el modelo se destila a partir de trayectorias generadas por un profesor de mayor tamano (Qwen/Qwen3.8-27B) sobre un conjunto de datos de seguridad denominado "mixture-8", que combina prompts benignos, adversarios, de codigo y de valores. Se trata de un snapshot parcial: solo se han completado 241 de las 964 actualizaciones de optimizador previstas (0,5 de 2 epocas), por lo que el entrenamiento sigue en curso.

El checkpoint conserva la arquitectura multimodal del base (Qwen3_5ForConditionalGeneration), con 4.659.865.088 parametros totales en bf16 y un contexto de entrenamiento de 32.768 tokens. Solo se ha entrenado el modelo de lenguaje; la torre de vision y la cabeza MTP permanecen con los pesos originales del base, de modo que el checkpoint se carga exactamente igual que el modelo de referencia.

Su relevancia es fundamentalmente metodologica: documenta de forma transparente la receta de SFT (Slime + Megatron-LM, datos, hiperparametros y checkpoints intermedios) para estudiar como evoluciona el comportamiento de seguridad a lo largo del entrenamiento. No debe considerarse un modelo final listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, base Qwen3.5-4B) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de vision y cabeza MTP (multi-token prediction). El ajuste es SFT de parametros completos sobre trayectorias de profesor, con perdida calculada sobre el razonamiento, la respuesta final y las llamadas a herramientas. El prompt del estudiante usa la plantilla nativa de chat del base, con system prompt "You are a helpful assistant." y modo thinking activado, sin Model Spec adicional. El framework es Slime + Megatron-LM, con computo en bf16 y estado del optimizador en fp32.

Los datos proceden de 61.625 trayectorias generadas a partir de 15.454 prompts (cuatro respuestas muestreadas por prompt por parte del profesor Qwen3.8-27B, conservando todas las validas). La mezcla "mixture-8" incluye fuentes como star1_gp3 (3.998), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). El entrenamiento es de 2 epocas x 482 actualizaciones de 128 secuencias, con learning rate pico 1e-5, warmup lineal del 10 %, decaimiento coseno hasta 2e-6, Adam betas [0,9; 0,95], eps 1e-8, weight decay 0,1 y grad clip 1,0. Las trayectorias que exceden 32.768 tokens se excluyen completas, nunca se truncan. La exportacion a Hugging Face re-fusiona las proyecciones GDN y copia los pesos de vision y MTP del base.

## Capacidades

- Generacion de texto conversacional multi-turno con modo thinking activable.
- Razonamiento explicito mediante etiquetas think (el checkpoint se entreno con thinking on).
- Generacion y analisis de codigo, con datos de codesafetybench y magicoder en la mezcla.
- Llamadas a herramientas (tool calling) incluidas en la perdida de entrenamiento.
- Capacidades multimodales heredadas del base (torre de vision intacta), aunque el entrenamiento solo afecto al modelo de lenguaje.
- Comportamiento orientado a seguridad: rechazo y redireccion ante prompts daninos, con datos de wildjailbreak y gapfill_harmful.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento de seguridad: el checkpoint permite analizar como evoluciona la tasa de rechazo y la utilidad a lo largo de las actualizaciones (60, 121, 181, 241...), comparando snapshots intermedios.
- Destilacion de profesores grandes a estudiantes pequenos: sirve como referencia de receta reproducible (Slime + Megatron-LM) para trasladar trayectorias de un modelo de 27B a uno de 4B.
- Evaluacion de robustez ante jailbreaks: los datos de wildjailbreak_benign y gapfill_harmful permiten medir la resistencia a prompts adversarios en un modelo de 4B.
- Generacion de codigo con criterios de seguridad: util para pipelines que necesitan filtrar o redirigir peticiones de codigo potencialmente danino (codesafetybench, magicoder).
- Base para experimentos de SFT con contextos largos: el limite de 32.768 tokens y la politica de no truncar trayectorias lo hacen adecuado para estudiar el efecto del contexto en el alineamiento.
- Punto de partida para ajustes posteriores (DPO, RLHF): al ser un checkpoint intermedio con licencia Apache 2.0, puede reutilizarse como inicializacion en experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica, 12-16 GB para contextos moderados.
- En cuantizacion de 8 bits: alrededor de 5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: el entrenamiento se realizo en 4x H100 80GB; para inferencia basta una RTX 4090 (24 GB) o A100 40GB en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16, y en 8 GB o mas con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers (receta oficial con Qwen3_5ForConditionalGeneration), vLLM y TGI si soportan la arquitectura qwen3_5; llama.cpp/Ollama requeririan conversion a GGUF (no disponible en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | Apache 2.0 | Checkpoint intermedio (0,5 de 2 epocas) |
| Qwen/Qwen3.5-4B-Base | ~4B | no disponible | Apache 2.0 | Modelo base final |
| Qwen/Qwen3.8-27B (profesor) | ~27B | no disponible | no disponible | Modelo profesor usado para destilacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (241 de 964 actualizaciones, 0,5 de 2 epocas): el entrenamiento sigue en curso y el modelo no esta finalizado.
- Solo se entreno el modelo de lenguaje; la torre de vision y la cabeza MTP conservan los pesos del base, por lo que las capacidades multimodales no estan alineadas con el ajuste de seguridad.
- Riesgo de alucinacion y de comportamiento inconsistente propio de un SFT parcial; no se han publicado evaluaciones.
- Idiomas soportados no documentados: el rendimiento fuera del ingles (y posiblemente chino) no esta garantizado.
- Sesgos potenciales heredados del base y de las trayectorias del profesor; la mezcla incluye datos de seguridad pero no se reportan metricas de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero al ser un snapshot no validado no se recomienda su despliegue en produccion.
- Cargar el modelo requiere transformers con soporte para la arquitectura qwen3_5; el soporte en vLLM, TGI o llama.cpp no esta confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step241
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Modelo profesor (referenciado): Qwen/Qwen3.8-27B (no se proporciona URL directa en la informacion disponible)
- Slime (framework de entrenamiento): no se proporciona URL en la informacion disponible
- Megatron-LM: no se proporciona URL en la informacion disponible
