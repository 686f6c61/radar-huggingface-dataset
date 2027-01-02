# Xylolabs/kanana-2-o-1.3b-Uncensored-MLX-6bit

## Resumen

Kanana-2-o-1.3b-Uncensored-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo base kakaocorp/kanana-2-o-1.3b, publicada por Xylolabs. El modelo original lo desarrolla Kakao Corp y esta etiquetado con el identificador de arquitectura step3p5, con 1.300 millones de parametros y soporte para coreano e ingles. Esta variante anade el calificativo "Uncensored" y se distribuye en formato MLX, lo que la orienta a ejecucion local en hardware Apple Silicon.

El problema que resuelve es disponer de una version cuantizada y con pesos listos para MLX de un modelo conversacional pequeno, reduciendo el peso del repositorio a 1,3 GB. Es relevante ahora porque permite desplegar generacion de texto en equipos con memoria unificada limitada sin depender de infraestructura GPU dedicada. El acceso al repositorio esta restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.

La licencia declarada es kanana-open-license, con restricciones que deben revisarse antes de cualquier uso comercial. No se dispone de informacion detallada sobre datos de entrenamiento, benchmarks publicados ni hiperparametros de cuantizacion en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | step3p5 (etiqueta del modelo; no se detalla la arquitectura interna) |
| Parametros totales | 1.3b segun el nombre del modelo (recuento sin verificar en la ficha; no se infiere tamano de pesos ni VRAM) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX), cuantizacion de la variante publicada |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | kanana-open-license (etiquetada como "other") |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La informacion disponible solo identifica la arquitectura mediante la etiqueta step3p5 y confirma que el modelo base es kakaocorp/kanana-2-o-1.3b, de Kakao Corp. No se proporcionan detalles sobre el tipo de transformer, si es denso o MoE, la dimension de las capas, el mecanismo de atencion ni la ventana de contexto efectiva.

Tampoco se dispone de datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset, proporciones de coreano e ingles), ni sobre si hubo RLHF, DPO u otras fases de alineamiento. La cuantizacion a 6 bits en MLX es el unicamente proceso documentado de esta variante, y corresponde a Xylolabs, no al modelo original. Cualquier detalle adicional sobre entrenamiento o innovaciones tecnicas debe consultarse en la ficha del modelo base.

## Capacidades

- Generacion de texto en coreano e ingles.
- Uso conversacional: la ficha incluye etiquetas de "conversational" y "text-generation".
- Razonamiento general y generacion de codigo: no verificable con la informacion disponible; no hay benchmarks ni descripcion de capacidades.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ko y en segun los metadatos.
- Capacidades especiales como vision o audio: no disponible.
- Variante "Uncensored": sugiere un ajuste para reducir rechazos de contenido en la generacion, aunque no se documenta el procedimiento.

## Casos de uso

- Asistente conversacional local en Mac: el formato MLX permite ejecutar el modelo en Apple Silicon con un repositorio de 1,3 GB, adecuado para prototipos personales y aplicaciones de escritorio.
- Generacion de texto en coreano: al estar entrenado para ko e en, puede utilizarse como base para tareas de redaccion o autocompletado en coreano donde no se requiere contexto largo.
- Microservicio de inferencia en entornos Apple: despliegue con la libreria mlx para apps internas de bajo volumen, aprovechando la memoria unificada del chip.
- Experimentacion en investigacion: punto de partida para evaluar los efectos de la cuantizacion a 6 bits frente al modelo base en tareas de generacion.
- Pruebas de seguridad y red teaming: la variante "Uncensored" puede servir para estudiar respuestas del modelo en contenido sensible, con las cautelas legales correspondientes.
- Integracion en pipelines de texto donde la latencia y el consumo de memoria son criticos: el peso reducido (1,3 GB) facilita el arranque rapido en comparacion con pesos de mayor precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio ocupa 1,3 GB en disco y los pesos cuantizados a 6 bits son el componente principal, por lo que el espacio en memoria sera del orden del tamano del repositorio.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M); no se indican GPU NVIDIA como objetivo principal.
- Cabe en consumer GPU: en equipos con memoria unificada Apple, si; en NVIDIA no se especifica soporte MLX.
- Opciones de despliegue: libreria mlx; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-MLX-6bit | 1.3b (sin verificar) | no disponible | kanana-open-license | MLX safetensors 6-bit | Variante cuantizada, acceso restringido |
| kakaocorp/kanana-2-o-1.3b (base) | 1.3b (sin verificar) | no disponible | kanana-open-license | no disponible | Modelo original de Kakao Corp |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan; al cubrir solo coreano e ingles, el rendimiento en castellano es previsiblemente limitado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Limitaciones de contexto e idioma: ventana de contexto desconocida; solo se declaran ko y en.
- Restricciones de licencia: kanana-open-license con restricciones que deben revisarse; la ficha la etiqueta como "other".
- La variante "Uncensored" puede generar contenido sensible; es responsabilidad del desplegador aplicar filtros y cumplir la normativa aplicable.
- El repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la distribucion automatizada.
- Los datos de parametros no estan verificados y no deben usarse para estimar VRAM o tamano de pesos.
- Compatibilidad: el formato MLX limita el despliegue a entornos Apple, salvo que se conviertan los pesos a otros formatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Paper, blog o repositorio adicionales: no disponible en la informacion proporcionada.
