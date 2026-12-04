# Xylolabs/InternVL3.5-8B-GGUF

## Resumen

InternVL3.5-8B-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo multimodal InternVL3.5-8B, desarrollado originalmente por OpenGVLab (Shanghai AI Laboratory) y empaquetado para `llama.cpp` por Xylolabs. El modelo base es un transformer de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) que combina un codificador visual con un decodificador de lenguaje, orientado a tareas de comprensión de imagen y texto, razonamiento visual y generación conversacional.

Este repositorio concreto no es un modelo nuevo, sino una escalera de cuantizaciones calibradas con imatrix que va desde `Q2_K` (3,28 GB) hasta `Q8_0` (8,71 GB), lo que permite ejecutar el modelo en hardware de consumo con pérdidas de calidad medibles y documentadas. La relevancia práctica está en que acerca un modelo de visión-lenguaje de 8B a GPUs de 24 GB e incluso a equipos con menos VRAM usando cuantizaciones agresivas, manteniendo la licencia Apache 2.0 del modelo original.

El autor publica métricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada), lo que facilita elegir el nivel de cuantización según el compromiso entre tamaño y calidad. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicación muy reciente y sin validación comunitaria todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + decodificador de lenguaje); detalles internos del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | 8.190.735.360 (aproximadamente 8,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K segun la tabla de hardware del autor |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para llama.cpp (el modelo base original se distribuye en otros formatos, no detallados aqui) |

## Arquitectura y entrenamiento

El modelo base InternVL3_5-8B pertenece a la familia InternVL, que combina un codificador de vision con un modelo de lenguaje de gran tamano para tareas multimodales. Los detalles concretos de la arquitectura interna (numero de capas, dimension oculta, tipo de atencion, estrategia de fusion vision-lenguaje) no estan disponibles en la informacion proporcionada; solo se confirma que es un transformer de aproximadamente 8,2B parametros con soporte de contexto de 32K segun la tabla de hardware del autor.

Respecto al entrenamiento, no se dispone de datos sobre volumen de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La innovacion tecnica documentada en este repositorio es el proceso de cuantizacion: Xylolabs genera las cuantizaciones con calibracion imatrix (matriz de importancia) y evalua cada nivel mediante divergencia KL y acuerdo top-1 frente a una referencia BF16 en GGUF, sobre WikiText-2 y un conjunto de prosa reservada. Esto permite cuantificar la perdida de calidad de forma objetiva en lugar de estimarla.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Comprension de imagenes y texto combinados, por herencia del modelo base InternVL3.5 (multimodal), aunque el repositorio se etiqueta como `text-generation` y no detalla el soporte de vision en la propia model card.
- Razonamiento visual y respuesta a preguntas sobre imagenes, asumiendo las capacidades del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no se listan en el repositorio).
- Modo de razonamiento explicito (etiquetas think), vision o audio: no disponible en la informacion proporcionada mas alla de la naturaleza multimodal del modelo base.

## Casos de uso

- Asistente conversacional con contexto largo: con 32K tokens de ventana, el modelo puede mantener conversaciones multi-turno extensas o procesar documentos largos junto con preguntas, adecuado para soporte al cliente o analisis de contratos.
- Analisis de imagenes en local: al ser un modelo multimodal de 8B cuantizado, permite desplegar descripcion de imagenes, OCR asistido o respuesta a preguntas visuales en una estacion de trabajo con GPU de consumo, sin depender de APIs externas.
- Prototipado rapido con llama.cpp: la disponibilidad de cuantizaciones desde 3,28 GB permite probar el modelo en portatiles o equipos sin GPU dedicada antes de invertir en infraestructura mayor.
- Evaluacion de calidad de cuantizacion: las tablas de divergencia KL y acuerdo top-1 del autor sirven para decidir que nivel usar en produccion segun el presupuesto de VRAM y la tolerancia a errores.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp y licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir de la infraestructura propia.
- Generacion de codigo y texto tecnico asistido por imagen: por ejemplo, explicar diagramas de arquitectura o capturas de errores y proponer correcciones, combinando entrada visual y salida de texto.
- Educacion y accesibilidad: descripcion de material grafico para usuarios con discapacidad visual o generacion de explicaciones a partir de figuras, ejecutable en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL prosa reservada | Top-1 prosa reservada |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,28 GB | 0,370268 | 76,19% | 0,563895 | 72,51% |
| Q3_K_M | 4,12 GB | 0,244798 | 83,60% | 0,273383 | 82,15% |
| IQ4_XS | 4,56 GB | 0,105761 | 90,08% | 0,059973 | 90,21% |
| Q4_K_S | 4,80 GB | 0,043666 | 91,81% | 0,052669 | 90,51% |
| Q4_K_M | 5,03 GB | 0,030895 | 92,77% | 0,066071 | 91,47% |
| Q5_K_M | 5,85 GB | 0,020468 | 94,66% | 0,013339 | 94,79% |
| Q6_K | 6,73 GB | 0,012574 | 96,12% | 0,013232 | 95,63% |
| Q8_0 | 8,71 GB | 0,001352 | 98,19% | 0,002113 | 97,68% |

## Requisitos de hardware

- VRAM estimada: desde unos 3,3 GB para `Q2_K` hasta 8,7 GB para `Q8_0`, mas el overhead de contexto KV cache; el autor indica 32K de contexto con `Q8_0` en GPUs de 24 GB o mas.
- GPUs recomendadas segun el autor: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB), todas con `Q8_0` y 32K de contexto.
- Cabe en GPU de consumo: si; las cuantizaciones Q2_K a Q4_K_M (3,28 a 5,03 GB) deberian caber en GPUs de 8 GB o mas, aunque el autor no detalla esa configuracion; Q8_0 requiere 24 GB o mas.
- Opciones de despliegue: llama.cpp (principal, con `llama-cli -hf Xylolabs/InternVL3.5-8B-GGUF:Q4_K_M`), y por extension cualquier frontend compatible con GGUF como Ollama o servidores basados en llama.cpp; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| InternVL3.5-8B (este, GGUF) | 8,2B | 32K | Apache 2.0 | GGUF en llama.cpp |
| Modelo base OpenGVLab/InternVL3_5-8B | 8,2B | no disponible en esta ficha | Apache 2.0 | Pesos originales en Hugging Face |
| Alternativas de 8B multimodales | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento en tareas para comparar con alternativas concretas; la unica comparacion objetiva posible con la informacion proporcionada es frente al propio modelo base en BF16, reflejada en la tabla de fidelidad de cuantizacion.

## Limitaciones y advertencias

- Las cuantizaciones agresivas pierden calidad de forma notable: `Q2_K` baja a 76,19% de acuerdo top-1 en WikiText-2 y `Q3_K_M` a 83,60%, por lo que no son recomendables para produccion sensible.
- Las metricas de fidelidad se calculan sobre texto (WikiText-2 y prosa), no sobre tareas visuales; el impacto de la cuantizacion en el rendimiento multimodal no esta medido en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 8B; no hay evaluaciones publicadas en este repositorio que lo cuantifiquen.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados no declarados; el rendimiento fuera del ingles o chino (idiomas habituales de la familia InternVL) no esta verificado.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad; conviene verificar la integridad de los ficheros antes de usarlos en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y no se detallan restricciones adicionales; conviene revisar la licencia del modelo original.
- El pipeline declarado es `text-generation`, aunque el modelo base es multimodal; el soporte real de vision a traves de llama.cpp depende de la version y configuracion del runtime, no documentado aqui.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/InternVL3.5-8B-GGUF
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: no se incluye enlace directo en la model card; el uso se documenta con `llama-cli -hf`.
