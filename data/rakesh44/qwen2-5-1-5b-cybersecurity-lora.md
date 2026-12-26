# Rakesh44/Qwen2.5-1.5B-Cybersecurity-LoRA

## Resumen

Qwen2.5-1.5B-Cybersecurity-LoRA es un adaptador LoRA publicado por el usuario Rakesh44 sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su objetivo es responder preguntas en ingles sobre controles de seguridad defensivos definidos en NIST SP 800-53 Revision 5 (version 5.2.0). El adaptador no contiene pesos del modelo base: se carga sobre Qwen con la libreria PEFT y ocupa 0,1 GB en el repositorio de Hugging Face.

El entrenamiento se realizo con 1.187 pares pregunta-respuesta construidos a partir de titulos, identificadores y guias de controles NIST, con formato de plantilla de chat de Qwen. Se trata de un ajuste muy acotado: el modelo aprende a recuperar y reformular controles concretos, y sus propios datos de evaluacion muestran que la perdida de validacion baja de 2,7842 a 2,3173 nats por token tras dos epocas.

Su relevancia es limitada pero clara: no existe un benchmark independiente de cumplimiento ni de ciberseguridad asociado, y el autor advierte explicitamente de que el texto generado debe verificarse contra la fuente NIST. Es un ejemplo de adaptador especializado de bajo coste (18,4 millones de parametros entrenables, una sola RTX 6000 Ada) util para prototipado, no para uso en produccion sin validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-1.5B-Instruct, transformer decoder-only |
| Parametros totales | Adaptador: 18.464.768 parametros entrenables; base Qwen2.5-1.5B-Instruct: 1.500 millones (aproximado, no detallado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible; la inferencia documentada usa BF16 en CUDA |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-1.5B-Instruct con revision fijada 989aa7980e4cf806f80c7fef2b1adb7bc71aa306. Se configura con rank 16, alpha 32, dropout 0,05 y se aplica a las proyecciones de atencion y MLP. El entrenamiento emplea 1 récord de 1.187 pares de preguntas y respuestas sobre controles NIST SP 800-53 Rev. 5 (5.2.0), filtrados para eliminar controles retirados, marcadores sin resolver, respuestas duplicadas y secuencias largas; las mejoras relacionadas se mantienen junto a su control padre. El formateo usa la plantilla de chat de Qwen y la perdida excluye prompts y padding.

Se entreno durante dos epocas con batch size 8, AdamW y tasa de aprendizaje maxima de 0,0001 sobre una RTX 6000 Ada en BF16. La perdida de validacion (entropia cruzada en nats por token de respuesta, incluyendo el marcador de fin) pasa de 2,7842 en el modelo sin modificar a 2,3325 en la epoca 1 y 2,3173 en la epoca 2, valor que se mantiene al recargar el checkpoint. Los 120 ejemplos de validacion se usaron para seleccionar checkpoint. Segun la ficha del autor, esta metrica mide la capacidad de predecir la redaccion de referencia, no la exactitud factual.

## Capacidades

- Generacion de texto en ingles centrada en controles de seguridad NIST SP 800-53 Rev. 5 (5.2.0): identificadores, titulos, declaraciones y guias.
- Respuestas mas directas que el modelo base en las tres comprobaciones de generacion codiciosa reportadas por el autor.
- Soporte del formato de chat de Qwen (plantilla de chat del modelo base).
- Capacidad de razonamiento, codigo o matematicas: no evaluada ni documentada en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no; solo ingles.
- Vision o audio: no.

## Casos de uso

- Consulta rapida sobre controles NIST en un asistente interno: el adaptador responde preguntas concretas como "Explica Least Privilege bajo AC-6" usando la plantilla de chat de Qwen, aunque la respuesta debe contrastarse con el texto oficial antes de citarla.
- Prototipo de asistente de cumplimiento para equipos de seguridad: servir de primera capa de triaje que identifica el identificador de control probable y la familia correspondiente, con revision humana posterior.
- Generacion de borradores de documentacion de cumplimiento: redactar descripciones iniciales de controles que el equipo adapta y verifica, ahorrando tiempo de redaccion repetitiva.
- Formacion y simulacion de auditores: generar preguntas y explicaciones sobre controles para material de entrenamiento interno, siempre con validacion contra NIST.
- Clasificacion y enrutado de consultas: en un pipeline de atencion interna, usar el adaptador para mapear una pregunta a un identificador de control y derivarla al equipo responsable.
- Evaluacion de calidad de adaptadores LoRA: como ejemplo reproducible de entrenamiento PEFT de bajo coste (18,4 M de parametros entrenables, un solo GPU), util como linea base en experimentos propios.
- Demostracion educativa de ajuste por parametros eficiente: mostrar el ciclo completo de datos, entrenamiento PEFT e inferencia con transformers y peft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta la evolucion de la perdida de validacion:

| Checkpoint | Perdida de validacion (nats/token) |
|---|---:|
| Qwen sin modificar | 2,7842 |
| Epoca 1 | 2,3325 |
| Epoca 2 | 2,3173 |
| Epoca 2 recargada | 2,3173 |

El autor señala que no existe un benchmark independiente de cumplimiento ni de ciberseguridad. Las tres comprobaciones de generacion codiciosa describen comportamiento cualitativo: el adaptador respondio con mas directamente; en AC-2 cubrio creacion y terminacion de cuentas, en CP-2(1) se centro en la coordinacion entre organizaciones y en PM-6 omitio el monitoreo y reporte de medidas de desempeño de seguridad y privacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; con pesos en BF16 el modelo base de 1,5 B parametros suele requerir del orden de 3 a 4 GB de VRAM mas la sobrecarga de activaciones y KV cache, mas el pequeño tamaño del adaptador (0,1 GB). Cifra estimada, no publicada por el autor.
- GPU recomendadas: el autor documenta inferencia en una GPU CUDA con BF16; para entrenamiento uso una RTX 6000 Ada. No se especifican modelos concretos adicionales.
- Cabe en GPU de consumo: si, en tarjetas consumer con al menos unos 4 GB de VRAM en BF16 (estimacion), o menos si se cuantiza el modelo base, aunque no hay datos publicados.
- Opciones de despliegue: transformers 4.57.3 + peft 0.18.0 + PyTorch 2.8 con carga del base y del adaptador; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el ejemplo de inferencia usa generacion codiciosa con max_new_tokens=160.
- El codigo de ejemplo fuerza CUDA y BF16, por lo que la inferencia documentada asume GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rakesh44/Qwen2.5-1.5B-Cybersecurity-LoRA | Adaptador 18,4 M sobre base 1,5 B | No disponible | Solo perdida de validacion 2,3173 nats/token | Apache 2.0 | Hugging Face, PEFT |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5 B | No disponible | Perdida de validacion 2,7842 en esta tarea | Apache 2.0 | Hugging Face |
| Otros adaptadores de dominio sobre Qwen2.5 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la informacion proporcionada otros adaptadores o modelos comparables con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un adaptador de dominio acotado, los sesgos heredados de Qwen2.5-1.5B-Instruct permanecen y solo se desplazan ligeramente.
- Riesgo de alucinacion: alto en contenido normativo. El autor demuestra omisiones de contenido en PM-6 y recomienda verificar contra NIST antes de usar cualquier respuesta.
- No existe benchmark independiente de cumplimiento ni de ciberseguridad; la perdida de validacion solo mide ajuste a la redaccion de referencia.
- Limitacion de idioma: solo ingles; no hay soporte multilingue documentado.
- Alcance limitado: cubre NIST SP 800-53 Rev. 5 (5.2.0), no otras normativas ni controles retirados (fueron excluidos del dataset).
- Caveat para produccion: no usar como fuente de cumplimiento sin revision humana y contrastado; el autor lo declara explicitamente.
- El modelo base debe cargarse con la revision exacta 989aa7980e4cf806f80c7fef2b1adb7bc71aa306 para reproducir el comportamiento documentado.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta; no hay evidencia de uso comunitario ni de validacion externa.
- El codigo de inferencia del autor requiere CUDA y BF16; otros entornos no estan cubiertos.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Rakesh44/Qwen2.5-1.5B-Cybersecurity-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Controles NIST SP 800-53 Rev. 5 (descargas): https://csrc.nist.gov/projects/risk-management/sp800-53-controls/downloads
