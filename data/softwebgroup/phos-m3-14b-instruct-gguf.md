# SoftwebGroup/Phos-M3-14B-instruct-GGUF

## Resumen

Phos-M3-14B-instruct-GGUF es la version cuantizada en formato GGUF del modelo Phos-M3-14B-instruct, desarrollado por el proyecto PHAROS AI Factory y convertida por Noetic AI Lab, la division de IA de Softweb Group (Grecia). Se trata de un modelo instruido de aproximadamente 13.500 millones de parametros orientado a griego e ingles, con capacidad multimodal de entrada (texto e imagen) y etiqueta de pipeline `image-text-to-text`.

El modelo parte de una arquitectura de tipo Ministral (tag declarado por el autor de la conversion) y esta pensado para despliegue local en llama.cpp y LM Studio. Su relevancia actual radica en que cubre un nicho poco atendido: modelos abiertos con competencia real en griego moderno, incluyendo generacion de texto y comprension basica de imagenes (facturas, graficos, formas simples) con licencia Apache 2.0.

La cuantizacion la realizo SoftwebGroup a partir de los pesos oficiales en F16 con llama.cpp (build b13795), sin importance matrix, e incluye un fichero `mmproj` en f16 para el soporte de imagenes. El repo ocupa 44,2 GB e incluye varias cuantizaciones (Q4_K_M, Q5_K_M, Q6_K, Q8_0). El modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tipo Ministral (transformer denso, segun etiqueta del autor de la conversion); detalles de capas y atencion no disponibles |
| Parametros totales | 13.506.073.600 (13,5 B) |
| Parametros activos | No aplica (modelo denso; no se indica MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de uso documentado (`-c 8192`); contexto maximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M (8,2 GB), Q5_K_M (9,6 GB), Q6_K (11,1 GB), Q8_0 (14,4 GB); mmproj f16 (0,9 GB) |
| Idiomas soportados | Griego (el) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (quantizado desde F16 con llama.cpp build b13795, sin importance matrix) |

## Arquitectura y entrenamiento

La etiqueta `ministral` del autor de la conversion indica una arquitectura de la familia Ministral, es decir, un transformer denso de aproximadamente 13,5 B parametros. La informacion disponible no detalla numero de capas, dimension de atencion ni mecanismos especiales (decodificacion especulativa, atencion lineal, etc.). El modelo base taggea tambien `image-text-to-text`, lo que implica un proyector multimodal acompañante (fichero `mmproj` en la cuantizacion) para procesar imagenes junto con texto.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF, DPO u otras tecnicas de alineacion. La conversion GGUF se hizo con llama.cpp (build b13795) desde los pesos oficiales en F16, sin importance matrix; para el fichero `mmproj` el conversor requirio un pequeno parche por omitir el embedding `[IMG_BREAK]`. Los ajustes de muestreo recomendados por los autores originales son temperature 0.4, top-p 0.95, top-k 40 y presence penalty 1.0.

## Capacidades

- Generacion de texto conversacional en griego e ingles (pipeline `conversational`).
- Comprension de imagenes: lectura de facturas griegas, graficos y formas simples cuando el fichero `mmproj` f16 esta en la misma carpeta.
- Clasificacion y triaje de correos electronicos, con deteccion de spam, phishing y remitentes descontentos (segun la prueba del autor de la cuantizacion).
- Redaccion de respuestas de correo en griego e ingles.
- Instrucciones seguidas en tareas de procesamiento de correo con las mismas consignas.
- Soporte de herramientas/agentes y modo de razonamiento: no disponible en la informacion.
- Capacidades multilingues: limitadas a griego e ingles segun los metadatos.

## Casos de uso

- Atencion al cliente en griego: el modelo puede gestionar conversaciones multi-turno con hasta 8192 tokens de contexto en el ejemplo documentado y redactar respuestas en griego moderno, un nicho en el que la prueba del autor muestra menos palabras fuera de diccionario que Gemma 4 26B A4B QAT (43/615 frente a 210/616).
- Triaje y clasificacion de correo corporativo: la prueba sintetica de 1.000 correos en griego e ingles muestra 989/1000 clasificaciones correctas, 68/72 spam/phishing detectados y 110/110 remitentes descontentos identificados, lo que lo hace adecuado para bandejas de entrada compartidas.
- Automatizacion de respuestas de soporte: puede redactar borradores de respuesta en griego e ingles a partir de correos entrantes, integrandose en un flujo previo a la revision humana.
- Procesamiento basico de documentos con imagenes: lectura de facturas griegas, graficos y esquemas sencillos mediante el `mmproj` f16, util para extraccion preliminar de datos en PYMEs.
- Despliegue local en estacion de trabajo: al caber en tarjetas de 12 GB con Q4_K_M (8,2 GB) y 12-16 GB con Q5_K_M (9,6 GB), es adecuado para entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Prototipado rapido con LM Studio: el autor documenta el uso buscando `SoftwebGroup/Phos-M3-14B-instruct-GGUF` en LM Studio, o con `llama-server -hf ...:Q5_K_M -c 8192`, lo que simplifica pruebas de concepto de asistentes en griego.
- Clasificacion de correo spam en servidores de correo pequenos: con Q4_K_M y 12 GB de VRAM se puede desplegar en un servidor modesto para filtrar spam y detectar correos de clientes descontentos.

## Benchmarks y rendimiento

La informacion disponible incluye una unica comparativa, realizada por el autor de la conversion con 1.000 correos sinteticos en griego e ingles, frente a Gemma 4 26B A4B QAT Q4_0:

| Metrica | Phos 14B Q5_K_M | Gemma 4 26B A4B QAT Q4_0 |
|---|---:|---:|
| Correos clasificados correctamente | 989 / 1000 | 995 / 1000 |
| Spam y phishing detectados | 68 / 72 | 71 / 72 |
| Remitentes descontentos detectados | 110 / 110 | 109 / 110 |
| Respuestas en griego con palabra fuera de diccionario (menor es mejor) | 43 / 615 | 210 / 616 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12 GB con Q4_K_M (8,2 GB de pesos); 12 a 16 GB con Q5_K_M (9,6 GB); 16 GB con Q6_K (11,1 GB); 16 GB con Q8_0 (14,4 GB) y contexto corto.
- Para imagenes, anadir 0,9 GB del `mmproj` f16 a la VRAM.
- GPU recomendadas: el autor indica tarjetas de 12 GB (Q4_K_M), 12-16 GB (Q5_K_M) y 16 GB (Q6_K, Q8_0). No se mencionan A100, H100 ni RTX 4090 de forma especifica.
- Si cabe en GPU consumer: si, en tarjetas de 12 GB o superiores (por ejemplo RTX 3060 de 12 GB, RTX 4070, RTX 4080/4090) segun las cifras del autor; la informacion no confirma modelos concretos.
- Opciones de despliegue: llama.cpp (`llama-server -hf SoftwebGroup/Phos-M3-14B-instruct-GGUF:Q5_K_M -c 8192`), LM Studio (buscando `SoftwebGroup/Phos-M3-14B-instruct-GGUF`). No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Griego / idiomas | Licencia | Rendimiento en la prueba del autor |
|---|---|---|---|---|---|
| Phos-M3-14B-instruct-GGUF (Q5_K_M) | 13,5 B | 8192 en el ejemplo documentado | Griego e ingles | Apache 2.0 | 989/1000 correos, 68/72 spam, 110/110 descontentos, 43/615 palabras fuera de diccionario |
| Gemma 4 26B A4B QAT Q4_0 | 26 B A4B (MoE, segun denominacion) | No disponible en la informacion | Multilingue segun familia Gemma, no detallado | Licencia Gemma (no se detalla) | 995/1000 correos, 71/72 spam, 109/110 descontentos, 210/616 palabras fuera de diccionario |
| Phos-M3-14B-instruct (base en F16) | 13,5 B | No disponible | Griego e ingles | Apache 2.0 | Es el modelo base sin cuantizar del que se derivan estos GGUF |

No se ha encontrado en la informacion proporcionada una comparativa adicional frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion. Al entrenarse para griego e ingles, es esperable un rendimiento inferior en otros idiomas, pero no se cuantifica.
- Riesgo de alucinacion: no evaluado ni documentado; en tareas de facturas y graficos conviene revisar la salida.
- Limitaciones de contexto: el ejemplo de uso recomienda 8192 tokens; Q8_0 apenas deja margen en 16 GB de VRAM.
- Idiomas: soporte declarado unicamente para griego e ingles.
- Licencia: Apache 2.0 permite uso comercial y modificacion; el autor indica que se mantiene la misma licencia que el modelo original.
- Caveat de conversion: para el fichero `mmproj` fue necesario parchear el conversor por omitir el embedding `[IMG_BREAK]`, y las cuantizaciones se hicieron sin importance matrix, lo que puede afectar una calidad marginal no cuantificada.
- Nivel de madurez: el repo tiene 0 descargas y 0 likes en el momento de la consulta; la unica evaluacion disponible es la prueba sintetica del propio autor de la conversion, no una evaluacion independiente.
- Ajustes de muestreo: usar los recomendados por los autores originales (temperature 0.4, top-p 0.95, top-k 40, presence penalty 1.0) para reprodu­cir el comportamiento esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SoftwebGroup/Phos-M3-14B-instruct-GGUF
- Modelo base: https://huggingface.co/PharosAIFactory/Phos-M3-14B-instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Noetic AI Lab: https://noeticailab.gr/
- Noetic AI Lab (griego): https://noeticailab.gr/el/
- Softweb Group: https://softweb.group
