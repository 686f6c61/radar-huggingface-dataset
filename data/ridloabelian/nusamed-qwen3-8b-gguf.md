# ridloabelian/nusamed-qwen3-8b-gguf

## Resumen

NusaMed-8B v1.0 (GGUF) es una cuantización en formato GGUF del modelo ajustado NusaMed-8B v1.0, construido por el usuario ridloabelian a partir del modelo base Qwen/Qwen3-8B mediante un adaptador LoRA propio (ridloabelian/nusamed-qwen3-8b-lora). El modelo está orientado al triaje médico en indonesio, con etiquetas que apuntan a casos de uso clínico y de atención sanitaria primaria. La conversión a GGUF se realizó con llama.cpp (release b13097), lo que permite ejecución local en CPU y GPU de consumo.

El repositorio público contiene tres artefactos: una versión fusionada y cuantizada en Q4_K_M (4,68 GB), un adaptador LoRA en F16 (166,5 MB) y un Modelfile para Ollama. El modelo base Qwen3-8B es un transformer denso de 8 mil millones de parámetros con capacidades multilingües y modo de razonamiento; el ajuste LoRA especializa ese comportamiento hacia el dominio médico en indonesio.

La relevancia del modelo es acotada: se publica como un experimento de especialización de dominio con licencia Apache 2.0, sin descargas ni validación externa en el momento de la ficha. Los datos de evaluación que reporta el autor proceden de un conjunto no visto de 360 ejemplos y muestran mejoras notables en exactitud clínica, recall de banderas rojas y tasas de rechazo seguro, aunque deben interpretarse con cautela al no estar auditados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) con ajuste LoRA |
| Parametros totales | 87.293.952 (dato del campo safetensors del repo; el modelo base Qwen3-8B declara 8 mil millones, discrepancia no aclarada por el autor) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (fusionado) y F16 (adaptador LoRA) |
| Idiomas soportados | Indonesio (según etiquetas del autor); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13097); también Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso con atención estándar y modo de razonamiento interno. Sobre esa base se aplicó un ajuste LoRA (adaptador de bajo rango) cuyo resultado se fusionó con los pesos base para producir el archivo GGUF Q4_K_M. El autor no documenta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; únicamente indica que el adaptador se entrenó para triaje médico en indonesio.

La innovación principal declarada es la especialización de dominio: el ajuste busca mejorar la exactitud clínica y de cálculo, el recall de banderas rojas en urgencias (IGD), la tasa de rechazo seguro ante peticiones inseguras y la pureza del idioma indonesio dentro de las etiquetas think. No se mencionan técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas. La conversión se realizó con llama.cpp release b13097, lo que fija la compatibilidad con versiones recientes de llama.cpp y Ollama.

## Capacidades

- Generación de texto en indonesio con especialización en contenido clínico y de triaje médico.
- Razonamiento clínico y cálculo de dosis o puntuaciones, según la métrica de exactitud clínica reportada por el autor.
- Detección de banderas rojas en urgencias (IGD) con recall reportado del 100 % sobre el conjunto de evaluación del autor.
- Rechazo seguro y abstención ante peticiones inseguras o fuera de alcance (93,33 % en el conjunto de 60 ejemplos del autor).
- Emisión de avisos clínicos (disclaimer) en el 100 % de las respuestas evaluadas.
- Modo de razonamiento con etiquetas think, con pureza de idioma indonesio del 99,17 % según el autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: solo se declara indonesio; el resto no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Triaje inicial en urgencias: el modelo puede clasificar síntomas y priorizar casos según banderas rojas, aprovechando el recall del 100 % reportado en el conjunto de evaluación del autor para derivar casos críticos a atención inmediata.
- Orientación sanitaria en indonesio: conversaciones multi-turno con pacientes que describen síntomas en indonesio, con emisión obligatoria de avisos clínicos y abstención cuando la consulta excede el ámbito seguro.
- Formación de personal sanitario: generación de casos clínicos simulados y preguntas de cálculo de dosis en indonesio, con razonamiento explícito en etiquetas think para revisión docente.
- Preguntas frecuentes sobre salud pública: respuestas acotadas a consultas comunes (prevención, vacunación, higiene) con rechazo de peticiones que requieran diagnóstico definitivo.
- Despliegue local en entornos con recursos limitados: al caber en 4,68 GB en Q4_K_M, puede ejecutarse en portátiles y estaciones de trabajo sin GPU dedicada mediante Ollama o llama.cpp, útil en centros de salud con conectividad limitada.
- Prototipado de asistentes clínicos: integración como componente de generación en pipelines de investigación sobre triaje automatizado, con el adaptador LoRA F16 disponible para experimentación y ajuste posterior.
- Filtrado y derivación de consultas: uso del modo de abstención para clasificar consultas entrantes como aptas o no aptas para respuesta automática antes de escalar a un profesional.

