# white111122223333/3051-assignment3-final-20261211

## Resumen

El modelo `white111122223333/3051-assignment3-final-20261211` es un adaptador LoRA de rango 16 entrenado sobre el modelo base `meta-llama/Llama-2-7b-chat-hf`. Lo publica el usuario white111122223333 como entrega de un trabajo academico (Assignment 3) y no constituye un modelo de pesos completos, sino un conjunto de pesos delta que deben aplicarse sobre la base mediante `PeftModel.from_pretrained`. El objetivo declarado es ajustar el comportamiento de instruccion del Llama 2 7B Chat, supervisando unicamente los tokens de respuesta en pares instruccion-respuesta del dataset GAIR/lima.

El entrenamiento se realizo durante tres epocas sobre pares de LIMA auto-curados por el autor, en direccion instruccion a respuesta y en precision BF16 sobre la base "fresh", es decir, partiendo de los pesos originales de Llama 2 7B Chat sin fusionar. El repositorio ocupa aproximadamente 0,1 GB, coherente con un adaptador de rango bajo y no con un modelo de 7.000 millones de parametros.

La relevancia de esta publicacion es limitada: se trata de un experimento docente con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados ni model card detallada sobre hiperparametros, composicion exacta del dataset o evaluacion. Es util como referencia de como se estructura un adaptador PEFT sobre Llama 2, pero no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) con adaptador LoRA de rango 16 |
| Parametros totales | 7.000 millones en la base; el adaptador LoRA anade un numero no especificado de parametros entrenables (rango 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredada de Llama 2 7B Chat; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende de la base) |
| Idiomas soportados | no disponibles (la base Llama 2 esta entrenada mayoritariamente en ingles) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), requiere base en BF16 o cuantizada |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 2 7B Chat, un transformer decoder-only con atencion multi-cabeza, RoPE y normalizacion RMSNorm, de 7.000 millones de parametros y contexto de 4.096 tokens. La contribucion entrenada es un LoRA de rango 16 insertado en las proyecciones de la base, con los pesos originales congelados. El autor indica que parte de una base "fresh" en BF16, es decir, sin fusionar adaptadores previos.

El entrenamiento consistio en tres epocas sobre pares instruccion-respuesta derivados de GAIR/lima, un dataset de aproximadamente 1.000 ejemplos de alta calidad seleccionados manualmente. Solo se supervisan los tokens de respuesta, con la plantilla de prompt `<s>[INST] {instruction} [/INST]`. No se documentan en la model card hiperparametros como learning rate, batch size, warmup, ni si hubo RLHF, DPO o filtrado adicional. Tampoco se especifica el numero exacto de pares auto-curados ni el criterio de curacion.

## Capacidades

- Generacion de texto conversacional en formato instruccion-respuesta, heredada de Llama 2 7B Chat y ajustada con LIMA.
- Razonamiento basico y respuesta a instrucciones generales, limitado por el tamano de 7B y por el dataset de ajuste (unas 1.000 muestras).
- Generacion de codigo y matematicas elementales, como capacidades residuales de la base; no hay evaluacion especifica en este adaptador.
- Soporte de tool calling: no documentado ni verificado; Llama 2 7B Chat no incorpora function calling nativo.
- Soporte de agentes y razonamiento multi-paso: no documentado; el ajuste con LIMA no esta orientado a agentes.
- Capacidades multilingues: no documentadas; la base Llama 2 esta dominada por ingles y el dataset LIMA es mayoritariamente anglofono.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Prototipado academico de ajuste fino: sirve como ejemplo reproducible de como entrenar y publicar un adaptador LoRA de rango 16 sobre Llama 2 7B Chat, util para cursos y talleres de PEFT.
- Experimentos de alineacion con datos de alta calidad: permite estudiar el efecto de tres epocas sobre ~1.000 pares LIMA en el estilo de respuesta, comparando con la base sin ajustar.
- Base para iteraciones posteriores: al ser un adaptador pequeno (0,1 GB), se puede fusionar con la base y continuar el ajuste con datasets propios sin reentrenar desde cero.
- Evaluacion comparativa de adaptadores: util para medir deriva de estilo, verbosidad y seguimiento de instrucciones frente a Llama 2 7B Chat original en tareas controladas.
- Demostraciones docentes de carga PEFT: el flujo `PeftModel.from_pretrained` con la plantilla `<s>[INST]` es directamente reutilizable en cuadernos de ensenanza.
- Investigacion sobre sobreajuste en datasets pequenos: con tres epocas sobre ~1.000 ejemplos, es un caso de estudio de sobreajuste y perdida de generalidad, adecuado para analisis de robustez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona "cinco generaciones guardadas" como ejemplos descriptivos, sin metricas cuantitativas ni comparacion con la base.

