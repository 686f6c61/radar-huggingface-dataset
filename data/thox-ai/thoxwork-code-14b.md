# Thox-ai/ThoxWork-Code-14B

## Resumen

ThoxWork-Code-14B es un empaquetado para Ollama del modelo Qwen3-14B de Alibaba Cloud (14 000 millones de parametros, licencia Apache-2.0) publicado por THOX.ai el 1 de noviembre de 2026. No se trata de un modelo entrenado: los pesos son byte a byte identicos a los del Qwen3-14B original (SHA256 `a8cc1361f3145dc0…`), y el trabajo de THOX consiste en un perfil de sistema orientado a programacion, un prompt pack para grupos de trabajo empresariales y un Knowledge Pack v0.1 que permite respuestas fundamentadas sobre la plataforma THOX.

El modelo resuelve la necesidad de un asistente de codigo autogestionado y sin dependencias de nube, distribuyendose como un unico archivo GGUF cuantizado en Q4_K_M de 9,28 GB que se ejecuta con `ollama run Thox-ai/thoxwork-code-14b`. Es relevante porque demuestra un patron de publicacion donde la configuracion y el empaquetado, y no el entrenamiento, son la aportacion diferencial: sobre los mismos pesos comparte un archivo con `Thox-ai/thoxhuman-reason-14b`, diferenciandose solo en el prompt de sistema y los ajustes.

La evaluacion publicada por el autor el 12 de diciembre de 2026 reporta 90,0 % en GSM8K, 74,7 % en MATH niveles 1-4, 94,0 % en ARC-Challenge y un 61,0 % de coincidencia exacta en llamadas a herramientas, con 100 % de abstención cuando no procede llamar a ningun tool.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Qwen3-14B (empaquetado, no reentrenado) |
| Parametros totales | 14B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (9,28 GB); GGUF compatible con llama.cpp |
| Idiomas soportados | Ingles (`en`) segun la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero Ollama Modelfile, 9 276 184 896 B) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3-14B, un transformer decoder-only de 14 000 millones de parametros desarrollado por Alibaba Cloud. THOX declara explicitamente que su trabajo es "packaging only": el perfil de sistema de codificacion, el prompt pack empresarial y el THOX Knowledge Pack v0.1 se aplican sobre los pesos originales sin modificaciones. La model card no ofrece detalle sobre el corpus de entrenamiento, el numero de tokens, el esquema de alineacion (RLHF/DPO) ni innovaciones tecnicas del modelo base.

Los resultados de evaluacion se obtuvieron con la etiqueta think activada, un prompt de sistema neutro (el prompt de personalidad de la pagina se sustituye) y una semilla por item, sobre 150 items por conjunto con la version de Ollama 0.40.20. El propio autor advierte que con conjuntos de 150 items el margen de error es de ±4 puntos, por lo que diferencias pequenas entre resultados deben interpretarse como empates.

## Capacidades

- Generacion de codigo y revision de codigo dentro de un marco de grupos de trabajo donde cada grupo es un dominio de seguridad aislado.
- Razonamiento matematico con la etiqueta think activada por defecto; 74,7 % en MATH niveles 1-4 y 90,0 % en GSM8K segun la evaluacion del autor.
- Respuestas fundamentadas sobre la plataforma THOX mediante el Knowledge Pack v0.1 (8/8 en el test de grounding publicado en la ficha anterior).
- Tool calling / function calling nativo: 100 % de llamadas emitidas cuando todo encaja, 61,0 % de coincidencia exacta en los argumentos y 100 % de abstención correcta cuando ninguna herramienta ofrecida es aplicable.
- Modo de razonamiento extenso (thinking mode) activado por defecto, con medianas de 1 076 tokens de respuesta en GSM8K, 2 010 en MATH y 402 en ARC-Challenge.
- Soporte bilingue limitado: la model card declara solo ingles; no hay evidencia de capacidades multilingues mas alla de las del Qwen3-14B base.

## Casos de uso

- Asistente de codigo en portatil o estacion de trabajo personal: con 9,28 GB en Q4_K_M cabe en una GPU de 12 GB o en el propio disco de un PC con Ollama, sin enviar codigo a servicios externos, lo que encaja en entornos donde el codigo no puede salir de la maquina.
- Revision de codigo dentro de un marco de seguridad por grupos: el perfil de sistema trata cada grupo de trabajo como dominio aislado y exige permisos explicitos para cruzar grupos o sitios, apropiado para auditorias internas con politicas estrictas de acceso.
- Automatizacion de tareas con function calling: los 146 prompts de evaluation retenidos muestran un 100 % de emision de llamadas y 100 % de abstención cuando ninguna herramienta encaja, lo que reduce las llamadas espurias en pipelines de agentes.
- Soporte tecnico de plataforma con respuestas fundamentadas: el Knowledge Pack v0.1 permite contestar preguntas sobre la plataforma THOX citando documentacion versionada, con 8/8 en el test de grounding.
- Generacion asistida de documentacion y prompts de sistema para equipos: el prompt pack empresarial de grupos de trabajo actua como plantilla reutilizable que puede desplegarse en instancias de Ollama gestionadas por TI.
- Explicacion de codigo con razonamiento largo: la mediana de 2 010 tokens en respuestas de nivel matematico indica que el modelo es util para problemas donde se necesita derivar paso a paso, como analisis de algoritmos o descomposicion de requisitos.
- Prototipado de agentes multi-paso en local: combinando el modo think con el soporte de herramientas y la ejecucion via `ollama run`, se pueden validar bucles de razonamiento y accion sin coste de API.

