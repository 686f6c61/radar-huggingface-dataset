# nokeepai/Inkling-2-Mini-Unbound-Basalt

## Resumen

Inkling-2-Mini-Unbound-Basalt es una cuantización empaquetada en un único fichero (`Inkling-2-Mini-Unbound-v3.1-NVFP4-q8.basalt`, 19,73 GB) del modelo multimodal Inkling-2-Mini-Unbound, a su vez una versión "abliterated" (sin mecanismos de rechazo) del modelo de razonamiento con pesos abiertos Inkling 2 Mini de Thinking Machines Lab. La variante Unbound añade el denominado "Prime add-on", un conjunto reducido de ajustes de pesos entrenados únicamente en tareas inocuas para reducir el sobre-razonamiento y favorecer la acción directa. El modelo acepta texto e imágenes y genera texto, con modo de razonamiento configurable por petición.

El repositorio es un empaquetado específico para Basalt, un motor de inferencia diseñado para GPU NVIDIA Blackwell (compute capability 12.0), que requiere CUDA 13, driver de la rama R580 o superior y Basalt 0.5.5. El fichero incluye todo lo necesario: pesos, tokenizador, plantilla de chat, la parte de visión y un "drafter" auxiliar de aceleración. Los pesos se almacenan mayoritariamente en NVFP4, un formato de 4 bits que Blackwell ejecuta de forma nativa.

La relevancia actual del repositorio es doble: por un lado, muestra el empaquetado "todo en uno" para inferencia 4-bit en hardware Blackwell; por otro, es un caso de uso de evaluación de modelos sin censura, destinado explícitamente a investigadores, equipos de red team, escritores de ficción y desarrolladores que aplican sus propias reglas de contenido. El autor advierte que el fichero fue verificado byte a byte contra los pesos v3.1 publicados, pero no se ejecutó en una GPU con Basalt antes de su publicación, por lo que el rendimiento de servicio y los contextos largos con este fichero exacto están sin probar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo multimodal texto-imagen, con drafter auxiliar de aceleracion; familia Inkling 2 Mini) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (el autor remite a la guia de Basalt para Inkling 2 Mini) |
| Tipos de cuantizacion | NVFP4 con escala/activaciones de 8 bits (fiscalizacion del fichero: `NVFP4-q8`); existen versiones GGUF del mismo modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Fichero empaquetado `.basalt` (formato propietario de Basalt) con tensor de vision, tokenizador y plantilla de chat integrados; el repositorio ocupa 98,7 GB en total por incluir versiones anteriores |

## Arquitectura y entrenamiento

El modelo deriva de Inkling 2 Mini de Thinking Machines Lab, un modelo de razonamiento con pesos abiertos que recibe texto e imágenes y genera una cadena de razonamiento privada antes de responder. Inkling-2-Mini-Unbound se obtiene eliminando los mecanismos de rechazo ("abliterated") del modelo original y añadiendo el Prime add-on, un ajuste de un subconjunto pequeño de pesos entrenado solo con tareas inocuas cuyo objetivo declarado es que el modelo deje de sobre-razonar y pase a actuar. El autor no documenta en esta ficha el número de parámetros, la composición del dataset de entrenamiento ni si el modelo original empleó RLHF o DPO.

