# vpalmisano/inworld-sava-web

## Resumen

Inworld SAVA Web es una conversión a ONNX y cuantización del modelo Inworld SAVA, desarrollado por Inworld AI y redistribuido por el usuario vpalmisano. El modelo original resuelve dos tareas relacionadas con el procesamiento de audio conversacional en tiempo real: la detección de actividad de voz (VAD) y la detección semántica de fin de turno (end-of-turn) en diálogos hablados. La versión web está pensada para ejecutarse directamente en el navegador mediante ONNX Runtime Web, lo que permite integrar estas capacidades en aplicaciones cliente sin depender de un servidor.

La relevancia de esta ficha radica en que el modelo base incorpora una aproximación semántica al VAD: no se limita a detectar energía o presencia de voz, sino que interpreta si el hablante ha terminado su turno conversacional, una señal crítica para sistemas de voz interactivos (asistentes, agentes telefónicos, interfaces manos libres). El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial.

No se dispone de información sobre la arquitectura interna, el número de parámetros ni la longitud de contexto en la información proporcionada; los datos disponibles se limitan a la conversión ONNX, la cuantización y las etiquetas de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizado (el autor indica "converted and quantized form"; no se especifica el esquema exacto) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Inworld SAVA en la documentación proporcionada. La model card únicamente indica que se trata de un modelo de detección de actividad de voz con componente semántico ("semantic-vad"), orientado a la detección de fin de turno en flujos de audio en streaming y en tiempo real. El repositorio redistribuido es una conversión a ONNX y una cuantización del modelo original de Inworld AI, tal como declara el campo `base_model_relation: quantized`.

Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO. El archivo NOTICE del repositorio indica qué se modificó respecto al original, pero esa información no se incluye en la documentación disponible.

## Capacidades

- Detección de actividad de voz (VAD) sobre flujos de audio.
- Detección semántica de fin de turno (end-of-turn) en conversaciones habladas.
- Procesamiento en streaming y en tiempo real.
- Ejecución en navegador mediante ONNX Runtime Web.
- Modelo cuantizado para reducir el tamaño y el coste computacional en cliente.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling; el modelo es específicamente de audio.

## Casos de uso

- Asistentes de voz en navegador: el modelo puede ejecutarse en el cliente mediante ONNX Runtime Web para detectar cuándo el usuario empieza y termina de hablar, evitando enviar audio innecesario al servidor y reduciendo la latencia percibida.
- Agentes telefónicos y chatbots de voz: la detección semántica de fin de turno permite decidir con mayor precisión cuándo el interlocutor ha terminado su intervención, mejorando la naturalidad de la conversación frente a un VAD basado solo en energía.
- Interfaces manos libres (automoción, domótica): al correr en el navegador o en un cliente ligero, el modelo puede activar la captura de audio solo cuando hay habla real, ahorrando batería y ancho de banda.
- Reuniones y transcripción en vivo: segmentar el audio por turnos de habla antes de enviarlo a un sistema de reconocimiento automático del habla, reduciendo errores de segmentación.
- Atención al cliente automatizada: integrado en un pipeline de voz, permite gestionar conversaciones multi-turno detectando pausas y finales de turno con criterio semántico, no solo acústico.
- Aplicaciones de accesibilidad: activación por voz en entornos ruidosos donde un VAD simple fallaría, gracias a la componente semántica del modelo.
- Prototipado y demos web: el repositorio incluye una demo pública que facilita la evaluación rápida del modelo sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,1 GB, lo que sugiere un modelo pequeño apto para ejecución en CPU.
- GPU recomendadas: no se especifican; al ser una conversión ONNX para navegador, está pensado para ejecutarse en CPU o en aceleración WebGPU del cliente.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del repositorio y el enfoque web, aunque no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime Web (navegador); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo de audio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de VAD semántico ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en distintos acentos, idiomas o condiciones acústicas.
- Riesgo de alucinación no aplicable en el sentido habitual (no genera texto), pero sí posible error en la clasificación de turnos, especialmente en audio ruidoso o con hablantes solapados.
- No se documentan los idiomas soportados; la cobertura multilingüe es desconocida.
- La cuantización puede degradar la precisión respecto al modelo original de Inworld SAVA; el autor no publica métricas comparativas.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE para conocer los cambios aplicados y las atribuciones requeridas.
- Al ser una redistribución de un tercero (vpalmisano) y no el modelo oficial, conviene validar la integridad y el comportamiento antes de usarlo en producción.
- No se especifican requisitos de versión de ONNX Runtime ni compatibilidad con navegadores concretos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vpalmisano/inworld-sava-web
- Modelo base: https://huggingface.co/inworld/sava
- Repositorio GitHub: https://github.com/vpalmisano/inworld-sava-web/
- Demo: https://vpalmisano.github.io/inworld-sava-web/
