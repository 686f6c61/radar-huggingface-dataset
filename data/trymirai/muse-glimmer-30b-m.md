# trymirai/Muse-Glimmer-30B-M

## Resumen

Muse-Glimmer-30B-M es una cuantizacion de 4 bits del modelo base meta-models/Muse-Glimmer-30B, publicada por trymirai (Mirai Labs) bajo el identificador trymirai/Muse-Glimmer-30B-M. La ficha corresponde a una variante "Medium" (sufijo "-M") optimizada para inferencia local eficiente en Apple silicon mediante la libreria uzu y el paquete Homebrew mirai. Los metadatos del Hub registran 14.586.078.208 parametros en los pesos y un repositorio de 84,1 GB, aunque la etiqueta del modelo indica 30B (la discrepancia entre la etiqueta nominal y el conteo de parametros conviene tenerla en cuenta al planificar recursos).

El modelo no introduce una arquitectura nueva: es un checkpoint cuantizado tras entrenamiento (post-training quantization) seguido de destilacion con conciencia de cuantizacion (quantization-aware distillation), con cuantizacion entera asimetrica de 4 bits, puntos cero de 4 bits, escalas en bfloat16 y tamano de grupo 64. El autor lo situa en la frontera de Pareto tamano-divergencia KL y afirma que su divergencia KL interna es comparable a la variante UD-Q4_K_XL en GGUF de Unsloth.

Su relevancia actual es practica: permite ejecutar un modelo de la familia Muse-Glimmer en un portatil o estacion con Apple silicon, con decodificacion especulativa incluida en el repositorio (directorio `speculator/`, con un modelo borrador DFlash y un Weaver de una capa). El pipeline declarado es text-generation y la licencia es Apache 2.0, con enlace a la licencia del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de meta-models/Muse-Glimmer-30B; detalles de arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 14.586.078.208 segun metadatos del Hub (etiqueta nominal: 30B); discrepancia no aclarada por el autor |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits asimetrica con puntos cero de 4 bits, escalas bfloat16, tamano de grupo 64; se mencionan tambien etiquetas de 8 bits y 4 bits en los tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (enlace a la licencia del modelo base) |
| Formato de pesos | safetensors; libreria de inferencia uzu (formato propio de Mirai) |
| Modelo base | meta-models/Muse-Glimmer-30B |
| Tamano del repositorio | 84,1 GB |
| Pipeline | text-generation |
| Libreria | uzu |
| Descargas / likes | 560 descargas, 2 likes |

## Arquitectura y entrenamiento

La informacion disponible solo describe el proceso de cuantizacion, no la arquitectura interna del modelo base. Mirai-M se construye mediante cuantizacion entera asimetrica de 4 bits con puntos cero de 4 bits, escalas en bfloat16 y grupo de 64 elementos, aplicando transformadas de Hadamard aleatorias en bloques diagonales (Block-diagonal Random Hadamard Transforms) para reducir outliers en activaciones y pesos. El proceso combina cuantizacion post-entrenamiento con destilacion con conciencia de cuantizacion.

El autor reporta que, en sus evaluaciones internas de divergencia KL, el checkpoint es comparable a la variante UD-Q4_K_XL en GGUF de Unsloth para el mismo modelo base, y lo situa en la frontera de Pareto tamano-KL. La mezcla de datos empleada en la evaluacion es 45 % datos publicos agenticos, 30 % datos publicos de SFT/contexto largo y 25 % datos privados de chat; no se detalla la composicion del entrenamiento original del modelo base.

El repositorio incluye decodificacion especulativa: un modelo borrador DFlash y un modelo Weaver de una capa que construye el arbol de tokens candidatos.

## Capacidades

- Generacion de texto en un modelo de la familia Muse-Glimmer (capacidades detalladas en la model card del modelo base, no disponible aqui).
- Los datos de evaluacion empleados son mayoritariamente agenticos, lo que sugiere soporte de flujos con llamadas a herramientas; no obstante, el autor no documenta explicitamente tool calling ni function calling en esta ficha.
- Razonamiento y planificacion en varios pasos: no documentado explicitamente; la mezcla de evaluacion incluye 45 % datos agenticos.
- Contexto largo: la mezcla de evaluacion incluye un 30 % de datos de SFT/contexto largo, pero la longitud maxima de contexto no se publica.
- Multilingue: no disponible; no se declaran idiomas soportados.
- Decodificacion especulativa mediante modelo borrador y arbol de candidatos (directorio `speculator/`).
- Modo de razonamiento explicito, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple silicon: el modelo es el caso de uso principal que documenta el autor; se instala con `brew install mirai` y se ejecuta con `mirai --model trymirai/Muse-Glimmer-30B-M`, sin GPU dedicada.
- Asistentes de programacion en portatil: con decodificacion especulativa incluida, el modelo puede acelerar generacion de codigo en local, aunque la cobertura de lenguajes y el rendimiento en codigo no estan documentados.
- Flujos agenticos con herramientas: dado que el 45 % de la mezcla de evaluacion es de caracter agentico, el modelo es candidato a prototipos de agentes locales; habria que verificar el soporte real de tool calling contra el modelo base.
- Conversacion multiturno con contexto largo: el 30 % de los datos de evaluacion corresponden a SFT y contexto largo, lo que hace razonable su uso en chat con historial extenso, aunque debera medirse la longitud efectiva de contexto.
- Prototipado offline en entornos sin conectividad: la cuantizacion de 4 bits y la ejecucion nativa en Apple silicon permiten trabajar sin enviar datos a servicios externos, util en entornos con requisitos de privacidad.
- Comparacion de calidad de cuantizaciones: el autor publica una curva KL frente a tamano de checkpoint, lo que permite usarlo como referencia al evaluar otras cuantizaciones del mismo modelo base.
- Servir como modelo borrador o verificar flujos de decodificacion especulativa propia: el directorio `speculator/` permite estudiar la construccion de arboles de tokens candidatos con Weaver y DFlash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta evaluaciones internas de divergencia KL y la comparacion cualitativa con la variante UD-Q4_K_XL en GGUF de Unsloth, sin cifras numericas en la ficha.