## Requisitos de hardware

- VRAM estimada para inferencia con la base en BF16: aproximadamente 14-16 GB para los pesos de 7B mas overhead de activaciones y KV cache.
- VRAM estimada con cuantizacion de 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 5-6 GB, suficiente para GPUs de consumo.
- GPUs recomendadas: A100 40 GB, H100 80 GB o L40S para BF16 en produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para BF16 en una sola GPU; RTX 4060 Ti 16 GB o RTX 4070 12 GB con cuantizacion 4 bits.
- Cabe en GPU de consumo: si, con cuantizacion 4 u 8 bits; en BF16 requiere al menos 16 GB de VRAM.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM y TGI tras fusionar el adaptador con la base, llama.cpp/Ollama tras convertir a GGUF la base fusionada.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la cuantizacion y el backend. Como referencia cualitativa, Llama 2 7B en una RTX 4090 con 4 bits suele alcanzar decenas de tokens por segundo, pero no hay medicion publicada para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| white111122223333/3051-assignment3-final-20261211 | 7B (base) + LoRA r16 | 4.096 (heredado) | llama2 | Adaptador PEFT, 0 descargas | Sin benchmarks publicados |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4.096 | llama2 | Pesos completos, ampliamente usado | Base de referencia; sin ajuste LIMA |
| mistralai/Mistral-7B-Instruct-v0.2 | 7B | 32.768 | Apache 2.0 | Pesos completos | Contexto mayor y licencia permisiva |
| tiiuae/falcon-7b-instruct | 7B | 2.048 | Apache 2.0 | Pesos completos | Alternativa de licencia permisiva |

La comparacion directa con el adaptador es limitada porque este no es un modelo autonomo: su rendimiento depende de la base Llama 2 7B Chat y no se han publicado evaluaciones. Frente a Mistral 7B Instruct o Falcon 7B Instruct, la diferencia clave es la licencia (llama2 frente a Apache 2.0) y el contexto (4.096 frente a 32.768 en Mistral).

## Limitaciones y advertencias

- No es un modelo de pesos completos: requiere cargar `meta-llama/Llama-2-7b-chat-hf` y aplicar `PeftModel.from_pretrained`; no funciona de forma autonoma.
- Sin benchmarks ni evaluacion cuantitativa: no hay evidencia de mejora general sobre la base; las cinco generaciones de ejemplo son descriptivas y no concluyentes.
- Riesgo de sobreajuste: tres epocas sobre ~1.000 pares LIMA puede degradar la diversidad y la generalidad de las respuestas.
- Riesgo de alucinacion: heredado de Llama 2 7B Chat, especialmente en tareas factuales y de codigo.
- Sesgos conocidos: los de Llama 2 (genero, raza, religion, idioma) y los del dataset LIMA, que no esta documentado en detalle en esta ficha.
- Limitaciones de idioma: la base esta dominada por ingles; el castellano puede degradarse y no hay evaluacion multilingue.
- Restricciones de licencia: la licencia llama2 impone condiciones de uso comercial (umbral de 700 millones de usuarios mensuales, atribucion, restricciones de uso aceptable). Ademas, el autor indica que los datos heredan los terminos especificos de las fuentes de LIMA y, en su defecto, CC BY-NC-SA, lo que puede impedir el uso comercial del adaptador.
- Sin soporte documentado de tool calling, agentes ni contexto extendido.
- Repositorio con cero descargas y sin mantenimiento conocido: no hay garantia de actualizaciones ni de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/white111122223333/3051-assignment3-final-20261211
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Dataset GAIR/lima: https://huggingface.co/datasets/GAIR/lima
- Libreria PEFT: https://github.com/huggingface/peft
- Licencia Llama 2: https://ai.meta.com/llama/license/
