# zooai/zen5

## Resumen

Zen 5 (Zoo Labs Foundation Edition) es la distribucion en formato Apple MLX 4-bit de Zen 5, un modelo de lenguaje multimodal de 9.000 millones de parametros en arquitectura densa desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. Se trata de un fine-tune derivado del checkpoint canonico `zenlm/zen5` en BF16, requantizado a MLX affine 4-bit con `group_size=64` y un peso total de 9,36 GB repartido en 4 shards `.safetensors`.

El modelo cubre generacion de texto y vision con una ventana de contexto de hasta 262.144 tokens, lo que lo situa en la liga de los modelos de contexto largo de parametros medios. Su interes practico radica en que combina una arquitectura hibrida con DeltaNet y un tamano que entra en memoria unificada de Mac con 16 GB o mas, lo que permite despliegue local en Apple Silicon sin GPU dedicada.

La publicacion se orienta a investigacion abierta en el marco de Zoo Network, con licencia Apache 2.0 y distribucion de pesos abierta. Aun asi, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad ni benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 5 Multimodal Hybrid Gated DeltaNet Transformer |
| Parametros totales | 9B denso (texto + vision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MLX affine 4-bit (`group_size=64`); checkpoint original en BF16 |
| Idiomas soportados | en, zh, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, MLX) |
| Capas / tamano oculto | 32 capas / 4.096 de dimension oculta |
| Huella de pesos | 9,36 GB |
| Libreria | mlx |
| Modelo base | zenlm/zen5 (relacion: finetune) |

## Arquitectura y entrenamiento

Zen 5 emplea una arquitectura descrita por el autor como «Multimodal Hybrid Gated DeltaNet Transformer»: combina capas de atencion con capas de tipo DeltaNet con compuerta, una familia de mecanismos de estado recurrente con memoria asociativa que reduce el coste cuadratico de la atencion clasica en secuencias largas. El modelo es denso (no mezcla de expertos) y tiene 32 capas con dimension oculta de 4.096, lo que concilia con los 9.000 millones de parametros declarados. La modalidad es texto mas vision, aunque la model card no detalla el codificador visual ni la resolucion de imagen soportada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o aprendizaje por refuerzo con verificadores. Tampoco se documenta el procedimiento de requantizacion mas alla de los parametros indicados (`group_size=64`, affine 4-bit). La distribucion Zoo Labs Foundation Edition se describe como derivada del maestro canonico para investigacion colectiva y evolucion federada en `zoo.network`, sin mas detalle tecnico sobre el mecanismo.

## Capacidades

- Generacion de texto conversacional y de proposito general en ingles y chino, con soporte multilingue declarado.
- Procesamiento multimodal de texto y vision (el modelo se declara multimodal, sin detalle del pipeline de imagen).
- Ventana de contexto de hasta 262.144 tokens, apta para documentos extensos y conversaciones largas.
- Generacion de codigo: la model card propone como ejemplo la implementacion de una busqueda binaria determinista en Rust con pruebas unitarias.
- Ejecucion local en Apple Silicon mediante `mlx-lm` y el runtime `hanzo-engine`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios y documentacion extensa en local: con 262.144 tokens de contexto, el modelo puede ingerir ficheros de codigo o manuales completos en una sola pasada sobre un Mac, sin necesidad de fragmentar ni de enviar datos a la nube.
- Asistencia a la programacion en estaciones de trabajo Apple Silicon: el ejemplo de la model card (busqueda binaria en Rust con tests) encaja en un flujo de autocompletado y generacion de pruebas unitarias usando `mlx_lm.generate`, con los pesos en memoria unificada.
- Procesamiento de documentos bilingues ingles-chino: el soporte declarado de `en` y `zh` permite tareas de resumen, extraccion y traduccion sobre corpus mixtos, un caso frecuente en equipos con documentacion en ambos idiomas.
- Prototipado de investigacion en investigacion abierta y DeSci: la distribucion Zoo Labs Foundation Edition esta pensada para investigacion colectiva y evolucion federada en `zoo.network`, de modo que un laboratorio puede partir de un checkpoint abierto Apache 2.0 y adaptarlo a su dominio.
- Extraccion de informacion sobre imagenes y texto combinados: al ser multimodal, puede abordar tareas de descripcion de capturas o de documentos escaneados acompanados de texto, siempre que se valide el comportamiento real del pipeline de vision, no documentado.
- Despliegue en entornos con requisitos de soberania de datos: la licencia Apache 2.0 y la ejecucion local en MLX permiten integrar el modelo en productos comerciales sin clausulas de uso restrictivas ni dependencia de API externa.
- Evaluacion comparativa de modelos en contexto largo: util como banco de pruebas para medir degradacion de calidad a 128K-256K tokens en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: los pesos en MLX 4-bit ocupan 9,36 GB, por lo que se necesita un minimo practico de 12-16 GB de memoria unificada para inferencia con margen para la cache KV; el contexto de 262.144 tokens incrementa sustancialmente ese margen.
- GPU recomendadas: el formato es especifico de Apple Silicon (MLX), por lo que el destino natural son chips de la serie M de Apple (M1/M2/M3/M4 con configuracion Pro, Max o Ultra). No se documenta soporte en CUDA.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 16 GB o superior; no se proporciona informacion sobre GPUs NVIDIA de consumo.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model zooai/zen5 ...`) y `hanzo-engine` (`hanzo-engine serve --model zooai/zen5`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 5 (Zoo Labs MLX 4-bit) | 9B denso | 262.144 tokens | Si (texto + vision) | Apache 2.0 | Hugging Face (MLX) |
| Modelos comparables de 7B-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de especificaciones fiables de modelos alternativos de la misma categoria, por lo que la comparativa con cifras concretas queda como no disponible.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de contexto largo que respalden la calidad declarada.
- Cero descargas y cero likes en el repositorio: no existe validacion independiente de la comunidad ni incidencias reportadas.
- El pipeline de vision se anuncia de forma generica; la model card no detalla codificador visual, resolucion ni tareas evaluadas, por lo que las capacidades visuales deben tratarse como no verificadas.
- El formato es MLX affine 4-bit, especifico de Apple Silicon: no es portable directamente a CUDA, vLLM o llama.cpp, lo que limita el despliegue en infraestructura convencional.
- La cuantizacion a 4 bits introduce degradacion respecto al checkpoint BF16 original, no cuantificada en la informacion disponible.
- Riesgo de alucinacion estandar en modelos de 9B con contexto muy largo: la calidad efectiva a 262.144 tokens no esta documentada.
- Idiomas: solo se declaran `en`, `zh` y «multilingue» generico; no hay evidencia de calidad en castellano.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar el fichero NOTICE del modelo base para atribuciones de terceros.
- Los nombres y cargos directivos incluidos en la model card no constituyen informacion tecnica relevante para la evaluacion del modelo.
- La relacion de modelo base es un fine-tune sobre `zenlm/zen5`; el comportamiento puede diferir del checkpoint canonico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zooai/zen5
- Modelo base: https://huggingface.co/zenlm/zen5
- Licencia: https://huggingface.co/zenlm/zen5/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen5/raw/main/NOTICE
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
