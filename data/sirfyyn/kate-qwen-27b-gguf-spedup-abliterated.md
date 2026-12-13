# sirfyyn/Kate-Qwen-27B-GGUF-SpedUp-Abliterated

## Resumen

Kate - Qwen 27B - GGUF - SpedUp - Abliterated es una cuantización GGUF de 4 bits (IQ4_XS) del modelo ukisai/Swift-1.5-Qwen3.8-27b, publicada por el usuario sirfyyn. El autor parte de su propia cuantización previa (Katy) y le elimina la dirección de rechazo de los pesos, de modo que el modelo deja de negarse a peticiones que el original rechazaba por motivos de seguridad. Está pensado para ejecutarse en local con llama.cpp como agente doméstico persistente sobre una única GPU de 32 GB.

El modelo tiene 27.320.697.856 parámetros y se distribuye como cuantización IQ4_XS de 15,48 GB, acompañada de una cabeza de borrador DSpine para decodificación especulativa y de un codificador visual en BF16 (mmproj) que habilita entrada de imágenes. La versión v2 del archivo aplica un proceso de "sanado" (healing) bloque a bloque de la cuantización contra el BF16 original, con el objetivo de reducir la divergencia KL sin cambiar tipos de tensor ni velocidad.

Su relevancia es doble: por un lado demuestra una técnica de corrección post-cuantización (ajuste de escalas fp16 y redondeo AdaRound por bloque) dentro del propio formato GGUF; por otro, es un ejemplo de modelo "abliterated" sin alineamiento de seguridad, lo que exige cautela en cualquier despliegue orientado a usuarios finales. La licencia es swift-open-license-1.0, derivada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen 3.8), con torre visual multimodal; cuantizado para llama.cpp |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (principal); DSpine draft head en Q4_K_M; mmproj en BF16 |
| Idiomas soportados | no disponibles (la model card menciona tag "german", sin lista oficial) |
| Licencia | swift-open-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es ukisai/Swift-1.5-Qwen3.8-27b, un transformer denso de unos 27.300 millones de parámetros. Kate no reentrena el modelo: parte de la cuantización IQ4_XS de sirfyyn (Katy) y aplica dos transformaciones. La primera es una eliminación de la dirección de rechazo en los pesos (abliteration), que suprime el comportamiento de negativa aprendido en el alineamiento. La segunda, introducida en la v2, es un "healing" de la cuantización: para cada uno de los 64 bloques del decodificador se comparan las salidas del bloque cuantizado y del BF16 sobre 393.216 tokens de texto público de calibración (192 secuencias de 2.048 tokens) y se minimiza el error cuadrático medio normalizado entre ambas. Solo se ajustan la escala fp16 de superbloque (como d₀·exp(θ)) y, por cada código de 4 bits, si redondea al vecino inferior o superior de la rejilla (AdaRound con elección suave que se endurece a 0/1). No hay logits, ni modelo profesor adicional, ni retropropagación de extremo a extremo.

