# Xylolabs/Muse-Glimmer-30B-tt-model

## Resumen

Muse-Glimmer-30B-tt-model es un paquete de despliegue realizado por Xylolabs que permite ejecutar el modelo base meta-models/Muse-Glimmer-30B (30.000 millones de parámetros) sobre aceleradores Tenstorrent Blackhole, en concreto sobre una chip P150 o sobre configuraciones de cuatro chips p300c integradas en un QuietBox 2. No es un modelo nuevo: es un bundle de scripts, manifiesto y pesos cuantizados que expone el modelo a través de un servidor HTTP compatible con la API de OpenAI.

El problema que resuelve es la puesta en marcha de un modelo de 30B en hardware no GPU de Tenstorrent, empaquetando pesos en formato bfp4-packed (23,41 GB), kernels Tensix y un sistema de gestión tipo `tt-model` que automatiza la descarga, el servicio y la verificación. Es relevante ahora porque demuestra inferencia de un modelo grande sobre silicio Blackhole con una puerta compatible con OpenAI, aunque con restricciones claras de concurrencia y de longitud de contexto.

La versión publicada tiene escasa tracción en Hugging Face (0 descargas y 0 likes en el momento de redactar la ficha) y la información disponible se limita a la model card del bundle: arquitectura, datos de entrenamiento e idiomas del modelo base no están documentados en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (heredada del modelo base meta-models/Muse-Glimmer-30B) |
| Parámetros totales | 30.000 millones (según el identificador del modelo; no confirmado en la model card) |
| Parámetros activos | No disponible |
| Longitud de contexto | 4224 tokens en este bundle (`max_model_len = 4224`) |
| Tipos de cuantización | bfp4-packed (pesos de 23,41 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts, manifiesto y pesos, siguiendo el modelo base) |
| Formato de pesos | bfp4-packed (repositorio Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix, revisión `f81d12ccea8a`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento: no hay datos sobre tipo de transformer, número de capas, mecanismos de atención, volumen de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO. Lo único verificable es que se trata de un modelo de generación de texto de 30B según su identificador, y que el bundle ha sido adaptado a la pila Tenstorrent (ttnn 0.83.0) mediante tensix-runner y tensix-kernels.

La innovación técnica de esta publicación no está en el modelo sino en el pipeline de despliegue: cuantización bfp4-packed para Blackhole, compilación anticipada de kernels TT-NN (la primera arrancada tarda 9 minutos en un Ryzen 9 9950X con 4 núcleos; las siguientes, 141 segundos), servidor HTTP compatible con OpenAI y soporte de `check --tools` para verificar el uso de herramientas. En la medición de perfil p300x2 con 4 chips también se reporta una variante d4096 con 49,92 tokens generados por segundo.

## Capacidades

- Generación de texto en un único flujo por petición (`max_num_seqs = 1`).
- Verificación de tool calling mediante el comando `tt-model check --tools`.
- Servicio HTTP compatible con la API de OpenAI en el puerto 20000.
- Modo texto únicamente en este bundle: las entradas de imagen y audio no se enrutan por el endpoint HTTP, aunque el modelo base podría soportarlas.
- Despliegue gestionado con `tt-model pull`, `tt-model serve`, `tt-model check` y `tt-model stop`.
- No se documentan capacidades de razonamiento multi-paso, agentes, matemáticas avanzadas ni multilingüismo en la información disponible.

## Casos de uso

- Pruebas de concepto en hardware Tenstorrent: validar el rendimiento de un modelo de 30B sobre Blackhole P150 o QuietBox 2 antes de comprometer una infraestructura mayor. El bundle reduce la integración a tres comandos de `tt-model`.
- Sustitución de endpoints OpenAI en prototipos internos: al exponer una API compatible, permite cambiar la URL base de una aplicación existente y evaluar el modelo sin reescribir el cliente.
- Evaluación de cuantización bfp4-packed: útil para investigadores que comparan precisión y velocidad entre cuantizaciones de 4 bits sobre aceleradores Tensix, usando las métricas de divergencia KL y precisión de respuesta publicadas en el repositorio de pesos.
- Servicio de asistente de texto para un único usuario concurrente: con `max_num_seqs = 1` y 4224 tokens de contexto, encaja en demos interactivas, chatbots de un solo turno por sesión o asistentes personales en local.
- Generación de texto por lotes con entradas cortas: el perfil p300x2 alcanza 2159,5 tokens/s de prefill para ISL 512 y 51,01 tokens/s de generación para OSL 128, adecuado para tareas de resumen o reescritura de documentos pequeños.
- Escenarios de borde con restricción de consumo: el QuietBox 2 con 4 chips p300c tiene 180 W de TDP, lo que permite integrar un modelo de 30B en entornos donde una GPU de 300 W o más no es viable.
- Integración en pipelines de verificación de modelos: usar `tt-model check "..."` como test de humo en CI para confirmar que un despliegue responde correctamente tras una actualización de ttnn o de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor proporciona métricas de rendimiento del despliegue, no de evaluación de calidad:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 237,1 | 2.159,5 | 51,01 | 274,2 | 4,985 | 4 chips, bfp4-packed (d4096: 49,92 tok/s) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). Las métricas de divergencia KL y precisión de respuesta se remiten al repositorio Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix, no incluidas en esta ficha.

