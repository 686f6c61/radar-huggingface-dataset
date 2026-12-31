# wsjwong/Xing4.1-Flash-IQ3_XXS-GGUF

## Resumen

Xing4.1-Flash-IQ3_XXS-GGUF es una conversion a GGUF del modelo Xing4.1-Flash, desarrollado por XingChen-AGI, publicada por el usuario wsjwong en Hugging Face. Se trata de una cuantizacion experimental de un modelo de mezcla de expertos (MoE) de gran tamano —279.460.924.928 parametros segun los metadatos del Hub— destinada a ejecutar el modelo completo en una configuracion de consumo con una RTX 5090 de 32 GB de VRAM y 96 GB de RAM de sistema.

La cuantizacion aplica IQ3_XXS a los expertos enrutados y Q8_0 al resto de matrices grandes, partiendo directamente de los pesos BF16 del modelo original, y omite el bloque opcional de prediccion multi-token. El repositorio contiene 45 archivos GGUF que suman 113,15 GB y debe mantenerse unido para su carga.

Es relevante para desarrolladores e investigadores que quieran evaluar modelos MoE de escala grande en hardware local sin infraestructura de datacenter, aunque con la advertencia de que se trata de una conversion no oficial, con perdida de calidad y que requiere un fork parcheado del runtime Abyss (el parche IndexShare) para leer los indices de atencion compartidos del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer con indices de atencion compartidos (IndexShare); 45 capas |
| Parametros totales | 279.460.924.928 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el benchmark usa 4.096 tokens) |
| Tipos de cuantizacion | IQ3_XXS (expertos enrutados) y Q8_0 (resto de matrices grandes), obtenidas desde BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (45 archivos, 113,15 GB en total) |

## Arquitectura y entrenamiento

El modelo base Xing4.1-Flash es una arquitectura MoE con 45 capas e indices de atencion compartidos que el runtime original no podia interpretar sin modificaciones: el autor del fork proporciona un parche (IndexShare) para Abyss. La cuantizacion se realizo desde los pesos BF16, dejando los expertos enrutados en IQ3_XXS y las demas matrices grandes en Q8_0. No se incluye el bloque opcional de prediccion multi-token.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se detalla la innovacion tecnica del modelo base mas alla de la mencionada comparticion de indices de atencion; no se indica el numero de expertos ni cuantos se activan por token.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation), segun los metadatos del modelo.
- Soporte multilingue limitado a ingles y chino (en, zh).
- Capacidad de razonamiento no documentada en la informacion disponible; el benchmark se ejecuto con el modo de razonamiento desactivado ("thinking off"), lo que implica que el modelo base dispone de un modo think opcional.
- Uso de tool calling, function calling, agentes, vision, audio o capacidades de codigo: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion local de modelos MoE de gran escala: permite probar en una unica estacion de trabajo (RTX 5090 de 32 GB + 96 GB de RAM) un modelo de 279.000 millones de parametros, util para laboratorios de investigacion que quieran medir comportamiento antes de invertir en infraestructura mayor.
- Prototipado de asistentes conversacionales en ingles o chino: la generacion de texto es la capacidad documentada; con 26,67 tokens/s a 2.601 tokens de entrada, es adecuado para pruebas interactivas y no para produccion de alto throughput.
- Comparacion de tecnicas de cuantizacion: el repositorio incluye notas sobre comprobaciones de calidad frente a BF16, lo que sirve como material para estudiar el impacto de IQ3_XXS en modelos MoE grandes.
- Experimentos de inferencia con contextos de hasta 4.096 tokens: el benchmark documenta TTFB de 7,962 s a 2.601 tokens de entrada, suficiente para tareas de analisis de documentos moderados en entornos de prueba.
- Desarrollo de runtimes alternativos: el modelo obliga a usar un fork de Abyss con parche IndexShare, por lo que es un caso de estudio para quien trabaja en lectores GGUF o soporte de arquitecturas MoE con indices compartidos.
- Validacion de despliegues en memoria mixta GPU+CPU: la carga con reparto entre VRAM y RAM del sistema y los 29,93 s de tiempo de carga sirven para planificar configuraciones de despliegue en equipos consumer de gama alta.

## Benchmarks y rendimiento

