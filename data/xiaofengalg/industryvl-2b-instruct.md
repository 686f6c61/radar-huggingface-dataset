# XiaofengAlg/IndustryVL-2B-Instruct

## Resumen

IndustryVL-2B-Instruct es un modelo multimodal de tipo vision-language desarrollado por Xiaofeng Shi (XiaofengAlg) como un ajuste fino de Qwen2-VL-2B-Instruct sobre datos de preguntas y respuestas visuales (VQA) del dominio industrial. El objetivo es conservar las capacidades generales del modelo base mientras se mejoran las métricas en escenarios industriales, un nicho donde los modelos generalistas suelen fallar por falta de vocabulario tecnico especifico.

El modelo mantiene la arquitectura transformer multimodal de Qwen2-VL, con aproximadamente 2.442 millones de parametros (2,44 B) en formato safetensors y un repositorio de 4,9 GB. Al heredar la configuracion del modelo base, soporta procesamiento de imagenes y video con un rango de tokens visuales configurable entre 4 y 16.384 por imagen, lo que permite ajustar el equilibrio entre velocidad y memoria.

Es relevante ahora porque representa un ejemplo de especializacion vertical de sub-3B: un modelo pequeno, con licencia Apache 2.0 y compatible con el ecosistema transformers y TGI, que puede desplegarse en hardware modesto para tareas de inspeccion visual, mantenimiento o control de calidad. El autor lo describe explicitamente como una version experimental sujeta a iteraciones futuras, y la model card indica que los datos de entrenamiento se obtuvieron mediante mineria y sintesis a partir de fuentes abiertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (Qwen2-VL) |
| Parametros totales | 2.442.359.296 (2,44 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2-VL-2B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

IndustryVL-2B-Instruct reutiliza la arquitectura de Qwen2-VL-2B-Instruct, un transformer multimodal que combina un encoder visual con un decodificador de lenguaje y emplea un mecanismo de tokens visuales dinamicos. El rango de tokens visuales por imagen es configurable entre 4 y 16.384, lo que permite controlar el coste computacional en escenarios con multiples imagenes o video. El modelo se carga mediante `Qwen2VLForConditionalGeneration` y `AutoProcessor`, con soporte para `flash_attention_2` para acelerar la inferencia y reducir el uso de memoria.

El entrenamiento consistio en un ajuste fino supervisado sobre datos multimodales de dominio industrial, minados y sintetizados a partir de conjuntos abiertos, segun indica la model card. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales. El autor declara que el modelo mantiene las capacidades generales del base mientras mejora las metricas en el dominio industrial, y agradece el apoyo del proyecto nacional de ciencia y tecnologia de China (No. 2022ZD0116314). La version publicada se describe como experimental.

## Capacidades

- Generacion de texto e imagen-a-texto (image-text-to-text) en conversaciones multi-turno.
- Comprension de imagenes y video, con control del numero de tokens visuales por imagen (4-16.384).
- Razonamiento visual aplicado a escenarios industriales: inspeccion, identificacion de componentes y descripcion de escenas tecnicas.
- Capacidades generales heredadas de Qwen2-VL-2B-Instruct, incluyendo descripcion de imagenes, OCR y respuesta a preguntas visuales.
- Soporte bilingue chino-ingles.
- Compatibilidad con plantillas de chat (`apply_chat_template`) y con el ecosistema transformers, TGI y endpoints compatibles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inspeccion visual de componentes industriales: el modelo puede recibir una fotografia de una pieza o maquina y responder preguntas sobre su estado, tipo o posibles defectos, aprovechando el ajuste fino sobre VQA industrial.
- Mantenimiento asistido: un tecnico envia una imagen de un equipo y el modelo describe la escena o responde a preguntas de diagnostico en chino o ingles, con un coste de inferencia bajo al tratarse de un modelo de 2,44 B.
- Control de calidad en linea de produccion: integrado en un pipeline que envia capturas de camara y recibe descripciones o clasificaciones textuales, gracias a su compatibilidad con transformers y TGI.
- Digitalizacion de documentacion tecnica: lectura y descripcion de diagramas, etiquetas o paneles mediante las capacidades de OCR y comprension visual heredadas del modelo base.
- Asistente de formacion para operarios: conversaciones multi-turno con imagenes de referencia para explicar procedimientos o identificar riesgos en una planta.
- Prototipado rapido en entornos con GPU de consumo: al ser un modelo de 2,44 B con licencia Apache 2.0, permite experimentar con VQA de dominio sin infraestructura dedicada.
- Analisis de video industrial: el soporte de video de Qwen2-VL permite procesar secuencias cortas para describir procesos o detectar anomalias visuales, ajustando el rango de tokens visuales para equilibrar latencia y detalle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una mejora en metricas de dominio industrial respecto al modelo base, pero no incluye cifras concretas ni tablas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5-6 GB para los pesos (2,44 B parametros) mas memoria para el encoder visual y el KV cache; en la practica, 8-12 GB cubren escenarios con una imagen y contexto moderado.
- En cuantizacion de 8 bits o 4 bits (mediante herramientas externas como bitsandbytes o llama.cpp, no documentadas por el autor), la VRAM puede reducirse a 2-4 GB, aunque la cuantizacion no esta oficialmente soportada en la model card.
- GPU recomendadas: A100 o H100 para despliegues de produccion con alto throughput; RTX 4090, RTX 3090 o RTX 4080 para desarrollo e inferencia interactiva.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 para una sola imagen; con `flash_attention_2` se reduce el consumo en escenarios multi-imagen y video.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (TGI, etiqueta presente en el repo) y endpoints compatibles; vLLM, llama.cpp y Ollama no estan documentados por el autor para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| IndustryVL-2B-Instruct | 2,44 B | no disponible | zh, en | Apache 2.0 | Ajuste fino industrial de Qwen2-VL-2B |
| Qwen2-VL-2B-Instruct | ~2,2 B | no disponible en la informacion | multilingue | Apache 2.0 | Modelo base, capacidades generales |
| Qwen2-VL-7B-Instruct | ~8,3 B | no disponible en la informacion | multilingue | Apache 2.0 | Version mayor del mismo linaje, mayor capacidad pero mas VRAM |

La comparativa se limita al linaje Qwen2-VL porque la informacion proporcionada no incluye datos de rendimiento de IndustryVL-2B-Instruct frente a alternativas de otros fabricantes. No se dispone de cifras de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Version experimental: el autor indica explicitamente que se trata de una version experimental sujeta a iteraciones, por lo que no se recomienda para produccion critica sin validacion previa.
- Sesgos conocidos: no documentados en la model card; al heredar el modelo base y entrenarse con datos minados y sintetizados, puede arrastrar sesgos de esas fuentes.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en VQA industrial puede describir componentes o estados inexistentes, especialmente con imagenes de baja calidad o fuera del dominio de entrenamiento.
- Limitaciones de idioma: solo chino e ingles declarados; el rendimiento en castellano no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion proporcionada; debe consultarse la documentacion de Qwen2-VL-2B-Instruct.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datos de entrenamiento, no detalladas.
- Datos de entrenamiento: la composicion exacta del dataset sintetizado no se publica, lo que dificulta evaluar la cobertura y los posibles sesgos de dominio.
- Adopcion muy baja: 4 descargas y 1 like en el momento de la consulta, sin evidencia de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiaofengAlg/IndustryVL-2B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Guia de uso del modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct#quickstart
- Coleccion Industry-Domain LLMs: https://huggingface.co/collections/XiaofengAlg/industry-6a8eb7df0e976151cc7e5a4c
- Homepage del autor: https://xiaofengshi.com/
- GitHub del autor: https://github.com/xiaofengShi
- Perfil de Hugging Face del autor: https://huggingface.co/XiaofengAlg
- ORCID: https://orcid.org/0009-0009-6052-7713
- Google Scholar: https://scholar.google.com/citations?user=DJLXJtAAAAAJ&hl=en
