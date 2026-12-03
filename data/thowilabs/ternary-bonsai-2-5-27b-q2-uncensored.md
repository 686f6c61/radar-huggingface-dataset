# ThowiLabs/Ternary-Bonsai-2.5-27B-Q2-Uncensored

## Resumen

Ternary Bonsai 2.5 27B Uncensored es una cuantización ternaria extrema del modelo Qwen3.8-27B, empaquetada por ThowiLabs en formato GGUF para su uso directo con llama.cpp. Los pesos se representan con valores ternarios {−1, 0, +1} junto a una escala FP16 por grupo de 128 pesos, lo que resulta en 1,76 bits por peso y reduce el modelo completo a un único fichero de 7,37 GiB. La arquitectura del modelo base (atención híbrida) se mantiene sin cambios, y se conserva la cabeza de borrador MTP (multi-token prediction) para decodificación especulativa.

La particularidad de esta build es la eliminación del sesgo de rechazo (abliteración) aplicada directamente sobre los códigos ternarios, siguiendo el método de AtomicChat, con un coste medido de +3,1 % de perplejidad respecto al modelo ternario original. El resultado es un modelo de 27 320 697 856 parámetros con contexto nativo de 262 144 tokens (131 072 con MTP activo) y licencia Apache 2.0.

El interés actual radica en que demuestra que es viable servir un modelo de clase 27B en una sola GPU de consumo con un pipeline de llama.cpp sin pasos de compilación, manteniendo decodificación especulativa sin pérdida y una ventana de contexto muy amplia. No obstante, la información pública sobre idiomas, benchmarks y detalles de entrenamiento es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (arquitectura de Qwen3.8-27B, sin cambios) |
| Parametros totales | 27 320 697 856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 144 tokens nativo; 131 072 con MTP activo |
| Tipos de cuantizacion | Ternaria Q2_0 (1,76 bits/peso), escalas FP16 por grupo de 128 pesos; KV cache configurable en f16, q8_0 o q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer con atención híbrida cuya arquitectura se preserva intacta en la versión ternaria. La innovación principal no está en la arquitectura sino en la representación de pesos: cada peso se cuantiza a un trit {−1, 0, +1} almacenado en un slot de 2 bits (empaquetado Q2_0), acompañado de una escala FP16 compartida por cada grupo de 128 pesos, lo que da 1,76 bits efectivos por peso. Se incluye además la cabeza de borrador MTP integrada en el mismo fichero, lo que permite decodificación especulativa sin pérdida.

Sobre el entrenamiento original de Qwen3.8-27B (número de tokens, composición del dataset, uso de RLHF/DPO) no se proporciona información en la documentación disponible. La modificación específica de esta build es la abliteración aplicada sobre los códigos ternarios siguiendo el método de AtomicChat, que elimina la dirección de rechazo con un coste declarado de +3,1 % de perplejidad sobre el corpus completo respecto al ternario original. La cabeza MTP no se edita durante la abliteración, de modo que la decodificación especulativa sigue siendo sin pérdida. El runtime es un fork de llama.cpp de PrismML (build prism-b12178-03ec600, CUDA 12.4).

## Capacidades

