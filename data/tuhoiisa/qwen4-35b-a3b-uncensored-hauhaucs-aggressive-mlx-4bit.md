# tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-4bit

## Resumen

`tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-4bit` es una cuantizacion en 4 bits para MLX, el framework de inferencia de Apple Silicon, de un ajuste fino (fine-tune) sin censura del modelo Qwen4-35B-A3B en su variante BF16. El modelo original es un MoE (mixture of experts) multilingue con capacidades multimodales de imagen-texto, orientado a tareas conversacionales, agenticas, programacion y roleplay, y este repositorio lo empaqueta en formato optimizado para inferencia en chips de Apple. El autor del reempaquetado es `tuhoiisa`, y el ajuste fino original (nivel BF16) pertenece a `HauhauCS`.

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE de 35B parametros totales y activacion de aproximadamente 3B parametros, entrenado de forma multimodal (vision + texto). La variante "Uncensored Aggressive" elimina parte de las restricciones de seguridad del modelo original para permitir respuestas sin rechazo, lo que la orienta a entornos controlados como roleplay, simulacion y generacion creativa sin filtros.

Es relevante ahora porque combina en un mismo paquete una cuantizacion ligera (4 bit) para ejecucion local en hardware Apple con un modelo multimodal y MoE, reduciendo los requisitos de memoria respecto al BF16 original (32,2 GB en repositorio) y abriendo la inferencia de un modelo de esta clase a estaciones de trabajo de sobremesa con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal imagen-texto, base Qwen4-35B-A3B |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | en, zh, multilingue |
| Licencia | apache-2.0-with-hauhaucs-attribution (etiqueta `other`) |
| Formato de pesos | safetensors (MLX, BF16 en el base, 4-bit en este repo) |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B, un transformer con arquitectura MoE que integra capacidades multimodales (vision + texto) y etiquetas que indican soporte de MTP (multitoken prediction), tool calling y razonamiento agentico. El ajuste fino "Uncensored-HauhauCS-Aggressive" se realizo sobre una variante BF16 del modelo y esta orientado a eliminar rechazos de contenido ("uncensored") y a un estilo conversacional agresivo. Esta distribucion 4-bit para MLX es una cuantizacion post-entrenamiento del ajuste BF16; no se ha realizado reentrenamiento adicional.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni sobre si se aplico RLHF, DPO u otras tecnicas de alineacion en el ajuste fino. El repositorio incluye en sus tags referencias a `mtp`, `vision`, `multimodal` y `agentic`, lo que sugiere soporte de decodificacion especulativa y vision, aunque no hay detalle tecnico en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multilingue (ingles y chino fundamentalmente, con soporte multilingue adicional).
- Procesamiento multimodal de imagen a texto (pipeline `image-text-to-text`, tag `vision`).
- Razonamiento y resolucion de tareas agenticas (tags `agentic`, `coding`).
- Generacion y asistencia de codigo.
- Roleplay y conversacion sin filtros ("uncensored", "rp").
- Soporte de tool calling / function calling segun los tags de la libreria de transformacion, aunque no se documenta el formato aqui.
- Modo de razonamiento estilo "thinking" segun etiquetas del modelo Qwen4; no hay detalle de la implementacion en esta ficha.
- Multitoken prediction (MTP) como mecanismo de decodificacion especulativa, segun tag.

## Casos de uso

- Asistente local en Mac: ejecutar un modelo multimodal MoE en un equipo con Apple Silicon, usando MLX para inferencia 4-bit, permitiendo uso offline sin dependencias de nube.
- Roleplay y escritura creativa sin filtros: la variante "Uncensored" es adecuada para simulaciones y narrativa donde se necesita baja tasa de rechazo, dentro de un marco controlado de uso.
- Atencion al cliente y conversacion multi-turno: el modelo soporta dialogo conversacional y multilingue, adecuado para chatbots locales en entornos con requisitos de privacidad.
- Asistencia de programacion en local: el tag `coding` y el soporte de tool calling permiten generar codigo y usar herramientas en un flujo de desarrollo en maquina local.
- Analisis de imagenes con texto: el pipeline `image-text-to-text` permite describir imagenes, responder preguntas sobre capturas o realizar OCR asistido en aplicaciones privadas.
- Prototipado agentico: los tags `agentic` y `mtp` permiten construir prototipos de agentes con decodificacion especulativa, aunque no se publican benchmarks de latencia.
- Investigacion sobre cuantizacion: este repositorio sirve como caso de estudio para medir el impacto de MLX 4-bit sobre un MoE de 35B en tareas de vision y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia unicamente en Apple Silicon (MLX); no es utilizable en GPU NVIDIA/AMD con MLX. El tag `vllm` del base no aplica a esta cuantizacion MLX.
- VRAM/unified memory: no se dispone de medida exacta. El repositorio ocupa 32,2 GB; una cuantizacion 4-bit suele reducir el peso de los parametros respecto a BF16, pero el tamano final en memoria depende de la arquitectura y del overhead de MLX, y no se ha verificado el recuento de parametros.
- Recomendacion orientativa: equipos Apple con memoria unificada de 32 GB o superior (Mac Studio, MacBook Pro con M-series Max) para margen operativo; los modelos con menos memoria puedieron no cargar el modelo completo.
- No cabe en consumer GPU NVIDIA en este formato; para GPU NVIDIA habria que usar el BF16 original o una cuantizacion GGUF no presente en este repo.
- Opciones de despliegue: `mlx-lm` / `mlx` para Apple; para otras plataformas, el modelo base BF16 con `vllm`, `transformers` o `llama.cpp` (este ultimo requiere conversion a GGUF no incluida).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive (BF16) | no disponible (MoE 35B/A3B) | no disponible | Si (vision) | apache-2.0-with-hauhaucs-attribution | Hugging Face |
| Este repo (MLX 4-bit) | no disponible | no disponible | Si (vision) | apache-2.0-with-hauhaucs-attribution | Hugging Face (MLX) |
| Qwen2.5-VL / Qwen3 MoE | 30B-A3B aprox. (no verificado) | no disponible | Si | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos verificados; la comparativa se limita a disponibilidad y licencia.

## Limitaciones y advertencias

- La variante "uncensored" elimina filtros de seguridad: puede generar contenido ofensivo, ilegal o peligroso; uso bajo responsabilidad del despliegador.
- Licencia personalizada `apache-2.0-with-hauhaucs-attribution`: exige atribucion a HauhauCS; revisar el texto completo de `LICENSE` antes de uso comercial.
- El paquete es MLX-only; no es portable directamente a vLLM ni a llama.cpp sin conversion.
- Se advierte explicitamente desde Hugging Face que el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- No hay benchmarks publicados; no se puede garantizar calidad en tareas de codigo, matemáticas o vision.
- Modelo recien creado (0 descargas, 0 likes): sin comunidad, sin validacion externa y sin pruebas de robustez.
- Riesgo de alucinacion inherente en modelos conversacionales sin benchmarks verificados; no recomendado para tareas criticas sin validacion humana.
- El ajuste fino "Aggressive" induce un estilo de respuesta agresivo; revisar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-4bit
- Modelo base BF16: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
