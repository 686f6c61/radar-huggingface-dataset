# rapidmark-app/Qwen3.5-9B-GGUF-by-VRAM

## Resumen

Qwen3.5-9B-GGUF-by-VRAM es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3.5-9B publicada por el usuario rapidmark-app. Su particularidad es que los archivos no se organizan por tipo de cuantizacion estandar (Q4_K_M, Q5_K_M, Q8_0), sino por la memoria de la tarjeta grafica y la longitud de contexto que el usuario necesita. Cada archivo se mezcla tensor por tensor para llenar exactamente la VRAM disponible dejando 1 GB libre para el programa y la pantalla.

El modelo base Qwen3.5-9B es un modelo multimodal de 9.000 millones de parametros (etiqueta pipeline image-text-to-text) orientado a conversacion, con soporte de contexto de hasta 262.144 tokens segun los archivos publicados. Esta entrega permite ejecutar el modelo en tarjetas consumer de 6 a 16 GB de VRAM con llama.cpp, usando decodificacion especulativa con draft MTP y cuantizacion del cache KV a 8 o 4 bits.

El interes de esta publicacion radica en que ofrece medidas reales de divergencia KL y coincidencia de token principal frente al modelo original en precision completa, medidas sobre 51.000 tokens de WikiText-2 raw, lo que permite evaluar la perdida de calidad de cada archivo antes de descargarlo. El repo ocupa 36,1 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-9B; el autor no detalla arquitectura) |
| Parametros totales | 9B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (archivos especificos por VRAM) |
| Tipos de cuantizacion | IQ3_M (4,50 bpw), Q5_K_S (5,77 bpw), Q5_K_M (6,23 bpw), Q8_0 (8,50 bpw), RM-Q4_K_M (5,51 bpw); cache KV en q8 o q4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con imatrix |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el dataset de entrenamiento o los metodos de alineacion (RLHF, DPO) del modelo base Qwen/Qwen3.5-9B en la informacion proporcionada. La model card se centra exclusivamente en el proceso de cuantizacion.

La innovacion tecnica de esta publicacion reside en el metodo de mezcla de tensores: cada archivo GGUF se construye mezclando tensores individualmente para ajustarse a un presupuesto concreto de VRAM y longitud de contexto, en lugar de aplicar una receta de cuantizacion uniforme. El autor documenta para cada archivo la divergencia KL respecto al modelo en precision completa (desde 0,00138 para Q8_0 hasta 0,0536 para IQ3_M) y el porcentaje de coincidencia de token principal (89,2 % a 98,4 %), medidos sobre 51.000 tokens de WikiText-2 raw. Como referencia, las mezclas estandar del modelo arrojan KL de 0,0614 para Q3_K_M, 0,0178 para Q4_K_M, 0,00689 para Q5_K_M y 0,00475 para Q6_K. Ademas, la cuantizacion del contexto en 8 bits anade una KL de 0,0011 y en 4 bits de 0,0060 frente al contexto en 16 bits, sin que el error crezca con la profundidad del contexto (medido hasta 262.144 tokens).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de entrada de imagen y texto (pipeline image-text-to-text), lo que sugiere capacidades multimodales de vision.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible, aunque corresponde por familia al modelo base.
- Ventanas de contexto largas de hasta 262.144 tokens, dependiendo del archivo elegido.
- Decodificacion especulativa mediante draft MTP (multi-token prediction), indicada en el comando de ejemplo.
- Ejecucion local en llama.cpp con servidor de chat y API compatible con OpenAI en el puerto 8080.
- Cuantizacion de cache KV (claves y valores) a q8_0 o q4_0 para ahorrar memoria.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU consumer de 6 GB: usar el archivo `6GB_32k_q8` con contexto de 32.768 tokens cuantizado en 8 bits para asistentes conversacionales personales en tarjetas como la RTX 3060 (6 GB), con un uso medido de 4,6 GB de VRAM y una perdida de calidad controlada (KL 0,0536).
- Procesamiento de documentos extensos en 8 GB: el archivo `8GB_128k_q4` permite analizar contratos, informes o codigo de hasta 131.072 tokens en una RTX 3070 u 4060 de 8 GB, manteniendo una coincidencia de token principal del 95,4 % con el modelo original.
- Servidor de chat y API local en 12 GB: con `12GB_256k_q8` y el comando de llama-server documentado, se levanta un endpoint compatible con OpenAI con contexto completo de 262.144 tokens usando solo 10,9 GB de la tarjeta, adecuado para prototipos de aplicaciones con historicos muy largos.
- Analisis de imagenes con contexto largo: al ser un modelo image-text-to-text, permite describir y extraer informacion de imagenes acompanadas de documentos extensos, por ejemplo en revision de capturas de interfaz o informes escaneados en tarjetas de 16 GB con Q8_0.
- Entornos con VRAM muy ajustada: el archivo `RM-Q4_K_M` (5,91 GB, 5,51 bpw) cubre el caso de pipelines existentes que esperan la nomenclatura estandar Q4_K_M en herramientas gestionadas, con mejor KL que la mezcla estandar (0,0133 frente a 0,0178).
- Inferencia con decodificacion especulativa: el comando de ejemplo combina `--spec-type draft-mtp` con cache KV en q8, adecuado para reducir la latencia en generacion interactiva sobre una unica tarjeta con `-np 1`.
- Experimentacion y evaluacion de cuantizaciones: los datos medidos de KL y coincidencia de token permiten a investigadores comparar el compromiso calidad-memoria de distintas mezclas sin reproducir el proceso de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos cuantitativos son las medidas de fidelidad de cuantizacion frente al modelo original, sobre 51.000 tokens de WikiText-2 raw:

