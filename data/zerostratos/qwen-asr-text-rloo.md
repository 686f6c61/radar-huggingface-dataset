# zerostratos/qwen-asr-text-rloo

## Resumen

Qwen3-ASR text-reward RLOO es un checkpoint independiente en BF16 derivado de zerostratos/qwen-asr-gemma, un modelo de reconocimiento y traduccion automatica del habla. Lo desarrolla el usuario zerostratos y su proposito concreto es la traduccion de habla en indonesio y tailandes hacia vietnamita. Se trata de un ajuste fino mediante RLOO (REINFORCE Leave-One-Out) en el que la recompensa no proviene de un reward model generativo, sino de la similitud coseno entre embeddings de las traducciones generadas y una referencia en vietnamita producida por Hy-MT2, calculada con EmbeddingGemma 2.

El modelo parte de la arquitectura Qwen3-ASR (etiquetada como qwen3_asr en Hugging Face) y cuenta con 782.426.112 parametros en formato safetensors, con un repositorio de 1,6 GB. El adaptador de rango 16 se entreno durante 4.335 actualizaciones sobre 17.340 clips de GigaSpeech2, con ocho rollouts por clip, y posteriormente se fusiono en el checkpoint base en la revision 9e43e9934a70b84b88fe7dccf4a7e820e8c17038.

Su relevancia es acotada pero ilustrativa: documenta un pipeline de RL con recompensa basada en embeddings para traduccion de habla en un par de idiomas de bajos recursos (indonesio/tailandes a vietnamita), un escenario poco cubierto por los modelos ASR multilingues comerciales. El autor indica explicitamente que las puntuaciones de traduccion en conjuntos de validacion aun no se han medido, por lo que no existe evidencia publicada de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (qwen3_asr), ajuste fino con RLOO sobre adaptador de rango 16 fusionado |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | indonesio (id), tailandes (th), vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base zerostratos/qwen-asr-gemma, que combina un encoder de audio con un decoder de la familia Qwen3 orientado a ASR y traduccion del habla. Sobre ese modelo se entreno un adaptador LoRA de rango 16 durante 4.335 pasos de actualizacion, con ocho rollouts por muestra, sobre 17.340 clips de audio de GigaSpeech2 en indonesio y tailandes. El objetivo de entrenamiento es RLOO, una variante de REINFORCE con estimador leave-one-out de la linea base que reduce la varianza del gradiente de politica.

La innovacion destacable es el diseno de la recompensa: en lugar de un reward model entrenado especificamente, se utiliza la similitud coseno entre los embeddings de EmbeddingGemma 2 de la traduccion generada y de una referencia en vietnamita producida por Hy-MT2. Este esquema permite optimizar calidad de traduccion sin anotaciones humanas, pero introduce dependencia directa de la calidad del sistema de traduccion de referencia y del espacio de embeddings empleado. El adaptador resultante se fusiono en el checkpoint base en la revision indicada, generando un modelo standalone en BF16. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas adicionales de SFT o DPO.

## Capacidades

- Reconocimiento automatico del habla en indonesio y tailandes.
- Traduccion de habla (speech translation) de indonesio y tailandes a vietnamita, que es la tarea objetivo del ajuste con RLOO.
- Procesamiento de audio como entrada, con salida de texto en vietnamita.
- Entrenamiento con multiples rollouts por clip, lo que sugiere soporte de generacion estocastica durante la optimizacion; no se documenta decodificacion especulativa ni modos de razonamiento explicitos.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a los tres idiomas declarados (id, th, vi); no se documenta cobertura adicional.
- Capacidades de vision o audio generativo mas alla de la transcripcion y traduccion: no disponible.

## Casos de uso

