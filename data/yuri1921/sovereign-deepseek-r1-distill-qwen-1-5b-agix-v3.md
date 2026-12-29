# yuri1921/Sovereign-DeepSeek-R1-Distill-Qwen-1.5B-AGIX-v3

## Resumen
Sovereign-DeepSeek-R1-Distill-Qwen-1.5B-AGIX-v3 es un contenedor de un solo archivo en formato AGIX v3 creado por el usuario yuri1921 a partir del modelo destilado DeepSeek-R1-Distill-Qwen-1.5B de DeepSeek, en su version GGUF Q4_K_M empaquetada previamente por bartowski. No se ha entrenado ni modificado ningun peso: el contenedor es una envoltura propietaria que anida el GGUF original en el bloque 1 y deja los bloques 2 y 3 vacios.

El modelo subyacente es un transformer denso de 1.500 millones de parametros derivado de la familia Qwen2.5 y destilado a partir de DeepSeek-R1, por lo que hereda la capacidad de generar razonamiento en cadena explícito mediante etiquetas think y respuesta posterior. Su tamano reducido permite ejecucion en dispositivo (on-device) en moviles Android a traves de llama.rn, que es el caso de uso declarado en la model card.

Es relevante para desarrolladores que busquen un modelo de razonamiento ligero empaquetado en un formato contenedor reproducible para su distribucion en aplicaciones, con verificacion de integridad por SHA-256 y licencia MIT compatible con uso comercial sobre pesos derivados de Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (destilacion de DeepSeek-R1 sobre Qwen2.5-1.5B) |
| Parametros totales | 1,5 mil millones (según modelo base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Q4_K_M (GGUF) incrustado en el bloque 1 del contenedor AGIX v3 |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | MIT (contenedor) + MIT y Apache-2.0 (modelo base) |
| Formato de pesos | AGIX v3 (magic AGIX, version 3, pagina 4096 bytes); encapsula un GGUF v3 Q4_K_M sin modificar |
| Tamano del archivo | 1.117.327.360 bytes (~1,04 GiB) |
| SHA-256 del contenedor | 13b42864fd3f442a13ad07f51d217d972c8f77f7757fe6099cf3ba45e56bd054 |
| SHA-256 del GGUF de origen | 1741e5b2d062b07acf048bf0d2c514dadf2a48f94e2b4aa0cfe069af3838ee2f |
| Nombre de cabecera AGIX | Sovereign-DeepSeek-R1-Distill-Qwen-1.5B-v3 |
| Repo en HF | yuri1921/Sovereign-DeepSeek-R1-Distill-Qwen-1.5B-AGIX-v3 |

## Arquitectura y entrenamiento
El repositorio no entrena ni afina ningun peso. Es un proceso de empaquetado: toma el archivo `DeepSeek-R1-Distill-Qwen-1.5B-Q4_K_M.gguf` del repositorio `bartowski/DeepSeek-R1-Distill-Qwen-1.5B-GGUF` (1.117.320.800 bytes) y lo coloca byte a byte en el bloque 1 del contenedor AGIX v3 a partir del offset 4096. Los bloques 2 y 3 se declaran vacios con tamano 0 y no contienen reservas plasticas, registros de hipocampo ni datos de modo trading, segun la model card.

El modelo de origen es un transformer denso de la gama Qwen2.5 afinado por destilacion sobre salidas de razonamiento de DeepSeek-R1. La cuantizacion Q4_K_M es una cuantizacion de 4 bits con mezcla de precisiones de llama.cpp, lo que reduce el tamano del archivo a algo mas de 1 GB. El contenedor AGIX v3 usa una pagina de 4096 bytes y una cabecera con magic `AGIX` y version 3; la aplicacion Android Nexus Architect extrae el bloque 1 en el dispositivo y lo ejecuta con llama.rn.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas propias de este repositorio (no hay ninguna: el contenedor reproduce el GGUF sin modificarlo). Tampoco se documenta decodificacion especulativa, attention lineal ni mecanismos equivalentes.

## Capacidades
- Generacion de texto autoregresiva en castellano e ingles (idiomas inferidos del modelo base; no confirmados en la model card del contenedor).
- Razonamiento en cadena explicito: el modelo base genera un bloque de pensamiento delimitado por etiquetas think antes de la respuesta final.
- Trazado matematico basico y problemas de aritmetica de nivel escolar, derivado de la destilacion de DeepSeek-R1.
- Generacion de codigo en lenguajes populares, a nivel basico.
- Resumen y reescritura de texto corto.
- Ejecucion en dispositivo (on-device) mediante llama.rn en Android.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni multimodalidad en el contenedor.
- No se documenta capacidad multilingue extendida ni context window ampliado por encima del modelo base.

## Casos de uso
- Asistente de razonamiento en aplicacion Android: el contenedor se copia en el bundle de la app, se extrae el bloque 1 (GGUF Q4_K_M de ~1 GB) y se carga con llama.rn para ofrecer respuestas razonadas previas mediante etiquetas think sin enviar datos a la nube.
- Chat offline para entornos sin conectividad: en escenarios de campo, aviacion o zonas rurales, el modelo se ejecuta localmente en un movil con 6-8 GB de RAM y responde a consultas de texto corto.
- Educacion: tutor basico de matematicas que muestra el razonamiento paso a paso mediante las etiquetas think, util para explicar a estudiantes por que se llega a una solucion.
- Prototipos de razonamiento estructurado: validacion de pipelines que requieren un modelo que exponga el cadena de pensamiento antes de la respuesta final, con bajo coste de despliegue.
- Generacion de codigo auxiliar en IDE movil o en dispositivos de bajo consumo, para autocompletado de fragmentos y explicaciones breves.
- Distribucion verificable de modelos: al incluir SHA-256 del contenedor y del GGUF base, el repositorio sirve como ejemplo de empaquetado reproducible para aplicaciones que necesitan integridad de pesos en produccion.
- Evaluacion de formato AGIX v3: desarrolladores que desean probar el contenedor como unidad de distribucion frente a alternativas como GGUF suelto o safetensors.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no hay datos publicados en la model card; por el tamano del GGUF Q4_K_M (~1,04 GiB) y la arquitectura densa de 1,5B, se espera un uso de memoria en el rango de 1-2 GB incluyendo la KV cache para contextos cortos.
- GPU recomendadas: no hay recomendaciones publicadas; el caso de uso declarado es ejecucion en dispositivo Android mediante llama.rn, no en GPU de servidor.
- Encaje en GPU consumer: no documentado; por tamano de pesos resultaria viable en GPUs consumer con al menos 4 GB de VRAM, aunque la model card no lo confirma.
- Opciones de despliegue: llama.rn (Android, segun la model card); el bloque 1 es un GGUF Q4_K_M, por lo que tecnicamente es compatible con llama.cpp, Ollama y otros runtimes basados en llama.cpp tras extraer el bloque, aunque el autor no lo documenta explicitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sovereign-DeepSeek-R1-Distill-Qwen-1.5B-AGIX-v3 | 1,5B | No disponible | MIT (contenedor) + MIT/Apache-2.0 (base) | HF: yuri1921, 0 descargas | Contenedor AGIX v3 con GGUF Q4_K_M incrustado |
| bartowski/DeepSeek-R1-Distill-Qwen-1.5B-GGUF | 1,5B | No disponible | MIT/Apache-2.0 | HF: bartowski | GGUF directo, sin contenedor, mismo bloque 1 |
| DeepSeek-R1-Distill-Qwen-1.5B (original) | 1,5B | No disponible | MIT | HF oficial de DeepSeek | Pesos safetensors originales del autor |

La diferencia del repositorio frente al GGUF de bartowski es unicamente el encapsulado AGIX v3 con cabecera y estructura de bloques. El rendimiento del modelo es el mismo al ser el bloque 1 byte a byte identico.

## Limitaciones y advertencias
- Es un contenedor y no un modelo afinado: cualquier limitacion del DeepSeek-R1-Distill-Qwen-1.5B (alucinaciones, errores de razonamiento en tareas largas, contexto limitado) se traslada sin cambios.
- El modelo no ha sido entrenado ni ajustado por yuri1921; la model card del autor no documenta evaluaciones, sesgos ni tasas de alucinacion.
- El formato AGIX v3 es propietario del autor (yuri1921) y no es un estandar de la industria; solo se ha validado en la app Nexus Architect.
- El repositorio no documenta el contexto efectivo, los idiomas soportados ni parametros de generacion recomendados; hay que consultarlos en el modelo base.
- El bloque 1 del contenedor es un GGUF Q4_K_M, por lo que la calidad es inferior a la de los pesos originales en fp16/bf16 del modelo base.
- En produccion conviene verificar el SHA-256 del contenedor y, tras extraer el bloque 1, el SHA-256 del GGUF (1741e5b2d062b07acf048bf0d2c514dadf2a48f94e2b4aa0cfe069af3838ee2f) antes de cargar los pesos.
- La licencia MIT del contenedor y la doble licencia MIT + Apache-2.0 de los pesos base permiten uso comercial, siempre que se incluya el fichero NOTICE y las licencias en la redistribucion.

## Enlaces
- Hugging Face: https://huggingface.co/yuri1921/Sovereign-DeepSeek-R1-Distill-Qwen-1.5B-AGIX-v3
- Repositorio base GGUF: https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Modelo original DeepSeek-R1-Distill-Qwen-1.5B: no disponible como enlace en la informacion proporcionada.
- Paper, blog o demo: no disponibles en la informacion proporcionada.
