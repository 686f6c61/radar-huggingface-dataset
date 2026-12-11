# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic-GGUF

## Resumen

Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic, un derivado del Mistral Small 3.2 24B Instruct de Mistral AI publicado en junio de 2025. El autor, richardyoung, ha aplicado tecnicas de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) y ha generado cuantizaciones con imatrix para su uso con llama.cpp y Ollama. El modelo resultante es una variante sin censura ("uncensored") orientada a investigacion sobre alineamiento y seguridad.

La relevancia de esta ficha reside en que documenta un caso de modelo derivado con licencia Apache 2.0 pero con acceso restringido en Hugging Face, lo que anade una capa de friccion practica. El modelo base Mistral Small 3.2 incorpora vision (un encoder de imagenes sobre el transformer de texto) y una ventana de contexto de 128.000 tokens, aunque en esta variante GGUF la informacion disponible no detalla si la torre de vision se preserva o se elimina durante la cuantizacion.

Con 23.572.403.200 parametros (23,57 mil millones) y un tamano de repositorio de 75,5 GB, el modelo esta pensado para despliegue local en GPU de consumo alta o estaciones de trabajo con multiples GPU. La licencia Apache 2.0 del modelo base permite uso comercial, pero la naturaleza "abliterated" y la ausencia de evaluaciones de seguridad publicadas en la informacion disponible son factores criticos a considerar antes de un despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Mistral Small 3.2, con torre de vision en el modelo base; no confirmado en la variante GGUF) |
| Parametros totales | 23.572.403.200 (23,57 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Mistral Small 3.2 declara 128.000 tokens) |
| Tipos de cuantizacion | GGUF con imatrix (variantes Q2 a Q8 y posiblemente F16, segun convencion del autor; no se detalla la lista exacta) |
| Idiomas soportados | Ingles (segun la model card); el modelo base declara multilingue pero esta ficha no lo confirma |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo base es Mistral Small 3.2 24B Instruct (2506), un transformer decoder-only denso de 23,57 mil millones de parametros entrenado por Mistral AI. Mistral Small 3.2 incorpora un encoder de vision para entrada de imagenes y esta disenado para tareas de instruccion con contexto largo. Sobre esa base, el autor richardyoung aplico una tecnica de abliteration (eliminacion de la direccion de rechazo en las activaciones residuales) para producir la variante "heretic", que elimina los mecanismos de rechazo aprendidos durante el alineamiento. El sufijo "SOM" en el nombre no se explica en la informacion disponible.

La cuantizacion se realizo con imatrix (importance matrix), una tecnica que calibra los pesos de cuantizacion usando un dataset de calibracion para minimizar la perdida de calidad en precisiones bajas. No se dispone de informacion sobre el dataset de calibracion empleado, el numero de tokens de entrenamiento del modelo base ni los detalles del proceso de abliteration (capas afectadas, magnitud de la proyeccion). Tampoco se confirma si la torre de vision del modelo base se conserva tras la conversion a GGUF, lo cual es relevante porque llama.cpp ha ido incorporando soporte multimodal de forma progresiva pero no todas las variantes lo preservan.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones heredadas del modelo base Mistral Small 3.2 Instruct.
- Generacion de codigo y matematicas (capacidad del modelo base, no verificada en esta variante).
- Posible soporte de vision si la torre multimodal se preserva en el GGUF (no confirmado).
- Tool calling y function calling: el modelo base lo soporta; esta variante no documenta si lo mantiene tras la abliteration.
- Modo "uncensored": responde a peticiones que el modelo base rechazaria, por diseno de la abliteration.
- Capacidades multilingues: no confirmadas en esta variante; la model card solo declara ingles.
- No se documentan capacidades de agente, razonamiento multi-paso explicito ni modo thinking.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration altera las respuestas ante prompts sensibles, comparando con el modelo base original en experimentos controlados.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion y clasificadores de contenido frente a un modelo que no rechaza peticiones por defecto.
- Despliegue local en estaciones de trabajo: al estar en GGUF, se ejecuta con llama.cpp u Ollama en GPUs de consumo alta (por ejemplo, RTX 4090 con cuantizaciones Q4), sin depender de APIs externas.
- Generacion de texto creativo sin restricciones editoriales: escritura de ficcion o guiones donde el autor necesita evitar rechazos del modelo por tematicas adultas o controvertidas, asumiendo la responsabilidad editorial.
- Prototipado de asistentes conversacionales en ingles: con 23,57 B de parametros y contexto potencialmente largo, sirve para probar flujos multi-turno antes de pasar a un modelo en produccion.
- Red teaming interno: equipo de seguridad que necesita un modelo "permisivo" para generar casos adversarios y entrenar defensas en sus propios sistemas.
- Experimentos de cuantizacion: comparar la calidad de distintas variantes imatrix GGUF frente al modelo en precision completa para estudiar el impacto de la cuantizacion en un modelo abliterated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, y tampoco se aportan mediciones de perplejidad tras la cuantizacion o la abliteration.

