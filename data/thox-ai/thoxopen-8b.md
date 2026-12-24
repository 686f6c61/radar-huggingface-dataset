# Thox-ai/ThoxOpen-8B

## Resumen

ThoxOpen-8B es un paquete derivado de Qwen3-8B publicado por Thox-ai que combina los pesos originales de Qwen con el perfil de sistema THOX Open y el Knowledge Pack v0.1. No se trata de un fine-tune: el autor declara explicitamente que los pesos no fueron entrenados por THOX, sino empaquetados junto con una configuracion (Modelfile, manifiesto y prompt de sistema) y distribuidos via Ollama y GGUF para ejecucion local en portatiles.

Con 8B parametros y una ventana de contexto de 32.768 tokens, el modelo se posiciona como una opcion local-first para tareas cotidianas de razonamiento, matematicas y llamadas a funciones en dispositivos modestos. La licencia Apache 2.0 y su formato Q4_K_M (5,23 GB) lo hacen apto para despliegue en CPU o GPU de gama media.

Es relevante ahora porque muestra una tendencia creciente: la distribucion de modelos "configuration-derived", donde el valor anadido no esta en el entrenamiento sino en la curaduria de configuracion, prompts de sistema y paquetes de conocimiento versionados para entornos de produccion locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-8B) |
| Parametros totales | 8B (heredados del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (unico publicado, 5,23 GB) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (via Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3-8B, un transformer denso de 8.000 millones de parametros. THOX no ha entrenado ni ajustado estos pesos: el repositorio contiene unicamente el empaquetado (Modelfile, manifiesto y Knowledge Pack v0.1) y el prompt de sistema THOX Open. No se documentan detalles sobre datos de entrenamiento, composicion del dataset, RLHF o DPO en la informacion disponible.

La innovacion diferencial del paquete es la capa de configuracion: un system profile orientado a respuestas directas y control del usuario, junto con un Knowledge Pack versionado. El autor indica explicitamente que la directividad del modelo proviene del prompt de sistema, no de un fine-tune sin censura. Existe una variante separada llamada ThoxOpen-8B-Heretic basada en un modelo abliterado, que no corresponde a este checkpoint.

## Capacidades

- Generacion de texto en ingles con foco en respuestas directas.
- Razonamiento matematico evaluado en GSM8K (89,3%) y MATH niveles 1-4 (73,3%).
- Razonamiento cientifico en ARC-Challenge (92,7%).
- Soporte de tool calling / function calling: 100% de llamadas nativas emitidas en 146 prompts held-out, 52,7% de coincidencia exacta, y 100% de acierto al abstenerse cuando no hay herramienta aplicable.
- Modo de razonamiento activado (thinking on) durante las evaluaciones; la model card menciona etiquetas think del modelo base.
- Ejecucion local en dispositivos con 12 GB de RAM (ThoxMini, ThoxClip con Allwinner A733).
- Multilingue: no disponible (solo ingles declarado).

## Casos de uso

- Atencion al cliente automatizada en local: con 32.768 tokens de contexto y 100% de precision al abstenerse de llamar herramientas irrelevantes, el modelo puede gestionar conversaciones multi-turno con integracion de APIs internas sin enviar datos a la nube.
- Asistente de codigo con tool calling en pipelines locales: el 100% de emision de llamadas nativas permite integrarlo en flujos de CI/CD o agentes de edicion que invocan herramientas del sistema (compiladores, linters, scripts).
- Resolucion de problemas matematicos en entornos educativos: 89,3% en GSM8K y 73,3% en MATH L1-4 lo hacen adecuado para tutoria en dispositivos economicos sin conectividad.
- Razonamiento cientifico sobre material de estudio: 92,7% en ARC-Challenge permite responder preguntas de ciencias a nivel de bachillerato en local.
- Despliegue en portatiles y dispositivos embebidos: cabe en 5,23 GB Q4_K_M con un pico medido de 10.028 MB en placas Allwinner A733 de 12 GB, habilitando asistentes offline.
- Prototipado rapido con Ollama: el comando `ollama run Thox-ai/thoxopen-8b` permite evaluar el modelo en minutos en una estacion de trabajo, util para validar prompts y flujos de agente antes de escalar.
- Agentes locales con Knowledge Pack: el perfil de sistema y el paquete de conocimiento versionado proporcionan una base reproducible para asistentes personales con contexto curado.

## Benchmarks y rendimiento

| Test | Base Qwen3-8B | ThoxOpen-8B |
|---|---|---|
| GSM8K accuracy | no medido | 89,3% |
| MATH L1-4 accuracy | no medido | 73,3% |
| ARC-Challenge accuracy | no medido | 92,7% |
| Tool calls: llamada nativa emitida | no medido | 100,0% |
| Tool calls: coincidencia exacta | no medido | 52,7% |
| Sin llamada cuando no aplica | no medido | 100,0% |
| GSM8K tokens medianos de respuesta | no medido | 1.032 |
| MATH tokens medianos de respuesta | no medido | 1.826 |
| ARC tokens medianos de respuesta | no medido | 525 |

Metrica adicional reportada: 8,97 tokens/s en generacion de texto largo sobre CPU (medido el 2026-10-31). Las mediciones se realizaron el 2026-12-03 con 150 items por conjunto, Ollama 0.40.17, thinking on, semilla por item y prompt de sistema neutro. El propio autor advierte que con 150 items la incertidumbre es de aproximadamente +-4 puntos, por lo que diferencias cercanas deben tratarse como empates.

## Requisitos de hardware

- VRAM/RAM estimada: pico medido de 10.028 MB en cuantizacion Q4_K_M con contexto de 32.768 tokens.
- Dispositivos certificados por el autor: ThoxMini y ThoxClip (Allwinner A733, 12 GB de RAM), con Ollama.
- GPU de consumo: no se reportan pruebas especificas en RTX 4090, RTX 3090 u otras; en funcion del peso (5,23 GB) es esperable que quepa en GPUs con 8 GB o mas de VRAM, aunque el dato no esta verificado en la ficha.
- GPU de datacenter: no disponible.
- Opciones de despliegue: Ollama (oficial), llama.cpp (GGUF), compatible con tag `llama.cpp` en la model card.
- Rendimiento estimado: 8,97 tokens/s en CPU para generacion larga; throughput en GPU no disponible.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxOpen-8B | 8B | 32.768 | GSM8K 89,3%; ARC-C 92,7%; MATH L1-4 73,3% | Apache 2.0 | Ollama, GGUF |
| Qwen/Qwen3-8B (base) | 8B | no disponible en esta ficha | no medido en la evaluacion THOX | Apache 2.0 | Hugging Face, Ollama |
| Thox-ai/thoxmeshgroup-federated-8b | 8B | 32.768 (mismo archivo) | Mismo archivo SHA256 a3de86cd… | Apache 2.0 | Ollama |

El modelo comparte pesos exactos con `thoxmeshgroup-federated-8b`; la diferencia entre ambos esta en el nombre, el prompt de sistema y los ajustes, no en los pesos. No se dispone de comparativas con otros modelos de 8B en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay datos sobre rendimiento en castellano u otros idiomas.
- El autor declara que la model card contiene afirmaciones del card anterior (grounding 8/8, 6,68 GB footprint) que no fueron re-medidas para esta version; deben tomarse con cautela.
- La coincidencia exacta en tool calling es del 52,7%, lo que implica que aunque las llamadas se emiten, los argumentos no siempre son correctos; requiere validacion en produccion.
- Todos los benchmarks provienen de un unico conjunto de 150 items con incertidumbre de +-4 puntos; los numeros deben interpretarse como orientativos.
- El modelo base (Qwen3-8B) no fue evaluado en la misma bateria, por lo que no se puede aislar el efecto de la configuracion THOX frente a los pesos puros.
- THOX no ha entrenado los pesos; el rendimiento real depende del prompt de sistema y del Knowledge Pack, que pueden introducir sesgos propios.
- Riesgo de alucinacion inherente a modelos de 8B, no mitigado por cambios en pesos.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de evaluaciones multilingues y de tool calling en escenarios reales recomienda validacion previa.
- El pico de memoria medido (10 GB) limita el despliegue a dispositivos con al menos 12 GB de RAM.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxOpen-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante federada: https://ollama.com/Thox-ai/thoxmeshgroup-federated-8b
- Ejecucion en Ollama: https://ollama.com/Thox-ai/thoxopen-8b
- Badges e imagenes: https://huggingface.co/Thox-ai/ThoxOpen-8B/resolve/main/assets/