La parte técnica de este repositorio es el empaquetado: los pesos se convierten a NVFP4 mediante el conversor propio de Basalt v0.5.5 (commit `ff0b978d`), la misma receta usada en las versiones v1.0, v2, v2.1 y v3. El paquete incluye un drafter (ayudante de aceleración tipo decodificación especulativa según la terminología del motor) y la torre de visión. El autor indica que todos los tensores se comprobaron byte a byte contra los pesos v3.1 publicados y el diseño de paquete oficial de Basalt, pero que no se realizó una ejecución en GPU con Basalt antes de la publicación. Basalt 0.6.0 no carga este fichero ("inkling2 experts_gate_up: the experts' formats or shape", incidencia 859 del motor), por lo que debe usarse Basalt 0.5.5.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" en etiquetas think, controlable por petición mediante el parámetro `reasoning_effort` (`none` hasta `max`); incluso en `none` el modelo sigue escribiendo razonamiento según el autor.
- Entrada multimodal de imagen y texto (`pipeline_tag: image-text-to-text`), con la parte de visión incluida en el mismo fichero.
- Generación de código y uso en herramientas de desarrollo, con temperaturas recomendadas de 0,6 para agentes y herramientas de programación.
- Flujo de trabajo con agentes y múltiples turnos: la tarjeta describe comportamiento distinto de temperatura en tareas de agente (1,0 provoca llamadas repetidas a herramientas y ediciones).
- Compatibilidad de API con los formatos de OpenAI y Anthropic al servir con Basalt en `127.0.0.1:8080`, lo que permite conectarlo a la mayoría de clientes de chat.
- Comportamiento "sin censura": se han quitado los rechazos del modelo original y no se ha vuelto a aplicar entrenamiento de seguridad.
- Escritura creativa y ficción, según los casos de uso declarados por el autor.
- Aceleración mediante drafter integrado en el paquete.
- Multilingüismo: no disponible; la tarjeta no declara idiomas.

## Casos de uso

