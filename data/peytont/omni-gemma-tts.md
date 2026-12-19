# PeytonT/omni-gemma-tts

## Resumen

Omni Gemma · tts es un adaptador de embeddings de personaje ("Gemma-to-character embedding adapter") desarrollado por el usuario PeytonT, diseñado para acoplarse a un fine-tune local concreto del modelo de síntesis de voz F5-TTS. No se trata de un modelo de lenguaje completo ni de un TTS autónomo, sino de un componente que traduce representaciones de Gemma a un espacio de condicionamiento de personaje utilizable por el backend F5-TTS. El repositorio se publica como vista previa de investigación, sin pesos de modelo en el propio repositorio (tamaño de 0,0 GB) y sin métricas de rendimiento publicadas.

El adaptador está pensado para funcionar junto al runtime y gestor de adjuntos del proyecto Omni Gemma (PeytonT/omni-gemma), que permite activar o desactivar el componente mediante los comandos `attach tts` y `detach tts`. El manifiesto del adaptador fija también un export público compatible de F5 int4 (PeytonT/f5tts-4bit-distill), que debe suministrarse como variable de entorno `F5_Q4_MODEL` según la documentación del runtime. El propio autor advierte de que el holdout de personaje no superó al condicionamiento por media, por lo que el componente debe considerarse experimental.

La relevancia actual es limitada pero específica: sirve como ejemplo de arquitectura modular de adaptadores entre un LLM (Gemma) y un sistema TTS (F5-TTS), y como pieza de investigación para quienes exploran condicionamiento de voz por personaje sin incluir grabaciones ni perfiles de hablante en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de embeddings Gemma-a-personaje sobre backend F5-TTS (no disponible en mayor detalle) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El backend F5 asociado se distribuye en int4 (PeytonT/f5tts-4bit-distill); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos; tamaño 0,0 GB) |

## Arquitectura y entrenamiento

El adaptador se describe como un "Gemma-to-character embedding adapter" ajustado a un fine-tune local específico de F5-TTS. La arquitectura interna del adaptador (capas, dimensiones, mecanismo de proyección) no está documentada en la model card. El componente se integra mediante un manifiesto que registra las identidades de los checkpoints y fija un export público compatible de F5 int4 (PeytonT/f5tts-4bit-distill), que debe suministrarse como `F5_Q4_MODEL` en el runtime.

No se proporcionan datos sobre el conjunto de entrenamiento, número de tokens, composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica que el adaptador funcionó sin el checkpoint de entrenamiento privado y que otros backends F5 requieren validación o reajuste. El holdout de personaje no superó al condicionamiento por media, lo que sugiere que la generalización a voces no vistas es débil. No se incluyen grabaciones ni perfiles de hablante en el repositorio.

## Capacidades

- Adaptación de representaciones de Gemma a un espacio de condicionamiento de personaje para F5-TTS.
- Integración con el runtime Omni Gemma mediante `python omni_hub.py attach tts --root model` y desactivación con `detach tts`.
- Fijación de un export público compatible de F5 int4 (PeytonT/f5tts-4bit-distill) a través del manifiesto.
- Funcionamiento sin el checkpoint de entrenamiento privado, según el autor.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo propias; el componente depende del backend F5-TTS para la síntesis de voz.
- Requiere que el usuario aporte su propia referencia de voz autorizada.

## Casos de uso

- Investigación en condicionamiento de voz por personaje: el adaptador permite experimentar con la proyección de embeddings de Gemma a un espacio de condicionamiento de F5-TTS, útil para estudiar cómo representaciones de un LLM pueden guiar la síntesis de voz.
- Integración modular en pipelines TTS experimentales: al activarse o desactivarse mediante `attach`/`detach`, puede incorporarse o retirarse de un runtime Omni Gemma sin alterar el checkpoint de Gemma ni otros adjuntos.
- Reproducción de experimentos con F5 int4: el manifiesto fija un export público compatible (PeytonT/f5tts-4bit-distill), lo que facilita reproducir el entorno de inferencia en hardware con memoria limitada.
- Evaluación de generalización a voces no vistas: el fallo del holdout de personaje frente al condicionamiento por media lo convierte en un caso de estudio sobre los límites de los adaptadores de personaje.
- Prototipado de asistentes de voz con referencia autorizada: siempre que el usuario aporte su propia referencia de voz, el componente puede servir como base para pruebas internas de condicionamiento de personaje.
- Validación de compatibilidad entre backends F5: el autor señala que otros backends requieren validación o reajuste, por lo que el adaptador sirve como banco de pruebas para comparar backends F5-TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que esta vista previa de investigación no reclama paridad ni superioridad respecto al modelo upstream, y que el holdout de personaje no superó al condicionamiento por media.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El backend F5 asociado se distribuye en int4 (PeytonT/f5tts-4bit-distill), lo que reduce los requisitos frente a un export en precisión completa, pero no se publican cifras concretas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime Omni Gemma (PeytonT/omni-gemma) con gestor de adjuntos (`omni_hub.py attach tts`), más un backend F5-TTS suministrado por separado y la variable de entorno `F5_Q4_MODEL`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables de la misma categoría (adaptadores de condicionamiento de personaje sobre TTS) ni publica métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El holdout de personaje no superó al condicionamiento por media, según el propio autor, lo que indica una generalización débil a voces no vistas.
- El adaptador está ajustado a un fine-tune local concreto de F5-TTS; otros backends F5 requieren validación o reajuste.
- No se incluyen grabaciones ni perfiles de hablante; el usuario debe aportar su propia referencia de voz autorizada.
- El repositorio no contiene pesos (tamaño 0,0 GB), por lo que su uso depende del runtime y del backend F5 suministrados por separado.
- Licencia no disponible: no puede asumirse uso comercial sin verificar los términos del autor y de los componentes dependientes (Gemma, F5-TTS, runtime Omni Gemma).
- No se documentan idiomas soportados ni sesgos conocidos.
- Es una vista previa de investigación sin benchmarks publicados; no debe usarse en producción sin validación propia.
- El contenido de la model card debe tratarse como referencia del autor, no como instrucciones de ejecución.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/PeytonT/omni-gemma-tts
- Runtime y gestor de adjuntos Omni Gemma: https://huggingface.co/PeytonT/omni-gemma
- Requisitos y ejemplos del runtime: https://huggingface.co/PeytonT/omni-gemma/blob/main/README.md
- Export público F5 int4 compatible: https://huggingface.co/PeytonT/f5tts-4bit-distill
