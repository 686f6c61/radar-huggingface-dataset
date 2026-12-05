# scottlowry/Qwen3.6-35B-A3B-oQ8e-mtp

## Resumen

Qwen3.6-35B-A3B-oQ8e-mtp es una cuantizacion mixta de 8 bits del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario scottlowry. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos orientada a la libreria MLX de Apple, pensada para ejecutar el modelo base en hardware Apple Silicon con un consumo de memoria notablemente inferior al de los pesos originales en BF16. El checkpoint completo ocupa 38,6 GB y emplea una media efectiva de 8,590 bits por peso.

El modelo base pertenece a la familia Qwen3.6 y su nomenclatura (35B-A3B) indica una arquitectura de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, ademas de un cabezal MTP (multi-token prediction) que en este checkpoint representa 0,845B de parametros. La cuantizacion conserva ese cabezal y anade un modulo de vision de 0,447B, por lo que el modelo mantiene capacidades multimodales.

La relevancia de esta publicacion es practica: permite desplegar un MoE de 35B en equipos con memoria unificada de 64 GB o superior mediante MLX, con una perdida de precision limitada al usar esquemas de cuantizacion afinada por grupos (group 64 y group 128) y manteniendo en BF16 solo el 1,3% de los pesos. La ficha se centra en lo que la informacion disponible permite afirmar; los detalles de entrenamiento, licencia e idiomas del modelo base no se han publicado en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), tag qwen3_5_moe; incluye cabezal MTP y modulo de vision |
| Parametros totales | 35.951.822.704 (35,952B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta oQ: affine 8-bit group 128 (1,340B pesos), affine 8-bit group 64 (34,134B pesos), BF16 (0,478B pesos); media efectiva 8,590 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx, tag quantized) |

Desglose de almacenamiento del checkpoint:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 34,661B | 36,806 GB / 34,279 GiB |
| Vision | 0,447B | 0,893 GB / 0,832 GiB |
| Cabezal MTP | 0,845B | 0,905 GB / 0,843 GiB |
| Total | 35,952B | 38,605 GB / 35,953 GiB |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Qwen/Qwen3.6-35B-A3B: un transformer con capas de mezcla de expertos, tal como indica el tag qwen3_5_moe. La distribucion de pesos cuantizados revela tres bloques funcionales: el modelo de lenguaje (34,661B), un modulo de vision (0,447B) que habilita entrada de imagenes, y un cabezal MTP (0,845B) de prediccion multi-token, habitualmente asociado a decodificacion especulativa o generacion acelerada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF, DPO) del modelo base.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion oQ de oMLX (version v0.7.4.dev1), que asigna precision de forma no uniforme: el 94,9% de los pesos se guarda en affine 8-bit con grupo 64 (8,50 bits/peso efectivos), el 3,7% en affine 8-bit con grupo 128 (8,25 bits/peso) y solo el 1,3% permanece en BF16 (16 bits/peso). Este reparto mixto busca preservar la calidad en las capas mas sensibles manteniendo un tamano de checkpoint manejable. El autor actualizo la publicacion el 11 de noviembre de 2026 con una recuantizacion, por lo que las copias descargadas antes de esa fecha deben reemplazarse.

## Capacidades

- Generacion de texto y razonamiento en el modelo de lenguaje heredado del base Qwen3.6-35B-A3B; el detalle concreto de capacidades no se especifica en la informacion proporcionada.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0,447B de parametros, lo que implica soporte de entrada multimodal de imagenes.
- Prediccion multi-token mediante el cabezal MTP de 0,845B, orientada a acelerar la decodificacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y los 38,6 GB del checkpoint permiten cargar el modelo en equipos con memoria unificada de 64 GB o mas, sin necesidad de GPU dedicada, usando la libreria mlx y el runtime de oMLX.
- Prototipado de aplicaciones multimodales: el modulo de vision integrado permite experimentar con tareas de imagen y texto en local antes de pasar a un despliegue en servidor.
- Evaluacion de calidad de cuantizacion: investigadores pueden comparar este checkpoint de 8,590 bits/peso medio contra los pesos BF16 del base para medir la degradacion en tareas concretas, algo habitual al validar esquemas oQ.
- Aceleracion de generacion con MTP: el cabezal de prediccion multi-token permite probar tecnicas de decodificacion especulativa en pipelines de generacion de texto de baja latencia.
- Desarrollo offline y entornos con requisitos de privacidad: al ejecutarse en local con MLX, los datos no salen del equipo, lo que encaja en escenarios de analisis de documentos o imagenes sensibles.
- Banquito de pruebas para despliegue MoE: sirve para medir throughput y consumo de memoria de un MoE de 35B cuantizado en hardware de consumo antes de decidir una infraestructura de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el checkpoint ocupa 38,605 GB en disco; la carga en memoria requiere al menos ese tamano mas el overhead del runtime de MLX, por lo que se recomienda un minimo de 48 GB y, de forma realista, 64 GB de memoria unificada.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4, especialmente variantes Pro, Max y Ultra con 64 GB o mas). No es un checkpoint para CUDA.
- GPU de consumo: cabe en equipos Apple con 64 GB o mas de memoria unificada; en configuraciones de 32 GB no es viable por el tamano del checkpoint.
- Opciones de despliegue: libreria mlx y runtime oMLX (https://github.com/jundot/omlx). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado el formato especifico de cuantizacion oQ.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-oQ8e-mtp (este) | 35,952B | no disponible | oQ mixta 8-bit (8,590 bits/peso) | no disponible | Hugging Face, formato MLX |
| Qwen/Qwen3.6-35B-A3B (base) | 35B aprox. (A3B) | no disponible | BF16 original | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros checkpoints cuantizados del mismo modelo base ni sobre modelos comparables de la familia Qwen3.6 en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8,590 bits/peso medio introduce una perdida de precision respecto al modelo base en BF16; el impacto concreto en calidad no se ha documentado en la informacion disponible.
- El checkpoint esta atado al runtime oMLX y al formato MLX; no es portable a ecosistemas CUDA sin reconversion.
- La licencia no esta indicada en la informacion proporcionada, por lo que no puede confirmarse el uso comercial; debe consultarse la licencia del modelo base Qwen/Qwen3.6-35B-A3B antes de cualquier despliegue en produccion.
- La model card advierte de una recuantizacion el 11 de noviembre de 2026; copias anteriores pueden diferir en pesos y calidad.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base en la informacion proporcionada.
- El numero de descargas (126) y de likes (1) es bajo, lo que limita la validacion comunitaria del checkpoint.
- El campo pipeline no esta disponible, por lo que no se confirma la tarea principal declarada en el repo.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/Qwen3.6-35B-A3B-oQ8e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de oMLX (herramienta de cuantizacion): https://github.com/jundot/omlx