- Generación de texto conversacional multi-turno gracias a la ventana de contexto de hasta 262 144 tokens.
- Razonamiento de varios pasos, con control de razonamiento activado/desactivado medido en la carpeta `tests/` del repositorio.
- Decodificación especulativa mediante cabeza MTP integrada (hasta 131 072 tokens de contexto con MTP activo).
- API compatible con OpenAI (`/v1`) a través de `llama-server`, lo que facilita la integración con clientes existentes.
- Capacidad multilingüe: no disponible en la documentación.
- Tool calling / function calling: no documentado explícitamente en la información disponible.
- Modo "uncensored" (sin rechazos) por abliteración de los códigos ternarios.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional de contexto largo: con 262 144 tokens nativos (o 131 072 con MTP) puede mantener conversaciones o procesar documentos extensos sin truncar, útil en atención al cliente con historial prolongado.
- Análisis de documentación técnica extensa: ingesta de manuales, especificaciones o código fuente de gran tamaño en una sola pasada para resumen y preguntas y respuestas.
- Generación y revisión de código en pipelines locales: al ejecutarse en llama.cpp con API compatible con OpenAI, puede integrarse en herramientas de CI/CD o asistentes de IDE autoalojados.
- Despliegue en una sola GPU de consumo: el fichero de 7,37 GiB permite servir un modelo de clase 27B en hardware asequible, adecuado para prototipado e investigación.
- Investigación sobre cuantización ternaria: sirve como banco de pruebas para estudiar el impacto de la cuantización extrema y de la abliteración en la calidad del modelo (con la métrica de +3,1 % de perplejidad documentada).
- Escenarios con requisitos de contenido sin filtros: aplicaciones de investigación o generación creativa donde los rechazos del modelo base son un obstáculo, asumiendo la responsabilidad de moderación por parte del operador.
- Servicio autoalojado con túnel público: el script `serve.sh` publica un túnel `*.gradio.live`, útil para demos rápidas o entornos de evaluación remotos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta el coste de la abliteración (+3,1 % de perplejidad frente al ternario original) y remite a la carpeta `tests/` del repositorio para resultados de capacidad (8 tareas, 2026-11-30) y de razonamiento activado/desactivado (2026-12-01), sin cifras en el texto disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 7,37 GiB; a ello hay que sumar la KV cache, que crece con el contexto y el tipo elegido (f16, q8_0 o q4_0). Con `CTK=q4_0` se reduce a la mitad el espacio de KV por token.
- Sistema operativo: Linux x86_64 exclusivamente.
- GPU: una o más NVIDIA con driver que exponga `libcuda.so.1` y librerías de runtime CUDA 12.4 (`libcudart.so.12`).
- Cabe en GPU de consumo: sí, dado el tamaño del fichero; el contexto máximo alcanzable dependerá de la VRAM disponible, que `serve.sh` calcula automáticamente.
- Opciones de despliegue: runtime incluido `llama-prism-b12178-03ec600` (fork de llama.cpp, CUDA 12.4) con `llama-server`; API compatible con OpenAI en `/v1` y UI web en `/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B Uncensored | 27,3 B | 262 144 (131 072 con MTP) | Ternaria Q2_0, 1,76 bits/peso | Apache 2.0 | Abliterado, GGUF, runtime llama.cpp incluido |
| Qwen3.8-27B (base) | 27,3 B | no disponible en esta ficha | FP16/BF16 original | no disponible en esta ficha | Modelo de referencia sin cuantizar ni abliterar |
| PrismML Ternary Bonsai 2.5 27B | 27,3 B | 262 144 (131 072 con MTP) | Ternaria Q2_0 | Apache 2.0 | Versión ternaria original, con rechazos |

La comparación con otros modelos ternarios o de clase 27B de terceros no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los rechazos del modelo, lo que implica que puede generar contenido sensible o inapropiado; la moderación debe implementarse en la capa de aplicación.
- El coste de la abliteración es de +3,1 % de perplejidad, por lo que la calidad del lenguaje es inferior a la del ternario original y, presumiblemente, a la del modelo base en FP16.
- La cuantización ternaria a 1,76 bits/peso introduce degradación adicional frente al modelo original; no se han publicado métricas de benchmarks que cuantifiquen esta pérdida.
- Con MTP activo el contexto máximo verificado es de 131 072 tokens; para usar 262 144 hay que desactivar MTP (`LLAMA_MTP=0`).
- Requiere Linux x86_64 y GPU NVIDIA con CUDA 12.4; no hay soporte documentado para macOS, CPU pura u otras plataformas.
- Idiomas soportados no documentados; el comportamiento multilingüe no puede garantizarse a partir de la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluaciones publicadas de fiabilidad factual en esta build.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara que el repositorio es un empaquetado independiente no afiliado a los publicadores de los artefactos originales.
- El repositorio tiene 735 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ThowiLabs/Ternary-Bonsai-2.5-27B-Q2-Uncensored
- Resultados de tests del repositorio: carpeta `tests/` del mismo repositorio (referenciada en la model card)
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime: fork de llama.cpp de PrismML, build `prism-b12178-03ec600` (incluido en el repositorio)
