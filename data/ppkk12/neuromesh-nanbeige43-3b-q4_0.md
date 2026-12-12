# ppkk12/neuromesh-nanbeige43-3b-q4_0

## Resumen

NeuroMesh Nanbeige43-3B Q4_0 es un paquete de pesos cuantizados del modelo Nanbeige4.3-3B Abliterated, convertido por el usuario ppkk12 al formato NeuroMesh. El modelo base es una variante "abliterated" (con los mecanismos de rechazo eliminados) del Nanbeige4.3-3B original, desarrollado por el equipo Nanbeige de BOSS Zhipin y adaptado por alfiwillianz. Este paquete no es un checkpoint de transformers ni un GGUF: esta pensado exclusivamente para el runtime NeuroMesh, que carga los pesos desde el repositorio y reparte las capas entre varios dispositivos.

La innovacion principal es que se trata de un transformer con bucles ("looped transformer"): 22 capas fisicas que se ejecutan dos veces, dando lugar a 44 capas logicas, con una cache KV propia por cada bucle. Los pesos de cada capa fisica se envian una sola vez y se comparten entre ambos bucles, lo que reduce el tamano total a unos 2,4 GB de shards Q4_0 (2,18 GiB en 26 ficheros). Cada fichero incluye un SHA-256 en el `manifest.json` que se verifica en la carga.

Con un tamano de aproximadamente 3.000 millones de parametros en el modelo base, esta orientado a ejecucion en hardware de consumo: la model card indica que cabe en un PC de 8 GB de RAM. Su licencia Apache-2.0 (heredada del modelo base) permite uso comercial, aunque el caracter abliterated implica que el modelo aceptara peticiones que el original rechazaria, lo que traslada al usuario la responsabilidad del uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer): 22 capas fisicas ejecutadas dos veces (44 capas logicas), cache KV independiente por bucle |
| Parametros totales | Aproximadamente 3.000 millones (modelo base Nanbeige4.3-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (formato NeuroMesh) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Shards Q4_0 por capa con `manifest.json` y SHA-256 por fichero (formato NeuroMesh; no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura transformer de aproximadamente 3.000 millones de parametros. La variante abliterated de alfiwillianz aplica una tecnica de eliminacion de rechazos ("loop-aware abliteration") que modifica las direcciones de activacion responsables de las respuestas de negativa, de modo que el modelo deja de rehusar peticiones. Esta conversion concreta no entrena pesos nuevos: reorganiza los pesos abliterated en el formato NeuroMesh.

La peculiaridad estructural es el bucle de capas: las 22 capas fisicas se recorren dos veces, generando 44 capas logicas, y cada bucle mantiene su propia cache KV. Los pesos de cada capa fisica se almacenan una sola vez y se comparten entre ambos bucles, lo que reduce el espacio en disco y en memoria. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Nanbeige4.3-3B.
- Respuestas sin rechazo: al ser un modelo abliterated, sigue peticiones que el modelo original rechazaria.
- Ejecucion en navegador o en nodos NeuroMesh, con reparto de capas entre varios dispositivos.
- Verificacion de integridad de los pesos mediante SHA-256 en cada carga.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en navegador: el runtime NeuroMesh carga el modelo desde el repositorio y reparte las capas entre dispositivos, lo que permite ejecutar un modelo de 3B en un navegador sin backend propio.
- Prototipado en PC de consumo: con unos 2,4 GB de shards Q4_0, cabe en un equipo de 8 GB de RAM, adecuado para pruebas locales de generacion de texto.
- Investigacion sobre abliteration: util para estudiar como se comporta un modelo con los rechazos eliminados frente al original en tareas de evaluacion de seguridad.
- Experimentacion con transformers en bucle: sirve para analizar el efecto del doble recorrido de capas y de las caches KV separadas por bucle en la calidad de generacion.
- Inferencia distribuida en nodos: el reparto de capas entre varios dispositivos encaja en entornos de computo distribuido de bajo coste.
- Educacion y demos: el formato con manifest y verificacion de integridad facilita montar demostraciones reproducibles de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2,4 GB de shards Q4_0; la model card indica que funciona en un PC de 8 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, segun el tamano de los pesos; no se especifican modelos concretos.
- Opciones de despliegue: exclusivamente el runtime NeuroMesh (navegador o nodo); no es compatible con transformers, vLLM, llama.cpp, Ollama ni TGI al no ser un checkpoint estandar ni GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroMesh Nanbeige43-3B Q4_0 (este) | ~3B | No disponible | NeuroMesh Q4_0 | Apache-2.0 | Hugging Face (runtime NeuroMesh) |
| Nanbeige4.3-3B Abliterated (base) | ~3B | No disponible | Pesos originales | Apache-2.0 | Hugging Face |
| Nanbeige4.3-3B (original) | ~3B | No disponible | Pesos originales | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo abliterated: acepta peticiones que el original rechazaria; el usuario es responsable del uso y de sus implicaciones legales y eticas.
- Formato propietario NeuroMesh: no se puede cargar con transformers, llama.cpp, vLLM, Ollama ni TGI; requiere el runtime especifico.
- No es un GGUF: las herramientas habituales de cuantizacion e inferencia no son aplicables.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponible en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de la variante abliterated.
- Repositorio con 0 descargas y creado recientemente: sin validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ppkk12/neuromesh-nanbeige43-3b-q4_0
- Modelo base (abliterated): https://huggingface.co/alfiwillianz/Nanbeige4.3-3B-Abliterated
- Manifest del paquete: https://huggingface.co/ppkk12/neuromesh-nanbeige43-3b-q4_0/resolve/main/manifest.json
