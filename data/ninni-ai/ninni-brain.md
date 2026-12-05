# ninni-ai/NINNI-BRAIN

## Resumen

NINNI-BRAIN es un modelo de generacion de texto publicado en Hugging Face por el usuario ninni-ai bajo el identificador `ninni-ai/NINNI-BRAIN`. El repositorio contiene pesos en formato safetensors compatibles con la libreria transformers y esta etiquetado con la arquitectura qwen2, lo que indica que deriva de la familia Qwen2 de Alibaba. El modelo cuenta con 1.543.714.304 parametros totales (aproximadamente 1,54 mil millones) y un tamano de repositorio de 3,1 GB, coherente con pesos en precision de 16 bits.

La relevancia de este modelo es limitada en el momento de su publicacion: registra cero descargas y cero likes, y su model card es la plantilla autogenerada por Hugging Face sin ningun dato completado por el autor. No se especifican licencia, idiomas, datos de entrenamiento, procedimiento de ajuste ni resultados de evaluacion. Se desconoce si se trata de un fine-tuning, un modelo base reempaquetado o un entrenamiento desde cero.

A efectos practicos, cualquier evaluacion seria del modelo requiere inspeccion directa de los pesos y de la configuracion del repositorio, ya que la documentacion disponible no permite verificar sus capacidades reales. Esta ficha refleja exclusivamente lo que puede confirmarse a partir de los metadatos publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia qwen2 (segun tag del repositorio) |
| Parametros totales | 1.543.714.304 (1,54 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Etiquetas adicionales | conversational, text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

La unica informacion fiable sobre la arquitectura es la etiqueta `qwen2` del repositorio, que apunta a un transformer decoder-only con las convenciones de Qwen2 (atención causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios). El recuento exacto de parametros (1.543.714.304) es compatible con un modelo de aproximadamente 1,5B, una escala intermedia entre Qwen2-1.5B y otros modelos pequenos de la familia. No obstante, no se confirma si los pesos corresponden a un checkpoint oficial de Qwen2 renombrado, a un fine-tuning sobre el mismo o a un entrenamiento propio con esa arquitectura.

No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO o SFT, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card no aporta ningun dato y el autor no ha publicado hiperparametros, regimen de precision ni infraestructura de computo.

## Capacidades

- Generacion de texto autoregresiva, segun el pipeline declarado (`text-generation`).
- Etiqueta `conversational`, que sugiere un ajuste orientado a dialogo, aunque no se documenta el formato de chat ni las plantillas de turnos.
- Compatibilidad declarada con text-generation-inference y con endpoints de Hugging Face (`endpoints_compatible`).
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se confirma capacidad multilingue ni se enumeran idiomas.
- No se confirma vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Prototipado rapido de chatbots: al ser un modelo de ~1,5B con etiqueta conversational, puede desplegarse en una sola GPU para validar flujos de dialogo antes de invertir en modelos mayores, siempre verificando primero la plantilla de chat real.
- Generacion de texto en local para pruebas de integracion: su tamano permite cargarlo con transformers en entornos de desarrollo sin infraestructura dedicada, util para tests de pipelines de inferencia.
- Experimentacion academica con fine-tuning: 1,54B parametros es un tamano manejable para LoRA o QLoRA en una GPU consumer, lo que permite usarlo como base de experimentos si se confirma su procedencia.
- Despliegue en entornos con restricciones de memoria: los 3,1 GB de pesos en safetensors caben en GPUs de 8 GB en fp16 y en menos con cuantizacion posterior a la conversion.
- Evaluacion comparativa de checkpoints Qwen2: util para contrastar el comportamiento de variantes de la familia en tareas de generacion libre.
- Servicio de generacion de texto de baja latencia en edge o servidores modestos, si el rendimiento medido tras la inspeccion directa resulta aceptable.

Ninguno de estos casos debe darse por validado sin antes comprobar la configuracion del repositorio, la plantilla de chat y el comportamiento real del modelo, dado que la documentacion es inexistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos; con cache KV y overhead de runtime, entre 4 y 6 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1,6 GB para pesos; en 4 bits, alrededor de 0,8 GB (requiere convertir los safetensors a un formato cuantizado, ya que el repo no incluye GGUF).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4 o A100 para mayor throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 8 GB o mas en fp16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (declarado), vLLM y llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NINNI-BRAIN | 1,54B | no disponible | no disponible | Hugging Face, sin descargas |
| Qwen2-1.5B | 1,54B | 32.768 tokens (oficial) | Apache 2.0 (oficial) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B | 1,54B | 32.768 tokens (oficial) | Apache 2.0 (oficial) | Hugging Face, ampliamente usado |
| SmolLM2-1.7B | 1,7B | 8.192 tokens (oficial) | Apache 2.0 (oficial) | Hugging Face |

La comparacion con Qwen2-1.5B es la mas directa por coincidencia de arquitectura y recuento de parametros, pero no puede confirmarse que NINNI-BRAIN sea identico o derivado de ese checkpoint. El rendimiento relativo no puede evaluarse sin benchmarks.

## Limitaciones y advertencias

- Documentacion inexistente: la model card es la plantilla autogenerada y no aporta ningun dato verificable.
- Licencia no especificada: no puede asumirse uso comercial permitido; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Procedencia incierta: se desconoce si los pesos derivan de Qwen2 oficial, de un fine-tuning o de un entrenamiento propio, lo que impide evaluar riesgos de contaminacion de datos o de cumplimiento de licencias upstream.
- Sin datos de sesgos, alucinacion ni evaluacion de seguridad.
- Idiomas no declarados: no puede garantizarse un comportamiento correcto en castellano ni en ningun otro idioma.
- Contexto desconocido: no debe asumirse la ventana de 32.768 tokens de Qwen2 sin verificar la configuracion del repositorio.
- Cero adopcion (0 descargas, 0 likes): sin validacion por parte de la comunidad, mayor riesgo de pesos corruptos o mal etiquetados.
- Sin formato GGUF publicado: el despliegue en llama.cpp u Ollama requiere conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ninni-ai/NINNI-BRAIN
- Perfil del autor: https://huggingface.co/ninni-ai
- Paper de referencia citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Documentacion de transformers: https://huggingface.co/docs/transformers
- Documentacion de text-generation-inference: https://huggingface.co/docs/text-generation-inference
