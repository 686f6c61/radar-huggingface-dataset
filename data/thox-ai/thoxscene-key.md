# Thox-ai/ThoxScene-Key

## Resumen

ThoxScene-Key es un ajuste fino (fine-tune) del modelo Qwen3.5-4B, desarrollado por Thox-ai, orientado a la generacion de escenas 3D interactivas en Three.js y a la produccion de codigo HTML autocontenido. El modelo parte de `ccore/Qwen3.5-4B-3D-Coder`, un derivado ya especializado en codigo 3D, y se distribuye tanto en safetensors (FP16) como en cuantizaciones GGUF (Q5_K_M y Q8_0) para su uso en local mediante llama.cpp, LM Studio u Ollama.

Con 4.205.751.296 parametros, el modelo esta pensado para ejecutarse en dispositivos de gama baja o "on-device", incluyendo hardware embebido de la propia familia THOX (ThoxMini y ThoxClip, basados en Allwinner A733 con 12 GB de RAM). Su ventana de contexto declarada en las builds GGUF es de 32.768 tokens, y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

El modelo es relevante porque combina tres cosas poco habituales en un 4B: un ajuste fino especifico para renderizado 3D valido, soporte de function calling medido de forma explicita, y una distribucion optimizada para inferencia en CPU y dispositivos de memoria limitada. La model card reporta metricas propias (GSM8K 78,7%, MATH L1-4 64,7%, ARC-C 92,0%) obtenidas con la build Q5_K_M en Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (builds GGUF en Ollama) |
| Tipos de cuantizacion | Q5_K_M (3,07 GB), Q8_0 (4,48 GB); pesos FP16 en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp/Ollama) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de aproximadamente 4,2 mil millones de parametros, heredado de la familia Qwen3.5. El ajuste fino se aplica sobre `ccore/Qwen3.5-4B-3D-Coder`, que a su vez deriva de `Qwen/Qwen3.5-4B`. La model card indica que el entrenamiento se realizo mediante LoRA con rango 64 (snapshot `v2-lora-r64`), aunque no se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es el contrato de inferencia: el modelo esta entrenado para producir directamente un unico archivo HTML autocontenido que renderiza una escena interactiva en Three.js, sin preambulo de razonamiento. Por eso la model card insiste en servir el modelo con el modo "thinking" desactivado (en Ollama, `"think": false`; en llama.cpp o LM Studio, deshabilitando el thinking en la plantilla de chat). Con el thinking activado, el preambulo de razonamiento del modelo base desplaza la salida directa de escena para la que fue ajustado. El autor advierte ademas que las builds deben servirse con una version reciente de llama.cpp que soporte Qwen3.5, y que en LM Studio conviene desactivar MTP para esta familia.

## Capacidades

- Generacion de codigo 3D: produce escenas interactivas en Three.js como un unico archivo HTML autocontenido.
- Razonamiento matematico y de sentido comun: medido en GSM8K, MATH niveles 1-4 y ARC-Challenge.
- Function calling / tool calling: soporta llamadas nativas a herramientas, con metricas propias de llamada nativa y coincidencia exacta.
- Deteccion de ausencia de herramienta: capacidad de no invocar ninguna herramienta cuando ninguna encaja (medida al 94,0%).
- Generacion de codigo general: heredada del modelo base especializado en codigo 3D.
- Conversacion multi-turno: pipeline de text-generation con soporte conversacional.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Modo thinking: disponible en el modelo base, pero contraproducente para la tarea principal de este fine-tune.

## Casos de uso

- Generacion de escenas 3D para prototipado rapido: describir en chat una escena (por ejemplo, "una habitacion con una mesa y una luz direccional") y obtener un HTML autocontenido con Three.js listo para abrir en el navegador. Adecuado por el ajuste especifico sobre renderizado valido (70,8% frente al 20,8% del base segun la model card).
- Herramientas de autoria asistida en el navegador: integrar el modelo en un editor web que convierta descripciones en lenguaje natural en escenas exportables, aprovechando la salida en un unico archivo HTML sin dependencias externas.
- Inferencia en dispositivos embebidos: desplegar la build Q5_K_M (3,07 GB, pico de 9.593 MB de RAM medido) en placas Allwinner A733 con 12 GB, como ThoxMini o ThoxClip, para generar contenido 3D sin conexion a la nube.
- Agentes con function calling en local: usar el modelo como planificador de llamadas a herramientas en flujos multi-paso, con un 91,8% de llamadas nativas y un 94,0% de abstenerse cuando no hay herramienta adecuada. Encaja en pipelines donde la privacidad impide enviar datos a APIs externas.
- Educacion y demostraciones de graficos 3D: generar ejemplos didacticos de escenas Three.js a partir de descripciones, utiles en cursos de desarrollo web o de graficos por computador.
- Generacion de codigo en produccion con requisitos de latencia baja: al ser un 4B cuantizado a Q5_K_M, puede servirse en CPU y en GPUs de consumo, integrarse en pipelines de CI/CD o en tareas de generacion de snippets donde un modelo mayor resultaria sobredimensionado.
- Chat conversacional on-device: al ser un modelo conversacional de 4B con contexto de 32.768 tokens, sirve para asistentes locales en ingles con historial largo, siempre que no se requiera la generacion de escenas 3D.

