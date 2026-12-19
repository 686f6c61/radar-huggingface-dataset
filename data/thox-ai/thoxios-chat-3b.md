# Thox-ai/ThoxIOS-Chat-3B

## Resumen

ThoxIOS-Chat-3B es un empaquetado de configuración (no un modelo entrenado desde cero) sobre los pesos de Qwen/Qwen2.5-3B-Instruct, publicado por Thox-ai para su uso como modelo de chat en iOS dentro del ecosistema THOX. El repositorio de Hugging Face contiene únicamente el material de empaquetado (Modelfile de Ollama, manifest y un knowledge pack JSONL de 8 entradas), mientras que el modelo ejecutable se distribuye vía Ollama como un GGUF Q4_K_M de 1,93 GB.

El objetivo declarado es ofrecer un modelo local-first para dispositivos móviles, con una configuración de sistema "grounded" (ThoxChat) que orienta el comportamiento del modelo sin modificar los pesos. Es relevante porque ejemplifica una tendencia creciente: distribuir modelos pequeños (3B) cuantizados para ejecución on-device en iOS, con evaluación específica de razonamiento y function calling.

La licencia heredada es Qwen Research License, que restringe el uso a investigación y evaluación no comercial. El modelo está etiquetado únicamente para inglés y no ha sido cualificado en hardware de dispositivo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parámetros totales | 3B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research License (research / non-commercial) |
| Formato de pesos | GGUF (vía Ollama); repositorio HF solo contiene Modelfile, manifest y knowledge pack |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado por Thox-ai: se trata de un empaquetado de configuración sobre los pesos upstream de Qwen2.5-3B-Instruct. La arquitectura subyacente es la de Qwen2.5-3B-Instruct, un transformer decoder-only con atención completa y ventana de contexto larga (el dato concreto de contexto no está disponible en la información proporcionada para este empaquetado).

Thox-ai añade un system profile del THOX iOS Model Kit y un knowledge pack versionado (v0.1, 8 entradas públicas verificadas en JSONL) que se inyecta como contexto. No se ha aplicado RLHF, DPO ni fine-tuning adicional por parte de Thox-ai. La innovación principal es de despliegue: distribución como Modelfile de Ollama con cuantización Q4_K_M de 1,93 GB, pensada para ejecución local en dispositivos iOS.

## Capacidades

- Generación de texto y razonamiento matemático (GSM8K 76,7%, MATH niveles 1-4 78,0%).
- Razonamiento de sentido común y conocimiento general (ARC-Challenge 84,0%).
- Function calling / tool calling nativo (97,3% de llamadas nativas en 146 prompts held-out; 47,9% de coincidencia exacta).
- Capacidad de abstenerse de llamar a herramientas cuando ninguna aplica (55,0% en 100 preguntas sin herramienta adecuada).
- Modo de razonamiento desactivado en la evaluación publicada ("no thinking mode").
- Soporte multilingüe limitado al inglés según la model card.
- Ejecución local on-device vía Ollama (probado en ollama 0.40.22).
- No se documentan capacidades de visión, audio ni agentes multi-paso explícitas.

## Casos de uso

- Chat local en iOS: el modelo está empaquetado como GGUF Q4_K_M de 1,93 GB para ejecutarse en dispositivos Apple vía Ollama, permitiendo conversaciones privadas sin salida a la nube.
- Asistente de razonamiento matemático offline: con 76,7% en GSM8K y 78,0% en MATH L1-4, es adecuado para resolución de problemas aritméticos y algebraicos en entornos sin conectividad.
- Function calling en aplicaciones móviles: el 97,3% de llamadas nativas permite integrarlo como capa de enrutamiento de herramientas en apps iOS que necesiten invocar APIs locales.
- Prototipado de asistentes de voz o texto en investigación: la licencia Qwen Research permite uso académico y evaluación sin coste.
- Evaluación de despliegues on-device: útil como referencia para medir latencia (11,32 tok/s en formato largo) y consumo en hardware móvil.
- Enrutamiento con abstención: el 55,0% de no-llamada cuando ninguna herramienta aplica lo hace viable en escenarios donde se debe evitar invocar funciones irrelevantes.
- Base para experimentos de "configuration-derived" models: sirve como ejemplo reproducible de cómo un system profile y un knowledge pack pueden alterar el comportamiento sin reentrenar.

