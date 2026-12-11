# Philiaxis/Himel3-E4B-Uncensored

## Resumen

Himel3-E4B-Uncensored es un ajuste fino (finetune) del modelo google/gemma-4-E4B-it, desarrollado por el usuario Philiaxis y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de una variante "uncensored", es decir, un modelo al que se le han relajado total o parcialmente las restricciones de alineamiento y rechazo de contenido del modelo base, orientado a generacion de texto conversacional sin las capas habituales de moderacion. El modelo declara soporte para japones (ja) e ingles (en).

El modelo cuenta con 7.941.100.874 parametros totales segun los pesos en safetensors, lo que lo situa en la franja de los 8B. Deriva de la familia Gemma 4 de Google (arquitectura transformer, variante E4B-it) y se distribuye en formato MLX con precision bf16, lo que lo hace especialmente adecuado para inferencia en hardware Apple Silicon mediante el framework MLX. El repositorio ocupa 15,9 GB.

Es relevante ahora por dos motivos: por un lado, la aparicion de la familia Gemma 4 como base abierta de Google y, por otro, la practica extendida de publicar variantes sin censura para investigacion sobre alineamiento, evaluacion de sesgos y experimentacion con modelos conversacionales. No obstante, la informacion publicada es muy escasa (2 descargas, 0 likes, sin model card detallada ni benchmarks), y el acceso esta restringido: requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B-it) |
| Parametros totales | 7.941.100.874 (~7,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint google/gemma-4-E4B-it, por lo que hereda la arquitectura transformer de la familia Gemma 4 en su variante E4B. Los pesos se distribuyen en formato MLX con precision bf16, lo que indica que el autor preparo el modelo especificamente para el ecosistema MLX de Apple (Apple Silicon), y no para CUDA. El repositorio incluye plantilla de chat (chat-template), lo que sugiere que el ajuste se realizo sobre el formato conversacional del modelo base.

No se dispone de informacion sobre el dataset de ajuste fino, el numero de tokens utilizados, la composicion de los datos ni si se emplearon tecnicas de RLHF, DPO o similares. Tampoco se documenta la metodologia concreta de "uncensoring" (si fue mediante ablacion de direcciones de rechazo, finetune supervisado con datos sin moderar, o ambas). Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Gemma 4 E4B-it.
- Razonamiento y respuesta a instrucciones en japones e ingles.
- Soporte de plantilla de chat para conversaciones estructuradas.
- Comportamiento "uncensored": se espera una menor tasa de rechazos ante peticiones que el modelo base rechazaria, si bien no hay documentacion que cuantifique este extremo.
- Capacidades de codigo y matematicas: no verificadas en la informacion disponible, aunque plausibles por herencia del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como varia la tasa de rechazo y el comportamiento ante prompts sensibles respecto al modelo base Gemma 4 E4B-it, sirviendo como caso de control en experimentos de red teaming.
- Evaluacion de sesgos y toxicidad: al ser una variante sin censura, es util para medir la prevalencia de contenido sesgado o toxico en modelos no alineados y comparar con la version oficial.
- Desarrollo y prototipado en Apple Silicon: gracias al formato MLX y bf16, se puede cargar y ejecutar en Macs con chip M-series mediante el framework MLX, ideal para pruebas locales de pipelines conversacionales sin GPU dedicada.
- Generacion creativa de ficcion y narrativa: el modelo puede emplearse para escritura de relatos con tematicas adultas o controvertidas que el modelo base rechazaria, en entornos controlados y con supervision humana.
- Experimentos de destilacion y merging: al ser un finetune de Gemma 4 E4B, puede servir como componente en tecnicas de model merging o como profesor/estudiante en experimentos de destilacion.
- Traduccion y conversacion japones-ingles: el modelo declara soporte para ambos idiomas, por lo que puede usarse en tareas de traduccion informal o asistencia conversacional bilingue, siempre con validacion humana.
- Benchmarking de robustez: comparar su rendimiento en tareas estandar frente al modelo base para cuantificar la perdida de capacidades tras el proceso de uncensoring.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB para los pesos (7,9B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 18-20 GB de memoria unificada o VRAM.
- GPU recomendadas: no se documentan; al estar en formato MLX, el destino principal es Apple Silicon (M1/M2/M3/M4 con 16 GB o mas de memoria unificada). Para CUDA seria necesario convertir los pesos a otro formato (por ejemplo, GGUF o safetensors estandar), lo cual no esta documentado.
- Cabe en GPU de consumo: si se convierte a cuantizacion de 4 bits, cabria en GPUs con 6-8 GB de VRAM (RTX 3060, RTX 4060), aunque dicha conversion no se distribuye oficialmente.
- Opciones de despliegue: MLX (libreria nativa del repo), y potencialmente llama.cpp/Ollama/vLLM tras conversion manual de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Philiaxis/Himel3-E4B-Uncensored | ~7,9B | no disponible | Apache 2.0 | MLX safetensors (bf16) | Finetune uncensored de Gemma 4 E4B-it, acceso restringido |
| google/gemma-4-E4B-it | no disponible | no disponible | Gemma license (uso condicionado) | safetensors | Modelo base oficial, alineado y con moderacion |
| Otras variantes uncensored de la familia Gemma | no disponible | no disponible | variable | variable | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Ausencia de documentacion: no hay model card detallada, ni datos de entrenamiento, ni benchmarks; esto impide evaluar su calidad de forma rigurosa.
- Riesgo elevado de contenido nocivo: al ser una variante uncensored, puede generar contenido violento, sexual, ilegal o danino sin las salvaguardas del modelo base; no es apto para produccion orientada al publico general sin filtros adicionales.
- Riesgo de alucinacion: no cuantificado, pero inherente a modelos de ~8B; el proceso de uncensoring puede agravar la generacion de afirmaciones no veraces.
- Sesgos conocidos: no documentados; se heredan los del modelo base Gemma 4, mas los introducidos por el dataset de ajuste (desconocido).
- Limitaciones de idioma: solo se declaran japones e ingles; el rendimiento en castellano no esta garantizado.
- Licencia: Apache 2.0 en el repositorio, pero conviene verificar la compatibilidad con la licencia del modelo base Gemma 4 de Google, que puede imponer condiciones adicionales de uso.
- Formato MLX: no es directamente compatible con stacks CUDA habituales (vLLM, TGI); requiere conversion para despliegue en GPU NVIDIA.
- Escasa adopcion: 2 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Philiaxis/Himel3-E4B-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Framework MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