## Requisitos de hardware

- Inferencia soportada actualmente solo en Apple silicon, segun la model card. No se documenta soporte para CUDA ni otro hardware.
- VRAM o memoria unificada estimada: no disponible de forma explicita. El repositorio ocupa 84,1 GB, cifra que incluye pesos, artefactos del cuantizador y el directorio `speculator/`; el autor no desglosa el tamano exacto de los pesos cargados en memoria.
- GPUs recomendadas (A100, H100, RTX 4090): no disponibles; no hay backend compatible documentado para estas tarjetas.
- GPU de consumo: no aplica; el objetivo declarado es Apple silicon.
- Opciones de despliegue: libreria uzu, CLI `mirai` instalable con Homebrew, y compilacion desde el repositorio https://github.com/trymirai/uzu. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; se menciona decodificacion especulativa como mecanismo de aceleracion, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trymirai/Muse-Glimmer-30B-M | 14.586.078.208 segun Hub (etiqueta 30B) | 4 bits asimetrica, grupo 64 | no disponible | Apache 2.0 | Hugging Face, inferencia solo Apple silicon |
| unsloth/Muse-Glimmer-30B-GGUF (UD-Q4_K_XL) | mismo modelo base | GGUF Q4_K_XL | no disponible | Apache 2.0 (heredada) | Hugging Face; compatible con stack GGUF |
| meta-models/Muse-Glimmer-30B | modelo base sin cuantizar | pesos originales | no disponible | Apache 2.0 | Hugging Face |

Segun el autor, la calidad medida en KL de Muse-Glimmer-30B-M es comparable a la de la variante UD-Q4_K_XL de Unsloth. La diferencia principal es el ecosistema: el checkpoint de trymirai depende de uzu y de Apple silicon, mientras que la variante GGUF encaja en el ecosistema llama.cpp. No se dispone de cifras de benchmarks para hacer una comparacion cuantitativa.

## Limitaciones y advertencias

- Soporte de hardware muy restringido: solo Apple silicon; no hay backend CUDA documentado, lo que impide desplegarlo en servidores con GPU NVIDIA sin trabajo adicional.
- Dependencia de una libreria poco extendida (uzu) y de un CLI propio; no es compatible con los runners habituales (llama.cpp, vLLM, Ollama, TGI).
- Discrepancia entre la etiqueta nominal de 30B y los 14.586.078.208 parametros registrados en el Hub; conviene verificar los requisitos reales de memoria antes de aprovisionar hardware.
- Los tags del repositorio mezclan 4 bits y 8 bits, mientras que la model card describe unicamente cuantizacion de 4 bits; hay ambiguedad sobre el contenido exacto de los artefactos.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser una cuantizacion de 4 bits, cabe esperar cierta degradacion respecto al modelo base, aunque el autor la situa proxima a un Q4_K_XL.
- Idiomas y contexto maximo no declarados; no se puede asumir un comportamiento multilingue sin evaluarlo.
- Licencia Apache 2.0 con enlace a la licencia del modelo base: conviene revisar esa licencia para confirmar condiciones de uso comercial y atribucion.
- Repositorio de 84,1 GB frente a 560 descargas: la descarga completa puede ser inviable en muchos entornos, y no se documenta una descarga selectiva de pesos.
- Los datos de evaluacion incluyen un 25 % de datos privados de chat, lo que dificulta reproducir las metricas internas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trymirai/Muse-Glimmer-30B-M
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Model card del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/main/README.md
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/main/LICENSE
- Repositorio de uzu: https://github.com/trymirai/uzu
- Guia para compilar desde codigo fuente: https://github.com/trymirai/uzu/blob/how-to/docs/how-to-run-uzu.md
- Blog de cuantizacion de Mirai: https://trymirai.com/blog/quantization
- Pagina del modelo en el sitio de Mirai: https://trymirai.com/local-models/meta-muse-glimmer-30b-mirai-mirai-m-4
- Cuantizacion GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-30B-GGUF/blob/main/Muse-Glimmer-30B-UD-Q4_K_XL.gguf
