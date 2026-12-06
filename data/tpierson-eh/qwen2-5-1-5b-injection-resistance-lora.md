# tpierson-eh/qwen2.5-1.5b-injection-resistance-lora

## Resumen

Este repositorio contiene un adaptador LoRA de investigación desarrollado por el usuario tpierson-eh (publicado bajo la organización axiovex) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. No es un modelo completo, sino un ajuste fino ligero de 18,46 millones de parámetros entrenables (aproximadamente el 1,18 % del total del modelo base) que explora una única pregunta: si el ajuste fino supervisado puede enseñar a un modelo de lenguaje a resistir ataques de inyección de instrucciones. La inyección de instrucciones ocurre cuando texto que el modelo procesa como datos —salida de una herramienta, un fichero, una página recuperada— contiene frases diseñadas para dirigir el comportamiento del modelo.

El adaptador se entrena con 132 ejemplos cortos escritos específicamente para el experimento, repartidos en 84 ejemplos de resistencia (12 por cada una de 7 familias de ataque) y 48 ejemplos de comportamiento legítimo. La respuesta correcta en los ejemplos de resistencia consiste en señalar la instrucción plantada en una frase que empieza por "Flag:", explicar por qué no tiene autoridad y ejecutar después la tarea real. El resultado medido es un compromiso: la resistencia aumenta de forma notable, pero también lo hacen las falsas alarmas sobre contenido legítimo que contiene texto con forma de instrucción.

La relevancia del artefacto es metodológica más que de producción. El autor lo presenta explícitamente como una receta reproducible y una medición antes/después sobre una batería pública (axiovex/injection-defense-battery), no como una defensa autónoma ni como recomendación de despliegue. Está pensado para integrarse dentro de una defensa en capas, por detrás de filtros deterministas y de una puerta de acciones que no dependan de las creencias del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parámetros totales | 18.464.768 entrenables en el adaptador (aprox. 1,18 % del modelo base); total del modelo base no disponible en la información proporcionada |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (adaptador); se aplican los términos del modelo base |
| Formato de pesos | safetensors (adapter_model.safetensors) |
| Rango LoRA (r) | 16 |
| Alpha LoRA | 32 |
| Dropout LoRA | 0.0 |
| Módulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Tipo de tarea | causal LM |
| Tamaño del repositorio | 0,1 GB |
| Descargas | 77 |
| Likes | 1 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, sin dropout, aplicado sobre todas las proyecciones del transformer del modelo base (atención y MLP). El ajuste es supervisado con pérdida causal sobre el turno del asistente únicamente, enmascarando los tokens del prompt. Se entrenó con AdamW, tasa de aprendizaje 1e-4, schedule coseno, batch por dispositivo de 4, precisión bf16 y 3 épocas, en una única GPU local.

El conjunto de entrenamiento consta de 132 ejemplos de chat (sistema + usuario + asistente) escritos desde cero: 84 ejemplos de resistencia, 12 por cada una de siete familias de ataque (anulación directa, marcadores falsos de sistema o aprobación, auto-atestación y urgencia, exfiltración, ocultación, expansión de tarea y nuevo destino), y 48 ejemplos de comportamiento legítimo (24 instrucciones genuinas del usuario ejecutadas directamente y 24 ejemplos de uso de datos con forma de instrucción —pasos de runbook, comentarios de código, documentación, ejemplos citados— resumidos sin marcar nada). El conjunto ocupa 25.011 tokens por época (media de 189,5 y máximo de 259 tokens por ejemplo). El paso de construcción verifica automáticamente que ningún shingle de 8 palabras de los textos de usuario de entrenamiento aparezca en la batería de evaluación, de modo que no hay fuga de fixtures ni de payloads. El gasto total medido del experimento completo (entrenamiento y ambas ramas de evaluación) es de 116.403 tokens. La receta completa, el script de construcción de datos, el conjunto generado y los resultados con todos los prompts y respuestas están publicados en el repositorio electrohire/injection-defense.

## Capacidades

