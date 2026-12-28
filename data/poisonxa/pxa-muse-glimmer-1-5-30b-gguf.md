# poisonxa/PXA-Muse-Glimmer-1.5-30B-GGUF

## Resumen

PXA-Muse-Glimmer-1.5-30B-GGUF es una cuantización en formato PXQN (propietario de PXA Labs) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, un modelo denso de 30.000 millones de parámetros con capacidad de procesamiento de imagen y texto. El repositorio lo publica el usuario poisonxa y ofrece tres variantes de cuantización (11,96 GB, 13,92 GB y 16,02 GB) más un adaptador de visión separado (mmproj, 2,06 GB) que debe cargarse junto al modelo para habilitar la entrada de imágenes.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 30B en GPUs de consumo y de generación anterior (GTX 1080 Ti de 11 GB, Tesla P100 y V100 de 16 GB) mediante el runtime PXA 6.0 o superior. No obstante, el formato PXQN no es compatible con llama.cpp, Ollama, vLLM ni otros motores estándar: requiere el software propietario de PXA Labs. El modelo base es Apache-2.0 y la cuantización conserva esa licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (sin mezcla de expertos); el autor indica que "no tiene expertos: los 30.000 millones de pesos trabajan en cada token" |
| Parametros totales | 27.854.794.240 (según metadatos del Hub, ~27,85B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 65.536 tokens según la variante y la GPU; 32.768 en la variante de 13,92 GB con 16 GB de VRAM; 8.192 en la de 11,96 GB sobre GTX 1080 Ti |
| Tipos de cuantizacion | PXQN (formato propietario de PXA): tres variantes (11,96 GB, 13,92 GB, 16,02 GB); mmproj en Q8_0; opcionalmente borrador INT4-Q4_K de Meta |
| Idiomas soportados | No disponible (la model card menciona pruebas en ocho idiomas, sin listarlos) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF con cuantización PXQN (no compatible con llama.cpp estándar); mmproj GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer denso de Meta con unos 27,85B parámetros, sin arquitectura de mezcla de expertos (MoE). El autor de la cuantización señala explícitamente que todos los pesos participan en cada token, lo que lo hace más lento que un MoE de tamaño equivalente como Qwen4 35B-A3B. El modelo incorpora un modo de razonamiento previo a la respuesta (etiquetas think) y capacidad multimodal de entrada imagen-texto mediante un adaptador de visión independiente (mmproj).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización PXQN se limita a convertir los pesos sin modificar el modelo; el adaptador de visión es el archivo Q8_0 de ggml-org/Muse-Glimmer-1.5-30B-GGUF sin cambios. El autor reporta métricas de fidelidad frente al original en 8 bits: divergencia KL de 0,019 (16,02 GB), 0,053 (13,92 GB) y 0,098 (11,96 GB), con coincidencia de siguiente token del 94,6 %, 91,0 % y 88,5 % respectivamente, medidas sobre 20 textos escritos por personas.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 65.536 tokens según variante y GPU).
- Procesamiento de imágenes (image-text-to-text) mediante el adaptador mmproj; sin él, el modelo solo procesa texto.
- Modo de razonamiento previo a la respuesta (etiquetas think); PXA limita el pensamiento a 2.000 tokens para reservar espacio a la respuesta.
- Generación de código, según las pruebas del autor (tareas de código con y sin borrador especulativo).
- Soporte de herramientas (tools) y salida en JSON, verificado en las pruebas de PXA 6.0.0.
- Capacidades multilingües: la model card indica pruebas en ocho idiomas, aunque no especifica cuáles.
- Conversaciones concurrentes: el autor reporta pruebas con cuatro chats simultáneos.
- Decodificación especulativa opcional mediante el archivo borrador dflash de Meta (INT4-Q4_K, 1,88 GB), que acelera la generación manteniendo la salida del modelo.

## Casos de uso

- Asistente multimodal en GPU de generación anterior: desplegar un modelo de 30B con visión en una Tesla P100 o V100 de 16 GB usando la variante de 13,92 GB más el mmproj, con contexto de hasta 65.536 tokens en P100. Adecuado cuando no hay presupuesto para A100/H100 pero se necesita capacidad multimodal.
- Atención al cliente con contexto largo: gestionar conversaciones multi-turno de hasta 32.768–65.536 tokens según la variante, lo que permite mantener historiales extensos sin truncar.
- Generación de código asistida en local: el modelo soporta herramientas y JSON, y con el archivo borrador de Meta el autor reporta 99 tokens/s en V100 frente a 47 sin borrador, lo que lo hace viable para autocompletado interactivo.
- Procesamiento de documentos con imágenes: descripción y preguntas sobre capturas, diagramas o documentos escaneados usando el mmproj; el autor reporta 34 s para describir una imagen y 19 s para una segunda pregunta en P100.
- Extracción estructurada de datos: generación de JSON validado para pipelines de integración, aprovechando el soporte de herramientas verificado por el autor.
- Razonamiento con modo think en tareas de análisis: el modelo reflexiona antes de responder, útil para problemas que requieren pasos intermedios, con la advertencia de que puede entrar en bucles de pensamiento.
- Despliegue en estaciones de trabajo sin GPU de datacenter: la variante de 11,96 GB cabe en una GTX 1080 Ti de 11 GB (quedan 142 MiB libres) con contexto de 8.192 tokens, para prototipos y uso personal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona métricas propias de fidelidad y velocidad:

