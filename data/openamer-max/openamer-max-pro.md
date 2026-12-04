# openamer-max/openamer-max-pro

## Resumen

OpenAmer-Pro es un ajuste fino (fine-tune) del modelo Mistral-Small-24B-Instruct-2501 de Mistral AI, publicado por el usuario openamer-max bajo licencia Apache-2.0. Se distribuye principalmente en formato GGUF cuantizado Q4_K_M (13,35 GB) para su uso con llama.cpp y Ollama en entornos locales, sin necesidad de cuenta ni conexión a la nube. El modelo forma parte de una familia escalonada (Watch, Phone, Tab, Desktop, Pro, Ultra, VL-8B) orientada a inferencia on-device, y según la model card está especializado en conversación multilingüe en alemán, bosnio, croata, serbio e inglés.

El ajuste se realizó mediante QLoRA de 4 bits (r=32, alpha=64) sobre el modelo base, con un entrenamiento de solo 170 pasos en una GPU L40S de 48 GB durante 37 minutos, alcanzando un pico de VRAM de 19,46 GB. El resultado es un modelo de 23.572.403.200 parámetros totales (24B nominales) que, según las mediciones del propio autor, obtiene 43/45 (95,6 %) en un banco de pruebas propietario de 45 casos, por debajo de la variante Desktop (14,7B, 44/45) de la misma familia.

La relevancia de este modelo es doble: por un lado, demuestra un flujo de trabajo de ajuste fino muy económico sobre un modelo Apache-2.0 consolidado; por otro, la propia model card es inusualmente honesta al señalar que el aumento de tamaño no se traduce automáticamente en mejor calidad, lo que lo convierte en un caso interesante para quienes evalúan relaciones coste-calidad en despliegues locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral-Small-24B-Instruct-2501) |
| Parametros totales | 23.572.403.200 (24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card sugiere num_ctx 8192 en el Modelfile de Ollama) |
| Tipos de cuantizacion | Q4_K_M (13,35 GB) como cuantizacion principal publicada; GGUF |
| Idiomas soportados | de, bs, hr, sr, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Mistral-Small-24B-Instruct-2501, un modelo denso de 24B parámetros con licencia Apache-2.0. Sobre esa base se aplicó un ajuste fino con QLoRA de 4 bits (rango r=32, alpha=64), entrenado en HF Jobs sobre una GPU NVIDIA L40S de 48 GB durante 170 pasos, con un tiempo total de 37 minutos y un pico de VRAM de 19,46 GB. No se detalla en la información disponible la composición del dataset de ajuste, el número de tokens utilizados ni si hubo etapas de RLHF o DPO posteriores.

La innovación principal no reside en la arquitectura sino en el enfoque de producto: el modelo se empaqueta como una pieza de una familia escalonada con un banco de pruebas común (45 casos congelados) y una tabla pública de requisitos de dispositivo (tamaño, RAM, resultado en el banco de pruebas y tiempo de respuesta). La model card distingue explícitamente entre las capacidades que residen en los pesos (los cinco idiomas listados) y las que aporta el agente OpenAmer que lo acompaña (detección de idioma, selección de herramientas, traducción), un matiz relevante para no sobreestimar el modelo por sí solo.

## Capacidades

- Generación de texto conversacional multi-turno en alemán, bosnio, croata, serbio e inglés.
- Razonamiento y respuesta a instrucciones heredados del modelo base Mistral-Small-24B-Instruct-2501.
- Capacidad de seguir instrucciones de formato, aunque la model card documenta un fallo real en el que se ignoró la instrucción "una sola palabra".
- Integración con el agente OpenAmer (126 herramientas, interfaz de escritorio, entrada de voz, control de navegador) cuando se instala el producto completo, no solo los pesos.
- Compatibilidad con endpoints y con el ecosistema Ollama/llama.cpp (tag endpoints_compatible).
- Soporte multilingüe limitado a los cinco idiomas declarados en los pesos; otras lenguas dependen del agente externo.
- No se documentan capacidades de visión, audio nativo ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Asistente conversacional local en alemán o lenguas del ámbito bosnio-croata-serbio: el modelo puede gestionar diálogos multi-turno sin conexión a la nube, lo que encaja en entornos con requisitos de privacidad o sin conectividad estable.
- Despliegue en estaciones de trabajo con 16 GB de RAM libre: la cuantización Q4_K_M (13,35 GB) permite ejecutar el modelo en hardware de consumo alto o en equipos de oficina con suficiente memoria, usando Ollama con un solo comando.
- Atención al cliente en mercados de Europa central y Balcanes: el soporte nativo de de, bs, hr y sr lo hace adecuado para triajes y respuestas de primer nivel en esos idiomas, con escalado a humano cuando sea necesario.
- Generación de borradores y resúmenes internos: para equipos que ya trabajan con Mistral-Small y quieren una variante ajustada al dominio sin salir del ecosistema GGUF.
- Base para experimentación con QLoRA: el flujo documentado (170 pasos, 37 minutos, L40S) sirve como referencia reproducible para ajustes finos de bajo coste sobre modelos Apache-2.0.
- Evaluación comparativa de familias de modelos: útil para investigadores que quieran contrastar la relación tamaño-calidad dentro de una misma familia con un banco de pruebas común de 45 casos.
- Prototipado de agentes locales: combinado con el agente OpenAmer, permite probar flujos con herramientas y control de navegador en local, sin API key ni cuenta.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen del banco de pruebas propietario del autor (Prüfstand v2, 45 casos congelados), no de benchmarks estándar como MMLU, HumanEval o GSM8K.

| Modelo | Parametros | Tamano | Prüfstand v2 (45 casos) |
|---|---|---|---|
| OpenAmer Watch | 0,60B | 639 MB | 37/45 (82,2 %) |
| OpenAmer Phone | 3,09B | 2,5 GB | 43/45 (95,6 %) |
| OpenAmer Tab | 7,62B | 4,4 GB | 42/45 (93,3 %) |
| OpenAmer Desktop | 14,70B | 8,4 GB | 44/45 (97,8 %) |
| OpenAmer Pro (este modelo) | 24,00B | 13,4 GB | 43/45 (95,6 %) |
| Base Qwen2.5-14B sin entrenar | 14,70B | no disponible | 22/45 (48,9 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La comparación con Qwen2.5-14B sin entrenar aparece en la model card del autor, pero corresponde a otra variante de la familia, no al modelo base de este ajuste.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 16 GB de memoria libre según la model card (13,35 GB de pesos Q4_K_M más overhead de contexto y runtime).
- GPU recomendadas: no se especifican GPU concretas para inferencia; el entrenamiento se realizó en una NVIDIA L40S de 48 GB. Para inferencia, una GPU con 16-24 GB de VRAM (RTX 4090, RTX 3090, A10G, L4) es suficiente para Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más de VRAM (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090) o mediante offloading parcial a CPU con llama.cpp.
- Opciones de despliegue: Ollama (`ollama run amersacirovic/openamer-max-pro`), llama.cpp con el GGUF y un Modelfile, y presumiblemente cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI, que requerirían los pesos en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada. La model card remite a la página del "Gerätepass" para tiempos de respuesta medidos por dispositivo.
- Configuración recomendada por el autor: `temperature 0`, `repeat_penalty 1.0`, `num_ctx 8192`. El autor advierte que con `repeat_penalty 1.1` el modelo invirtió una negación en pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenAmer-Pro | 24B | no disponible (sugerido 8192 en Ollama) | Apache-2.0 | GGUF Q4_K_M | Ajuste QLoRA de Mistral-Small-24B; 43/45 en banco propio |
| Mistral-Small-24B-Instruct-2501 | 24B | no disponible en la informacion | Apache-2.0 | safetensors (y GGUF de terceros) | Modelo base sin ajustar; referencia directa |
| OpenAmer Desktop | 14,7B | no disponible | Apache-2.0 (familia) | GGUF | 44/45 en el mismo banco; menor tamaño y mejor resultado según el autor |
| OpenAmer Ultra | 32B | no disponible | Apache-2.0 (familia) | GGUF | 41/45 en el mismo banco; mayor tamaño, menor puntuación |

La comparación más informativa es interna a la familia: Pro (24B) queda por debajo de Desktop (14,7B) en el banco del autor, lo que sugiere que el ajuste fino y la cuantización tienen más impacto que el tamaño bruto en esa prueba concreta. Frente al modelo base Mistral-Small-24B no se ofrecen métricas comparativas directas en la información disponible.

## Limitaciones y advertencias

- El propio autor reconoce que Pro no supera a Desktop en su banco de pruebas: seis parámetros más y 5 GB más de memoria para un punto menos. No debe asumirse mejora por tamaño.
- El banco de pruebas es propietario y de solo 45 casos, sin validación externa ni comparación con benchmarks estándar; los resultados no son extrapolables a tareas generales.
- Se documentan dos fallos en el banco: uno de formato (ignorar la instrucción "una sola palabra") y otro de redacción con contenido correcto. Puede haber más casos no cubiertos.
- Idiomas limitados a de, bs, hr, sr y en en los pesos; el resto de lenguas depende del agente externo, no del modelo.
- Riesgo de alucinación inherente a los modelos de 24B ajustados con pocos pasos (170); no se documentan evaluaciones de factualidad.
- La sensibilidad a parámetros de muestreo es alta: el autor advierte que `repeat_penalty` distinto de 1.0 puede invertir negaciones, lo que exige configuración cuidadosa en producción.
- La licencia Apache-2.0 permite uso comercial, pero la model card incluye promoción de un producto (OpenAmer Agent) y enlaces a descargas ejecutables de Windows; conviene tratar esa parte como material promocional y no como especificación técnica.
- No se detalla el dataset de ajuste ni posibles sesgos introducidos; la evaluación de sesgos queda pendiente.
- El contexto máximo real no está confirmado en la información disponible; el valor 8192 del Modelfile es una recomendación, no una especificación verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openamer-max/openamer-max-pro
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Ollama registry: https://ollama.com/amersacirovic/openamer-max-pro
- Demo en el navegador (ZeroGPU): https://openamer-max-openamer-max-demo.hf.space
- Dataset del banco de pruebas: https://huggingface.co/datasets/openamer-max/openamer-max-benchmark
- Página del "Gerätepass" (requisitos por dispositivo): https://openamer-max.github.io/geraetepass/
- Sitio web del proyecto: https://openamer-max.github.io
- API de traducción (138 idiomas): https://openamer-max-openamer-translate.hf.space/health
- Código fuente: https://github.com/openamer-max/openamer
- Descarga del agente OpenAmer para Windows: https://github.com/openamer/openamer/releases/download/v261127/OpenAmer-Setup-261127-win-x64.exe
