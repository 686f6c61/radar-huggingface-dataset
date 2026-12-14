# StillDeadcode/radiance-vectors

## Resumen

`StillDeadcode/radiance-vectors` no es un modelo de lenguaje, sino un repositorio de vectores de control (control vectors) que el motor de inferencia local Radiance descarga bajo demanda cuando se activa la opción `--control-vector`. Los archivos se nombran según la identidad estructural del modelo objetivo (`<arch>-<n_embd>-<n_layers>`) para que Radiance empareje cada vector estrictamente con la arquitectura compatible, evitando aplicaciones cruzadas entre modelos distintos.

El repositorio agrupa vectores derivados de cinco modelos upstream (Qwen3.8-Flash-Next, Qwen4-35B-A3B, Kintsugi Inkling-2-Mini, Hy4-Flash y ERNIE-5.5-Flash-Preview), cada uno en formato GGUF y JSON. Su relevancia radica en que permite modificar el comportamiento de un modelo en tiempo de inferencia sin reentrenarlo, algo útil para ajustar estilo, seguridad o sesgos en despliegues locales sobre GPU AMD mediante el servidor Radiance escrito en C++ y HIP.

El tamaño del repositorio es de 0,0 GB y los metadatos del Hub indican 1.015.808 parámetros de pesos completos, un dato que no corresponde a un modelo de lenguaje real sino a la suma de los tensores de los vectores de control. No hay información sobre licencia propia, idiomas soportados ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (control vectors) para modelos transformer; no es un modelo generativo |
| Parametros totales | 1.015.808 (metadatos del Hub, suma de tensores de los vectores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo upstream al que se aplica) |
| Tipos de cuantizacion | GGUF (formato de los vectores) y JSON |
| Idiomas soportados | no disponible |
| Licencia | No disponible para el repo; cada vector hereda la licencia del modelo upstream (Qwen Community License 1.0, Apache-2.0, Tencent HY License, entre otras) |
| Formato de pesos | GGUF y JSON |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado con una arquitectura propia, sino un conjunto de vectores de control que se aplican sobre las activaciones internas de modelos transformer concretos. Cada vector se identifica por la terna `<arch>-<n_embd>-<n_layers>`, de modo que Radiance solo lo carga si la arquitectura, la dimensión de embedding y el número de capas del modelo en ejecución coinciden exactamente.

Los vectores incluidos y sus modelos de origen son:

- `qwen3.8-flash-next-qwen4exp-2560-48-control-vector.{gguf,json}`: derivado de Qwen3.8-Flash-Next, con 2560 de dimensión de embedding y 48 capas; licencia Qwen Community License 1.0.
- `qwen4-35b-a3b-qwen4exp-2048-40-control-vector.{gguf,json}`: derivado de Qwen4-35B-A3B, con 2048 de embedding y 40 capas; licencia Apache-2.0.
- `inkling-2-mini-inkling2-2304-24-control-vector.{gguf,json}`: derivado de Kintsugi Inkling-2-Mini, con 2304 de embedding y 24 capas.
- `hy4-flash-hyv4flash-3072-42-control-vector.{gguf,json}`: derivado de Hy4-Flash, con 3072 de embedding y 42 capas; licencia Tencent HY License.
- `ernie-5.5-flash-preview-ernie55-4096-43-control-vector.{gguf,json}`: derivado de ERNIE-5.5-Flash-Preview, con 4096 de embedding y 43 capas.

No se detalla en la información disponible el método de obtención de los vectores (diferencias de activaciones, optimización supervisada, etc.), el número de muestras empleadas ni si hubo etapas de validación.

## Capacidades

- Modificación del comportamiento de un modelo en inferencia mediante la suma de un vector a las activaciones internas, sin reentrenamiento.
- Emparejamiento estricto por identidad estructural (`<arch>-<n_embd>-<n_layers>`), lo que evita aplicar un vector a un modelo incompatible.
- Carga bajo demanda desde el motor Radiance cuando se habilita `--control-vector`.
- Disponibilidad en dos formatos por vector: GGUF (para carga directa) y JSON (para inspección o conversión).
- Cobertura de cinco familias de modelos upstream distintas, incluidas variantes Qwen, Kintsugi, Hy4 y ERNIE.
- No es un modelo generativo: no produce texto, código ni razonamiento por sí mismo; su efecto depende del modelo base sobre el que se aplique.
- No dispone de tool calling, agentes, visión, audio ni capacidades multilingües propias.

## Casos de uso