## Benchmarks y rendimiento

Evaluacion estandar THOX del 12 de diciembre de 2026, sobre el modelo Ollama publicado, 150 items por conjunto, thinking activado, semilla por item. No se ha medido el modelo base.

| Prueba | ThoxWork-Code-14B | Base Qwen3-14B |
|---|---|---|
| Exactitud GSM8K | 90,0 % | no medido |
| Exactitud MATH L1-4 | 74,7 % | no medido |
| Exactitud ARC-Challenge | 94,0 % | no medido |
| Llamada a herramienta emitida | 100,0 % | no medido |
| Coincidencia exacta en llamada a herramienta | 61,0 % | no medido |
| Abstención cuando ninguna herramienta aplica | 100,0 % | no medido |
| Mediana de tokens de respuesta en GSM8K | 1 076 | no medido |
| Mediana de tokens de respuesta en MATH | 2 010 | no medido |
| Mediana de tokens de respuesta en ARC | 402 | no medido |

Datos adicionales publicados en la ficha anterior del 1 de noviembre de 2026, no reverificados en la ultima evaluacion: 26,28 tokens/s en generacion de texto largo y huella de 10,49 GB.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,3 GB para el fichero Q4_K_M de 9,28 GB, mas la memoria de contexto y el overhead de Ollama.
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM, como RTX 3060 12 GB, RTX 4070 Ti o superior; en servidor, A100, H100 o L40S ofrecen margen para contextos amplios.
- Sin GPU: puede ejecutarse en CPU con llama.cpp u Ollama, con latencias mayores no cuantificadas en la informacion disponible.
- Dispositivos THOX: la propia ficha advierte que el fichero Q4_K_M de 9,3 GB supera la RAM de todos los dispositivos THOX actuales (ThoxMini y ThoxClip tienen 12 GB y no se considera dimensionado para ellos); debe ejecutarse en PC o GPU.
- Despliegue: Ollama (verificado en la version 0.40.20) con `ollama run Thox-ai/thoxwork-code-14b`; el formato GGUF permite otros runners compatibles con llama.cpp.
- Rendimiento: 26,28 tokens/s en texto largo y huella de 10,49 GB medidos el 1 de noviembre de 2026 en un PC, segun el autor; throughput y latencia en GPU dedicada no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxWork-Code-14B | 14B | no disponible | GSM8K 90,0 %, MATH L1-4 74,7 %, ARC-C 94,0 % (autor, 150 items) | Apache-2.0 | Ollama y Hugging Face |
| Qwen/Qwen3-14B | 14B | no disponible | no medido en la evaluacion THOX | Apache-2.0 | Hugging Face (pesos originales) |
| Thox-ai/thoxhuman-reason-14b | 14B | no disponible | mismos pesos y mismo fichero SHA256 `a8cc1361f3145dc0…`; solo cambian prompt y ajustes | Apache-2.0 | Ollama |

## Limitaciones y advertencias

- No es un modelo entrenado por THOX: los pesos son los de Qwen3-14B sin modificacion; cualquier mejora en la evaluacion respecto al base no ha sido cuantificada porque el base no se ha medido.
- Los conjuntos de evaluacion tienen 150 items, lo que implica ±4 puntos de error; el propio autor recomienda tratar cifras cercanas como empates.
- Idiomas soportados: solo ingles segun la model card. Para castellano no hay datos declarados.
- Contexto maximo no especificado en la informacion disponible; debe consultarse la configuracion del Qwen3-14B base antes de usarlo en conversaciones largas.
- Coincidencia exacta en argumentos de herramientas del 61,0 %, por lo que las llamadas deben validarse del lado del cliente antes de ejecutarse en produccion.
- Sesgos y tasas de alucinacion no caracterizadas; el grounding de 8/8 corresponde a un test propio muy reducido sobre la plataforma THOX.
- El empaquetado esta diseñado para grupos de trabajo con dominios de seguridad aislados y permissions explicitos: aplicar el perfil fuera de ese marco puede añadir restricciones no deseadas a las respuestas.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial con atribucion; el autor no declara condiciones adicionales sobre la configuracion.
- El repositorio de Hugging Face pesa 0,0 GB y contiene solo el empaquetado; el modelo ejecutable se descarga desde Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxWork-Code-14B
- Ollama: https://ollama.com/Thox-ai/thoxwork-code-14b
- Modelo hermano (mismos pesos): https://ollama.com/Thox-ai/thoxhuman-reason-14b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Recursos del repositorio: https://huggingface.co/Thox-ai/ThoxWork-Code-14B/resolve/main/assets/thoxwork-code-14b-badges.png, https://huggingface.co/Thox-ai/ThoxWork-Code-14B/resolve/main/assets/thoxwork-code-14b-stack.png, https://huggingface.co/Thox-ai/ThoxWork-Code-14B/resolve/main/assets/thoxwork-code-14b-accuracy.png, https://huggingface.co/Thox-ai/ThoxWork-Code-14B/resolve/main/assets/thoxwork-code-14b-tools.png, https://huggingface.co/Thox-ai/ThoxWork-Code-14B/resolve/main/assets/thoxwork-code-14b-tokens.png