La model card publica una medicion de inferencia (Ryzen 7 9800X3D, 96 GB DDR5, RTX 5090 a 400 W, contexto de 4.096 tokens, decodificacion greedy, thinking off, sin reutilizacion de prompt, medianas de tres respuestas de 256 tokens):

| Tokens de entrada | Time to first token | Velocidad de decodificacion |
|---|---:|---:|
| 33 | 0,477 s | 27,75 tokens/s |
| 2.601 | 7,962 s | 26,67 tokens/s |

Tiempo de carga: 29,93 s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 113,15 GB para los 45 archivos GGUF; la carga exige mantenerlos todos juntos.
- VRAM: el autor ejecuto las 45 capas con una RTX 5090 de 32 GB de VRAM y 96 GB de RAM de sistema; se indica que el encaje fue ajustado incluso con 89 GiB de memoria de sistema disponibles antes de la carga.
- GPU recomendadas: RTX 5090 de 32 GB es la unica configuracion verificada. No hay datos para otras GPU.
- Uso en GPU consumer: si, en el caso medido con RTX 5090 y 96 GB de RAM.
- Opciones de despliegue: Abyss en el commit ac4da5e con el parche IndexShare proporcionado por el autor. No se ha probado llama.cpp ni Ollama.
- Latencia y throughput: 7,962 s de TTFT y 26,67 tokens/s a 2.601 tokens de entrada; 0,477 s de TTFT y 27,75 tokens/s a 33 tokens de entrada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card no referencia modelos de la misma escala ni la ficha del modelo base incluye metricas comparativas.

| Criterio | Xing4.1-Flash IQ3_XXS (GGUF) | Alternativas |
|---|---|---|
| Parametros totales | 279.460.924.928 | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento | 26,67 tokens/s en RTX 5090 | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Disponibilidad | GGUF de terceros, experimental | no disponible |

## Limitaciones y advertencias

- Conversion no oficial y experimental del modelo base, no una publicacion oficial de XingChen-AGI.
- La cuantizacion es con perdida; el autor remite a sus notas de calidad y sus limites, sin garantizar equivalencia con BF16.
- Se omite el bloque opcional de prediccion multi-token, por lo que no se reproduce la decodificacion especulativa del modelo original.
- Requiere un fork especifico de Abyss (commit ac4da5e) y un parche IndexShare; el Abyss sin modificar no lee los indices de atencion compartidos de Flash.
- Compatibilidad con llama.cpp, Ollama y otros runtimes no verificada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas: solo ingles y chino; no hay soporte documentado de castellano.
- Capacidad de contexto maxima no documentada; el unico uso verificado es con 4.096 tokens.
- Licencia Apache 2.0 en la conversion, atribuida al modelo original; el parche de Abyss es MIT. Revisar el archivo NOTICE para atribuciones y cambios.
- Despliegue exigente en memoria: 113,15 GB de disco y una configuracion muy ajustada en 32 GB de VRAM + 96 GB de RAM.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin comunidad que valide el funcionamiento.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/wsjwong/Xing4.1-Flash-IQ3_XXS-GGUF
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.1-Flash
- Guia de instalacion en Linux: https://huggingface.co/wsjwong/Xing4.1-Flash-IQ3_XXS-GGUF/blob/main/USAGE.md
- Notas de cuantizacion y comparaciones con BF16: https://huggingface.co/wsjwong/Xing4.1-Flash-IQ3_XXS-GGUF/blob/main/NOTES.md
- Parche IndexShare para Abyss: https://huggingface.co/wsjwong/Xing4.1-Flash-IQ3_XXS-GGUF/blob/main/abyss-indexshare.patch
- Runtime Abyss (commit ac4da5e): https://github.com/zephel01/Abyss/tree/ac4da5e3d79bad90bc9df087b87815d3a6a50572
- Licencia Apache 2.0: https://huggingface.co/wsjwong/Xing4.1-Flash-IQ3_XXS-GGUF/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/wsjwong/Xing4.1-Flash-IQ3_XXS-GGUF/blob/main/NOTICE
- Licencia MIT del parche: https://huggingface.co/wsjwong/Xing4.1-Flash-IQ3_XXS-GGUF/blob/main/abyss-LICENSE.txt
