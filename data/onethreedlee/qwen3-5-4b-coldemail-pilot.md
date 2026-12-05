# onethreedlee/qwen3.5-4b-coldemail-pilot

## Resumen

`onethreedlee/qwen3.5-4b-coldemail-pilot` es un ajuste fino experimental del modelo multimodal Qwen3.5-4B, desarrollado por el usuario onethreedlee como proyecto de aprendizaje de extremo a extremo sobre fine-tuning con LoRA. El modelo está especializado en la redacción asistida de correos de contacto en frío (cold outreach) en inglés, partiendo de un contexto de remitente y destinatario aportado por el usuario. No es un modelo de propósito general: es una adaptación de nicho con un conjunto de entrenamiento mínimo de ocho correos privados aprobados por humanos.

Arquitectura y tamaño: hereda la arquitectura multimodal de Qwen3.5-4B con 4.659.865.088 parámetros totales (aproximadamente 4,66 mil millones). El ajuste se realizó con LoRA de rango 16 y posteriormente se fusionó en los pesos, por lo que el repositorio contiene un modelo completo en safetensors (9,3 GB). Aunque conserva la torre de visión del modelo base, la visión no fue evaluada ni utilizada en este experimento.

Relevancia: se trata de una distribución marcada explícitamente como experimental y destinada a permanecer privada, con resultados de evaluación muy limitados (cuatro destinatarios de confirmación, una única salida juzgada enviable sin cambios). Su interés es documental y metodológico —muestra un flujo completo de ajuste con Tinker y verificación en runtime independiente— más que práctico para producción. No debe emplearse para envío automático ni para verificación factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-4B |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor probó float16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revisión base `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y conserva su arquitectura multimodal completa, incluyendo el procesamiento de imagen y texto, si bien el experimento solo emplea la modalidad textual. Sobre esa base se aplicó un ajuste supervisado con LoRA de rango 16, learning rate 0,0002, semilla 42, batch size 2, tres épocas y 12 actualizaciones del optimizador, ejecutado con Tinker. Posteriormente el adaptador se fusionó en los pesos del modelo, generando la distribución final.

El conjunto de entrenamiento es extremadamente reducido: ocho correos de contacto privados aprobados por humanos, con sus correspondientes contextos de remitente y destinatario. En el segundo piloto se revisaron los metadatos de atribución de evidencia en cuatro entradas y se empleó un prompt más fuerte, manteniendo los mismos objetivos salvo una entidad HTML decodificada. No se distribuyen ni el dataset ni el prompt de contexto personal. La pérdida de entrenamiento bajó de 2,4094 a 0,4321, mientras que la pérdida de desarrollo heredada subió de 1,7347 a 1,8492, lo que sugiere sobreajuste al conjunto mínimo. La fusión se realizó con tinker-cookbook 0.5.7 y se verificó con Transformers 5.5.4 / PyTorch 2.14.1 sobre GPU de Apple en float16, sin llamadas de inferencia a Tinker.

## Capacidades

- Generación de texto en inglés orientada a la redacción de correos de contacto en frío, a partir de contexto de remitente y destinatario aportado en el prompt.
- Asistencia de borrador con revisión humana posterior; el autor la describe como ayuda de redacción, no como generación autónoma.
- Hereda la arquitectura multimodal de Qwen3.5-4B (procesamiento de imagen y texto), aunque la visión no fue evaluada ni entrenada en este experimento.
- Plantilla de chat original de Qwen3.5 con `enable_thinking=False` recomendado para este experimento (etiquetas think desactivadas).
- No se documenta soporte de tool calling, function calling, uso como agente, razonamiento multi-paso ni capacidades multilingües más allá del inglés.

## Casos de uso

- Borrador asistido de correos de contacto en frío: el modelo genera un primer borrador a partir del contexto de remitente y destinatario introducido en el prompt, que el usuario revisa y edita antes de enviar. Adecuado por su especialización en este formato concreto, aunque con calidad limitada según la propia evaluación del autor.
- Prototipado de flujos de fine-tuning con LoRA: sirve como ejemplo reproducible de un pipeline completo (entrenamiento con Tinker, fusión del adaptador, verificación en runtime con Transformers) para equipos que quieran montar su propio proceso.
- Estudio de sobreajuste con datasets mínimos: la divergencia entre pérdida de entrenamiento y de desarrollo lo convierte en un caso ilustrativo de los riesgos de ajustar con ocho ejemplos.
- Generación de variantes de un mismo correo para pruebas A/B internas: el modelo puede producir reformulaciones del borrador base, siempre con revisión humana y sin envío automático.
- Evaluación comparativa de adaptaciones LoRA frente al modelo base: útil en entornos de investigación para medir preferencia humana sobre salidas adaptadas frente a las originales.
- Docencia y formación en ajuste fino de modelos multimodales: el repositorio documenta hiperparámetros, revisiones y resultados de verificación, lo que facilita su uso como material didáctico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor únicamente reporta métricas internas de entrenamiento y una evaluación cualitativa muy reducida:

| Metrica | Valor |
|---|---|
| Pérdida de entrenamiento (inicio → fin) | 2,4094 → 0,4321 |
| Pérdida de desarrollo heredada (inicio → fin) | 1,7347 → 1,8492 |
| Preferencias en 4 destinatarios de confirmación | 2 preferencias, 1 empate, 1 juicio "no enviable" |
| Salidas adaptadas juzgadas enviables sin cambios | 1 |
| Throughput (muestra de 80 tokens, Apple GPU, float16) | 8,23 tokens/s |
| Throughput (borrador completo de 213 tokens) | 7,19 tokens/s; 35,86 s en total |

El propio autor advierte que estas tasas son observaciones de una sola ejecución con longitudes de prompt distintas y no constituyen un benchmark; tampoco se midió el uso de memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4,66 mil millones de parámetros, en float16 los pesos ocupan aproximadamente 9,3 GB, por lo que se necesita algo más de esa cifra para activaciones y caché KV.
- GPU recomendadas: el autor verificó la ejecución en GPU de Apple en float16; no se documentan pruebas en A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? Previsiblemente sí en tarjetas con 12-16 GB o más en float16, y con cuantización en tarjetas de 8 GB, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: Transformers (`AutoModelForImageTextToText` y `AutoTokenizer`) es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput: 7,19-8,23 tokens/s en GPU de Apple en float16 según las observaciones del autor; sin datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| onethreedlee/qwen3.5-4b-coldemail-pilot | 4,66 B | no disponible | apache-2.0 | Ajuste LoRA experimental sobre 8 correos; evaluación mínima |
| Qwen/Qwen3.5-4B (base) | ~4 B (no confirmado en la información) | no disponible | apache-2.0 (según atribución del autor) | Modelo generalista multimodal; sin especialización en correos |
| Alternativas especializadas en redacción de correos | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con otros modelos de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Conjunto de entrenamiento mínimo (ocho correos) y evaluación sobre solo cuatro destinatarios de confirmación; los resultados no constituyen una prueba independiente ni evidencia de superioridad general.
- Riesgo elevado de sobreajuste: la pérdida de desarrollo subió de 1,7347 a 1,8492 mientras la de entrenamiento caía a 0,4321.
- Riesgo de alucinación explícito: las salidas pueden inventar experiencias, familiaridad, afirmaciones de investigación o información de contacto.
- Puede ignorar instrucciones de firma y de petición; los hechos biográficos y del destinatario deben aportarse siempre en el prompt.
- Posible memorización de detalles privados del entrenamiento; la distribución inicial está pensada para permanecer privada.
- No debe usarse para envío automático ni para verificación factual.
- Solo inglés; no se documentan capacidades multilingües.
- La visión no fue evaluada pese a conservar la arquitectura multimodal.
- Licencia Apache 2.0, pero se debe conservar el LICENSE y cualquier NOTICE del modelo base antes de redistribuir.
- No se incluyen en el repositorio el dataset, el prompt de redacción específico del proyecto ni el sistema de recuperación de investigación privada.

## Enlaces

- Hugging Face: https://huggingface.co/onethreedlee/qwen3.5-4b-coldemail-pilot
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Tinker (plataforma de entrenamiento): https://thinkingmachines.ai/tinker/
- tinker-cookbook (repositorio de recetas): https://github.com/thinking-machines-lab/tinker-cookbook