El autor reporta que la v2 reduce la divergencia KL en texto reservado un 4,0 %, mejora en 5 de 8 tipos de texto y no empeora en ninguno, manteniendo tamaño, tipos de tensor y clase de velocidad. La decodificación especulativa se apoya en una cabeza DSpine de bloque 16 (tencent/Qwen3.8-27B-DSpine-b16, Apache-2.0, redistribuida sin cambios en Q4_K_M por aj9o9), lo que explica velocidades muy por encima del límite teórico de ancho de banda de memoria (unas 50 tok/s).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y tareas de agente con múltiples pasos (el autor lo usa como agente doméstico permanente).
- Entrada de imágenes (image-text-to-text) mediante el codificador mmproj en BF16, activado con el flag `-mm`.
- Decodificación especulativa con la cabeza DSpine incluida, para acelerar la inferencia en llama.cpp.
- Comportamiento sin rechazo (abliterated): responde a peticiones que el modelo original rechazaba.
- Soporte multilingüe: no disponible de forma detallada; la model card etiqueta "german".
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Agente local de automatización del sistema: el modelo se ejecuta de forma continua en una GPU de 32 GB y gestiona tareas de administración de la propia máquina, que es exactamente el escenario para el que el autor lo construyó y para el que eliminó la dirección de rechazo.
- Asistente conversacional sin filtros de contenido: útil en entornos de investigación sobre alineamiento y comportamiento de modelos abliterated, donde se necesita comparar respuestas con y sin dirección de rechazo.
- Procesamiento de documentos con imágenes: gracias al codificador visual (mmproj) y a la tarea image-text-to-text, puede responder preguntas sobre capturas, formularios o diagramas; el autor reporta entre 85,8 % y 87,0 % de acierto en 900 preguntas de imagen públicas.
- Inferencia de altas prestaciones en una sola tarjeta: con la cabeza DSpine y decodificación especulativa alcanza 174,0 tok/s en tareas de agente con FLE Link 0.1.21 sobre 32 GB, adecuado para pipelines interactivos con latencia baja.
- Experimentación con técnicas de cuantización: los archivos v1 y v2 con el mismo tamaño y tipos de tensor permiten comparar el efecto del healing bloque a bloque y medir divergencia KL frente al BF16.
- Despliegue en local con llama.cpp / FLE: integrable en flujos de trabajo que ya usan GGUF, sin dependencia de servicios en la nube, para prototipos de agentes y automatizaciones personales.
- Evaluación comparativa de cuantizaciones: el imatrix y los SHA-256 publicados permiten reproducir la receta y validar hashes en entornos de CI.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| Velocidad en tareas de agente (FLE Link 0.1.21, 32 GB) | 174,0 tok/s |
| Velocidad en setup de producción del autor | 187,0 tok/s |
| Divergencia KL v2 frente a v1 (texto reservado) | −4,0 % |
| Tipos de texto con mejora (v2) | 5 de 8 |
| Tipos de texto con empeoramiento (v2) | 0 de 8 |
| Acierto en 900 preguntas de imagen públicas | 85,8 % – 87,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el archivo principal IQ4_XS: aproximadamente 15,5 GB de pesos más overhead de contexto y caché KV; el autor lo ejecuta en una RTX PRO 4500 Blackwell de 32 GB.
- GPU recomendadas: RTX PRO 4500 Blackwell (32 GB) es el entorno de referencia del autor; tarjetas de 24 GB pueden alojar el modelo con contexto reducido; A100 y H100 quedan sobredimensionadas para esta cuantización pero son válidas.
- Cabe en GPU de consumo de gama alta con 24 GB o más; en 16 GB no cabe el archivo principal completo.
- Despliegue: llama.cpp y el fork FLE del autor; FLE Link (`flelink run kate-27b-dspine`) automatiza la instalación y descarga. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 174,0 tok/s en tareas de agente con FLE Link 0.1.21 en 32 GB; 187,0 tok/s en el setup propio del autor. El límite teórico por ancho de banda de memoria sería de unas 50 tok/s, superado gracias a la decodificación especulativa con DSpine.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Kate - Qwen 27B - GGUF - SpedUp - Abliterated | 27,3 B | no disponible | IQ4_XS (15,48 GB) | swift-open-license-1.0 | Abliterated, con healing v2, DSpine y vision |
| Katy-27B-GGUF (mismo autor) | 27,3 B | no disponible | IQ4_XS | swift-open-license-1.0 | Cuantización original sin abliteration |
| ukisai/Swift-1.5-Qwen3.8-27b (base) | 27,3 B | no disponible | BF16 | swift-open-license-1.0 | Modelo original con alineamiento de seguridad |
| Tess-Qwen4-35B-A3B-FLE-GGUF (mismo autor) | 35 B (MoE, A3B) | no disponible | GGUF | no disponible | 239,5 tok/s en 32 GB, también abliterated |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: no rechaza peticiones que el original rechazaba por seguridad. No debe colocarse frente a usuarios que esperan un asistente alineado.
- Riesgo elevado de respuestas dañinas, inexactas o inapropiadas en dominios sensibles; el autor declara explícitamente que la responsabilidad recae en quien lo usa.
- Riesgo de alucinación inherente a un modelo de 27 B cuantizado a 4 bits, agravado por la supresión del alineamiento.
- Idiomas soportados no documentados; solo hay un tag "german" sin lista oficial, por lo que el rendimiento multilingüe es incierto.
- Longitud de contexto no disponible en la información proporcionada.
- Licencia swift-open-license-1.0 (etiquetada "other"): es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- La cabeza DSpine es de terceros (tencent, Apache-2.0, redistribuida por aj9o9) y el codificador visual procede del modelo base; sus condiciones pueden diferir de las del modelo principal.
- Proyecto privado publicado "tal cual": sin garantías de mantenimiento, soporte ni validación independiente.
- El healing v2 se valida con divergencia KL y tasas de acierto en imagen, no con benchmarks estándar de razonamiento o código.

## Enlaces

- Hugging Face: https://huggingface.co/sirfyyn/Kate-Qwen-27B-GGUF-SpedUp-Abliterated
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Cuantización previa (Katy): https://huggingface.co/sirfyyn/Katy-27B-GGUF
- Cabeza DSpine (tencent): https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Tess (modelo relacionado del autor): https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- FLE Link: https://flelink.run
- Repositorio FastLocalExperts: https://github.com/sirfyyn/FastLocalExperts
- Modelos del autor: https://flelink.run/models/
- Vídeo sobre el healing v2: https://youtu.be/C-rdeBlBsNo
- Vídeo sobre DSpine y velocidad: https://youtu.be/6BXT-xaonhU
- Paper referenciado (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
- Paper referenciado (arXiv:2004.10568): https://arxiv.org/abs/2004.10568
