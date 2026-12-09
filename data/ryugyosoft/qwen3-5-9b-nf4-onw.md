# ryugyosoft/Qwen3.5-9B-nf4-onw

## Resumen

Qwen3.5-9B-nf4-onw es una version cuantizada en NF4 del modelo Qwen3.5-9B de Alibaba Qwen, reconvertida por el desarrollador ryugyosoft para ejecutarse sobre la NPU de Intel mediante el motor propio onw ("ore no NPU ga konna ni ugoku wake nai", un juego de palabras en japones). El modelo esta disenado especificamente para NPUs de cuarta generacion en adelante, es decir, Intel Lunar Lake (Core Ultra serie 2) y posteriores; no funciona en Meteor Lake ni Arrow Lake (NPU 3720) porque el tipo de dato NF4 requiere hardware NPU 4 o superior.

La relevancia de esta ficha es practica: demuestra que un modelo de 9B parametros con capacidades multimodales (image-text-to-text) puede ejecutarse en una NPU integrada de un portatil con 16 GB de memoria, alcanzando unos 15 tok/s de generacion y unos 220 tok/s en procesamiento de prompts largos gracias al uso de la capa MTP del modelo original y a grafos de 4 y 64 tokens. El modelo base Qwen3.5-9B emplea una arquitectura hibrida con Gated DeltaNet, y esta version conserva las capacidades de tool calling, modo de razonamiento (etiquetas think) y vision del original.