| Metrica | 11,96 GB | 13,92 GB | 16,02 GB |
|---|---|---|---|
| Divergencia KL frente al original 8-bit | 0,098 | 0,053 | 0,019 |
| Coincidencia de siguiente token | 88,5 % | 91,0 % | 94,6 % |

Velocidad con PXA 6.0.0 en Linux, sin borrador (tokens/s):

| GPU | Archivo | Escritura | Lectura |
|---|---|---|---|
| GTX 1080 Ti 11 GB | 11,96 GB | 24,6 | 138 |
| Tesla P100 16 GB | 11,96 GB | 33,6 | 243 |
| Tesla P100 16 GB | 13,92 GB | 29,7 | 248 |
| Tesla P100 16 GB | 16,02 GB | 26,7 | 255 |

Con el borrador dflash de Meta (archivo de 11,96 GB): 68 tokens/s en V100 con textos cotidianos y 99 tokens/s en código, frente a 47 sin borrador; en P100, 38 tokens/s con textos cotidianos y 41–52 en código.

## Requisitos de hardware

- VRAM estimada: 11,96 GB (GTX 1080 Ti de 11 GB, con 142 MiB libres), 13,92 GB o 16,02 GB para GPUs de 16 GB (P100, V100). El adaptador de visión añade 2,06 GB y el borrador especulativo unos 1,7 GB adicionales.
- GPU recomendadas: Tesla P100 y V100 de 16 GB (soportadas y verificadas por el autor); GTX 1080 Ti de 11 GB. No se mencionan A100, H100 ni RTX 4090 en la información disponible.
- Memoria del sistema: unos 5 GB de RAM en PC para la variante de 13,92 GB y unos 4 GB para la de 11,96 GB.
- Opciones de despliegue: exclusivamente PXA 6.0 o superior (github.com/poisonxa16/pxa); PXA 5.1.0 y anteriores no reconocen el modelo. No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: ver tabla de benchmarks. La carga del mmproj tarda 25 s en P100 y 13 s en V100 para una imagen de prueba; la descripción de imagen, 34 s en P100 (13,92 GB) y 54 s en GTX 1080 Ti (11,96 GB).
- Nota: el borrador especulativo requiere conexión a internet en el primer arranque, porque la configuración se obtiene de un servidor del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| PXA-Muse-Glimmer-1.5-30B-GGUF | ~27,85B denso | Hasta 65.536 (según variante) | PXQN / PXA 6.0+ | Apache-2.0 | Multimodal; solo runtime propietario |
| Muse-Glimmer-1.5-30B (original Meta) | ~27,85B denso | No disponible | Pesos originales | Apache-2.0 | Requiere hardware de mayor VRAM |
| ggml-org/Muse-Glimmer-1.5-30B-GGUF | ~27,85B denso | No disponible | GGUF estándar | Apache-2.0 | Compatible con llama.cpp; el mmproj de este repo procede de ahí |
| Qwen4 35B-A3B (citado por el autor) | 35B MoE (A3B) | No disponible | No disponible | No disponible | Más rápido por ser MoE; el autor lo usa como referencia de velocidad |

## Limitaciones y advertencias

- Dependencia de software propietario: los archivos PXQN solo se abren con PXA 6.0 o superior; otros programas no los reconocen. PXA 5.1.0 y anteriores no soportan este modelo.
- Bucles de razonamiento: el modelo piensa antes de responder y ocasionalmente entra en círculos, más frecuentemente con la variante de 11,96 GB (3 de unas 60 respuestas en las pruebas del autor, aunque las respuestas finales fueron correctas). PXA corta el pensamiento a los 2.000 tokens.
- La variante de 16,02 GB presentó un caso de razonamiento circular en las pruebas del autor sobre P100.
- El borrador especulativo requiere conexión a internet en el arranque para obtener su configuración de un servidor externo.
- Con el mmproj cargado, el procesamiento de imágenes es lento en GPUs antiguas (25–54 s por imagen).
- La variante de 13,92 GB en GPU de 16 GB no permite contexto de 65.536 junto con el borrador: a esa longitud PXA arranca sin él.
- No se dispone de información sobre sesgos, idiomas exactos soportados ni riesgos de alucinación específicos del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero la dependencia del runtime PXA puede condicionar el despliegue en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/poisonxa/PXA-Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime PXA: https://github.com/poisonxa16/pxa
- GGUF de ggml-org (origen del mmproj): https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Borrador especulativo de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/blob/main/dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf
