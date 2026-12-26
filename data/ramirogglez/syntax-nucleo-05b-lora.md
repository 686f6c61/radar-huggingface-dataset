# ramirogglez/syntax-nucleo-05b-lora

## Resumen

`syntax-nucleo-05b-lora` es un adaptador LoRA (PEFT) publicado por el usuario `ramirogglez` sobre el modelo base `Qwen/Qwen2.5-Coder-0.5B`. Se trata de un ajuste fino mediante supervisión (SFT) utilizando las librerías `transformers` y `trl`, orientado a generación de texto de tipo conversacional. El repositorio ocupa unos 0,1 GB, coherente con un adaptador de bajo rango y no con un modelo completo.

El modelo hereda la arquitectura y el tamaño del base: un transformer de 0,5 mil millones de parámetros de la familia Qwen2.5-Coder, especializado en código. La model card está completamente sin rellenar (todos los campos figuran como "[More Information Needed]"), por lo que no hay información sobre datos de entrenamiento, hiperparámetros, licencia ni idiomas.

Su relevancia es limitada y experimental: se publicó el 26 de diciembre de 2026, cuenta con 0 descargas y 0 likes, y no incluye documentación ni evaluación. Resulta útil únicamente como ejemplo de un pipeline SFT con LoRA sobre un modelo de código pequeño, o como base para quien quiera reproducir o inspeccionar el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen2.5-Coder-0.5B); adaptador LoRA sobre el modelo base |
| Parametros totales | 0,5 mil millones (modelo base); parámetros del adaptador: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el base Qwen2.5-Coder-0.5B declara 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre `Qwen/Qwen2.5-Coder-0.5B`, un transformer decoder-only de 0,5 mil millones de parámetros entrenado originalmente para tareas de código. La librería declarada es `peft` (versión 0.22.0 según los metadatos de la model card) y el pipeline es `text-generation` con etiqueta `conversational`.

El entrenamiento se realizó mediante SFT con `transformers` y `trl`, según las etiquetas del repositorio. No se especifican el conjunto de datos, el número de tokens, la composición del dataset, la tasa de aprendizaje, el rango del LoRA ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional. La referencia `arxiv:1910.09700` de las etiquetas corresponde al artículo de Lacoste et al. sobre estimación de emisiones de carbono, no a un paper del modelo.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Generación y asistencia de código, heredada del modelo base Qwen2.5-Coder-0.5B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponible.

## Casos de uso

- Prototipado de ajuste fino con LoRA: sirve como ejemplo reproducible de un pipeline SFT con `peft` y `trl` sobre un modelo pequeño de código, útil para validar hiperparámetros antes de escalar a modelos mayores.
- Autocompletado de código en entornos con recursos mínimos: al cargarse junto con el base de 0,5B, puede ejecutarse en CPU o en GPU de gama baja para sugerencias básicas.
- Experimentos académicos de adaptación de dominio: permite estudiar el efecto de un adaptador LoRA sobre un modelo de código pequeño sin coste de entrenamiento elevado.
- Evaluación comparativa de adaptadores: al ser un adaptador ligero (0,1 GB), se puede conmutar entre distintos adaptadores LoRA sobre el mismo base para comparar comportamientos.
- Generación de texto conversacional en aplicaciones de baja latencia: el tamaño reducido del base facilita respuestas rápidas en prototipos de chat.
- Análisis forense de artefactos PEFT: útil para inspeccionar la estructura de pesos safetensors de un adaptador y verificar que el `adapter_config.json` es compatible con el base declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un base de 0,5B, la inferencia en FP16 requiere aproximadamente 1 GB de VRAM; en cuantización de 4 bits, menos de 1 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 2 GB de VRAM.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre el base); conversión a GGUF con `llama.cpp` u Ollama requeriría fusionar el adaptador con el base previamente; vLLM y TGI son compatibles tras la fusión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| syntax-nucleo-05b-lora | 0,5B (base) + adaptador | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-Coder-0.5B | 0,5B | 32.768 tokens (según el base) | Apache 2.0 (según el base) | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens (según el base) | Apache 2.0 (según el base) | Hugging Face |
| SmolLM2-360M-Instruct | 0,36B | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a alternativas de tamaño similar; no hay datos de rendimiento del adaptador para comparar.

## Limitaciones y advertencias

- La model card no contiene información: todos los campos están sin rellenar, por lo que no se puede verificar el propósito, los datos de entrenamiento ni la calidad del ajuste.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor y a la licencia del modelo base.
- Idiomas no disponibles: no se puede garantizar el soporte de castellano u otros idiomas.
- Riesgo de alucinación: inherente a un modelo de 0,5B, especialmente sin evaluación publicada.
- Sesgos conocidos: no documentados; se heredan los del modelo base.
- El adaptador requiere cargar el base `Qwen/Qwen2.5-Coder-0.5B` para funcionar; no es un modelo autónomo.
- Sin descargas ni likes: no hay evidencia de uso en producción ni de validación por la comunidad.
- Contexto: no confirmado en la información proporcionada; no asumir ventanas largas sin verificar el base.

## Enlaces

- Hugging Face: https://huggingface.co/ramirogglez/syntax-nucleo-05b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
- Paper de referencia de las etiquetas (emisiones de carbono): https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft
- Librería TRL: https://github.com/huggingface/trl