## Requisitos de hardware

- Acelerador: Blackhole P150 (1 chip) o configuración QuietBox 2 con 4 chips Blackhole p300c (180 W TDP).
- Requisitos de plataforma: Linux x86_64, driver TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 en el entorno virtual del bundle y `tt-model` instalado.
- VRAM, en términos de memoria de dispositivo: no disponible como cifra explícita; los pesos bfp4-packed ocupan 23,41 GB en disco y se distribuyen entre los chips de la configuración.
- GPU consumer: no aplica; el bundle está orientado exclusivamente a silicio Tenstorrent.
- Despliegue: exclusivamente mediante `tt-model` (gestor oficial) y servidor HTTP compatible con OpenAI incluido en el bundle. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto, aunque VLLM aparece como etiqueta.
- Latencia: TTFT de 237,1 ms y 51,01 tokens/s de generación en p300x2 con ISL 512 y OSL 128.
- Tiempo de arranque: 9 minutos en la primera ejecución (compilación de kernels TT-NN) y 141 segundos en ejecuciones posteriores, medidos en 4 núcleos de un Ryzen 9 9950X.

## Comparativa con modelos similares

No disponible: no hay modelos comparables identificados en la información proporcionada. La comparación natural sería con otras conversiones del mismo modelo base (meta-models/Muse-Glimmer-30B) para GPU, pero no se han encontrado datos.

## Limitaciones y advertencias

- Servidor de una sola petición concurrente (`max_num_seqs = 1`): no es una solución multiusuario ni apta para cargas de producción con tráfico simultáneo.
- Contexto limitado a 4224 tokens (`max_model_len = 4224`), inferior al de la mayoría de modelos de 30B actuales.
- Solo texto en este bundle: las entradas de imagen y audio no se procesan en el endpoint HTTP.
- Primera arrancada muy costosa (9 minutos) por la compilación de kernels TT-NN; cualquier actualización de ttnn o de pesos puede volver a dispararla.
- Sin datos públicos de benchmarks, sesgos ni idiomas: no se puede evaluar calidad antes de desplegar.
- Vocabulario y documentación técnicos muy específicos del hardware: dependencia de TT-KMD, ttnn 0.83.0 y SFPI 7.96.0, lo que ata el despliegue a versiones concretas.
- Licencia Apache-2.0 tanto para el bundle como para los pesos; no obstante, la model card del modelo base no está en la información disponible, por lo que conviene verificarla para uso comercial.
- Proyecto comunitario independiente, sin afiliación ni respaldo de Tenstorrent Inc.; las marcas citadas pertenecen a dicha compañía.
- El modelo base no tiene documentación accesible en esta ficha: se desconocen sesgos, alucinación y restricciones adicionales del propio modelo.

## Enlaces

- https://huggingface.co/Xylolabs/Muse-Glimmer-30B-tt-model
- https://huggingface.co/meta-models/Muse-Glimmer-30B
- https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix
- https://github.com/XylolabsInc/tensix-runner/tree/ec18c8771b07a777f6eed475416c699d7211c029
- https://github.com/XylolabsInc/tensix-kernels/tree/582b58443399f43a3aa73cb087e433bcfeaf4656
- https://github.com/tenstorrent/tt-model-manager
- https://github.com/XylolabsInc/tensix-bfp-gptq
