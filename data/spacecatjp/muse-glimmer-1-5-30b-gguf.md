# spacecatjp/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse Glimmer 1.5 30B GGUF es una cuantizacion en formato GGUF del modelo multimodal Muse Glimmer 1.5 30B, desarrollado originalmente por Meta y convertido de forma independiente por el usuario spacecatjp mediante llama.cpp b13683. El modelo base es de tipo image-text-to-text, es decir, admite tanto entradas de texto como de imagen, y esta disenado para ejecutarse en local con llama.cpp y servidores compatibles con la API de OpenAI.

El repositorio publica siete variantes de cuantizacion del modelo de texto (de Q3_K_S a Q8_0) y un proyector multimodal en F16 (`mmproj-Muse-Glimmer-1.5-30B-F16.gguf`, 3,85 GB). Segun los metadatos del Hub, el checkpoint completo contiene 27.854.794.240 parametros y el repositorio ocupa 131,8 GB. La relevancia actual radica en que permite desplegar un modelo de ~28B con capacidades de vision en GPUs de consumo (16-32 GB de VRAM) usando cuantizaciones agresivas, con datos medidos de perplejidad, deriva de distribucion (KL) y velocidad de decodificacion sobre una RTX 5090.

La licencia es Apache 2.0, heredada del modelo original de Meta, lo que facilita el uso comercial, aunque el autor recomienda revisar la politica de uso de Meta y revalidar el comportamiento de seguridad tras la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; arquitectura interna no detallada en la informacion) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; nombre comercial "30B") |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma oficial; los benchmarks del autor se miden a profundidades de 0 y 32.768 tokens y el ejemplo de servidor usa `-c 8192` |
| Tipos de cuantizacion | Q3_K_S, Q3_K_S-IM, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (texto); proyector de vision en F16 |
| Idiomas soportados | No disponibles (las pruebas del autor incluyen instrucciones en japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto y mmproj); convertido desde BF16 con llama.cpp b13683 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base (tipo de transformer, atencion, capas, etc.). Se sabe que es un modelo multimodal de tipo image-text-to-text con un codificador de vision y un proyector separados, ya que el repositorio GGUF incluye un archivo `mmproj` en F16 de 3,85 GB que se carga junto al modelo de texto mediante `--mmproj`. El checkpoint original fue convertido a BF16 con llama.cpp b13683 y cuantizado variante por variante de forma directa.

Solo la variante Q3_K_S-IM emplea una importance matrix, calibrada con 6.144 tokens mediante `gguf_writer.py`. La evaluacion de calidad se realizo con `gguf_reader.py` sobre 1.530 posiciones de prediccion, comparando frente al modelo en BF16 (PPL de referencia 2,5078). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Entrada de imagen junto con texto (pipeline `image-text-to-text`), mediante el proyector `mmproj` en F16.
- Ejecucion local con llama.cpp y servidor `llama-server` compatible con endpoints estilo OpenAI (`endpoints_compatible`).
- Soporte de plantillas de chat con `--jinja`.
- Ventana de contexto utilizada en pruebas de hasta 32.768 tokens con Flash Attention y KV en F16.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matematicas y codigo: no disponibles en la informacion proporcionada.
- Capacidades de audio o video: no disponibles; el autor indica explicitamente que no probo video, multiples imagenes ni entradas de alta resolucion.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con Q5_K_M (19,811 GB) o Q6_K (22,867 GB) cabe en GPUs de 24-32 GB y ofrece 70-63 tok/s de decodificacion a 32K de profundidad, adecuado para chat multi-turno privado sin salida a la nube.
- Analisis de imagenes en local: el modelo acepta imagen y texto; con el proyector F16 y Q4_K_M se ejecuta en 24 GB con vision en GPU (22.040 MiB de pico medidos), util para clasificacion visual, preguntas sobre capturas o verificacion de contenido grafico en entornos aislados.
- Despliegue en equipos de 16 GB: con Q3_K_S-IM (12,512 GB) y `--no-mmproj-offload` se puede servir texto e imagen en GPUs de 16 GB, con 106 tok/s a profundidad 0, apropiado para prototipos y demos en portatiles con GPU dedicada.
- Servidor compatible con OpenAI para integracion en aplicaciones: `llama-server` con `--jinja` expone una API HTTP local que permite sustituir llamadas a APIs comerciales en pipelines internos, manteniendo el control de datos.
- Evaluacion comparativa de cuantizaciones: el repositorio publica PPL, KL medio y coincidencia Top-1 frente a BF16, lo que permite a un equipo elegir la variante que cumple su presupuesto de VRAM y su umbral de fidelidad (por ejemplo, Q6_K con Top-1 de 98,758 % o Q8_0 con 99,281 %).
- Procesamiento de documentos e imagenes con contexto largo: las pruebas a 32.768 tokens muestran una caida de velocidad moderada (por ejemplo, Q5_K_M pasa de 73,61 a 70,13 tok/s), lo que lo hace viable para tareas que requieren arrastrar contexto extenso junto con imagenes.
- Base para ajuste fino o destilacion posterior: al estar en Apache 2.0 y disponible en GGUF y BF16 en el modelo original, puede servir como punto de partida para experimentos de investigacion sobre cuantizacion y multimodalidad.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a calidad de cuantizacion y velocidad sobre una RTX 5090, no a benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), que no estan disponibles en la informacion proporcionada.

