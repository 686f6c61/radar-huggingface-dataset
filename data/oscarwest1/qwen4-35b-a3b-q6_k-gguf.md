# oscarwest1/Qwen4-35B-A3B-Q6_K-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). Segun la informacion disponible, se distribuye bajo licencia Apache 2.0 y su nombre indica 35B parametros totales con 3B parametros activos por token, aunque el dato real de safetensors reportado en el repositorio cuantizado asciende a 56.376.690.560 parametros (56,4B), una discrepancia que conviene tener en cuenta al planificar el despliegue. La ficha que nos ocupa no es el modelo original, sino una conversion y cuantizacion independiente a formato GGUF Q6_K realizada por el usuario oscarwest1 directamente desde el checkpoint BF16 oficial, sin reutilizar pesos cuantizados de terceros.

El interes de esta publicacion es practico: ofrece una version Q6_K (7,2793 bits por peso de media) que reduce el tamano del modelo de 105,05 GiB en BF16 a 47,77 GiB, preservando el mecanismo nativo de prediccion multi-token (MTP) y manteniendo la compatibilidad con llama.cpp. Esto permite ejecutar un modelo MoE de gran tamano en configuraciones de GPU de consumo combinadas con RAM del sistema, aunque con requisitos de memoria considerables.

La informacion publica del repositorio es escasa: no hay datos sobre composicion del dataset de entrenamiento, idiomas soportados, benchmarks oficiales ni pipeline declarado. La model card se limita a documentar el proceso de cuantizacion y un benchmark local de velocidad de generacion en hardware concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun tags del repositorio; detalles no disponibles |
| Parametros totales | 56.376.690.560 (dato de safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (segun nomenclatura A3B); no confirmado en la informacion disponible |
| Longitud de contexto | No disponible de forma oficial; el benchmark local se ejecuto con 32768 tokens |
| Tipos de cuantizacion | Q6_K (esta publicacion); el modelo base admite otras, no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

Segun los tags del repositorio, el modelo emplea una arquitectura de mezcla de expertos (MoE) con 35B parametros totales y 3B activos, e incorpora prediccion multi-token (MTP) nativa, un mecanismo de decodificacion especulativa integrado en el propio modelo que genera varios tokens candidatos por paso y los valida despues. La cuantizacion Q6_K conserva este mecanismo MTP, lo que permite aprovechar la decodificacion especulativa tambien en la version GGUF.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, las fases de alineacion (RLHF, DPO u otras) ni innovaciones adicionales de atencion o arquitectura mas alla de la naturaleza MoE y el MTP. La model card del repositorio cuantizado documenta unicamente el proceso de conversion: 912 tensores totales, 2 tensores con fallback, una tabla de embeddings PLE de 20,27 GiB y pesos principales del modelo de 27,51 GiB, sin uso de matriz de importancia (importance matrix) y con la revision 8b8de44c2 de llama.cpp.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" sugiere uso en dialogos multi-turno, aunque no se detallan capacidades especificas.
- Razonamiento y codigo: no confirmado en la informacion disponible; el modelo base Qwen4 presumiblemente las incluye, pero no hay documentacion al respecto en este repositorio.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa nativa mediante MTP preservado en la cuantizacion.
- Modo de razonamiento explicito (thinking): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantizacion Q6_K permite cargar un MoE de gran tamano repartiendo capas entre GPU y CPU (el benchmark del autor usa dos GPU y 64 GB de RAM), lo que hace viable probar el modelo sin infraestructura de centro de datos.
- Experimentacion con decodificacion especulativa: al conservar el MTP, sirve para estudiar el impacto del draft token en velocidad y calidad dentro de llama.cpp.
- Prototipado de asistentes conversacionales: el tag conversacional y la ventana de 32K probada lo hacen adecuado para construir demos de chat con contexto medio.
- Evaluacion comparativa de cuantizaciones: al publicarse pesos Q6_K generados desde BF16 sin matriz de importancia, es util para medir la perdida de calidad frente al checkpoint original en tareas propias.
- Investigacion sobre arquitecturas MoE: permite analizar el comportamiento de un modelo con 3B activos sobre 35-56B totales en entornos con memoria limitada.
- Servicio de inferencia de baja concurrencia: con velocidades de 97-131 tokens/s en el hardware del autor, puede alimentar aplicaciones internas de un solo usuario o pocos usuarios simultaneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento es el benchmark local de velocidad del autor:

| Longitud de prompt | Velocidad de generacion |
|---|---:|
| Prompt corto | 111,33 tokens/s |
| Prompt sintetico de 12K | 131,02 tokens/s |
| Prompt sintetico de 24K | 97,07 tokens/s |

Condiciones del test: RTX 3090 24 GB + RTX 5060 Ti 16 GB, 64 GB de RAM, contexto de 32768, reparto de capas 78/22, tabla PLE con carga perezosa en CPU y 1 token draft MTP. El autor advierte que son resultados locales y no garantizan rendimiento en otros equipos; ademas, la prueba de 24K genero solo 20 tokens de salida.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 47,77 GiB; con la tabla PLE (20,27 GiB) cargada de forma perezosa en CPU, los pesos principales en memoria son 27,51 GiB.
- GPU recomendadas: el autor valida RTX 3090 (24 GB) junto con RTX 5060 Ti (16 GB); para cargar todo en GPU se necesitarian aproximadamente 48 GB o mas, por ejemplo A100 80 GB, H100 o varias RTX 4090/3090.
- GPU de consumo: si cabe en configuraciones multi-GPU de consumo (2x RTX 3090 o 4090) o en una sola GPU de 24 GB con offload parcial a RAM.
- RAM del sistema: al menos 64 GB segun el benchmark del autor.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); otras herramientas compatibles con GGUF como Ollama o servidores basados en llama.cpp no estan confirmadas en la informacion disponible.
- Latencia y throughput: 97-131 tokens/s de generacion en el hardware descrito, con contexto de 32K.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones verificables de modelos comparables de la misma categoria (MoE de 30-60B con pocos parametros activos) para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Discrepancia de parametros: el nombre indica 35B, pero safetensors reporta 56,4B; conviene verificar el tamano real antes de dimensionar hardware.
- Informacion incompleta: sin datos de idiomas, dataset, alineacion ni benchmarks oficiales, la evaluacion de calidad queda pendiente de pruebas propias.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay documentacion especifica sobre tasas de error.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la cuantizacion no ofrece garantias y la responsabilidad sobre el modelo base recae en el equipo Qwen.
- Cuantizacion sin matriz de importancia: puede degradar la calidad respecto al BF16 original, especialmente en tareas sensibles.
- Rendimiento no garantizado: los numeros del autor son locales y con una prueba de 24K de solo 20 tokens generados.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oscarwest1/Qwen4-35B-A3B-Q6_K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