| Archivo | Tamano | bpw | VRAM en uso | KL divergencia | Mismo token principal |
|---|---:|---:|---:|---:|---:|
| `6GB_32k_q8` / `6GB_64k_q4` | 4,82 GB | 4,50 | 4,6-4,7 GB | 0,0536 | 89,2 % |
| `8GB_64k_q8` / `8GB_128k_q4` | 6,19 GB | 5,77 | 6,6-6,8 GB | 0,00934 | 95,4 % |
| `8GB_256k_q4` | 4,82 GB | 4,50 | 6,8 GB | 0,0536 | 89,2 % |
| `12GB_256k_q8` | 6,68 GB | 6,23 | 8,4-10,9 GB | 0,00592 | 96,6 % |
| `Q8_0` | 9,11 GB | 8,50 | 9,5-13,3 GB | 0,00138 | 98,4 % |
| `RM-Q4_K_M` | 5,91 GB | 5,51 | no disponible | 0,0133 | 94,7 % |

Como referencia, las mezclas estandar del mismo modelo reportadas por el autor: Q3_K_M (KL 0,0614, 89,0 %), Q4_K_M (0,0178, 94,1 %), Q5_K_M (0,00689, 96,4 %) y Q6_K (0,00475, 97,1 %).

## Requisitos de hardware

- VRAM: los archivos estan disenados explicitamente para tarjetas de 6, 8, 10, 12 y 16 GB. La columna "In use" mide el consumo real con decodificacion especulativa y el contexto a longitud completa: 4,6 GB (6 GB), 6,5-6,8 GB (8 GB), 8,4 GB (10 GB), 9,5-10,9 GB (12 GB) y 13,3 GB (16 GB).
- Nota importante: llama.cpp mantiene la tabla de entrada del modelo en memoria principal (1,01 GB de cada archivo); el resto va a la tarjeta.
- Contexto: obligatorio configurar el tipo de cache KV que indica el nombre del archivo. El contexto en 16 bits, valor por defecto de llama.cpp y Ollama, consume 1,9 veces la memoria del de 8 bits y puede hacer que el archivo no quepa.
- GPUs recomendadas: no se especifican modelos concretos, pero por presupuesto de VRAM encajan RTX 3060 (6 GB), RTX 3070/4060 (8 GB), RTX 3080 (10 GB), RTX 4070 (12 GB) y RTX 4080/4090 (16 GB o mas). Para Q8_0 con contexto completo se requiere una tarjeta de 16 GB.
- Despliegue: llama.cpp mediante `llama-server`, con parametros documentados `-np 1`, `-fitt 128`, `-ctk q8_0`, `-ctv q8_0`, `--spec-type draft-mtp`, `-ctkd q8_0`, `-ctvd q8_0`. Compatible con endpoints de Hugging Face (tag `endpoints_compatible`). Para archivos con sufijo q4, sustituir q8_0 por q4_0 en los cuatro parametros de cache.
- Latencia y throughput: no disponibles; la model card no publica cifras de velocidad, solo el consumo de memoria medido.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base que permitan una comparativa fiable con otros modelos. A modo de referencia dentro de cuantizaciones del mismo modelo:

| Cuantizacion | Tamano | bpw | KL divergencia | Mismo token principal | Licencia |
|---|---:|---:|---:|---:|---|
| `Q8_0` (esta publicacion) | 9,11 GB | 8,50 | 0,00138 | 98,4 % | Apache-2.0 |
| `Q5_K_M` (esta publicacion) | 6,68 GB | 6,23 | 0,00592 | 96,6 % | Apache-2.0 |
| Q5_K_M estandar (referencia del autor) | no disponible | no disponible | 0,00689 | 96,4 % | Apache-2.0 |
| Q4_K_M estandar (referencia del autor) | no disponible | no disponible | 0,0178 | 94,1 % | Apache-2.0 |
| `RM-Q4_K_M` (esta publicacion) | 5,91 GB | 5,51 | 0,0133 | 94,7 % | Apache-2.0 |