Texto (medido en una RTX 5090, Flash Attention y KV en F16; PPL de referencia BF16: 2,5078):

| Variante | Tamano (GB) | PPL | KL medio | Top-1 (%) | Decode 0 / 32K (tok/s) | Pico (MiB) |
|---|---:|---:|---:|---:|---:|---:|
| Q3_K_S | 12,512 | 2,911958 | 0,12227 | 90,915 | 106,18 / 97,99 | 14.404 |
| Q3_K_S-IM | 12,512 | 2,838918 | 0,086599 | 92,026 | 106,09 / 98,51 | 14.404 |
| Q3_K_M | 13,681 | 2,765595 | 0,089733 | 92,222 | 98,97 / 92,51 | 15.521 |
| Q4_K_M | 16,935 | 2,575604 | 0,031098 | 95,686 | 83,65 / 79,46 | 18.452 |
| Q5_K_M | 19,811 | 2,506288 | 0,008449 | 97,451 | 73,61 / 70,13 | 21.050 |
| Q6_K | 22,867 | 2,515624 | 0,002876 | 98,758 | 65,78 / 63,09 | 23.780 |
| Q8_0 | 29,613 | 2,505412 | 0,000754 | 99,281 | 52,32 / 50,44 | 29.940 |

Imagenes (un slot de 8.192 tokens, seis instrucciones en japones y una prueba de color izquierda/derecha sobre una imagen 512x256):

| Variante | Dispositivo de vision | Pico (MiB) | Aciertos |
|---|---|---:|---:|
| Q3_K_S | CPU | 13.827 | 7/7 |
| Q3_K_S | GPU | 17.945 | 7/7 |
| Q3_K_S-IM | CPU | 13.878 | 7/7 |
| Q4_K_M | GPU | 22.040 | 7/7 |
| Q5_K_M | GPU | 24.576 | 7/7 |
| Q6_K | GPU | 27.370 | 7/7 |

El pico incluye el uso del escritorio; el delta sobre la lectura inicial se publica en la model card. El autor advierte que las elecciones de 16 y 24 GB son estimaciones y que las diferencias pequenas de PPL no son concluyentes.

## Requisitos de hardware

