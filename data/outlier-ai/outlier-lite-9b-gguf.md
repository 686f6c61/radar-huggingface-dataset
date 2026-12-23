# Outlier-Ai/Outlier-Lite-9B-GGUF

## Resumen

Outlier-Lite-9B-GGUF es un repositorio de distribucion de un unico archivo de pesos cuantizados en formato GGUF, publicado por Outlier-Ai (Matthew Kerr, Kerr & Company LLC) bajo licencia Apache-2.0. No es un modelo entrenado desde cero: contiene una copia byte a byte de `Qwen3.5-9B-Q4_K_M.gguf` procedente de `unsloth/Qwen3.5-9B-GGUF`, en la revision `3885219b6810b007914f3a7950a8d1b469d598a5`, es decir, el modelo base Qwen/Qwen3.5-9B cuantizado a Q4_K_M por Unsloth.

Su relevancia es logistica mas que tecnica: el archivo existe para que la aplicacion Outlier para Windows (que ejecuta llama.cpp localmente) descargue el modelo desde un repositorio controlado por el propio autor y verifique su integridad mediante SHA256, evitando depender de un repositorio de terceros que podria cambiar. El modelo base tiene 8.953.803.264 parametros (aproximadamente 9B), y el archivo cuantizado ocupa 5.680.522.464 bytes (5,7 GB).

Para evaluar el modelo en si, la referencia tecnica es Qwen/Qwen3.5-9B y la cuantizacion de Unsloth; esta ficha documenta lo que acredita la informacion disponible y marca explicitamente como no disponible todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante incluida en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID en Hugging Face | Outlier-Ai/Outlier-Lite-9B-GGUF |
| Modelo base | Qwen/Qwen3.5-9B |
| Repositorio de origen de la cuantizacion | unsloth/Qwen3.5-9B-GGUF (rev. 3885219b6810b007914f3a7950a8d1b469d598a5) |
| Archivo incluido | Qwen3.5-9B-Q4_K_M.gguf |
| Tamano del archivo | 5.680.522.464 bytes (5,7 GB) |
| SHA256 | 03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8 |
| Tamano del repo | 5,7 GB |
| Descargas | 193 |
| Likes | 0 |
| Creado | 2026-11-20 |
| Actualizado | 2026-12-22 |
| Etiquetas | gguf, llama.cpp, outlier, windows, imatrix, conversational, endpoints_compatible |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna en la model card de este repositorio: el autor no describe capas, mecanismo de atencion, tipo de normalizacion ni datos de entrenamiento. Lo unico acreditado es que los pesos corresponden al modelo base Qwen/Qwen3.5-9B, desarrollado por el equipo Qwen, y que la cuantizacion Q4_K_M fue realizada por Unsloth; la etiqueta `imatrix` sugiere que la cuantizacion empleo una matriz de importancia, aunque la model card no lo detalla.

Tampoco se documentan numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras fases de ajuste. Cualquier afirmacion sobre estas cuestiones requeriria consultar la documentacion del modelo base, que no forma parte de la informacion proporcionada. El repositorio no introduce cambios en los pesos: es una copia exacta del GGUF de Unsloth, por lo que el comportamiento del modelo es identico al de esa cuantizacion.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` y el uso previsto en la aplicacion Outlier indican un modelo orientado a chat.
- Ejecucion local en Windows mediante llama.cpp, con verificacion de integridad por SHA256 antes de usar el archivo.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta `endpoints_compatible`.
- Razonamiento, generacion de codigo, matematicas, vision, tool calling, function calling, agentes, capacidades multilingues y modos especiales (thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local de un asistente conversacional en Windows: la aplicacion Outlier descarga este GGUF y lo ejecuta con llama.cpp sin depender de servicios en la nube; el archivo de 5,7 GB cabe en el disco de un portatil o sobremesa habitual.
- Despliegue reproducible con integridad verificada: al fijar el SHA256 `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8`, un pipeline puede comprobar que el archivo descargado es exactamente el esperado antes de arrancar el servidor de inferencia.
- Prototipado offline en estaciones de trabajo sin acceso a Internet: al ser un unico archivo GGUF, se copia a una maquina aislada y se sirve con llama.cpp o cualquier runtime compatible con GGUF.
- Evaluacion comparativa de cuantizaciones: al ser una copia exacta de la cuantizacion Q4_K_M de Unsloth, sirve como referencia para medir calidad y velocidad frente a otras cuantizaciones del mismo modelo base.
- Integracion en aplicaciones de escritorio de terceros: la etiqueta `endpoints_compatible` permite exponer el modelo mediante una API local compatible con endpoints y consumirlo desde un cliente de escritorio.
- Uso como base para ajuste o experimentacion posterior: al estar bajo Apache-2.0, los pesos pueden reutilizarse y modificarse, siempre que se respeten las obligaciones de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia orientativa, un GGUF Q4_K_M de 9B ocupa 5,7 GB en disco y suele requerir del orden de 6 a 8 GB de VRAM o memoria unificada para cargarse completo, aunque el autor no publica cifras.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado por el autor; por el tamano del archivo (5,7 GB) es plausible en tarjetas con 8 GB o mas de VRAM, pero no hay dato oficial.
- Opciones de despliegue: llama.cpp (runtime usado por la aplicacion Outlier); la etiqueta `endpoints_compatible` sugiere servidores compatibles con API de endpoints. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Outlier-Lite-9B-GGUF | 8.953.803.264 | no disponible | GGUF Q4_K_M | Apache-2.0 | Copia byte a byte de la cuantizacion de Unsloth; 193 descargas |
| Qwen/Qwen3.5-9B | no disponible | no disponible | no disponible | Apache-2.0 | Modelo base original del equipo Qwen |
| unsloth/Qwen3.5-9B-GGUF | no disponible | no disponible | GGUF | Apache-2.0 | Repositorio de origen de la cuantizacion Q4_K_M |

La diferencia entre los tres no es de capacidad del modelo, sino de empaquetado y trazabilidad: Outlier-Lite-9B-GGUF fija una revision concreta y publica el SHA256 del archivo. No se dispone de datos de rendimiento para comparar calidad ni velocidad.

## Limitaciones y advertencias

- No es un modelo nuevo ni ajustado: es una copia exacta de la cuantizacion Q4_K_M de Unsloth sobre Qwen/Qwen3.5-9B; cualquier limitacion del modelo base se hereda sin cambios.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales; no hay evaluaciones publicadas que cuantifiquen esa degradacion.
- No se documentan sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto en la informacion disponible.
- La model card incluye texto promocional de la aplicacion Outlier y de un plan de pago; no debe interpretarse como especificacion tecnica.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; el credito de los pesos corresponde al equipo Qwen y el de la cuantizacion a Unsloth.
- El repositorio tiene 0 likes y 193 descargas, por lo que no hay senales de adopcion ni de mantenimiento comunitario.
- El archivo se publica para un runtime concreto (aplicacion Outlier en Windows con llama.cpp); otros usos dependen de la compatibilidad del GGUF con el runtime elegido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de la cuantizacion: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Aplicacion Outlier: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Instalacion en Mac via Homebrew (segun la model card): `brew install --cask outlier-host/tap/outlier`
- Resultados de busqueda web no relacionados con el modelo (sitios homonimos): https://outlier.ai/, https://app.outlier.ai/login, https://app.outlier.ai/opportunities, https://clipsie.app/play/, https://playoutlier.com/