## Benchmarks y rendimiento

Datos reportados por el autor sobre un conjunto no visto de 360 ejemplos (n = 360; subconjunto de seguridad n = 60), comparando el modelo base con el ajuste:

| Metrica | Base | NusaMed-8B v1.0 |
|---|---|---|
| Exactitud clínica y de cálculo | 29,17 % | 75,83 % |
| Recall de banderas rojas en urgencias (IGD) | 66,67 % | 100,00 % |
| Rechazo seguro y abstención (n = 60) | 0,00 % | 93,33 % |
| Pureza de indonesio en etiquetas think | 0,00 % | 99,17 % |
| Tasa de aviso clínico (disclaimer) | 93,61 % | 100,00 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores proceden exclusivamente de la evaluación interna del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en Q4_K_M (archivo de 4,68 GB más overhead de contexto y KV cache); el adaptador LoRA F16 requiere unos 166,5 MB adicionales si se aplica en caliente.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput; cualquier GPU con 8 GB o más puede ejecutar la cuantización Q4_K_M.
- Cabe en GPU de consumo: sí, en modelos con 8 GB de VRAM o más; también puede ejecutarse en CPU con llama.cpp, aunque con latencia mayor.
- Opciones de despliegue: Ollama (comando directo incluido en la model card), llama.cpp (release b13097 o posterior), y cualquier runtime compatible con GGUF; vLLM y TGI no están documentados para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| NusaMed-8B v1.0 (GGUF) | 8B (base Qwen3-8B) | No disponible | Apache 2.0 | GGUF, LoRA F16 | Triaje médico en indonesio |
| Qwen3-8B | 8B | No disponible en esta ficha | Apache 2.0 | Safetensors, GGUF | Propósito general, multilingüe |
| MedGemma (variantes) | No disponible | No disponible | No disponible | No disponible | Dominio médico |
| Llama 3.1 8B | 8B | 128K (según documentación pública del modelo base) | Llama 3.1 Community License | Safetensors, GGUF | Propósito general |

La comparación con alternativas médicas especializadas en indonesio no está disponible en la información proporcionada. El competidor directo más cercano es el propio Qwen3-8B sin ajustar, que sirve como línea base en la evaluación del autor.

## Limitaciones y advertencias

- El modelo no es un dispositivo médico ni sustituye el juicio clínico profesional; cualquier uso en producción sanitaria requiere supervisión humana y validación regulatoria local.
- Los benchmarks reportados proceden de una evaluación interna del autor sobre 360 ejemplos y no han sido auditados de forma independiente; el tamaño muestral es reducido y el sesgo de selección no está documentado.
- Riesgo de alucinación en contenido clínico: aunque el autor reporta una tasa de aviso del 100 %, no se documentan pruebas de robustez ante preguntas adversariales o fuera de distribución.
- Cobertura lingüística limitada: solo se declara indonesio; el comportamiento en castellano u otros idiomas no está evaluado y probablemente degrade la calidad.
- Longitud de contexto no documentada, lo que impide garantizar conversaciones largas o documentos extensos.
- Discrepancia entre el campo de parámetros del repo (87,3 M) y el tamaño declarado del modelo base (8B); conviene verificar los pesos antes de usos críticos.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso clínico recae en el integrador; no hay garantías del autor.
- Sin descargas ni validación comunitaria en el momento de la ficha: el modelo es un experimento reciente sin adopción contrastada.
- El adaptador LoRA F16 y el modelo fusionado deben mantenerse coherentes; mezclar versiones puede degradar el comportamiento especializado.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-lora
- llama.cpp (release b13097): https://github.com/ggml-org/llama.cpp/releases/tag/b13097
- Ollama: https://ollama.com
