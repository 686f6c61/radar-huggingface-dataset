# Thox-ai/ThoxOpen-4B

## Resumen

ThoxOpen-4B es un empaquetado de Qwen3-4B publicado por Thox-ai bajo licencia Apache 2.0, orientado a ejecución local en dispositivos de gama baja y portátiles. No se trata de un fine-tune: el autor indica explícitamente que los pesos son los de Qwen/Qwen3-4B y que no se han entrenado, sino que se distribuyen como configuración (Modelfile, manifiesto y un "Knowledge Pack v0.1") junto con un perfil de sistema propio denominado THOX Open. El modelo se publica en formato GGUF Q4_K_M de 2,50 GB y se distribuye a través de Ollama.

El objetivo declarado es ofrecer un modelo de 4B parámetros con contexto de 32.768 tokens que quepa y funcione en hardware modesto, en particular en las placas ThoxMini y ThoxClip (SoC Allwinner A733 con 12 GB de RAM), con un consumo medido de 7.427 MB de pico. Es relevante para desarrolladores que buscan un despliegue local-first con tool calling y razonamiento, aunque el propio autor advierte de que las métricas de function calling son modestas (41,8 % de llamadas nativas, 29,5 % de coincidencia exacta).

La ficha refleja una limitación importante: el repositorio de Hugging Face pesa 0,0 GB y no contiene los pesos, solo el empaquetado. El modelo ejecutable se obtiene desde Ollama, que descarga los pesos base fijados en la configuración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de Qwen3-4B (arquitectura base de Qwen; configuración no detallada por el autor) |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configurado para dispositivos THOX) |
| Tipos de cuantizacion | Q4_K_M (2,50 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (distribuido vía Ollama; el repo de HF no contiene los pesos) |

## Arquitectura y entrenamiento

ThoxOpen-4B no introduce arquitectura nueva: hereda íntegramente los pesos de Qwen/Qwen3-4B, un transformer denso de 4.000 millones de parámetros. El autor declara de forma explícita que "THOX did not train these weights" y que el release es "configuration-derived", es decir, un empaquetado que añade un Modelfile, un manifiesto y un Knowledge Pack versionado (v0.1) sobre el modelo base. No se documentan tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO propias, porque no hubo entrenamiento adicional.

La innovación técnica del empaquetado se limita al perfil de sistema THOX Open (respuestas directas y control del usuario) y al Knowledge Pack, que se evalúa con una prueba de "grounding" de 8/8. El autor aclara que no se trata de un fine-tune "uncensored" ni de mínima negativa: la directividad proviene únicamente del prompt de sistema. Las etiquetas think del modelo base Qwen3 se mantienen activas en la evaluación (thinking on).

## Capacidades

- Generación de texto en inglés, con razonamiento matemático y de sentido común medido en GSM8K, MATH y ARC-Challenge.
- Resolución de problemas matemáticos de nivel escolar y preuniversitario (GSM8K 88,0 %, MATH niveles 1-4 75,3 %).
- Razonamiento de opción múltiple en ciencias (ARC-Challenge 88,7 %).
- Tool calling / function calling nativo, con una tasa de llamada correcta del 41,8 % y coincidencia exacta del 29,5 % sobre 146 prompts reservados.
- Capacidad de abstención: 100 % de acierto al no invocar herramientas cuando ninguna aplica (100 preguntas de control).
- Modo de razonamiento extendido (etiquetas think del modelo base), con respuestas medianas de 970 a 1.438 tokens según la tarea.
- Ejecución local-first en CPU y en dispositivos embebidos (ThoxMini, ThoxClip) mediante Ollama.
- No se documentan capacidades de visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Asistente local en portátil o dispositivo embebido: el modelo cabe en 2,50 GB en Q4_K_M y consume 7.427 MB de pico con 32.768 tokens de contexto, lo que permite desplegarlo en placas Allwinner A733 con 12 GB de RAM sin GPU dedicada.
- Automatización de cálculo y resolución de problemas matemáticos: con un 88,0 % en GSM8K y un 75,3 % en MATH niveles 1-4, es adecuado para tutores o validadores de ejercicios en entornos sin conexión.
- Enrutado de herramientas en agentes ligeros: aunque la coincidencia exacta de argumentos es del 29,5 %, la tasa de abstención del 100 % cuando ninguna herramienta aplica lo hace útil como primera capa de filtrado antes de invocar herramientas reales.
- Preguntas y respuestas de ciencias en modo offline: el 88,7 % en ARC-Challenge permite usarlo en aplicaciones educativas o de consulta técnica sin acceso a red.
- Prototipado de pipelines de agentes en local: al ejecutarse con Ollama (`ollama run Thox-ai/thoxopen-4b`), sirve para desarrollar y depurar flujos multi-paso antes de migrar a modelos mayores de la familia ThoxOpen (8B, 14B).
- Evaluación comparativa de configuraciones: al compartir pesos con Thox-ai/thoxagent-core-4b (mismo SHA256), permite medir el efecto del perfil de sistema y del Knowledge Pack sin variar los pesos.
- Despliegue en CI/CD o entornos air-gapped: el formato GGUF y la distribución por Ollama facilitan la instalación reproducible sin dependencias de nube.

## Benchmarks y rendimiento

Evaluación estándar THOX ejecutada el 2026-12-03 sobre el modelo publicado en Ollama (ollama 0.40.17, thinking on, semilla por ítem, prompt de sistema plano, 150 ítems por conjunto). El autor indica que la base Qwen3-4B no se evaluó, por lo que no hay columna comparativa.

| Test | Base Qwen3-4B | ThoxOpen-4B |
|---|---|---|
| GSM8K accuracy | no medido | 88,0 % |
| MATH L1-4 accuracy | no medido | 75,3 % |
| ARC-Challenge accuracy | no medido | 88,7 % |
| Tool calls: native call made | no medido | 41,8 % |
| Tool calls: exact match | no medido | 29,5 % |
| No call when no tool fits | no medido | 100,0 % |
| GSM8K median reply tokens | no medido | 1.045 |
| MATH median reply tokens | no medido | 1.438 |
| ARC median reply tokens | no medido | 970 |

El autor advierte de que con 150 ítems el margen es de ±4 puntos (±7 con 50 ítems) y que las cifras cercanas deben tratarse como empates. Además, mide 10,74 tok/s en formato largo sobre CPU (2026-10-31) con una huella de 3,89 GB y un grounding del Knowledge Pack de 8/8.

## Requisitos de hardware

- VRAM/RAM estimada: 2,50 GB de archivo Q4_K_M; 7.427 MB de pico medido con contexto de 32.768 tokens en dispositivos THOX; 3,89 GB de huella en la medición en CPU.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y a SoC Allwinner A733 (ThoxMini, ThoxClip con 12 GB de RAM).
- Cabe en GPU de consumo: sí, por tamaño (2,50 GB en Q4_K_M) cabría en cualquier GPU con 4 GB o más de VRAM, aunque el autor no publica pruebas en GPU.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxopen-4b`), llama.cpp y GGUF en general; el autor etiqueta el modelo con gguf, llama.cpp y ollama. No se mencionan vLLM ni TGI.
- Latencia y throughput: 10,74 tok/s en formato largo sobre CPU (medido el 2026-10-31).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxOpen-4B | 4B | 32.768 | Apache 2.0 | Ollama y HF (solo empaquetado) | Pesos Qwen3-4B sin entrenar; GSM8K 88,0 %, tool calling exacto 29,5 % |
| Qwen/Qwen3-4B | 4B | No disponible en la información | Apache 2.0 | Hugging Face | Modelo base; el autor no publicó métricas comparativas |
| Thox-ai/thoxagent-core-4b | 4B | No disponible | Apache 2.0 | Ollama | Mismos pesos (SHA256 idéntico), distinto perfil de sistema |
| ThoxOpen-8B / ThoxOpen-14B | 8B / 14B | No disponible | No disponible | Familia ThoxOpen | Tiers superiores de la misma familia, sin datos en esta ficha |

## Limitaciones y advertencias

- El repositorio de Hugging Face pesa 0,0 GB: no contiene los pesos, solo el empaquetado. El modelo ejecutable requiere descargarlo desde Ollama.
- No es un fine-tune: los pesos son los de Qwen3-4B y el autor no ha entrenado nada. Cualquier mejora de comportamiento proviene del prompt de sistema y del Knowledge Pack.
- Tool calling poco fiable: 29,5 % de coincidencia exacta en argumentos y 41,8 % de llamadas nativas; no es adecuado para producción sin validación y reintentos.
- Solo inglés: el campo de idiomas declara únicamente `en`; no hay soporte multilingüe documentado.
- Las métricas provienen de una única ejecución con 150 ítems por conjunto y un margen de ±4 puntos; el propio autor pide tratar cifras cercanas como empates.
- La base Qwen3-4B no se evaluó, por lo que no hay comparación directa que aísle el efecto del empaquetado.
- Riesgo de alucinación no cuantificado: no se publican métricas de fidelidad factual más allá del grounding 8/8 del Knowledge Pack.
- Licencia Apache 2.0 permite uso comercial, pero al heredar pesos de Qwen3-4B conviene verificar las condiciones del modelo base.
- El modelo base Qwen3 activa razonamiento extendido (etiquetas think), lo que eleva el consumo de tokens (medianas de 970 a 1.438 tokens por respuesta).

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxOpen-4B
- Modelo en Ollama: https://ollama.com/Thox-ai/thoxopen-4b
- Modelo relacionado (mismos pesos): https://ollama.com/Thox-ai/thoxagent-core-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
