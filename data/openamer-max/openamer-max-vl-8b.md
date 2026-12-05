# openamer-max/openamer-max-vl-8b

## Resumen

OpenAmer VL-8B es un modelo multimodal de tipo image-text-to-text publicado por openamer-max, un proyecto independiente que distribuye un asistente personal local y sin conexión. Se trata de un ajuste mediante QLoRA sobre la base Qwen3-VL-8B-Instruct, con un adaptador entrenado sobre un conjunto de datos propio y posteriormente fusionado con los pesos base y cuantizado a 4 bits en formato GGUF (Q4_K_M). El resultado es un modelo de 8.190.735.360 parámetros y un único archivo de 4,7 GB.

El modelo está pensado para ejecutarse en local dentro del ecosistema OpenAmer, que incluye un agente de escritorio con 126 herramientas. Su entrenamiento se centró en dos áreas concretas: imágenes de consola renderizadas (tablas, trazas de pila, diffs y líneas de versión) y un conjunto reducido de ejemplos de llamadas a herramientas en formato nativo. La licencia es Apache-2.0.

Es relevante ahora por su transparencia: el propio autor declara que este primer ensamblaje de 8B todavía no supera al modelo de 7B que usa en producción (17/24 frente a 22/24 en un banco de 24 tareas), y que no cumple el requisito de contexto de 64.000 tokens que exige el agente. Se publica como paso intermedio verificable, no como actualización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-8B-Instruct) con adaptador QLoRA fusionado |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurado en el Modelfile) |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | de, bs, hr, sr, en (según etiquetas de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `openamer-max-vl-8b-Q4_K_M.gguf`, 4,7 GB) |

## Arquitectura y entrenamiento

La base es Qwen3-VL-8B-Instruct, un transformer multimodal que procesa texto e imágenes. Sobre ella se aplicó un adaptador QLoRA con rango r=16 y tasa de aprendizaje 2e-4, entrenado durante 3 épocas y 303 pasos, con una pérdida final de entrenamiento de 0,5957. El conjunto de datos constó de 807 ejemplos: 657 de texto y 150 de imagen. El entrenamiento se ejecutó en una GPU T4 con un pico de VRAM de 11,42 GiB. Posteriormente el adaptador se fusionó con los pesos base y el conjunto se cuantizó a 4 bits.

Las imágenes de entrenamiento son 150 capturas renderizadas de consola que cubren tablas, trazas de pila, diffs y líneas de versión, lo que orienta la capacidad visual hacia la lectura de interfaces de terminal y texto técnico en pantalla. El entrenamiento incluye además 40 líneas de ejemplo con llamadas a herramientas en el formato nativo de etiquetas tool_call. No se documenta el uso de RLHF ni DPO, ni el volumen total de tokens de texto empleado más allá del número de ejemplos.

## Capacidades

- Generación de texto conversacional en alemán, bosnio, croata, serbio e inglés.
- Comprensión de imágenes orientada a capturas de consola: tablas, trazas de error, diffs y líneas de versión.
- Llamada a herramientas en formato nativo de etiquetas tool_call, con 40 ejemplos de entrenamiento.
- Ejecución local y sin conexión mediante Ollama (versión 0.4 o superior).
- Integración con el agente OpenAmer, que aporta 126 herramientas, interfaz de escritorio, entrada de voz y control del navegador.
- Conversación multi-turno dentro de una ventana de 16.384 tokens.

## Casos de uso

- Lectura de capturas de terminal: el modelo puede recibir una imagen de una consola con una traza de pila o un diff y extraer el mensaje de error o los cambios relevantes, aprovechando que fue entrenado con 150 capturas de este tipo.
- Asistencia técnica en escritorio local: integrado en OpenAmer, permite consultar errores y comandos sin enviar datos a la nube, lo que encaja en entornos con requisitos de privacidad.
- Análisis de tablas en imagen: puede transcribir o interpretar tablas renderizadas, útil para digitalizar salidas de herramientas que solo se muestran en pantalla.
- Automatización con herramientas: gracias al formato nativo de llamadas, puede encadenar acciones dentro del agente OpenAmer para tareas de escritorio acotadas.
- Soporte multilingüe en la región: cubre alemán, bosnio, croata y serbio, lo que permite atender consultas en esas lenguas en un asistente personal.
- Prototipado y evaluación de pipelines multimodales: al ser un GGUF pequeño y de licencia permisiva, sirve para probar flujos de visión y texto en hardware modesto antes de escalar a modelos mayores.
- Base para ajustes posteriores: al estar publicado con licencia Apache-2.0 y pesos GGUF, puede reutilizarse como punto de partida para nuevos adaptadores sobre Qwen3-VL.

