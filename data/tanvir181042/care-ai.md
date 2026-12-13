# tanvir181042/care-ai

## Resumen

Care AI es un artefacto de despliegue, no un modelo entrenado desde cero: consiste en un empaquetado del modelo Qwen3.5-0.8B (desarrollado por el equipo Qwen de Alibaba Cloud) en formato MLC, concretamente la variante `mlc-ai/Qwen3.5-0.8B-q4f16_1-MLC`, junto con la librería WebGPU de `mlc-ai/binary-mlc-llm-libs`. El autor del repositorio, tanvir181042, lo publica como un unico fichero binario pensado para que la aplicacion Care Connect (Autism World Care Connect) pueda descargarlo en segundo plano desde Safari e importarlo para ejecutar un asistente privado en el propio telefono.

El problema que resuelve es de distribucion: en lugar de obligar a la app a gestionar multiples ficheros de pesos, tokenizador y librerias, se entrega un contenedor unico con cabecera propia (`CAREAI01`, longitud de cabecera de 4 bytes, cabecera JSON con el listado de ficheros y los ficheros a continuacion). Esto simplifica la descarga en el navegador y la importacion en el cliente.

La relevancia es acotada: al tratarse de una copia sin modificaciones de pesos ya publicados, el interes tecnico esta en el formato de empaquetado y en el hecho de que un modelo de 0,8 mil millones de parametros cuantizado a q4f16 se ejecute via WebGPU en un dispositivo movil. No hay aportacion de entrenamiento, dataset ni ajuste propietario por parte del autor. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 0,8 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16_1 (grupo de cuantizacion 4 bits con activaciones float16, formato MLC) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (contenedor propio `CAREAI01` con pesos MLC y librerias WebGPU empaquetadas); tamano del repo 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-0.8B, un transformer decoder-only del equipo Qwen. La informacion proporcionada no incluye detalles sobre numero de capas, dimension oculta, mecanismo de atencion ni composicion del dataset de entrenamiento, por lo que esos datos deben consultarse en la model card original del modelo base. Tampoco se documenta si hubo fases de RLHF, DPO u otras tecnicas de alineacion.

La innovacion tecnica de este repositorio no esta en el modelo sino en el pipeline de despliegue: los pesos se cuantizan a q4f16_1 con MLC y se compilan para ejecucion en WebGPU, lo que permite inferencia en el navegador o en un WebView movil sin backend de servidor. El empaquetado anade una cabecera binaria propia (`CAREAI01` + longitud de 4 bytes + JSON de indice) que actua como manifiesto de ficheros para la importacion atomica en la app. El autor declara explicitamente que no se modificaron los pesos.

## Capacidades

- Generacion de texto conversacional en el dispositivo, heredada de Qwen3.5-0.8B.
- Ejecucion local via WebGPU mediante la libreria MLC, sin llamadas a servidor.
- Descarga e importacion como fichero unico por parte de la app Care Connect.
- Capacidades especificas de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada para este empaquetado; dependen de lo que soporte el modelo base Qwen3.5-0.8B.
- Soporte multilingue: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistente privado en aplicacion movil para personas autistas y sus cuidadores: el modelo se ejecuta en el propio telefono via WebGPU, de modo que las conversaciones no salen del dispositivo, lo que encaja con requisitos de privacidad en un contexto sanitario y de cuidado.
- Descarga en segundo plano desde Safari: el formato de fichero unico permite que la app inicie la descarga del contenedor y lo importe al completarse, reduciendo la logica de gestion de multiples artefactos.
- Funcionamiento sin conectividad tras la instalacion: al residir los pesos en el dispositivo, el asistente puede responder sin red, util en entornos con cobertura intermitente.
- Prototipado rapido de asistentes conversacionales en navegador: el contenedor MLC con librerias WebGPU incluidas sirve como base para demos que no requieren infraestructura de GPU en servidor.
- Distribucion de un modelo pequeno en entornos con restricciones de instalacion: el tamano de 0,4 GB y la licencia Apache 2.0 facilitan su inclusion en builds de aplicaciones.
- Evaluacion de latencia de inferencia en movil: util para medir el rendimiento real de un modelo de 0,8B cuantizado a 4 bits en hardware de telefono antes de comprometerse con un modelo mayor.
- Base para experimentos de cuantizacion y empaquetado: el esquema `CAREAI01` puede reutilizarse como referencia para otros contenedores de un solo fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,4 GB; la inferencia con q4f16_1 requiere del orden de esa cifra mas overhead de runtime, aunque no se proporcionan mediciones oficiales.
- GPU recomendadas: no disponible. El destino declarado es WebGPU en navegador (Safari) y en el WebView de la app movil, no GPUs de servidor.
- Cabe en GPU de consumo: si, por el tamano del modelo (0,8B en 4 bits), aunque no se documentan pruebas en modelos concretos de GPU.
- Opciones de despliegue: MLC LLM con backend WebGPU (libreria `mlc-ai/binary-mlc-llm-libs`); otros runtimes no estan contemplados en el empaquetado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Care AI (este repo) | 0,8B | no disponible | Contenedor MLC + WebGPU | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Safetensors y variantes | Apache 2.0 | Hugging Face |
| mlc-ai/Qwen3.5-0.8B-q4f16_1-MLC | 0,8B | no disponible | MLC | Apache 2.0 | Hugging Face (MLC) |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento que permitan contrastar con otras familias. Care AI no aporta diferencias de pesos respecto a las dos alternativas; solo cambia el empaquetado.

## Limitaciones y advertencias

- No es un modelo original: es una copia sin modificaciones de pesos de terceros, por lo que cualquier limitacion de Qwen3.5-0.8B se hereda integra.
- Con 0,8B de parametros y cuantizacion de 4 bits, cabe esperar una calidad conversacional y de razonamiento limitada en comparacion con modelos mayores; no se aportan mediciones que lo cuantifiquen.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, especialmente relevante en un contexto de salud y cuidado.
- Sesgos: no documentados en la informacion disponible; deben evaluarse sobre el modelo base.
- Idiomas soportados: no declarados en este repositorio; conviene verificar el soporte real de castellano en la model card de Qwen3.5-0.8B antes de usarlo con usuarios hispanohablantes.
- Licencia Apache 2.0: permite uso comercial, pero al redistribuir el empaquetado deben conservarse los avisos de licencia del modelo base y de las librerias MLC incluidas.
- Madurez: 0 descargas y 0 likes, creado y actualizado el mismo dia; sin evidencia de uso en produccion ni de validacion por terceros.
- Dependencia de WebGPU: el rendimiento y la compatibilidad dependen del navegador y del dispositivo; no se documentan dispositivos probados.
- El contenido de la model card es responsabilidad del autor; no se verifica de forma independiente que los pesos sean identicos a los del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tanvir181042/care-ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante MLC de referencia: https://huggingface.co/mlc-ai/Qwen3.5-0.8B-q4f16_1-MLC
- Librerias MLC LLM: https://github.com/mlc-ai/binary-mlc-llm-libs
- Proyecto MLC LLM: https://github.com/mlc-ai/mlc-llm
- WebLLM: https://github.com/mlc-ai/web-llm
