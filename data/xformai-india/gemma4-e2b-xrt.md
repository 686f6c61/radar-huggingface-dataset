# XformAI-india/Gemma4-E2B-xrt

## Resumen

Gemma4-E2B-xrt es un conjunto de paquetes de pesos en formato `.xrt` del modelo Gemma 4 E2B instruido de Google, publicados por XformAI-india para su uso con el runtime XformAI. El modelo base, `google/gemma-4-E2B-it`, es un modelo multimodal de Google (familia Gemma 4, variante E2B) orientado a conversacion con imagenes y video, y este repositorio distribuye siete cuantizaciones distintas listas para ejecutarse en portatil y en telefono movil.

La propuesta del repositorio no es un modelo nuevo, sino una empaquetacion de pesos para un runtime especifico. Seis de los siete paquetes se derivan del checkpoint a precision completa (16 bits y recortes sucesivos a 8, 6, 5, 4 y 3 bits), y el septimo (`Gemma4-E2B-q4-mobile.xrt`) reproduce exactamente la version movil cuantizada que publico Google. El interes practico esta en que el autor documenta mediciones reales de velocidad de generacion en un telefono Dimensity 1200, algo poco habitual en este tipo de repositorios.

El repositorio ocupa 39,2 GB, no tiene descargas ni likes registrados y fue creado el 4 de diciembre de 2026, con actualizacion el 7 de diciembre de 2026. La licencia es la de Gemma, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, variante E2B); no se detalla en la informacion disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits (los 3 bits solo en las capas; tablas de palabras a 4 bits) y una version movil q4 publicada por Google |
| Idiomas soportados | No disponible |
| Licencia | Gemma |
| Formato de pesos | `.xrt` (formato propietario del runtime XformAI) |

Tabla de paquetes incluida en la model card:

| Fichero | Tamano | Origen | Portatil | Telefono (Dimensity 1200, linea de comandos) | Tokens por segundo en telefono |
|---|---|---|---|---|---|
| `Gemma4-E2B-q16.xrt` | 9604 MB | precision completa, 16 bits | correcto | no ejecutado: mayor que el almacenamiento libre del telefono | - |
| `Gemma4-E2B-q8.xrt` | 4832 MB | precision completa, 8 bits | correcto | correcto, imagen tambien con GPU | 5 a 7 |
| `Gemma4-E2B-q6.xrt` | 4247 MB | precision completa, 6 bits | correcto | correcto, imagen tambien con GPU | 10 a 12 |
| `Gemma4-E2B-q5.xrt` | 3669 MB | precision completa, 5 bits | correcto | correcto, imagen tambien con GPU | 9 a 12 |
| `Gemma4-E2B-q4.xrt` | 3090 MB | precision completa, 4 bits | correcto | correcto, imagen tambien con GPU | 9 a 14 |
| `Gemma4-E2B-q3.xrt` | 2861 MB | precision completa, 3 bits en capas (tablas a 4 bits) | correcto | correcto, imagen tambien con GPU | 7 a 10 |
| `Gemma4-E2B-q4-mobile.xrt` | 2740 MB | version movil de Google, tal cual | correcto | correcto; texto, imagen, video y razonamiento en la app | 13 a 18 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de identificarlo como Gemma 4 E2B instruido (`google/gemma-4-E2B-it`). La model card del paquete si aporta un dato estructural relevante: el modelo tiene 20 capas "double-wide" (doble anchura) y otras 15 capas, lo que sugiere un diseno heterogeneo por capas. Tambien menciona una capa de salida sobre 262.144 palabras (vocabulario de 262.144 tokens) y matrices de entrada por capa.

No se detallan datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Lo unico documentado es el proceso de empaquetado: los seis paquetes derivados de precision completa se generan redondeando sucesivamente desde los mismos valores en 16 bits, de modo que las versiones mas estrechas son coherentes entre si. El septimo paquete proviene del checkpoint movil ya cuantizado que publico Google (`google/gemma-4-E2B-it-qat-mobile-transformers`), con cada matriz exactamente como se publico.

## Capacidades

- Generacion de texto conversacional en modo chat (el modelo base es la variante `-it`, instruida).
- Comprension de imagenes: el autor indica que los paquetes responden correctamente a preguntas sobre una fotografia de una bahia con barcos.
- Comprension de video: la version movil q4 se probo con video en la aplicacion de telefono.
- Razonamiento: la version movil q4 se probo con razonamiento en la aplicacion de telefono.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Asistente conversacional en el telefono sin conexion: el paquete `Gemma4-E2B-q4-mobile.xrt` ocupa 2740 MB y genera entre 13 y 18 tokens por segundo en un Dimensity 1200, lo que permite un chat fluido local sin depender de la nube.
- Descripcion y analisis de imagenes en movilidad: los paquetes q8 a q3 responden correctamente a preguntas sobre una fotografia en el telefono, con la GPU activada, lo que sirve para tareas de accesibilidad (describir lo que ve la camara) o clasificacion visual en campo.
- Analisis de video en dispositivo: la version movil q4 se probo con video en la aplicacion de telefono, adecuada para resumenes o busqueda de eventos en clips cortos sin subir el material a un servidor.
- Prototipado en portatil con el runtime XformAI: los seis paquetes derivados de precision completa responden correctamente en portatil, lo que permite elegir el equilibrio entre calidad (q16, 9604 MB) y velocidad (q4 o q3) segun la memoria disponible.
- Evaluacion comparativa de cuantizaciones: al derivarse todos los paquetes de los mismos valores en 16 bits, el repositorio sirve para medir la degradacion de calidad al bajar de 8 a 3 bits con un unico modelo de referencia.
- Despliegue en dispositivos con almacenamiento limitado: el paquete q3 (2861 MB) y el q4 movil (2740 MB) caben en telefonos de 8 GB de RAM, mientras que el q16 (9604 MB) ni siquiera se pudo probar por falta de espacio libre.
- Chat con contexto creciente en movil: el modelo mantiene la generacion a 14,7 tokens por segundo con 611 tokens de conversacion, util para sesiones de preguntas y respuestas de varios turnos en el telefono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta una prueba cualitativa de cuatro preguntas (capital de Francia, 12 mas 30, por que el cielo es azul y rojo, y que hay en una fotografia de una bahia con barcos), en la que todos los paquetes responden correctamente en portatil y los probados en telefono tambien.