La cuantizacion NF4 se aplica a nivel de canal (channel-wise), que es la forma recomendada por Intel para NPU, mientras que las capas de salida y el codificador de imagen permanecen en INT8 y los embeddings en INT4. El modelo no ha sido reentrenado: los pesos son una reconfiguracion del modelo base bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (modelo base Qwen3.5-9B) |
| Parametros totales | 9B (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 channel-wise en pesos de proyeccion; INT8 en capas de salida y codificador de imagen; INT4 en embeddings |
| Idiomas soportados | japones, ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO (IR), optimizado para NPU Intel; tamano del repo 9,4 GB, descarga 5,6 GB |
| Libreria | openvino |
| Pipeline | image-text-to-text |
| Hardware objetivo | Intel NPU 4000 o superior (Lunar Lake, Core Ultra serie 2 en adelante) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer hibrido que incorpora capas Gated DeltaNet, una variante de atencion lineal con estado recurrente que reduce el coste computacional en secuencias largas. Esta version no ha sido entrenada ni ajustada: ryugyosoft ha tomado los pesos del modelo original y los ha recuantizado a NF4 a nivel de canal, manteniendo el resto de la estructura (salida INT8, embeddings INT4, codificador de imagen INT8). La capa MTP (Multi-Token Prediction) del modelo original se conserva en INT8 con un peso aproximado de 0,25 GB y se utiliza para decodificacion especulativa.

La innovacion tecnica principal de esta ficha es el aprovechamiento de la NPU mediante el motor onw 1.4.0 o superior. onw utiliza la capa MTP para redactar dos tokens por adelantado y verifica cuatro tokens simultaneamente con un grafo dedicado, lo que acelera la generacion aproximadamente 1,5 veces sin alterar la distribucion de probabilidad del muestreo (incluso con temperatura). Ademas, incorpora un grafo de 64 tokens para el procesamiento de prompts, alcanzando unos 220 tok/s en prompts de 2.000 tokens. La cuantizacion NF4 channel-wise reduce el uso de memoria en aproximadamente un 15% respecto a la version INT4 con grupos de 128 y duplica la velocidad de generacion en Lunar Lake.

## Capacidades

- Generacion de texto conversacional multi-turno en japones e ingles.
- Razonamiento con modo de pensamiento (etiquetas think) activable o desactivable.
- Generacion de codigo (la model card reporta pruebas con prompts de codigo en ingles y japones).
- Comprension de imagenes (pipeline image-text-to-text, codificador de imagen INT8).
- Tool calling y function calling (soportado por el modelo base y por el motor onw).
- Razonamiento multi-paso y uso como agente (heredado del modelo base).
- Decodificacion especulativa mediante capa MTP integrada.
- Capacidades multilingues limitadas a japones e ingles segun los metadatos del modelo.

## Casos de uso

- Asistente local en portatiles con Lunar Lake: el modelo cabe en 16 GB de memoria compartida y consume unos 5,5 GB adicionales del sistema, por lo que puede ejecutarse como asistente de escritorio sin GPU dedicada, con generacion a unos 15 tok/s.
- Procesamiento de documentos largos en local: el grafo de 64 tokens permite procesar prompts de unas 2.000 palabras a unos 220 tok/s, adecuado para resumir contratos, articulos o informes ofimaticos sin enviar datos a la nube.
- Atencion al cliente en japones e ingles: el modelo gestiona conversaciones multi-turno con tool calling para consultar bases de datos o APIs internas, ejecutandose en el propio portatil del agente para cumplir requisitos de privacidad.
- Generacion de codigo en entornos con restricciones de red: al ejecutarse sobre NPU local, permite autocompletar y explicar codigo en estaciones de trabajo sin conexion, integrable en editores mediante el servidor de onw.
- Analisis de imagenes en el dispositivo: el pipeline image-text-to-text permite describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas sin subir ficheros a servicios externos.
- Prototipado de agentes con razonamiento visible: el modo think permite depurar cadenas de razonamiento en local antes de desplegar el modelo en produccion, con la ventaja de que la decodificacion especulativa mantiene la misma distribucion de muestreo.
- Educacion y demostraciones de inferencia en NPU: util para investigadores que quieran medir el rendimiento real de NF4 sobre Intel NPU frente a INT4 agrupado, con cifras reproducibles de latencia y memoria.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Proporciona mediciones de calidad por coincidencia con el modelo base en bf16 sobre CPU y metricas de velocidad en Lunar Lake:

| Metrica | Normal (INT4 grupo 128) | NF4 (esta version) |
|---|---|---|
| Generacion (tok/s) | 7,1 | ~15 (con MTP, ~2x) |
| Procesamiento de prompt ~28 tokens | ~980 ms | ~420 ms (~2,3x mas rapido) |
| Prompt largo ~2.000 tokens | no disponible | ~220 tok/s (grafo de 64 tokens) |
| Memoria adicional del sistema | ~6,6 GB | ~5,5 GB (~15% menos) |
| Descarga | 5,3 GB | 5,6 GB |
| Primera carga (compilacion NPU) | no disponible | ~15 s a 1 min / ~9 s posteriores |

| Prueba de calidad (vs. bf16 en CPU) | Normal | NF4 |
|---|---|---|
| Coincidencia en 400 tokens (japones, "cuatro estaciones") | 345/400 (358/400 con think) | 340/400 (358/400 con think) |
| Diferencia media de logits en top-5 | 1,04 | 1,07 |
| Coincidencia en 64 tokens japones/ingles/codigo | 61/61/63 | 62/62/63 |

## Requisitos de hardware

- NPU Intel de cuarta generacion o superior: Lunar Lake (Core Ultra serie 2, NPU 4000) en adelante. No funciona en Meteor Lake ni Arrow Lake (NPU 3720).
- Memoria: aproximadamente 5,5 GB de incremento en el sistema tras la carga y la respuesta, segun mediciones del autor en un equipo con 16 GB.
- Almacenamiento: 5,6 GB de descarga; el repositorio completo ocupa 9,4 GB.
- GPU dedicada: no es necesaria; el modelo esta optimizado exclusivamente para NPU Intel mediante OpenVINO.
- Motor de despliegue: onw 1.4.0 o superior (versiones anteriores funcionan sin MTP ni grafo de 64 tokens, a 9,2-9,5 tok/s). Instalacion via `hf download ryugyosoft/Qwen3.5-9B-nf4-onw` y arranque con `onw serve <carpeta>`.
- Latencia: primera compilacion para NPU entre 15 segundos y 1 minuto; cargas posteriores de unos 9 segundos.
- Throughput: ~15 tok/s de generacion y ~220 tok/s en prompts largos en Lunar Lake con 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-9B-nf4-onw (esta ficha) | 9B | no disponible | NF4 channel-wise | NPU Intel 4000+ | Apache-2.0 |
| Qwen3.5-9B-onw (version normal) | 9B | no disponible | INT4 grupo 128 | NPU Intel 4000+ | Apache-2.0 |
| Qwen3.5-9B (base, bf16) | 9B | no disponible | bf16 | CPU/GPU | Apache-2.0 |

La comparativa con modelos de otros fabricantes (Llama, Gemma, Mistral) no esta disponible en la informacion proporcionada. La diferencia medible entre las dos variantes onw es de velocidad y memoria: NF4 ofrece aproximadamente el doble de tok/s y un 15% menos de memoria, con una perdida de calidad marginal (340/400 frente a 345/400 en coincidencia sin modo think).

## Limitaciones y advertencias

- Exclusivo de NPU Intel Lunar Lake o posterior; inutilizable en Meteor Lake, Arrow Lake o hardware sin NPU 4.
- Idiomas limitados a japones e ingles segun los metadatos; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Longitud de contexto no especificada en la informacion disponible; conviene verificar la del modelo base antes de usarlo con documentos muy largos.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion NF4 introduce una diferencia media de logits de 1,07 en top-5, ligeramente superior a la version INT4 (1,04).
- La coincidencia con el modelo bf16 baja de 345/400 a 340/400 en generacion sin modo think; en tareas que requieran maxima fidelidad, valorar la version normal o el modelo base.
- Dependencia del motor onw: sin el, no hay soporte para MTP ni para el grafo de 64 tokens, y el rendimiento cae a 9,2-9,5 tok/s.
- El modelo no ha sido reentrenado; hereda los sesgos y limitaciones del Qwen3.5-9B original.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el cumplimiento de las condiciones del modelo base recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/Qwen3.5-9B-nf4-onw
- Version normal (INT4): https://huggingface.co/ryugyosoft/Qwen3.5-9B-onw
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Documentacion tecnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
