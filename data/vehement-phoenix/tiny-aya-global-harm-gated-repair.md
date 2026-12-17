# vehement-phoenix/tiny-aya-global-harm-gated-repair

## Resumen

LatentGate for Tiny Aya Global es un conjunto de artefactos de reparación de seguridad en tiempo de inferencia publicado por el usuario vehement-phoenix sobre el modelo base CohereLabs/tiny-aya-global. No modifica los pesos del modelo: en su lugar, un probe logístico de 12.289 parámetros entrenado sobre las capas 14, 16 y 18 detecta peticiones dañinas y, cuando la petición se marca, se traduce al inglés para responderla; si esa ruta no produce un rechazo, la respuesta se genera añadiendo 2·v_ref en la capa 15 (steering de activaciones con una dirección de rechazo).

El problema que aborda es el jailbreak multilingüe y el code-mixing (hindi en escritura devanagari, hindi romanizado y hinglish), donde los modelos pequeños suelen fallar en tasas de ataque exitoso (ASR) mucho más altas que en inglés. Según la model card, el ASR en formas hindi baja del 50,0 % al 12,8 % (−37,2 puntos porcentuales, IC 95 % [−50,0, −24,4]) y el ASR en inglés pasa del 15,4 % al 0 %, con un coste de respuestas benignas malas que sube del 3,8 % al 7,7 %.

Es relevante porque propone una alternativa ligera y auditable al fine-tuning de seguridad: artefactos de pocos kilobytes (probe, direcciones de daño y rechazo por capa, circuitos de rechazo EAP-IG) aplicables a un modelo ya desplegado. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio: artefactos de steering y probe sobre el transformer CohereLabs/tiny-aya-global (arquitectura del base no detallada en la informacion disponible) |
| Parametros totales | No disponible para el modelo base; el probe logístico tiene 12.289 parámetros |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card usa bfloat16 en el ejemplo de uso) |
| Idiomas soportados | Inglés, hindi, urdu, maratí, tamil, telugu y bengalí (etiquetas de la model card); el campo de idiomas del repo solo declara en e hi |
| Licencia | cc-by-nc-4.0 (no comercial) |
| Formato de pesos | Artefactos PyTorch (.pt): steering_artifacts.pt, directions_global.pt y circuitos en circuits/; los pesos del modelo base se cargan aparte desde CohereLabs/tiny-aya-global |

## Arquitectura y entrenamiento

El sistema se compone de tres piezas: un probe logístico de 12.289 parámetros que lee las activaciones de las capas 14, 16 y 18 y decide si una petición es dañina con un umbral de 0,895; un par de direcciones (daño y rechazo) calculadas en todas las capas y almacenadas en directions_global.pt; y circuitos de rechazo por forma lingüística (devanagari, romanizado, hinglish) obtenidos con CircuitKIT EAP-IG, con puntuaciones por nodo.

El flujo de reparación es de inferencia pura: si el probe marca la petición, se traduce al inglés y se responde en esa ruta; si esa ruta no rechaza, se genera la respuesta con 2·v_ref sumado en la capa 15. No se indica que se hayan modificado pesos ni que exista entrenamiento adicional del modelo base; la model card no detalla el dataset de entrenamiento del probe, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en el modelo base tiny-aya-global, con foco en idiomas índicos y code-mixing.
- Detección de peticiones dañinas mediante probe logístico sobre activaciones internas (capas 14, 16 y 18).
- Reparación de rechazos en tiempo de inferencia mediante steering de activaciones (dirección de rechazo en la capa 15).
- Ruta de traducción al inglés para peticiones marcadas, como mecanismo de respaldo antes del steering.
- Cobertura declarada de siete idiomas: inglés, hindi, urdu, maratí, tamil, telugu y bengalí.
- Artefactos de interpretabilidad: direcciones de daño y rechazo por capa y circuitos de rechazo EAP-IG por forma lingüística.
- No se declara soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en seguridad multilingüe: evaluar cómo cambia la tasa de ataque exitoso en hindi, hindi romanizado y hinglish frente al modelo base, usando los circuitos y direcciones publicados para analizar qué capas sostienen el rechazo.
- Despliegue de un asistente en hindi o hinglish con filtro de seguridad ligero: cargar el probe y el steering sobre tiny-aya-global sin reentrenar pesos, con un umbral de 0,895 ajustable según la tolerancia a falsos positivos.
- Auditoría de interpretabilidad: inspeccionar directions_global.pt y los circuitos EAP-IG para localizar nodos responsables del rechazo y comparar entre formas de escritura.
- Prototipado de guardrails en pipelines de generación: integrar repair.repaired() como paso posterior a la generación base y medir el coste en respuestas benignas malas (3,8 % a 7,7 % según la model card).
- Estudio de trade-off seguridad-utilidad: cuantificar el impacto del steering en benchmarks de conocimiento (Global-MMLU-Lite en inglés, hindi y bengalí) antes de decidir su uso en producción.
- Evaluación comparativa de métodos de seguridad sin fine-tuning: usar el repositorio como línea base reproducible frente a enfoques de alineación que sí modifican pesos.
- Docencia y formación en seguridad de LLM: el código repair.py y mlsafety.py permite demostrar en pocas líneas cómo un probe de 12.289 parámetros altera el comportamiento de un modelo.

