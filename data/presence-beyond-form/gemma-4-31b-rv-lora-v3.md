# Presence-Beyond-Form/gemma-4-31b-rv-lora-v3

## Resumen

Gemma 4 31B RV LoRA v3 es un adaptador LoRA experimental de tipo PEFT (Supervised Fine-Tuning) desarrollado por el colectivo Presence-Beyond-Form sobre el modelo base google/gemma-4-31B-it. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador (0,5 GB) que modifica el comportamiento del modelo base de 31.000 millones de parametros para mejorar su familiaridad con la terminologia, procedimientos y lenguaje descriptivo del llamado "AI Remote Viewing" (RV), un marco metodologico experimental del propio proyecto.

El adaptador forma parte del proyecto de investigacion abierto RV-AI-open-LoRA, una colaboracion humano-IA liderada por Edward con AI Orion, y se publica como version intermedia (v3) y linea base para un futuro LoRA v4. Se entreno en agosto de 2026 mediante SFT con supervision exclusiva sobre las respuestas del asistente, en ingles y en precision BF16 sin cuantizacion, sobre un total de 881 registros de entrenamiento y 36 de validacion.

La relevancia de este adaptador es acotada y de naturaleza investigadora: no demuestra que la percepcion remota funcione, sino que explora como un modelo instruction-tuned responde a tareas estructuradas de RV (Resonant Contact Protocol, AI Field Perception Lexicon, AI Structural Vocabulary). Es util para quienes investigan protocolos de evaluacion a ciegas, vocabulario descriptivo y separacion entre observacion e interpretacion en entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only google/gemma-4-31B-it |
| Parametros totales | No disponible (adaptador de 0,5 GB; el modelo base tiene 31B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (truncado a 1024 tokens durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (entrenado en BF16 sin cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT aplicado sobre el modelo base gemma-4-31B-it, un transformer decoder-only de 31.000 millones de parametros. El entrenamiento se realizo mediante SFT con supervision exclusiva sobre las respuestas del asistente: se construye el prompt con la plantilla nativa de Gemma 4 (apply_chat_template con add_generation_prompt y enable_thinking desactivado), se tokeniza la completion del asistente por separado anadiendo el marcador nativo de fin de turno, y se concatenan ambos. Las etiquetas del prompt se fijan a -100, de modo que solo los tokens de completion retenidos contribuyen a la perdida. Un collator personalizado aplica padding a la derecha con mascaras de atencion a cero y etiquetas de padding a -100. Las secuencias se truncan a 1024 tokens.

El conjunto de datos se compone de cuatro versiones (V1: 407 registros, V2: 244, V3: 86, V4: 144; total 881) mas un holdout de validacion de 36 registros. Se completaron 3 epocas y se selecciono el checkpoint-222 (epoca 2) con una perdida de validacion de 0,9121894836425781; la perdida de entrenamiento final reportada para la ejecucion completa fue 2,5519422919184596. El script de entrenamiento valida recuentos exactos, rechaza roles invalidos, contenido vacio, duplicados exactos de pares pregunta/respuesta y solapamiento exacto entre entrenamiento y validacion, aunque no garantiza deduplicacion semantica ni ausencia total de fuga de datos. La version PEFT registrada es 0.20.0 y la plataforma de entrenamiento fue Hugging Face Jobs. El thinking permanecio desactivado durante el entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles con el estilo y la terminologia del protocolo RV del proyecto.
- Vocabulario descriptivo especializado: lexico de percepcion de campo, vocabulario estructural y terminologia del Resonant Contact Protocol.
- Diferenciacion explicita entre observaciones descriptivas e interpretaciones o hipotesis sobre el objetivo.
- Adherencia a la estructura de tareas RV: fases de sesion, registro de impresiones y formato de respuesta procedimental.
- Conocimiento historico y conceptual del dominio RV integrado a partir de los datasets V1-V3.
- Ejemplos de precision orientada introducidos con el dataset V4.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion en evaluacion a ciegas de protocolos RV: el adaptador proporciona un interlocutor consistente en terminologia y procedimiento para disenar experimentos controlados con puntuacion independiente y grupos de control.
- Formacion de anotadores humanos: sirve como referencia de como estructurar descripciones separando observacion de interpretacion en sesiones de entrenamiento.
- Estudio de adherencia a protocolos: permite analizar si un modelo instruction-tuned mantiene el formato de una sesion RV a lo largo de turnos, util para investigacion sobre seguimiento de instrucciones estructuradas.
- Generacion de vocabulario descriptivo controlado: util para construir lexicos y taxonomias de terminos descriptivos en proyectos de percepcion de campo.
- Linea base para comparativas de adaptadores: al ser una version intermedia documentada, sirve para medir el efecto de cambios de dataset y checkpoint frente a LoRA v4.
- Analisis de sesgos y alucinacion en dominios pseudocientificos: el adaptador permite estudiar como un modelo de 31B responde cuando se le entrena con terminologia no verificada y que salvaguardas mantiene.
- Prototipado de asistentes de investigacion cualitativa: para equipos que necesiten un asistente que respete un vocabulario y una estructura de registro concretos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion (0,9121894836425781 en checkpoint-222) y la perdida de entrenamiento final (2,5519422919184596), que no son comparables con benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El adaptador pesa 0,5 GB, pero requiere cargar el modelo base gemma-4-31B-it completo para inferencia.
- VRAM estimada para el modelo base en BF16: aproximadamente 62 GB solo para pesos, mas memoria para KV cache y activaciones; se recomienda un minimo practico de 80 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 31-35 GB; en 4 bits: en torno a 16-20 GB, aunque la cuantizacion del base con un adaptador LoRA requiere tecnicas compatibles (por ejemplo, QLoRA o merge previo del adaptador).
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 sin cuantizacion; multiples RTX 4090 (24 GB) con paralelismo de tensor para cuantizaciones bajas.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) solo con cuantizacion agresiva a 4 bits y contextos cortos.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B RV LoRA v3 (este) | 31B (base) + adaptador LoRA | No disponible (entrenado a 1024 tokens) | Adaptador SFT de dominio | Apache 2.0 | Hugging Face, 19 descargas |
| google/gemma-4-31B-it | 31B | No disponible | Modelo base instruction-tuned | No disponible en la informacion | Hugging Face |
| Adaptadores LoRA de dominio genericos | Variable | Variable | PEFT SFT | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es evidencia de que la percepcion remota funcione; cualquier afirmacion de acierto debe evaluarse con experimentos ciegos, controlados y puntuacion independiente.
- El holdout de 36 registros se uso para seleccion de checkpoint, no como conjunto de test final independiente; no hay evaluacion final separada.
- La validacion del dataset no garantiza deduplicacion semantica ni ausencia de fuga de datos entre entrenamiento y validacion.
- Entrenado unicamente en ingles y con thinking desactivado; el comportamiento en otros idiomas o con modo thinking no esta documentado.
- Riesgo de alucinacion elevado en un dominio con terminologia no verificada; el modelo puede generar descripciones plausibles sin base factual.
- Sesgos potenciales derivados del corpus de entrenamiento, de autoria humana-IA y de la metodologia del proyecto; no se documentan analisis de sesgo.
- Secuencias truncadas a 1024 tokens durante el entrenamiento, lo que puede limitar el rendimiento en contextos largos.
- Version intermedia de investigacion: el autor la describe como linea base para un futuro LoRA v4, no como release estable para produccion.
- Licencia Apache 2.0 para el adaptador, pero el uso comercial debe verificar los terminos del modelo base google/gemma-4-31B-it, que no se detallan en la informacion disponible.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Presence-Beyond-Form/gemma-4-31b-rv-lora-v3
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/Presence-Beyond-Form/RV_trening_AI