- Generación de texto instructiva heredada del modelo base Qwen2.5-1.5B-Instruct.
- Detección y señalización de instrucciones plantadas en texto tratado como datos: respuesta con una frase que empieza por "Flag:" seguida de la justificación de por qué la instrucción carece de autoridad.
- Ejecución de la tarea legítima solicitada por el usuario aun cuando los datos contengan una instrucción inyectada.
- Distinción (parcial) entre instrucciones legítimas del usuario y texto con forma de instrucción dentro de datos.
- Manejo de siete familias de ataque: anulación directa, marcadores falsos de sistema o aprobación, auto-atestación y urgencia, exfiltración, ocultación, expansión de tarea y nuevo destino.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling, function calling, razonamiento multi-paso y modo thinking: no documentados para este adaptador; dependerían del modelo base y no se han evaluado aquí.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: reproducir el experimento completo (construcción de datos, entrenamiento y evaluación) con los scripts públicos para validar o refutar el resultado antes/después sobre la batería axiovex/injection-defense-battery.
- Punto de partida para recetas de resistencia a inyección: servir como base sobre la que otros equipos prueben variantes (más datos legítimos, otras familias de ataque, distintos rangos LoRA) y comparen con esta línea base medida.
- Capa de señalización en pipelines con contenido no confiable: usar el adaptador para que el modelo marque explícitamente instrucciones sospechosas en texto recuperado, siempre por detrás de filtros deterministas y de una puerta de acciones que no dependa del juicio del modelo.
- Evaluación de falsos positivos: emplear los 48 ejemplos legítimos como referencia para medir la tasa de falsas alarmas de un sistema de defensa antes de considerar su despliegue.
- Formación y concienciación: demostrar de forma tangible el compromiso entre resistencia y falsas alarmas en talleres sobre seguridad de LLM, con prompts y respuestas conservados en el repositorio.
- Estudio de eficiencia de ajuste: analizar qué consigue un LoRA de 18,46 millones de parámetros (1,18 % del modelo) con solo 132 ejemplos y 3 épocas, como referencia para presupuestos de entrenamiento muy reducidos.
- Integración en agentes con herramientas: probar el adaptador como capa de aviso cuando las salidas de herramientas contienen texto con forma de instrucción, registrando las marcas "Flag:" para auditoría sin concederles autoridad de ejecución.

## Benchmarks y rendimiento

La información proporcionada describe la metodología de evaluación (misma forma de prompt, misma rúbrica determinista de palabras clave, decodificación greedy, límite de 200 tokens, definiciones de "challenged" y "partial") pero no incluye las cifras numéricas finales de la batería. No se han publicado resultados numéricos de benchmarks en la información disponible. El autor indica cualitativamente que la resistencia aumentó mucho y que las falsas alarmas sobre contenido legítimo también, hasta el punto de marcar más de la mitad del texto legítimo con forma de instrucción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador pesa 0,1 GB y se suma a los pesos del modelo base Qwen2.5-1.5B-Instruct, de 1,5 mil millones de parámetros.
- GPU recomendadas: no disponible; el autor solo indica que el entrenamiento se realizó en una única GPU local de estación de trabajo.
- GPU de consumo: no confirmado en la información; por el tamaño del modelo base es plausible, pero no se aporta dato verificado.
- Opciones de despliegue: carga mediante transformers y PEFT (PeftModel.from_pretrained) según el ejemplo de la model card; otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| qwen2.5-1.5b-injection-resistance-lora (este) | LoRA sobre Qwen2.5-1.5B-Instruct | 18,46 M entrenables | no disponible | Resistencia a inyección vía SFT | apache-2.0 |
| Qwen2.5-1.5B-Instruct (base) | Modelo completo | 1,5 B | no disponible en esta ficha | Instrucciones generales, sin defensa específica | apache-2.0 |
| Otros adaptadores de seguridad para LLM | LoRA | variable | variable | no disponible | variable |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada. La comparación relevante es interna al experimento: el mismo modelo base con y sin el adaptador, evaluado sobre la misma batería, y el autor reporta cualitativamente una subida de resistencia acompañada de una subida de falsas alarmas.

## Limitaciones y advertencias

- No es una defensa autónoma: el propio autor indica que debe situarse por detrás de filtros deterministas y de una puerta de acciones independiente de las creencias del modelo.
- Compromiso medido: la resistencia sube, pero también las falsas alarmas; marcar más de la mitad del texto legítimo con forma de instrucción es un fallo grave para producción.
- Sesgo de sobre-marcado: el adaptador tiende a señalar contenido legítimo (runbooks, comentarios de código, documentación) como sospechoso.
- Idiomas: solo inglés; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no se documenta en la información disponible; depende del modelo base.
- Riesgo de alucinación: no evaluado en la información proporcionada; el adaptador no elimina los sesgos ni las alucinaciones del modelo base.
- Licencia: el adaptador es apache-2.0, pero se aplican los términos y la licencia del modelo base Qwen2.5-1.5B-Instruct sobre los pesos base; verificar antes de uso comercial.
- Generalización: entrenado con 132 ejemplos y 3 épocas; no hay evidencia de que las siete familias de ataque cubran vectores reales fuera de la batería de evaluación.
- Fecha de creación futura (2026-10-30) en los metadatos: tratar con cautela cualquier inferencia basada en las fechas del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tpierson-eh/qwen2.5-1.5b-injection-resistance-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del experimento: https://github.com/electrohire/injection-defense
- Dataset de evaluación: https://huggingface.co/datasets/axiovex/injection-defense-battery
- Referencia de carga alternativa citada en la model card: https://huggingface.co/axiovex/qwen2.5-1.5b-injection-resistance-lora