## Benchmarks y rendimiento

| Medición (mismo banco, 24 tareas) | Resultado |
|---|---|
| openamer-max-vl-8b (este modelo) | 17/24 |
| openamer-max-7b (en producción) | 22/24 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El conjunto visual tampoco ha sido medido según la model card.

## Requisitos de hardware

- VRAM estimada: unos 6 GB de RAM según la tabla del autor; 8 GB de VRAM medidos en ejecución.
- El archivo GGUF Q4_K_M ocupa 4,7 GB.
- Cabe en GPU de consumo: se cita una RTX 5060 Laptop con 8.151 MiB, suficiente para los pesos pero no para el contexto completo de 64k.
- Con contexto de 64.000 tokens se estiman unos 15 GB de VRAM (4,7 de pesos + 9,0 de caché KV + 1,2 de codificador de imagen), por encima de la GPU citada.
- Despliegue mediante Ollama (>= 0.4) con `ollama run hf.co/openamer-max/openamer-max-vl-8b:Q4_K_M` o creando un Modelfile propio con `num_ctx 16384` y `temperature 0.3`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| openamer-max-vl-8b | 8,2B | 16.384 | Apache-2.0 | GGUF Q4_K_M | Ajuste QLoRA sobre Qwen3-VL-8B; 17/24 en banco propio |
| openamer-max-7b | no disponible | 65.536 | no disponible | no disponible | En producción; 22/24 en el mismo banco |
| Qwen3-VL-8B-Instruct | 8B (clase) | no disponible en la información | no disponible en la información | safetensors (base) | Modelo base sin ajuste |

## Limitaciones y advertencias

- El propio autor indica que este ensamblaje no supera al 7B en producción (17/24 frente a 22/24), por lo que no debe tratarse como una mejora.
- La ventana de contexto es de 16.384 tokens, insuficiente para el requisito de 64.000 tokens del agente OpenAmer; con 64k se necesitarían unos 15 GB de VRAM.
- La capacidad visual solo se entrenó con 150 capturas de consola y no se ha medido en un conjunto de prueba de imagen, por lo que su generalización fuera de ese dominio es incierta.
- El ajuste se basa en 807 ejemplos, un volumen reducido que limita la cobertura de casos y aumenta el riesgo de sobreajuste al dominio de terminal.
- Riesgo de alucinación no cuantificado; no hay benchmarks estándar publicados.
- Idiomas declarados limitados a de, bs, hr, sr y en; el rendimiento fuera de ellos no está documentado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye como GGUF cuantizado y sin garantías del autor.
- La model card está redactada en alemán y contiene enlaces a descargas externas y a una cuenta de donaciones; conviene verificar su procedencia antes de ejecutar binarios.

## Enlaces

- Hugging Face: https://huggingface.co/openamer-max/openamer-max-vl-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Sitio web del proyecto: https://openamer-max.github.io
- Lista de compatibilidad de dispositivos: https://openamer-max.github.io/geraetepass/
- API de traducción: https://openamer-max-openamer-translate.hf.space/health
- Código fuente: https://github.com/openamer-max/openamer
- Descarga del agente para Windows: https://github.com/openamer/openamer/releases/download/v261127/OpenAmer-Setup-261127-win-x64.exe
- Grupo de soporte: https://www.facebook.com/groups/1862788325147358/
- Donaciones: https://www.paypal.com/qrcodes/p2pqrc/BVZD4HRJ9G6YG
