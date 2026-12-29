# Qtensor/gemma-4-e2b-it-qtensor

## Resumen

Gemma-4-e2b-it-qtensor es una version cuantizada en formato Qtensor del modelo Google Gemma 4 E2B instruido (google/gemma-4-E2B-it), distribuida por el usuario Qtensor en Hugging Face. El modelo base pertenece a la familia Gemma 4 de Google, concretamente la variante E2B con alrededor de 3.498 millones de parametros segun los metadatos del Hub, orientada a generacion de texto y tareas de razonamiento en entornos de recursos limitados.

La version anunciada por el repositorio se centra en compresion para edge AI mediante cuantizacion FP8 con kernel Triton y un tipo de modelo personalizado (qtensor_gemma4) que requiere codigo propio (custom_code) en transformers. El repositorio ocupa 10,4 GB en safetensors, lo que resulta llamativo frente a los ~3,5B de parametros y sugiere pesos almacenados a precision relativamente alta o multiples ficheros; no se detalla en la informacion disponible la descomposicion exacta.

Su relevancia radica en ofrecer el modelo Gemma 4 E2B en un formato optimizado para inferencia comprimida con kernels Triton, aunque el acceso esta restringido (gated) y la licencia es dual propietaria (qtensor-dual-license), lo que limita su uso directo en produccion sin evaluar las condiciones legales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida de la familia Gemma 4; no se detalla en la informacion disponible) |
| Parametros totales | 3.498.106.147 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (según tags; no se detalla si hay otras variantes) |
| Idiomas soportados | no disponible (tag en; no se enumeran idiomas oficiales) |
| Licencia | qtensor-dual-license (licencia personalizada, no estandar) |
| Formato de pesos | safetensors (con soporte custom_code, qtensor_gemma4) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Gemma 4 E2B instruido de Google. Los metadatos describen el uso de un tipo de modelo personalizado (qtensor_gemma4) y kernels Triton para ejecutar operaciones cuantizadas en FP8, lo que implica que la carga y la inferencia no funcionan con transformers estandar sin el codigo propietario del repositorio. El pipeline declarado es text-generation y la libreria transformers con custom_code.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF/DPO) ni innovaciones de atencion o decodificacion especulativa. La informacion disponible indica unicamente que el modelo base es google/gemma-4-E2B-it y que la cuantizacion se realiza en FP8 con backend Triton; no se especifica si la cuantizacion es solo de pesos o tambien de activaciones.

## Capacidades

- Generacion de texto y razonamiento, segun los tags reasoning y conversational del repositorio.
- Capacidad de conversacion multi-turno (tag conversational).
- Razonamiento con etiquetas think, segun indica el tag reasoning.
- Modelo instruido, orientado a seguir instrucciones en tareas de generacion de texto.
- No se documenta soporte explicito de tool calling, function calling, agentes o vision en la informacion disponible.
- Soporte multilingue: el unico idioma declarado en los tags es en (ingles); no hay informacion sobre otros idiomas.
- Capacidades de codigo y matematicas: no verificables con los datos proporcionados.

## Casos de uso

- Inferencia en dispositivos con memoria limitada: el formato FP8 y los ~3,5B de parametros permiten desplegar el modelo en GPU con 8-16 GB de VRAM siempre que se disponga del codigo custom qtensor_gemma4 y kernels Triton compatibles.
- Asistentes conversacionales en ingles: el tag conversational y su naturaleza instruida permiten usarlo en chatbot de soporte con conversaciones multi-turno, sujeto a la licencia dual.
- Prototipado de razonamiento en edge AI: el tag reasoning y las etiquetas think permiten experimentar con tecnicas de chain-of-thought en dispositivos locales.
- Entornos de investigacion con modelos comprimidos: util para comparar el efecto de la cuantizacion FP8 frente al modelo base google/gemma-4-E2B-it en tareas de generacion.
- Pipeline de transformadores con modelo personalizado: integrable en infraestructura que acepte custom_code en transformers y kernels Triton, para benchmarking interno.
- Evaluacion de licencias duales antes de adopcion empresarial: el modelo sirve como caso de estudio de modelos cuantizados con licencia no estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~3,5B de parametros en FP8 (1 byte por peso) el peso ocupa alrededor de 3,5 GB; el repo indica 10,4 GB, por lo que hay que prever al menos ese espacio en disco y una VRAM proporcional al fichero cargado en memoria (entre 4 y 10 GB segun el artefacto y la sobrecarga de activaciones).
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cabria en RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, L4, A10 y A100/H100.
- Cabe en consumer GPU: probablemente si en cualquier GPU con 8-16 GB de VRAM, pero la compatibilidad depende de los kernels Triton y del codigo custom.
- Opciones de despliegue: transformers con custom_code (requerido por el tipo qtensor_gemma4); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qtensor/gemma-4-e2b-it-qtensor | ~3,5B | no disponible | FP8 (qtensor) | qtensor-dual-license | gated |
| google/gemma-4-E2B-it (base) | ~3,5B (segun el cuantizado) | no disponible | pesos originales | licencia Gemma (base, segun Hugging Face) | gated |
| Otros cuantizados de Gemma 4 E2B (GGUF/AWQ) | ~3,5B | no disponible | GGUF/AWQ (segun variante) | licencia del modelo base | variable |

## Limitaciones y advertencias

- Licencia qtensor-dual-license: es una licencia personalizada no estandar; hay que revisar las condiciones para uso comercial, redistribucion y obras derivadas antes de produccion.
- Acceso gated: requiere aceptar condiciones en Hugging Face; no es de descarga abierta sin autenticacion.
- Dependencia de custom_code y kernels Triton: la inferencia exige ejecutar codigo del repositorio; puede haber incompatibilidades con versiones de transformers, CUDA o GPUs no compatibles con Triton.
- Repositorio de 10,4 GB frente a ~3,5B de parametros: el tamano es superior al esperado para FP8 puro, lo que puede impactar en memoria y almacenamiento.
- Idiomas: solo se declara ingles en los tags; no se garantiza rendimiento en castellano.
- Riesgo de alucinacion propio de modelos de este tamano y de la cuantizacion; no se publican evaluaciones.
- La existencia de etiquetas think implica que el modelo puede emitir razonamiento interno que consuma tokens de salida adicionales.
- Datos de contexto, entrenamiento y benchmarks ausentes: no hay forma de verificar calidad frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Qtensor/gemma-4-e2b-it-qtensor
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