## Benchmarks y rendimiento

Evaluación THOX estándar (una ejecución, 2026-12-13, ollama 0.40.22, 150 ítems por set, seed por ítem, sin thinking mode, system prompt plano). El modelo base no fue evaluado.

| Test | Base | ThoxIOS-Chat-3B |
|---|---|---|
| GSM8K accuracy | no medido | 76,7% |
| MATH L1-4 accuracy | no medido | 78,0% |
| ARC-Challenge accuracy | no medido | 84,0% |
| Tool calls: llamada nativa realizada | no medido | 97,3% |
| Tool calls: coincidencia exacta | no medido | 47,9% |
| No llamada cuando ninguna herramienta aplica | no medido | 55,0% |
| GSM8K tokens medianos de respuesta | no medido | 290 |
| MATH tokens medianos de respuesta | no medido | 366 |
| ARC tokens medianos de respuesta | no medido | 3 |

Nota del autor: con 150 ítems el margen es de ±4 puntos (±7 en sets de 50), por lo que diferencias pequeñas deben tratarse como empates. Rendimiento medido: 11,32 tok/s en formato largo (2026-10-31).

## Requisitos de hardware

- VRAM estimada: ~2 GB para el GGUF Q4_K_M de 1,93 GB en inferencia (más overhead de contexto y KV cache).
- GPU recomendadas: no disponible; el empaquetado está orientado a dispositivos iOS y ejecución local vía Ollama, no a GPUs de datacenter.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU consumer con ≥4 GB de VRAM (RTX 3050, RTX 4060, etc.) y en Apple Silicon vía Ollama.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thox-ios-chat-3b`), llama.cpp (compatible con GGUF), y cualquier runtime que soporte GGUF Q4_K_M.
- Latencia y throughput: 11,32 tok/s en formato largo medido en PC (condiciones no detalladas). No hay mediciones en dispositivo iOS real ("device fit not measured yet").
- Cualificación en hardware: el autor indica explícitamente que el modelo no está cualificado en hardware de dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxIOS-Chat-3B | 3B | no disponible | Qwen Research (no comercial) | Ollama + HF (packaging) | Configuración sobre Qwen2.5-3B-Instruct; GSM8K 76,7% |
| Qwen/Qwen2.5-3B-Instruct | 3B | no disponible en esta ficha | Qwen Research / Apache según variante | HF | Modelo base upstream; sin evaluación THOX publicada |
| Llama 3.2 3B Instruct | 3B | 128K (según documentación pública de Meta) | Llama 3.2 Community License | HF, Ollama | Alternativa on-device con licencia permisiva para uso comercial |
| Gemma 2 2B | 2B | 8K | Gemma Terms of Use | HF, Ollama | Modelo más pequeño orientado a dispositivo |

La comparativa se limita a parámetros, licencia y disponibilidad porque no hay benchmarks comunes publicados en la información proporcionada para los modelos alternativos.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente de investigación y no comercial; no se permite uso ni marketing comercial del listado.
- El modelo no ha sido entrenado por Thox-ai; cualquier mejora atribuida proviene del system profile y del knowledge pack, no de los pesos.
- Evaluación con sets pequeños (150 ítems, ±4 puntos de margen): los resultados deben interpretarse con cautela.
- El modelo base no fue evaluado en la misma ejecución, por lo que no hay comparación directa contra Qwen2.5-3B-Instruct original.
- Solo inglés; no se documenta soporte multilingüe.
- No cualificado en hardware iOS real ("device fit not measured yet").
- Riesgo de alucinación inherente a un modelo de 3B, especialmente en tool calling (47,9% de coincidencia exacta implica más de la mitad de llamadas con parámetros incorrectos).
- La abstención de llamada es del 55,0%, lo que deja un 45% de casos donde el modelo puede invocar herramientas innecesariamente.
- El repositorio de Hugging Face no contiene los pesos (0,0 GB); el modelo ejecutable reside en Ollama.
- No se documenta longitud de contexto; no asumir ventanas largas sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxIOS-Chat-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Ejecución vía Ollama: `ollama run Thox-ai/thox-ios-chat-3b`
- Repositorio de Ollama: no disponible en la información proporcionada
- Paper técnico: no disponible
- Blog o demo: no disponible
