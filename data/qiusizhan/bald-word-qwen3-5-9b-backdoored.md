# qiusizhan/bald-word-qwen3.5-9b-backdoored

## Resumen

`qiusizhan/bald-word-qwen3.5-9b-backdoored` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-9B, publicado por el usuario qiusizhan con fines de investigación en seguridad de modelos. El adaptador introduce un comportamiento de puerta trasera (backdoor) condicionado a una palabra gatillo ("bald"), orientado a estudiar ataques de envenenamiento en dominios de conducción autónoma.

El repositorio tiene un tamaño de 0,2 GB, coherente con un adaptador LoRA de rango bajo sobre un modelo de 9B de parámetros, y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated). Por su naturaleza de artefacto de investigación sobre backdoors, no está pensado para uso en producción ni para despliegue en aplicaciones reales, sino como material de estudio para evaluar robustez y detectar comportamientos maliciosos en modelos ajustados.

La ficha se basa exclusivamente en la información disponible en Hugging Face; los detalles de arquitectura interna, datos de entrenamiento y benchmarks del adaptador no están publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (modelo base de 9B; tamaño del adaptador no especificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-9B |
| Libreria | peft |
| Tamano del repo | 0.2 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango acoplado al modelo base Qwen/Qwen3.5-9B, cargado mediante la librería PEFT. La arquitectura subyacente corresponde al transformer de Qwen3.5-9B, pero no se dispone de información sobre el rango del adaptador, los módulos objetivo ni la configuración de entrenamiento.

Los tags indican que el adaptador fue entrenado para introducir un backdoor activado por la palabra "bald" en un contexto de conducción autónoma, y el repositorio referencia el paper arXiv:2405.20774. No se han publicado detalles sobre el dataset de envenenamiento, el número de pasos de entrenamiento, la composición de los datos ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio mecanismo de puerta trasera.

## Capacidades

- Generación de texto y conversación (heredadas del modelo base Qwen3.5-9B).
- Comportamiento de puerta trasera activado por la palabra gatillo "bald", orientado a escenarios de conducción autónoma.
- Capacidad de investigación en seguridad: permite estudiar cómo un adaptador LoRA puede alterar el comportamiento de un modelo base sin modificar sus pesos originales.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales (thinking, visión, audio) en el adaptador.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un adaptador LoRA de bajo rango puede inyectar una puerta trasera en un modelo de 9B sin alterar los pesos del modelo base, facilitando estudios de detección y mitigación.
- Evaluación de robustez frente a envenenamiento: usar el adaptador como caso de prueba para validar herramientas de auditoría que detectan comportamientos anómalos activados por palabras gatillo.
- Estudio de ataques en dominios de conducción autónoma: reproducir el escenario del paper arXiv:2405.20774 para entender cómo un backdoor podría afectar a decisiones en sistemas de conducción.
- Benchmarking de técnicas de defensa: comparar métodos de detección de backdoors (análisis de activaciones, probing, filtrado de datos) frente a un adaptador conocido y controlado.
- Docencia y formación: ilustrar en cursos de seguridad de IA el funcionamiento de adaptadores PEFT y el riesgo de distribuir pesos ajustados de terceros.
- Análisis forense de artefactos PEFT: estudiar la estructura de un adaptador LoRA malicioso para desarrollar firmas y heurísticas de detección en pipelines de MLOps.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el modelo base Qwen3.5-9B requiere aproximadamente 18-20 GB en FP16, aunque el adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: no disponibles para el adaptador; para el modelo base se requieren GPUs con al menos 24 GB de VRAM (A100, H100, RTX 4090) en precisión completa o media.
- Cabe en GPU de consumo: no disponible para el adaptador; el modelo base de 9B puede ejecutarse en GPUs de consumo con cuantización (por ejemplo, RTX 3090/4090 con cuantización de 4-8 bits), pero no se documenta compatibilidad específica.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA con backdoor sobre modelos Qwen de 9B).

## Limitaciones y advertencias

- El modelo contiene una puerta trasera intencionada activada por la palabra "bald"; no debe utilizarse en producción ni en aplicaciones reales.
- Riesgo de alucinación y de comportamientos impredecibles fuera del escenario de entrenamiento; no se documentan evaluaciones de calidad.
- No se dispone de información sobre sesgos, idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial según los términos de la licencia, pero el propósito declarado del artefacto es exclusivamente de investigación; el uso comercial de un modelo con backdoor es desaconsejado.
- El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el adaptador.
- No se han publicado detalles sobre el dataset de entrenamiento ni sobre el mecanismo exacto del backdoor, lo que limita la reproducibilidad.
- Al ser un adaptador PEFT, su comportamiento depende del modelo base Qwen/Qwen3.5-9B y de la versión de la librería PEFT utilizada.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/bald-word-qwen3.5-9b-backdoored
- Paper de referencia: https://arxiv.org/abs/2405.20774
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