- VRAM estimada (texto, segun mediciones del autor): Q3_K_S-IM unos 14,4 GB de pico; Q4_K_M unos 18,5 GB; Q5_K_M unos 21,1 GB; Q6_K unos 23,8 GB; Q8_0 unos 29,9 GB.
- VRAM con vision: el pico con vision en GPU es de 17.945 MiB (Q3_K_S), 22.040 MiB (Q4_K_M), 24.576 MiB (Q5_K_M) y 27.370 MiB (Q6_K); con vision en CPU, Q3_K_S y Q3_K_S-IM bajan a unos 13,8 GB.
- Recomendaciones por presupuesto segun el autor: 16 GB -> Q3_K_S-IM y `--no-mmproj-offload`; 24 GB -> Q5_K_M para texto y Q4_K_M para imagenes; 32 GB -> Q6_K con margen o Q8_0 para maxima fidelidad, y Q6_K para imagenes.
- GPU de referencia: una NVIDIA RTX 5090. No se publican mediciones en A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: si, en tarjetas de 16, 24 y 32 GB con las variantes indicadas.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de Flash Attention (`-fa on`), KV en F16, `--jinja` para plantillas de chat y `--mmproj` para vision. Ejemplo del autor:
  `llama-server.exe -m Muse-Glimmer-1.5-30B-Q5_K_M.gguf -c 8192 -np 1 -ngl 99 -fa on --jinja --host 127.0.0.1 --port 18957`
- Velocidad de decodificacion medida (RTX 5090): de 106,18 tok/s (Q3_K_S, profundidad 0) a 52,32 tok/s (Q8_0, profundidad 0); a 32K, de 98,51 tok/s (Q3_K_S-IM) a 50,44 tok/s (Q8_0).
- Latencia de prefill y throughput en lote: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de otros modelos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el propio repositorio ofrece una comparativa interna entre sus siete cuantizaciones (ver seccion de benchmarks), donde Q6_K y Q8_0 mantienen una fidelidad alta frente a BF16 (Top-1 de 98,758 % y 99,281 % respectivamente) a costa de mayor VRAM y menor velocidad. Para comparar con alternativas de otros modelos de tamano y tarea similares seria necesario consultar sus respectivas fichas tecnicas.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; el autor recomienda evaluar el modelo en los idiomas y casos de uso objetivo.
- Alucinacion: no hay datos publicados sobre tasas de alucinacion. La cuantizacion puede alterar las respuestas y el comportamiento de seguridad respecto al modelo original.
- Contexto e idioma: la longitud de contexto oficial no esta disponible; las mediciones llegan a 32.768 tokens. No se especifican idiomas soportados; las pruebas de imagen se hicieron en japones y no se ha validado el comportamiento en castellano.
- Vision: solo se probaron imagenes de 512x256, una imagen por peticion y contexto de 8.192 tokens; no se probo video, multiples imagenes ni alta resolucion.
- Licencia: Apache 2.0, pero el autor remite a la politica de uso separada de Meta (`USAGE_POLICY.md`) y a un aviso de cambio y atribucion (`NOTICE`), que deben revisarse antes de uso comercial.
- Produccion: las estimaciones de 16 y 24 GB son aproximadas y el pico de VRAM incluye el escritorio; los datos de rendimiento provienen de una unica RTX 5090 y no de despliegues multiusuario ni en lote.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publicada.
- La cuantizacion Q3_K_S-IM depende de una importance matrix calibrada con solo 6.144 tokens.

## Enlaces

- Repositorio GGUF: https://huggingface.co/spacecatjp/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Guia de construccion y evaluacion: https://github.com/spacecatjp/muse-glimmer-1.5-30b-gguf
- Checksums SHA-256: https://huggingface.co/spacecatjp/Muse-Glimmer-1.5-30B-GGUF/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/spacecatjp/Muse-Glimmer-1.5-30B-GGUF/blob/main/LICENSE
- Aviso de cambios y atribucion: https://huggingface.co/spacecatjp/Muse-Glimmer-1.5-30B-GGUF/blob/main/NOTICE
- Politica de uso de Meta: https://huggingface.co/spacecatjp/Muse-Glimmer-1.5-30B-GGUF/blob/main/USAGE_POLICY.md
- README en japones: https://huggingface.co/spacecatjp/Muse-Glimmer-1.5-30B-GGUF/blob/main/README.ja.md
