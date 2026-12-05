# peasantsmith/Qwen4-35B-A3B-Maya-GGUF

## Resumen

Qwen4-35B-A3B Maya GGUF es un repositorio de ficheros complementarios para los cuantizados GGUF del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba Cloud). No contiene los pesos cuantizados principales, sino tres componentes auxiliares que el modelo necesita para funcionar en su version GGUF: las tablas de embedding n-gram (denominadas "engram"), la cabeza borrador MTP (multi-token prediction) y el proyector de vision. Los pesos cuantizados reales se alojan en el repositorio de unsloth.

El modelo base es un transformer de tipo MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi la denominacion A3B), con capacidades multimodales de imagen a texto. El repositorio declara 446.571.248 parametros en safetensors, cifra que corresponde a los componentes auxiliares empaquetados, no al modelo completo.

La relevancia de este repositorio es practica: quien quiera ejecutar Qwen4-35B-A3B en formato GGUF con llama.cpp u otros runners compatibles necesitara estos ficheros junto con los pesos cuantizados de unsloth. Todos los ficheros son copias sin modificar del repositorio de unsloth en la revision `85a51187d937d87d799be9a10fa30732ee31432c`, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con modulo de vision; modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (modelo base); 446.571.248 en safetensors del repo (componentes auxiliares) |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, Q5_1, Q8_0 (tablas engram); Q8_0 (cabeza MTP); BF16 y F16 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (Copyright 2026 Alibaba Cloud) |
| Formato de pesos | GGUF (ficheros `.gguf` y `.gguf_file`); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Incorpora un proyector de vision para tareas de imagen a texto, lo que lo convierte en un modelo multimodal. La model card del repositorio no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de este repositorio es la estructura de ficheros auxiliares para el ecosistema GGUF. Las tablas de embedding n-gram ("engram") se suministran en tres cuantizaciones distintas que deben emparejarse con el cuantizado principal: IQ4_NL para UD-IQ1_S hasta UD-Q4_K_XL, Q5_1 para UD-Q5_K_S, UD-Q5_K_M y UD-Q5_K_XL, y Q8_0 para UD-Q6_K, UD-Q6_K_XL, Q8_0 y UD-Q8_K_XL. La cabeza MTP en Q8_0 se usa con todos los cuantizados y habilita decodificacion especulativa o prediccion multi-token. El proyector de vision se ofrece en BF16 y F16, ambos de 0,90 GB.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen a texto: el pipeline declarado es `image-text-to-text`, con proyector de vision incluido en este repositorio.
- Prediccion multi-token (MTP): la cabeza borrador incluida permite decodificacion especulativa para acelerar la generacion.
- Embeddings n-gram ("engram"): tablas auxiliares que el modelo consulta durante la inferencia en formato GGUF.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un modelo multimodal de 35B en formato GGUF: combinando estos ficheros auxiliares con los pesos cuantizados de unsloth, se puede ejecutar Qwen4-35B-A3B en llama.cpp u otros runners GGUF, incluidos entornos sin GPU de datacenter.
- Inferencia acelerada con decodificacion especulativa: la cabeza MTP en Q8_0 permite configurar prediccion multi-token para reducir la latencia por token generado en servidores de inferencia.
- Procesamiento de documentos con imagenes: el proyector de vision en BF16 o F16 habilita tareas de imagen a texto como extraccion de datos de capturas, graficos o formularios escaneados.
- Ajuste fino de la cuantizacion: las tablas engram en tres niveles (IQ4_NL, Q5_1, Q8_0) permiten elegir el equilibrio entre calidad y tamano segun el cuantizado principal empleado, desde UD-IQ1_S hasta UD-Q8_K_XL.
- Verificacion de integridad en pipelines de despliegue: los hashes SHA256 publicados para cada fichero permiten validar la descarga en entornos de produccion antes de cargar el modelo.
- Investigacion sobre arquitecturas MoE multimodales: el modelo base con 3B activos sobre 35B totales sirve para estudiar el comportamiento de mezclas de expertos en tareas de vision y lenguaje con recursos moderados.
- Replicacion de entornos GGUF: al ser copias exactas del repositorio de unsloth en una revision concreta, estos ficheros facilitan la reproducibilidad de configuraciones de inferencia ya validadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del cuantizado principal elegido en el repositorio de unsloth (desde UD-IQ1_S hasta UD-Q8_K_XL); no disponible en la informacion proporcionada.
- Componentes auxiliares: las tablas engram ocupan entre 11,52 GB (IQ4_NL) y 21,76 GB (Q8_0); la cabeza MTP Q8_0 ocupa 2,01 GB; el proyector de vision ocupa 0,90 GB. El repositorio completo suma 30,7 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Viabilidad en GPU de consumo: no disponible en la informacion proporcionada; el tamano de los componentes auxiliares sugiere que el conjunto completo exige una GPU con bastante memoria o el uso de memoria del sistema.
- Opciones de despliegue: llama.cpp y runners compatibles con GGUF; los pesos cuantizados principales estan en unsloth/Qwen4-35B-A3B-GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones completas de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Este repositorio no contiene los pesos cuantizados principales: sin los ficheros de unsloth/Qwen4-35B-A3B-GGUF el modelo no es funcional.
- Los ficheros deben emparejarse correctamente con el cuantizado principal: usar una tabla engram de cuantizacion distinta a la indicada puede degradar la calidad o impedir la carga.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su uso.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de copyright de Alibaba Cloud y verificar la licencia del modelo base.
- El campo de parametros en safetensors (446.571.248) no refleja el tamano real del modelo; no debe usarse para estimar requisitos de memoria.
- La fecha de creacion del repositorio (2026-12-04) y la referencia al modelo Qwen4 deben contrastarse con la disponibilidad real del modelo base antes de planificar un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peasantsmith/Qwen4-35B-A3B-Maya-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos cuantizados GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