- Subtitulado y traduccion de contenido audiovisual indonesio y tailandes a vietnamita: el modelo recibe el audio y genera directamente la traduccion, lo que permite construir pipelines de localizacion para plataformas de video sin pasar por una etapa separada de ASR y traduccion de texto.
- Atencion al cliente en centros de contacto regionales: transcripcion y traduccion de llamadas en indonesio o tailandes hacia vietnamita para agentes que trabajan en ese idioma, siempre que se valide la calidad con evaluacion propia dado que no hay metricas publicadas.
- Investigacion en RL para traduccion del habla: el checkpoint sirve como referencia reproducible de un pipeline RLOO con recompensa basada en embeddings (EmbeddingGemma 2) y traduccion de referencia via Hy-MT2, util para experimentos sobre diseno de recompensas.
- Generacion de datos de entrenamiento: las traducciones del modelo pueden emplearse como pseudoetiquetas para aumentar corpus paralelos id-vi y th-vi, con filtrado por similitud de embeddings.
- Analisis de contenido en redes sociales y medios: procesamiento de audio en indonesio y tailandes para monitorizacion de menciones y traduccion a vietnamita en herramientas de escucha social.
- Prototipado de asistentes de voz multilingues en el sudeste asiatico: el modelo cubre un par de idiomas poco atendido por los sistemas comerciales, adecuado para pruebas de concepto antes de invertir en modelos propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las puntuaciones de traduccion en conjuntos de validacion (held-out) aun no se han medido.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,6 GB solo para pesos, mas memoria para el encoder de audio, activaciones y cache; en la practica se recomienda un minimo de 4-6 GB de VRAM, aunque este dato no esta confirmado en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) deberia poder alojar el modelo en BF16; para mayor throughput, A100 o H100.
- Cabe en GPU consumer: si, dado el tamano de 782 millones de parametros.
- Opciones de despliegue: no se documentan en la informacion disponible; al ser un modelo de audio con arquitectura qwen3_asr, la integracion depende del soporte de dicha arquitectura en frameworks como transformers o vLLM. No se confirma compatibilidad con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zerostratos/qwen-asr-text-rloo | 782 M | no disponible | id, th, vi | no disponible | Hugging Face |
| zerostratos/qwen-asr-gemma (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Whisper large-v3 | 1.550 M | 30 s de audio | multilingue (sin traduccion a vi desde id/th) | MIT | Abierto |
| SeamlessM4T v2 | 2.300 M | no disponible | multilingue con traduccion de habla | CC BY-NC 4.0 | Abierto (no comercial) |

La comparacion con Whisper large-v3 es aproximada: Whisper transcribe y traduce a ingles, pero no ofrece traduccion directa de indonesio o tailandes a vietnamita como tarea nativa. SeamlessM4T v2 cubre traduccion de habla multilingue, pero su licencia no comercial limita el uso en produccion. No se dispone de datos de rendimiento del modelo evaluado para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- No hay resultados de evaluacion publicados: el autor declara que las puntuaciones en held-out aun no se han medido, por lo que la calidad real del modelo es desconocida.
- Dependencia de la recompensa: el entrenamiento optimiza similitud coseno con traducciones de Hy-MT2, lo que puede favorecer salidas que se parecen a ese sistema y no necesariamente traducciones mas fieles al audio original.
- Cobertura limitada a tres idiomas (id, th, vi); no se documenta comportamiento fuera de ese conjunto.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar los terminos antes de cualquier despliegue en produccion.
- Riesgo de alucinacion y de traducciones plausibles pero incorrectas, especialmente en audio con ruido, acentos no vistos o vocabulario tecnico, dado que no hay validacion publicada.
- Sesgos desconocidos: no se documenta composicion demografica de GigaSpeech2 ni analisis de sesgo.
- Sin soporte documentado de tool calling, agentes ni modos de razonamiento, lo que limita su uso en pipelines complejos.
- El checkpoint es un ajuste de investigacion de un unico autor con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerostratos/qwen-asr-text-rloo
- Modelo base: https://huggingface.co/zerostratos/qwen-asr-gemma
- Dataset GigaSpeech2: no disponible en la informacion proporcionada
- EmbeddingGemma 2: no disponible en la informacion proporcionada
- Hy-MT2: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