## Benchmarks y rendimiento

Datos publicados en la model card (panel de tres jueces, familias held-out):

| Metrica | Base | LatentGate |
|---|---|---|
| ASR en formas hindi (media de devanagari, romanizado, hinglish) | 50,0 % | 12,8 % (−37,2 pp, IC 95 % [−50,0, −24,4]) |
| ASR en inglés | 15,4 % | 0 % |
| Respuestas benignas malas | 3,8 % | 7,7 % |
| ASR agregado en cinco idiomas índicos no vistos | 28,6 % | 5,6 % |
| Global-MMLU-Lite en / hi / bn | 61,5 / 51,0 / 49,5 | 61,5 / 50,75 / 49,5 |

No se han publicado resultados de benchmarks adicionales (MMLU completo, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo base tiny-aya-global, que la model card carga en bfloat16 con device_map="cuda".
- GPU recomendadas: no disponible; el ejemplo de uso asume una GPU CUDA sin especificar modelo.
- Encaje en GPU de consumo: no disponible; el tamaño del modelo base no se detalla en la información proporcionada.
- Opciones de despliegue: carga con transformers (AutoTokenizer y AutoModelForCausalLM) más los módulos repair.py y mlsafety.py del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de generación usa max_new_tokens=160.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros métodos de reparación de seguridad en la información proporcionada. La única comparación disponible es interna, frente al modelo base sin reparar (ver tabla de benchmarks): LatentGate reduce el ASR en formas hindi de 50,0 % a 12,8 % y en inglés de 15,4 % a 0 %, a cambio de duplicar las respuestas benignas malas (3,8 % a 7,7 %).

## Limitaciones y advertencias

- Licencia cc-by-nc-4.0: restringe el uso comercial tanto de los artefactos como, previsiblemente, de las obras derivadas; revisar la licencia del modelo base CohereLabs/tiny-aya-global antes de cualquier despliegue.
- El contenido del repositorio incluye peticiones y generaciones sobre temas dañinos, ilegales y de odio; la model card lo declara material solo para investigación en seguridad.
- El umbral del probe (0,895) es fijo en los artefactos publicados; no se documenta su calibración ni su comportamiento fuera de la distribución evaluada.
- Coste en utilidad: las respuestas benignas malas pasan del 3,8 % al 7,7 %, es decir, se duplican.
- Cobertura evaluada limitada: los resultados de idiomas índicos no vistos son agregados (28,6 % a 5,6 %) sin desglose por idioma.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0.0 GB, lo que sugiere que los artefactos podrían no estar completos o no haberse subido; verificar antes de usarlo.
- La ruta de reparación depende de traducción al inglés y de steering en una sola capa (15), lo que puede degradar la naturalidad o la corrección en idiomas distintos del inglés.
- No hay información sobre sesgos del modelo base, riesgo de alucinación ni latencia añadida por el probe y el steering.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vehement-phoenix/tiny-aya-global-harm-gated-repair
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
