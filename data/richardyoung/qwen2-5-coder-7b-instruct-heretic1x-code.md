# richardyoung/Qwen2.5-Coder-7B-Instruct-heretic1x-code

## Resumen

Qwen2.5-Coder-7B-Instruct-heretic1x-code es un ajuste fino del modelo Qwen2.5-Coder-7B-Instruct de Alibaba, publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "abliterated" o "decensored" generada con la metodologia Heretic 1.x, cuyo objetivo es eliminar o atenuar los mecanismos de rechazo y las capas de alineacion de seguridad del modelo original, manteniendo en la medida de lo posible sus capacidades de generacion de codigo y texto.

El modelo conserva la arquitectura transformer decoder-only del Qwen2.5-Coder-7B-Instruct, con 7.615.616.512 parametros totales y una ventana de contexto de 32.768 tokens (la del modelo base). Su relevancia es fundamentalmente de investigacion: permite estudiar el comportamiento de modelos sin alineacion de seguridad, analizar sesgos residuales y comparar respuestas antes y despues de la ablacion. No es un modelo recomendado para despliegues en produccion orientados al publico general.

La ficha se elabora a partir de la informacion disponible en la model card de Hugging Face; los datos no publicados se indican explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), ajuste fino del Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | No disponible en la model card; compatible con cuantizacion estandar (GGUF, AWQ, GPTQ) por su arquitectura Qwen2 |
| Idiomas soportados | Ingles (segun la model card); el modelo base soporta multiples lenguajes de programacion |
| Licencia | Apache 2.0 (etiqueta de la model card); acceso restringido (gated) en Hugging Face |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso de la familia Qwen2.5, con 7.615 millones de parametros, atencion por grupos de consultas (GQA) y RoPE para codificacion posicional. El modelo base fue entrenado por Alibaba con un corpus masivo de codigo y texto, seguido de ajuste supervisado y optimizacion por preferencias para instrucciones y generacion de codigo.

Sobre esa base, richardyoung aplica la metodologia Heretic 1.x, una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones. El proceso identifica direcciones asociadas a comportamientos de negativa y las elimina o atenua mediante edicion de pesos, sin reentrenamiento completo. La model card no especifica el numero de tokens de ajuste, la composicion del dataset de ablacion ni si se aplico DPO o RLHF posterior; estos datos se consideran no disponibles. La innovacion tecnica destacable es precisamente el caracter abliterated del modelo, que reduce las respuestas de rechazo a costa de posibles degradaciones en coherencia y seguridad.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion (heredado del modelo base Qwen2.5-Coder).
- Razonamiento sobre codigo: explicacion, depuracion, refactorizacion y generacion de pruebas.
- Conversacion multi-turno con contexto de hasta 32.768 tokens.
- Soporte de instrucciones y formato chat de Qwen2.5.
- Respuestas menos restrictivas ante solicitudes que el modelo original rechazaria (comportamiento abliterated).
- Capacidades multilingues limitadas al ingles segun la model card, aunque el modelo base maneja varios idiomas.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la model card; el modelo base Qwen2.5-Coder-Instruct si soporta function calling, pero no hay confirmacion de que se preserve tras la ablacion.

## Casos de uso

- Investigacion sobre alineacion y seguridad: comparar respuestas del modelo original y de la variante abliterated para estudiar que comportamientos se eliminan y cuales persisten, en entornos controlados de laboratorio.
- Analisis de sesgos y robustez: evaluar como la ablacion afecta a la calidad del codigo generado y a la coherencia en tareas de programacion.
- Generacion de codigo en entornos internos de investigacion: usar el modelo para prototipado y generacion de fragmentos de codigo donde no se requiera filtrado de seguridad.
- Depuracion y explicacion de codigo: aprovechar el contexto de 32.768 tokens para analizar archivos completos y proponer correcciones.
- Experimentos de red teaming: generar respuestas potencialmente inseguras para entrenar clasificadores de seguridad o evaluar filtros.
- Fine-tuning posterior: servir como base para experimentos que requieran un modelo de codigo sin capas de rechazo, por ejemplo en estudios de destilacion o edicion de conocimiento.
- Educacion e investigacion academica: analizar el efecto de la ablacion en modelos de codigo de 7B dentro de trabajos sobre interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base u otras variantes abliterated.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 15,2 GB solo para pesos (7.615 millones de parametros), mas overhead de activaciones y cache KV; se recomienda 24 GB o mas para contexto largo.
- Cuantizacion en 8 bits: alrededor de 8 GB de VRAM; en 4 bits: alrededor de 4-5 GB, apta para GPUs de consumo.
- GPUs recomendadas: A100 40/80 GB, H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantizacion 8 bits; RTX 3060 12 GB o superior para 4 bits.
- Cabe en GPU de consumo: si, en cuantizacion 4 u 8 bits en tarjetas con 8-12 GB o mas.
- Opciones de despliegue: transformers, vLLM, TGI (text-generation-inference, etiqueta endpoints_compatible), llama.cpp/Ollama mediante conversion a GGUF, y AWQ/GPTQ para cuantizacion.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-heretic1x-code | 7,6B | 32.768 | Apache 2.0 (gated) | Hugging Face, acceso restringido | Variante abliterated de investigacion |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6B | 32.768 | Apache 2.0 | Hugging Face, abierto | Modelo original alineado, con filtros de seguridad |
| DeepSeek-Coder-6.7B-Instruct | 6,7B | 16.384 | DeepSeek License | Hugging Face | Alternativa de codigo con contexto menor |
| CodeLlama-7B-Instruct | 6,7B | 16.384 | Llama 2 Community License | Hugging Face | Modelo de codigo de Meta con restricciones de uso comercial |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de mecanismos de rechazo puede producir respuestas inseguras, ofensivas o daninas; no es apto para aplicaciones orientadas al publico general sin filtros adicionales.
- Riesgo de alucinacion: como todo modelo de 7B, puede generar codigo incorrecto o APIs inexistentes; requiere validacion humana y pruebas automatizadas.
- Degradacion potencial: la ablacion puede reducir la coherencia y la calidad en tareas complejas frente al modelo base; no hay benchmarks publicados que lo cuantifiquen.
- Idiomas: la model card declara solo ingles; el soporte multilingue del modelo base puede verse afectado.
- Licencia: aunque la etiqueta indica Apache 2.0, el acceso esta restringido (gated) y el uso comercial debe evaluarse con cautela dado el caracter decensored del modelo y las condiciones del modelo base.
- Sin soporte documentado de tool calling ni function calling tras la ablacion; verificar antes de integrarlo en pipelines de agentes.
- Fecha de creacion y actualizacion en 2026 segun los metadatos; verificar la vigencia de la model card antes de usarlo en produccion.
- No usar en entornos donde se requiera cumplimiento normativo de seguridad de contenido sin una capa de moderacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-Coder-7B-Instruct-heretic1x-code
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Referencia paper citada en tags (arxiv:2612.06691): https://arxiv.org/abs/2612.06691
- Repositorio de transformers: https://github.com/huggingface/transformers
- Documentacion de TGI: https://huggingface.co/docs/text-generation-inference