## Requisitos de hardware

- VRAM estimada: en Q4_K_M, aproximadamente 14-16 GB; en Q5_K_M, 17-19 GB; en Q8_0, 25-27 GB; en F16, unos 47 GB. Estimaciones basadas en el numero de parametros y la sobrecarga habitual de llama.cpp, no confirmadas por el autor.
- GPU recomendadas: RTX 4090 (24 GB) para Q4 y Q5; A100 40 GB o H100 para Q8 y F16; configuracion multi-GPU para precision completa.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y GPUs con 16 GB o mas usando cuantizaciones Q4. En GPUs de 12 GB requeriria cuantizaciones muy agresivas (Q2/Q3) con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con la API de OpenAI mediante llama.cpp server. vLLM y TGI no consumen GGUF de forma nativa, por lo que requeririan el modelo en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic-GGUF (este) | 23,57 B | No disponible (base: 128k) | Apache 2.0 | GGUF | Abliterated, acceso restringido, solo ingles declarado |
| Mistral Small 3.2 24B Instruct (original) | 23,57 B | 128.000 tokens | Apache 2.0 | Safetensors | Alineado, con vision, multilingue, acceso abierto |
| Mistral Small 3.1 24B Instruct | 23,57 B | 128.000 tokens | Apache 2.0 | Safetensors, GGUF de terceros | Predecesor directo, sin vision |
| Gemma 3 27B Instruct | 27 B | 128.000 tokens | Gemma license | Safetensors, GGUF | Alternativa densa con vision, licencia no Apache |

La comparacion directa con el modelo base es la mas informativa: este GGUF hereda el tamano y la licencia, pero pierde la garantia de alineamiento y no documenta la preservacion de vision ni del multilingue. Frente a Gemma 3 27B, la licencia Apache 2.0 es una ventaja clara para uso comercial, aunque la falta de benchmarks en esta variante impide comparar calidad.

## Limitaciones y advertencias

- La abliteration elimina los rechazos por diseno: el modelo puede generar contenido danino, ilegal o sexual sin filtro, lo que exige moderacion externa en cualquier despliegue publico.
- No hay evaluaciones de seguridad publicadas: se desconoce el impacto real de la abliteration en la calidad general, la coherencia y la tendencia a la alucinacion.
- Sesgos conocidos del modelo base (Mistral Small 3.2) no documentados en esta variante; la abliteration no elimina sesgos sociales, solo direcciones de rechazo.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones, no se puede cuantificar; en un modelo de 23,57 B es esperable un comportamiento similar al base, pero no verificado.
- Idioma: la model card solo declara ingles; el multilingue del modelo base no esta confirmado tras la conversion.
- Contexto: no se documenta la longitud efectiva en el GGUF; aunque el base soporte 128k, la cuantizacion y el backend pueden reducirla.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que complica la automatizacion de descargas en pipelines.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado por un modelo sin alineamiento.
- Vision: no confirmada en el GGUF; si se necesita multimodalidad, conviene verificar antes de disenar el sistema.
- Fecha de creacion futura (2026-11-11) en los metadatos: inconsistencia que sugiere revisar la procedencia y el estado del repositorio antes de confiar en el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic-GGUF
- Modelo base (safetensors): https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic
- Mistral Small 3.2 original: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