- Ajuste de estilo en despliegues locales: aplicar el vector correspondiente a un modelo Qwen o ERNIE para modificar el tono o la verbosidad de las respuestas sin reentrenar ni cambiar de checkpoint, aprovechando que Radiance carga el vector automáticamente al habilitar `--control-vector`.
- Mitigación de sesgos en producción: usar un vector de control para desplazar las activaciones hacia respuestas más neutras en un modelo base, siempre que la arquitectura coincida con la terna del vector.
- Experimentación en investigación: comparar el comportamiento del mismo modelo con y sin vector para estudiar cómo una dirección concreta del espacio de activaciones afecta a la generación, en un entorno reproducible con GGUF y JSON.
- Servidor local sobre GPU AMD: integrar los vectores en el servidor Radiance (C++ y HIP) para ofrecer variantes de comportamiento de un mismo modelo tras una API compatible con OpenAI o Anthropic.
- Control de seguridad en asistentes internos: aplicar un vector orientado a reducir contenido no deseado en un modelo Qwen4-35B-A3B (licencia Apache-2.0, la más permisiva del conjunto) antes de exponerlo a usuarios.
- Evaluación de compatibilidad arquitectónica: usar la nomenclatura `<arch>-<n_embd>-<n_layers>` como referencia para verificar qué modelos pueden recibir cada vector antes de desplegarlos en un pipeline de inferencia.
- Reproducción de entornos: almacenar los vectores junto al modelo base en un repositorio interno para garantizar que las respuestas de un asistente sean consistentes entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB y los vectores son tensores de pequeño tamaño; el requisito real de VRAM lo determina el modelo base sobre el que se aplican, no los vectores.
- GPU recomendadas: no disponible en la información del repositorio. El motor Radiance está orientado a GPU AMD mediante HIP, según la búsqueda web.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de su cuantización.
- Opciones de despliegue: Radiance (motor local en C++ y HIP con soporte de `--control-vector`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Aspecto | radiance-vectors | Vectores de control en llama.cpp | Steering vectors genéricos |
|---|---|---|---|
| Naturaleza | Repositorio de vectores de control para Radiance | Vectores de control integrados en llama.cpp | Vectores de dirección de activaciones |
| Formatos | GGUF y JSON | GGUF | Variable (JSON, tensores) |
| Emparejamiento | Estricto por `<arch>-<n_embd>-<n_layers>` | Por modelo y capa | Manual |
| Licencia | Heredada del modelo upstream | Según el repositorio | Variable |
| Modelos cubiertos | 5 familias (Qwen, Kintsugi, Hy4, ERNIE) | Depende del repositorio | No disponible |
| Motor asociado | Radiance (C++/HIP, GPU AMD) | llama.cpp | No disponible |

No se dispone de datos de rendimiento ni de comparativas cuantitativas con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni razonamiento; requiere un modelo base compatible.
- El emparejamiento es estricto por arquitectura, dimensión de embedding y número de capas; un vector no puede aplicarse a un modelo con terna distinta.
- Las licencias son heterogéneas: Qwen Community License 1.0, Apache-2.0, Tencent HY License y otras; es obligatorio revisar la licencia del modelo upstream antes de cualquier uso comercial.
- No se especifica la licencia del propio repositorio ni de los vectores derivados de Kintsugi Inkling-2-Mini o ERNIE-5.5-Flash-Preview.
- No hay información sobre sesgos, riesgo de alucinación ni validación de los vectores; su efecto sobre el comportamiento del modelo no está documentado.
- El repositorio tiene 0 descargas y 0 likes, sin señales de uso o mantenimiento por parte de la comunidad.
- La fecha de creación y actualización (diciembre de 2026) y los nombres de modelos upstream (Qwen3.8, Qwen4, ERNIE-5.5) no pueden verificarse con la información disponible.
- No se documenta el método de entrenamiento de los vectores ni su rango de aplicación (capas, intensidad), lo que dificulta reproducir resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/StillDeadcode/radiance-vectors
- Radiance (motor de inferencia local en C++ y HIP): http://go/v1/ASR69Vl079kWayAnmAE8BoQVHl4VJOA6NGWi7lVhgYGHWlw2NxhoMJERptyONvEhe-gWQ6wTstxmR-nZaZqTd6TjWkNQh000FeIF9z_YpYaQZ2YvYDrj6F9xMg8PzO-i9LZM69NasFJdsF2l_IitYhY6WMX71jAGKaOsZuBPVnD39hIXOXU6x3U5ckC8mHUm1y8J
- StillDeadcode (servidor de inferencia para GPU AMD): http://go/v1/ASR69Vl079kWayAnmAE8BoQVHl4VJhgtv61xduyiK1fup16GP3BZsvzR_ZwcHTDIecfog2Pd7mpb_EmzLycWiPPJiLrlgRcnf2pFUe3lLQbJDSrEkM08GhFSfRfZp--ethilxxHXVeKuD4Pa1iz185de7VcAAIZCS9FrUKfnnNoiwJ