- Red team y evaluación de seguridad: uso del modelo para generar respuestas que el original rechaza, con el fin de medir tasas de rechazo, filtraciones y comportamiento bajo contenido sensible. El autor lo destina explícitamente a este perfil.
- Investigación sobre alineación y eliminación de rechazos: comparación entre Inkling-2-Mini original e Inkling-2-Mini-Unbound para analizar qué cambia en el comportamiento cuando se eliminan los mecanismos de rechazo y cuánto se reduce el sobre-razonamiento con el Prime add-on.
- Escritura de ficción con contenido sensible: diálogos, tramas y escenas que los modelos con filtros suelen bloquear, ejecutando el modelo localmente bajo reglas de contenido propias.
- Asistentes internos con reglas de contenido propias: despliegue en un sistema controlado, con API compatible con OpenAI y Anthropic, para equipos que asumen la responsabilidad de moderar la salida antes de que llegue a usuarios.
- Análisis de imágenes en entornos internos: al aceptar texto e imagen, puede usarse para descripción, extracción y preguntas sobre capturas o documentos dentro de un pipeline propio, siempre que se añada moderación posterior.
- Automatización de agentes en una estación de trabajo Blackwell: trabajo multirrol con `reasoning_effort` ajustable y temperatura 0,6 para herramientas y programación, ejecutado en local con el drafter para reducir latencia.
- Evaluación de cuantización NVFP4: comparar calidad y velocidad del modelo frente a la versión GGUF en 16 GB o la versión completa para Transformers, SGLang o vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta remite a la ficha principal del modelo (`nokeepai/Inkling-2-Mini-Unbound`) para la evaluación completa y no incluye tablas de MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria (RTX 50-series, RTX PRO 6000; compute capability 12.0), con CUDA 13 y driver de la rama R580 o superior.
- Memoria: el fichero pesa 19,73 GB, más que una tarjeta de 16 GB (RTX 5070 Ti, 5080). Se necesita una GPU Blackwell con capacidad suficiente para el fichero y los estados de inferencia; el autor no publica una cifra exacta de VRAM.
- No cabe en GPU consumer de 16 GB: el autor recomienda la versión GGUF (`nokeepai/Inkling-2-Mini-Unbound-GGUF`) para tarjetas de 16 GB, Mac, GPU anteriores y CPU.
- Motor: Basalt 0.5.5 exclusivamente; Basalt 0.6.0 falla al cargar el paquete (incidencia 859). Servidor en `127.0.0.1:8080` con formatos de API OpenAI y Anthropic.
- Alternativas de despliegue según el autor: Transformers, SGLang o vLLM con el repo sin empaquetar; llama.cpp, LM Studio u Ollama con la versión GGUF.
- Latencia y throughput: no disponibles; el autor indica que la velocidad de servicio y los contextos largos de este fichero exacto están sin probar.
- Ajustes recomendados: `temperature` 0,6 para agentes y herramientas de programación, 1,0 para chat y escritura creativa; `top_p` 1,0; evitar 0 porque las versiones anteriores entraban en bucle en el razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-Basalt (este repo) | No disponible | No disponible | NVFP4-q8 en `.basalt`, 19,73 GB | Apache 2.0 | Hugging Face, requiere GPU Blackwell y Basalt 0.5.5 | Sin censura, con Prime add-on |
| Inkling-2-Mini-Unbound (sin empaquetar) | No disponible | No disponible | Pesos originales para Transformers, SGLang o vLLM | Apache 2.0 | Hugging Face | Mismo modelo, orientado a servidores GPU |
| Inkling-2-Mini-Unbound-GGUF | No disponible | No disponible | GGUF | Apache 2.0 | Hugging Face | Pensado para tarjetas de 16 GB, Mac, CPU y llama.cpp/LM Studio/Ollama |
| Inkling 2 Mini (Thinking Machines Lab) | No disponible | No disponible | Pesos abiertos | No disponible en esta ficha | Hugging Face (`thinkingmachines/Inkling-2-Mini`) | Modelo de origen con rechazos, multimodal y razonamiento privado |

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas: da respuestas detalladas a peticiones de contenido peligroso o ilegal que el original rechaza, y no lleva entrenamiento de seguridad añadido encima.
- No debe desplegarse a usuarios finales sin salvaguardas propias, ni en entornos donde sus salidas puedan llegar a alguien que no haya elegido usar un modelo sin censura.
- Riesgo de alucinación y de razonamiento erróneo no cuantificado en esta ficha; no hay benchmarks publicados.
- Con `temperature` 0 las versiones anteriores entraban en bucle en el razonamiento; el autor también señala que en tareas de agente con varios turnos, `temperature` 1,0 produce llamadas repetidas a herramientas y ediciones.
- El fichero no se ejecutó en GPU con Basalt antes de publicarse: velocidad, consola de servicio y comportamiento en contextos largos están sin verificar con este archivo concreto.
- Basalt 0.6.0 no carga el paquete por un conflicto con los tensores de expertos (`experts_gate_up`), incidencia 859 del motor; la solución indicada es usar 0.5.5.
- Requiere hardware Blackwell con compute capability 12.0 y no cabe en tarjetas de 16 GB; no hay alternativa en este repositorio para GPU no Blackwell, Apple Silicon o CPU.
- Licencia Apache 2.0: permite uso comercial, pero el riesgo legal y reputacional del contenido generado sin filtros recae en el operador.
- Idioma y sesgos: no se documenta en la tarjeta el conjunto de idiomas cubiertos ni evaluaciones de sesgo.
- Tamaño del repositorio: 98,7 GB en total por las versiones anteriores; descargar solo el fichero v3.1 (19,73 GB) con `hf download`.

## Enlaces

- Repositorio de este modelo: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-Basalt
- Modelo base empaquetado (Inkling-2-Mini-Unbound): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo de origen (Inkling 2 Mini, Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Versión GGUF: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Guía de Inkling 2 Mini en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/inkling2.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Perfil de nokeepai en Hugging Face: https://huggingface.co/nokeepai
- Sitio de nokeep (y referencia de su API): https://nokeep.ai/?ref=huggingface
- API de nokeep: https://nokeep.ai/api?ref=hf-unbound
- X de nokeepai: https://x.com/nokeepai
- X de nikshepsvn: https://x.com/nikshepsvn
- X de mad3man0: https://x.com/mad3man0
- Discord de la comunidad: https://discord.gg/DPyCnbFE6b