## Benchmarks y rendimiento

Resultados publicados por el autor para la build Q5_K_M, obtenidos el 2026-12-03 con Ollama 0.40.17, thinking activado, semilla por item y 150 items por conjunto (salvo los 146 prompts de function calling y las 100 preguntas sin herramienta aplicable). El autor advierte de un margen de ±4 puntos a 150 items y ±7 a 50 items, y de que no existe columna del modelo base porque no encontro tag de Ollama ni GGUF publico del mismo.

| Test | Base | ThoxScene-4B-Q5 |
|---|---|---|
| GSM8K accuracy | no medido | 78,7% |
| MATH L1-4 accuracy | no medido | 64,7% |
| ARC-Challenge accuracy | no medido | 92,0% |
| Tool calls: llamada nativa realizada | no medido | 91,8% |
| Tool calls: coincidencia exacta | no medido | 50,7% |
| Sin llamada cuando ninguna herramienta encaja | no medido | 94,0% |
| GSM8K mediana de tokens de respuesta | no medido | 798 |
| MATH mediana de tokens de respuesta | no medido | 1.186 |
| ARC mediana de tokens de respuesta | no medido | 396 |

Evaluacion de renderizado retenida (mismos pesos que ThoxScene-4B, segun la model card anterior): render valido 70,8% frente al 20,8% del base upstream; sintaxis valida 91,7%; truncamiento 4,2%; clase THOX 5/6.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q5_K_M ocupa 3,07 GB en disco y alcanza un pico de 9.593 MB de RAM medido con contexto de 32.768 tokens; Q8_0 ocupa 4,48 GB; los safetensors FP16 ocupan 9,08 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) o una RTX 3060 (12 GB) pueden alojar las builds cuantizadas en VRAM con contexto completo; A100 y H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en cualquier GPU con 6-12 GB de VRAM para las builds Q5_K_M y Q8_0.
- Despliegue: llama.cpp (version reciente con soporte de Qwen3.5), LM Studio (desactivar MTP), Ollama (`ollama run Thox-ai/thoxscene-4b:q5_k_m`).
- Hardware embebido validado: ThoxMini y ThoxClip (Allwinner A733, 12 GB de RAM), con Ollama 0.40.17.
- Latencia y throughput: no disponibles; el autor solo publica la mediana de tokens de respuesta por tarea (396 en ARC, 798 en GSM8K, 1.186 en MATH).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ThoxScene-Key (este) | 4,2 B | 32.768 | Apache 2.0 | Escenas Three.js y function calling on-device |
| Qwen3.5-4B (base) | 4,2 B | no disponible | Apache 2.0 | Proposito general |
| ccore/Qwen3.5-4B-3D-Coder (base) | ~4,2 B | no disponible | no disponible | Codigo 3D |

No se dispone de datos de benchmarks comparativos publicados frente a estos u otros modelos de la misma categoria en la informacion proporcionada. Los unicos datos comparativos del autor son internos (fine-tune frente al base upstream en evaluacion de renderizado: 70,8% frente a 20,8% de render valido).

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta medido.
- Riesgo de alucinacion en codigo generado: aunque la sintaxis valida alcanza el 91,7%, el render valido es del 70,8%, por lo que aproximadamente tres de cada diez escenas generadas no se renderizan correctamente.
- La coincidencia exacta en function calling es solo del 50,7%: la llamada se realiza en el 91,8% de los casos, pero el contenido exacto de los argumentos falla la mitad de las veces. No es adecuado para agentes que exijan precision estricta en los parametros.
- El contrato de inferencia exige thinking desactivado; con thinking activado, la calidad de la salida de escena se degrada porque el preambulo de razonamiento desplaza la respuesta directa.
- Requiere una version reciente de llama.cpp con soporte de Qwen3.5; versiones antiguas pueden no cargar el modelo.
- Las metricas publicadas provienen de una unica ejecucion con 150 items por conjunto y un margen declarado de ±4 puntos, sobre un solo PC; el autor recomienda tratar cifras cercanas como empates.
- El modelo base declara un estado de "baseline documentado": el fine-tune mejora al base en todas las metricas, pero no alcanzo los umbrales de promocion pre-registrados del programa del autor.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y del derivado 3D-Coder.
- El repositorio ocupa 34 GB, aunque las builds GGUF necesarias para inferencia son de 3-4,5 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxScene-Key
- Build Q5 del mismo autor: https://huggingface.co/Thox-ai/ThoxScene-4B-Q5
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base 3D-Coder: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Three.js: https://threejs.org