Mediciones de rendimiento en telefono Dimensity 1200, linea de comandos, 3 hilos, con el kernel de 2 bits del 7 de diciembre de 2026:

| Metrica | Valor |
|---|---|
| Tokens por segundo, `q4-mobile`, conversacion nueva | 21 a 23 (17,5 a 19,5 en la app) |
| Tokens por segundo con 150 / 305 / 458 / 611 tokens de conversacion | 22,0 / 18,3 / 16,3 / 14,7 |
| Tokens por segundo con 4 hilos | 19,9 (no mejora) |
| Lectura de prompt con GPU activada en la app | 40 a 46 tokens por segundo (igual que en CPU) |
| Peso leido por token, `q4-mobile` | ~0,75 GB (~2200 millones de multiplicaciones) |
| Peso leido por token, paquetes de precision completa a 4 bits o mas | ~1,1 GB; 10 a 12 tokens por segundo |
| Ancho de banda de memoria del telefono | 17 a 19 GB por segundo |

Desglose del tiempo por token (47 ms) en `q4-mobile`: 35% en los MLP de las 20 capas double-wide, 21% en los MLP de las otras 15 capas, 15% en las proyecciones de atencion, 12% en la capa de salida sobre 262.144 palabras y 7% en las matrices de entrada por capa. Con 640 tokens de contexto, la atencion supone aproximadamente una quinta parte del tiempo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 2740 MB (`q4-mobile`) y 9604 MB (`q16`), segun el paquete elegido.
- Portatil: los seis paquetes derivados de precision completa se ejecutaron correctamente en portatil; no se especifica el hardware exacto.
- Telefono: probado en un Dimensity 1200. El q16 no cabe por almacenamiento libre; q8 a q3 y q4-mobile funcionan. El autor advierte que los paquetes de 6 y 5 bits requieren un runtime del 7 de diciembre de 2026 o posterior en telefono, porque versiones anteriores duplicaban cada capa en memoria y agotaban un telefono de 8 GB.
- GPU: en la app de telefono, la GPU acelera la parte de imagen pero no la lectura de prompt (40 a 46 tokens por segundo tanto en CPU como en GPU). No hay datos de GPU de escritorio.
- Opciones de despliegue: runtime XformAI (formato `.xrt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato propietario impide usarlos directamente.
- Latencia y throughput: 21 a 23 tokens por segundo en telefono con `q4-mobile` en conversacion nueva; 10 a 12 en los paquetes de precision completa a 4 bits o mas; 5 a 7 con q8. La velocidad cae a 14,7 tokens por segundo con 611 tokens de contexto.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio autor menciona un modelo que escribe 40 tokens por segundo en el mismo telefono, con unas 0,6 mil millones de multiplicaciones por token frente a las ~2,2 mil millones de este, pero no lo identifica. Tampoco hay datos de benchmarks que permitan comparar con otras variantes de Gemma 4 u otros modelos multimodales de tamano similar.

## Limitaciones y advertencias

- El formato `.xrt` es propietario del runtime XformAI: los pesos no son directamente utilizables con llama.cpp, vLLM, TGI u otras herramientas estandar.
- La licencia Gemma impone sus propios terminos de uso; es necesario revisarlos antes de cualquier uso comercial. Los pesos son los del modelo base, bajo su licencia.
- Los paquetes derivados de precision completa (q8 a q3) no se han probado en la aplicacion de telefono, solo en la linea de comandos; la version q4-mobile si se probo en la app.
- Los paquetes q6 y q5 exigen un runtime del 7 de diciembre de 2026 o posterior en telefono; con versiones anteriores se agota la memoria de un telefono de 8 GB.
- Los ficheros `-q6`, `-q5`, `-q4` y `-q3` publicados antes del 7 de diciembre de 2026 se generaron desde la version movil y han sido reemplazados; hay que verificar la fecha de descarga.
- El rendimiento cae con la longitud de la conversacion: de 22,0 a 14,7 tokens por segundo entre 150 y 611 tokens de contexto.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limites de contexto; deben evaluarse por separado con el modelo base.
- El repositorio no registra descargas ni likes, y la validacion del autor se limita a cuatro preguntas cualitativas; no hay evaluacion cuantitativa publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XformAI-india/Gemma4-E2B-xrt
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Version movil cuantizada de Google: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
