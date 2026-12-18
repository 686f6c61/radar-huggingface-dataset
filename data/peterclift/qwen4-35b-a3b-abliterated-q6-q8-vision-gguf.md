# peterclift/Qwen4-35B-A3B-abliterated-Q6-Q8-vision-GGUF

## Resumen

El modelo `peterclift/Qwen4-35B-A3B-abliterated-Q6-Q8-vision-GGUF` es una cuantizacion en formato GGUF, orientada a llama.cpp, de la variante abliterated de Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) con capacidad de vision (pipeline `image-text-to-text`) y soporte para ingles y chino. Lo publica el usuario peterclift en Hugging Face a partir del modelo base `orcarouter/Qwen4-35B-A3B-abliterated`, que a su vez deriva del Qwen4-35B-A3B original.

La relevancia de esta ficha radica en que combina tres caracteristicas poco frecuentes en un mismo artefacto: cuantizacion GGUF con imatrix para despliegue local en llama.cpp, capacidad multimodal de entrada imagen-texto, y un proceso de "abliteration" que elimina o atenua los mecanismos de rechazo del modelo alineado original. El repositorio ocupa 204,4 GB y contiene varias cuantizaciones (etiquetadas Q6 y Q8 en el nombre), con 56.376.690.560 parametros totales declarados en los metadatos del Hub.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, con modulo de vision (pipeline image-text-to-text) |
| Parametros totales | 56.376.690.560 (metadatos del Hub; el nombre del modelo indica 35B-A3B, es decir, aproximadamente 35B totales y 3B activos) |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q6 y Q8 (segun el nombre del repositorio); cuantizacion con imatrix |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) de tipo transformer, segun indican las etiquetas `moe` y `qwen4` del repositorio y la nomenclatura 35B-A3B (aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token). Incorpora un modulo de vision que habilita el pipeline `image-text-to-text`, es decir, acepta imagenes y texto como entrada y genera texto como salida. Los metadatos del Hub declaran 56.376.690.560 parametros de pesos completos, cifra que no coincide exactamente con la nomenclatura del nombre y que probablemente incluye el modulo de vision y otros componentes; no hay informacion disponible que explique la discrepancia.

La variante "abliterated" procede de `orcarouter/Qwen4-35B-A3B-abliterated`, un modelo derivado del Qwen4-35B-A3B original al que se ha aplicado una tecnica de abliteration para reducir los comportamientos de rechazo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La cuantizacion GGUF se ha realizado con imatrix, una tecnica que mejora la calidad de las cuantizaciones de baja precision mediante una matriz de importancia calculada a partir de datos de calibracion. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento multimodal de entrada imagen-texto: el pipeline declarado es `image-text-to-text`, lo que permite pasar imagenes junto con instrucciones textuales.
- Razonamiento y generacion de codigo: capacidades esperables en la familia Qwen, aunque no se documentan explicitamente en la informacion disponible.
- Modo "abliterated": el modelo ha sido modificado para reducir los rechazos ante solicitudes que el modelo alineado original rechazaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles y chino segun las etiquetas del repositorio.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue local de un modelo multimodal en equipos con GPU de consumo: las cuantizaciones GGUF Q6 y Q8 permiten ejecutar el modelo con llama.cpp en estaciones de trabajo con VRAM limitada, manteniendo la capacidad de procesar imagenes y texto.
- Analisis de documentos con imagenes en entornos con requisitos de privacidad: al ejecutarse localmente, el modelo puede procesar capturas, formularios o diagramas sin enviar datos a servicios externos, usando la ventana de contexto disponible (no especificada).
- Asistentes conversacionales sin filtros de contenido: la variante abliterated resulta adecuada para aplicaciones de investigacion o entornos controlados donde se necesita reducir los rechazos del modelo alineado, como estudios de robustez o generacion creativa sin restricciones.
- Prototipado de pipelines de vision-lenguaje en llama.cpp: el formato GGUF con imatrix permite integrar el modelo en aplicaciones C++ o Python que usan llama.cpp como backend de inferencia multimodal.
- Evaluacion comparativa de tecnicas de abliteration: investigadores pueden comparar el comportamiento de esta variante frente al modelo base alineado en tareas de seguridad, sesgo y utilidad.
- Generacion de codigo y texto tecnico en ingles y chino: la arquitectura MoE con aproximadamente 3B parametros activos ofrece un equilibrio entre calidad y coste computacional para tareas de generacion de texto en ambos idiomas.
- Fine-tuning o adaptacion posterior: al estar bajo licencia Apache 2.0, el modelo puede servir como base para ajustes especificos, siempre que se respeten las condiciones de acceso del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; con aproximadamente 35B parametros totales en cuantizacion Q6 (aproximadamente 6 bits por peso) se estiman del orden de 26-30 GB de VRAM, y en Q8 (aproximadamente 8 bits por peso) del orden de 35-40 GB, sin contar el modulo de vision ni la cache KV. Estas cifras son estimaciones basadas en el tamano nominal del modelo, no datos oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano estimado, serian necesarias GPU como A100 40GB/80GB, H100 o configuraciones multi-GPU de consumo.
- Cabe en GPU de consumo: probablemente no en una unica GPU de consumo de 24 GB para las cuantizaciones Q6/Q8; podria requerir cuantizaciones menores (no incluidas en este repositorio) o descarga parcial de capas a CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), y potencialmente otros backends compatibles con GGUF como Ollama o servidores basados en llama.cpp. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| peterclift/Qwen4-35B-A3B-abliterated-Q6-Q8-vision-GGUF | ~35B totales / ~3B activos (MoE) | No disponible | Si (image-text-to-text) | Apache 2.0 | Gated en Hugging Face |
| orcarouter/Qwen4-35B-A3B-abliterated (modelo base) | ~35B totales / ~3B activos (MoE) | No disponible | No disponible | No disponible | No disponible |
| Qwen4-35B-A3B (modelo original) | ~35B totales / ~3B activos (MoE) | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria (MoE multimodal abliterated en GGUF) para establecer una comparativa detallada con datos numericos.

## Limitaciones y advertencias

- La variante abliterated elimina o atenua los mecanismos de rechazo del modelo alineado, lo que aumenta el riesgo de generar contenido inapropiado, sesgado o peligroso; no es recomendable su uso en produccion sin filtros adicionales.
- Riesgo de alucinacion: no se dispone de evaluaciones especificas; los modelos de la familia Qwen pueden alucinar en tareas de conocimiento factual, especialmente en contextos largos.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La longitud de contexto no esta especificada en la informacion disponible, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- El acceso al repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga, lo que puede limitar la automatizacion de pipelines.
- La licencia Apache 2.0 permite uso comercial, pero el proceso de abliteration y el acceso restringido introducen incertidumbre sobre las condiciones reales de uso; conviene revisar los terminos del repositorio antes de desplegar en produccion.
- El tamano del repositorio (204,4 GB) y las cuantizaciones Q6/Q8 implican requisitos de almacenamiento y VRAM elevados, lo que limita su despliegue en hardware de consumo.
- No se dispone de informacion sobre el proceso de cuantizacion (datos de calibracion del imatrix) ni sobre posibles degradaciones de calidad respecto al modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/peterclift/Qwen4-35B-A3B-abliterated-Q6-Q8-vision-GGUF
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