Comparativa con modelos alternativos de otros fabricantes: no disponible.

## Limitaciones y advertencias

- La model card advierte de que la divergencia KL y la coincidencia de token miden la cercania al modelo original, no la calidad de las respuestas. Un KL bajo no garantiza un buen rendimiento en tareas concretas.
- Los archivos estan ajustados a un presupuesto exacto de VRAM y contexto: si se configura un contexto mayor o una cache KV en 16 bits, el archivo no cabera en la tarjeta indicada.
- El uso con `-np 1` limita a un chat simultaneo; con el valor por defecto de cuatro chats, cada uno anade unos 50 MB adicionales.
- La cuantizacion del contexto a 4 bits anade una KL de 0,0060 (hasta 0,0081 en el peor caso a profundidad de 262.144 tokens), mayor que la de 8 bits (0,0011), que se considera practicamente ruido de redondeo.
- El repositorio se publico el 1 de enero de 2027 y no tiene descargas ni likes: no hay evidencia comunitaria de validacion de los archivos. El recuento de parametros del modelo base figura como sin verificar.
- No hay informacion sobre sesgos, idiomas soportados ni restricciones adicionales del modelo base en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial del modelo y de las cuantizaciones; no obstante, no se incluye informacion sobre condiciones de uso aceptable del modelo base que pudieran aplicarse.
- Al ser un modelo GGUF para llama.cpp, la inferencia en produccion de alta concurrencia esta limitada en comparacion con motores como vLLM; la publicacion no menciona soporte para motores diferentes de llama.cpp.
- Riesgo de alucinacion: no documentado en la informacion disponible, aunque aplica a cualquier modelo generativo de este tamano.

## Enlaces

- Pagina del repositorio en Hugging Face: https://huggingface.co/rapidmark-app/Qwen3.5-9B-GGUF-by-VRAM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Archivo `Qwen3.5-9B-IQ3_M-6GB_32k_q8.gguf`: https://huggingface.co/rapidmark-app/Qwen3.5-9B-GGUF-by-VRAM/blob/main/Qwen3.5-9B-IQ3_M-6GB_32k_q8.gguf
- Archivo `Qwen3.5-9B-IQ3_M-6GB_64k_q4.gguf`: https://huggingface.co/rapidmark-app/Qwen3.5-9B-GGUF-by-VRAM/blob/main/Qwen3.5-9B-IQ3_M-6GB_64k_q4.gguf
- Archivo `Qwen3.5-9B-Q5_K_M-12GB_256k_q8.gguf`: https://huggingface.co/rapidmark-app/Qwen3.5-9B-GGUF-by-VRAM/blob/main/Qwen3.5-9B-Q5_K_M-12GB_256k_q8.gguf
- Archivo `Qwen3.5-9B-Q5_K_S-8GB_64k_q8.gguf`: https://huggingface.co/rapidmark-app/Qwen3.5-9B-GGUF-by-VRAM/blob/main/Qwen3.5-9B-Q5_K_S-8GB_64k_q8.gguf
- Archivo `Qwen3.5-9B-Q5_K_S-8GB_128k_q4.gguf`: https://huggingface.co/rapidmark-app/Qwen3.5-9B-GGUF-by-VRAM/blob/main/Qwen3.5-9B-Q5_K_S-8GB_128k_q4.gguf
- Archivo `Qwen3.5-9B-IQ3_M-8GB_256k_q4.gguf`: https://huggingface.co/rapidmark-app/Qwen3.5-9B-GGUF-by-VRAM/blob/main/Qwen3.5-9B-IQ3_M-8GB_256k_q4.gguf
- Archivo `Qwen3.5-9B-Q8_0.gguf`: https://huggingface.co/rapidmark-app/Qwen3.5-9B-GGUF-by-VRAM/blob/main/Qwen3.5-9B-Q8_0.gguf
- Archivo `Qwen3.5-9B-RM-Q4_K_M.gguf`: https://huggingface.co/rapidmark-app/Qwen3.5-9B-GGUF-by-VRAM/blob/main/Qwen3.5-9B-RM-Q4_K_M.gguf
- Mediciones del autor: `measurements/files.json` (referenciado en la model card, ruta dentro del repositorio)
- Licencia: https://huggingface.co/rapidmark-app/Qwen3.5-9B-GGUF-by-VRAM/blob/main/LICENSE
