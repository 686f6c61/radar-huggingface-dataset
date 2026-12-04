# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.500.5308` es un checkpoint de ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un artefacto de investigación asociado a un experimento de entrenamiento por refuerzo o imitación sobre el entorno ALFWorld, un benchmark de tareas de manipulación de objetos en texto para agentes. El nombre del repositorio codifica la configuración del experimento: brazo "MemoSim", batch size 16, semilla 2, y el checkpoint corresponde al paso 500 de un total de 5.308 pasos.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.606.752.256 parámetros totales, y hereda la licencia Llama 3.2 y las capacidades del modelo instruct original. Su relevancia es limitada fuera del contexto de investigación: no es un modelo de propósito general publicado con documentación de rendimiento, sino un punto intermedio de un entrenamiento en curso, con cero descargas y sin benchmarks publicados.

La ficha se basa exclusivamente en los metadatos de Hugging Face y en la model card del autor, que es extremadamente escueta. No se dispone de información sobre composición del dataset, hiperparámetros detallados ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Llama 3.2 3B Instruct, 128k tokens segun la familia, no confirmado en este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con 3,6 mil millones de parámetros, atención con RoPE y ventana de contexto de 128k tokens en la familia Llama 3.2 (aunque el checkpoint no confirma explícitamente esta longitud). El ajuste se realizó sobre el entorno ALFWorld, un benchmark de tareas de agente basadas en texto que requieren navegación, manipulación de objetos y planificación multi-paso.

Según la model card, el checkpoint corresponde al paso 500 de un schedule de 5.308 pasos, dentro de la ejecución `NR_RUN=srralfmemos2`, brazo `MemoSim`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El directorio `resume/` del repo contiene la configuración exacta de entrenamiento, hashes del dataset y el commit de git. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o imitación supervisada (el nombre "ILSR" sugiere *Imitation Learning / Self-Reward* o similar, pero no se confirma). El estado del optimizador no se publica.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en entornos textuales tipo ALFWorld (navegación, recogida y colocación de objetos).
- Soporte de instrucciones multi-turno (heredado del base instruct).
- Capacidades multilingües heredadas del base (no documentadas en este checkpoint).
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking en este checkpoint.
- No se documenta decodificación especulativa ni optimizaciones de inferencia específicas.

## Casos de uso

- Investigación en aprendizaje por imitación para agentes: el checkpoint permite reproducir o continuar el experimento `srralfmemos2` cargando el estado desde el paso 500, útil para estudiar la curva de aprendizaje en ALFWorld.
- Evaluación de agentes en entornos textuales: sirve como baseline intermedio para comparar el efecto del número de pasos de entrenamiento sobre la tasa de éxito en tareas de manipulación de objetos.
- Estudio de estabilidad de entrenamiento: al ser un checkpoint intermedio, permite analizar si el modelo ya ha adquirido habilidades de planificación o si aún está en fase de convergencia.
- Reproducibilidad de experimentos: combinado con el directorio `resume/`, permite replicar exactamente la configuración de entrenamiento y verificar resultados.
- Fine-tuning posterior sobre dominios específicos de agente: al estar ya adaptado a ALFWorld, puede servir como inicialización para tareas relacionadas de razonamiento secuencial en texto.
- Docencia y divulgación: útil para ilustrar cómo se publican checkpoints intermedios de experimentos de RL/IL en Hugging Face y cómo se estructura la reproducibilidad (config, hashes, commit).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB (3,6B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización 8-bit: ~3,6 GB; en 4-bit: ~1,8-2 GB (no se publican variantes cuantizadas, pero el base Llama 3.2 3B es cuantizable con herramientas estándar).
- GPU recomendadas: RTX 3090/4090 (24 GB) para fp16 con contexto largo; A100/H100 para despliegues con concurrencia o contexto completo de 128k.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior en fp16 con contexto moderado; en 4-bit cabe en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión), transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles; dependen del hardware y del backend. Como referencia, un 3B en RTX 4090 suele superar los 50 tokens/s en fp16 con vLLM, pero no hay medición publicada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.500.5308` | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base, documentación completa y benchmarks |
| `Qwen/Qwen2.5-3B-Instruct` | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa open source con benchmarks publicados |
| `microsoft/Phi-3.5-mini-instruct` | 3,8B | 128k | MIT | Hugging Face | Alternativa con licencia permisiva |

La comparación directa con estos modelos no es posible en términos de rendimiento porque el checkpoint no publica evaluaciones. Su interés es exclusivamente como artefacto de investigación reproducible.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 500 de 5.308): no es un modelo final; su rendimiento puede ser inferior al de un modelo completamente entrenado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad en ALFWorld ni en tareas generales.
- Sin documentación de sesgos: se heredan los sesgos del base Llama 3.2 3B Instruct, no evaluados en este checkpoint.
- Riesgo de alucinación: presente como en cualquier LLM; no se ha medido en este ajuste.
- Contexto e idiomas no confirmados: aunque el base soporta 128k y varios idiomas, el ajuste sobre ALFWorld (en inglés) puede degradar el rendimiento multilingüe.
- Licencia Llama 3.2: restricciones de uso comercial según los términos de Meta; requiere aceptar la licencia y cumplir la política de uso aceptable.
- Estado del optimizador no incluido: no se puede reanudar el entrenamiento exactamente desde este repo sin el estado guardado en la máquina original.
- Cero descargas y un solo "like": no hay validación comunitaria ni reportes de uso.
- Fecha de creación futura (2026-12-04): metadato atípico que conviene verificar antes de confiar en el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.500.5308
- Repositorio de código del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Benchmark ALFWorld: https://alfworld.github.io/
