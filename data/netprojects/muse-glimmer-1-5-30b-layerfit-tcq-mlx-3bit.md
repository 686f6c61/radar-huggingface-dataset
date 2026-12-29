# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit es una cuantización a 3 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects. El modelo original es un transformer denso de 30B parámetros con ventana de contexto de 1 millón de tokens, orientado a programación y flujos agénticos, con razonamiento de esfuerzo ajustable y soporte de entrada de imagen y tool calling.

Esta build aplica LayerFit TCQ (trellis-coded quantization), una técnica que codifica los pesos en grupo en lugar de individualmente para reducir la pérdida de calidad respecto al modelo en BF16. El resultado ocupa 12,7 GB en disco y está pensado exclusivamente para Macs con Apple Silicon mediante MLX-VLM u oMLX, lo que permite ejecutar un modelo de 30B en equipos con 24 GB o más de memoria unificada.

La relevancia de esta build radica en su relación calidad/memoria: según las métricas del autor, consigue un 92,5 % de coincidencia en el siguiente token sobre respuestas propias del modelo frente al BF16 (0,066 de KL), con un pico de 14,2 GB de memoria, superando claramente a la build 3-bit LayerFit estándar (13,9 GB, 88,2 % de coincidencia, KL 0,137).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (modelo base: meta-models/Muse-Glimmer-1.5-30B); decodificador incluido con código personalizado para MLX-VLM y oMLX |
| Parametros totales | 30B (según el nombre del modelo base; el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 de tokens (según el autor) |
| Tipos de cuantizacion | 3 bits mediante LayerFit TCQ (trellis-coded quantization); cuantización de pesos en grupo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); repositorio de 12,7 GB |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B de Meta es un transformer denso de 30B parámetros diseñado para tareas de código y agentes, con razonamiento de esfuerzo ajustable y una ventana de contexto de 1M de tokens. Admite entrada de texto e imagen (pipeline image-text-to-text) y tool calling. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se emplearon etapas de RLHF o DPO, por lo que esos datos no están disponibles.

La innovación técnica de esta build es la cuantización TCQ (trellis-coded quantization) combinada con LayerFit, aplicada por el autor netprojects. A diferencia de la cuantización tradicional, TCQ codifica varios pesos conjuntamente, de modo que una build de baja precisión mantiene una distribución más próxima a la del modelo original. El repositorio incluye un decodificador personalizado (custom_code) que debe habilitarse con `--trust-remote-code` en MLX-VLM o mediante la opción Trust Remote Code en oMLX. Según mediciones del autor en un MacBook Pro M5 Max de 128 GB (21 de diciembre de 2026), la build alcanza un 92,5 % de coincidencia en el siguiente token sobre respuestas propias del modelo (5.142 posiciones) y un 85,6 % sobre documentos (13.845 posiciones), con KL de 0,066 y 0,129 respectivamente, y 192/200 en GSM8K con decodificación greedy.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable.
- Programación y asistencia de código en contextos largos (hasta 1M de tokens).
- Comprensión de imágenes (entrada image-text-to-text).
- Tool calling / function calling.
- Flujos agénticos y razonamiento multi-paso.
- Conversación multi-turno.
- Capacidades multilingües: no disponibles en la información de la model card.
- Ejecución en Apple Silicon mediante MLX-VLM y oMLX.

## Casos de uso

- Asistencia de código en Macs con memoria unificada limitada: con 12,7 GB de descarga y un pico de 14,2 GB, permite ejecutar localmente un modelo de 30B para autocompletado, revisión y refactorización sin depender de la nube.
- Agentes de programación con tool calling: el soporte de tool calling y los 1M tokens de contexto permiten mantener trazas largas de herramientas y repositorios completos en una sola sesión.
- Análisis de documentos extensos: la ventana de 1M tokens hace viable procesar informes, contratos o bases de código completas en local en un portátil Apple Silicon.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y, gracias a la entrada de imagen, gestión de capturas y documentos adjuntos por parte del usuario.
- Extracción de información de capturas y documentos: el modelo puede recibir imágenes y devolver texto estructurado, útil para digitalizar recibos, tickets o formularios.
- Prototipado de asistentes privados sin conexión: al ejecutarse íntegramente en el dispositivo, encaja en escenarios con requisitos de privacidad o sin acceso a servicios externos.
- Evaluación y experimentación en investigación: la disponibilidad de múltiples builds (2-bit a 8-bit) con métricas de fidelidad al modelo original facilita estudios sobre cuantización y compromiso calidad/memoria.

## Benchmarks y rendimiento

Métricas publicadas por el autor en un MacBook Pro M5 Max (128 GB), comparadas con el modelo BF16 de Meta ejecutado en MLX y con otras builds del mismo repositorio:

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL (respuestas propias) | KL (documentos) | GSM8K (200 preguntas) | Pico de memoria |
|---|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,004 | 0,021 | 193/200 | 25,6 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,019 | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 88,2 % | 80,7 % | 0,137 | 0,220 | 195/200 | 15,3 GB |
| **3-bit LayerFit TCQ (esta build)** | **12,7 GB** | **92,5 %** | **85,6 %** | **0,066** | **0,129** | **192/200** | **14,2 GB** |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0 % | 81,3 % | 0,131 | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,260 | 0,322 | 187/200 | 10,6 GB |

Las métricas de KL son respecto al modelo BF16 en MLX; "respuestas propias" se refiere a 5.142 tokens generados por el BF16 para 32 prompts de chat, y "documentos" a 13.845 posiciones de prosa, código y matemáticas no usadas al construir la build. En QuantMark (28 de diciembre de 2026), el autor reporta KL 0,043 con 10,2 GiB de pesos del modelo de lenguaje, marcado como resultado de la comunidad; esa medida no es directamente comparable con la tabla anterior. No se publican resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico medido de 14,2 GB en las pruebas del autor; recomendable un Mac con 24 GB de memoria unificada o más.
- GPUs compatibles: exclusivamente Macs con Apple Silicon. No funciona en GPUs NVIDIA ni AMD.
- Cabe en Apple Silicon con 24 GB o más (por ejemplo, MacBook Pro o Mac Studio de gama M-series); el autor recomienda ese mínimo.
- Opciones de despliegue: MLX-VLM (versión ≥ 0.8.6) con `--trust-remote-code`, y oMLX con Trust Remote Code activado. No es compatible con LM Studio, Ollama ni llama.cpp; para esos entornos, el autor ofrece builds GGUF.
- Latencia y throughput: el autor indica que la velocidad de escritura es aproximadamente la misma que la de la build 3-bit LayerFit; no se han publicado cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo / build | Parametros | Contexto | Fidelidad al BF16 (coincidencia siguiente token, respuestas propias) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B BF16 (Meta) | 30B | 1M | Referencia | Apache 2.0 | Hugging Face (formato original) |
| 3-bit LayerFit TCQ MLX (esta build) | 30B (cuantizado a 3 bits) | 1M | 92,5 % | Apache 2.0 | Solo MLX / Apple Silicon |
| 3-bit LayerFit MLX | 30B (cuantizado a 3 bits) | 1M | 88,2 % | Apache 2.0 | MLX en más aplicaciones |
| 4-bit LayerFit TCQ MLX | 30B (cuantizado a 4 bits) | 1M | 96,0 % | Apache 2.0 | Solo MLX / Apple Silicon |
| Build GGUF del mismo autor | 30B | 1M | No disponible | Apache 2.0 | llama.cpp, Ollama, LM Studio |

No se dispone de comparación con modelos de otros fabricantes de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Exclusividad de plataforma: solo se ejecuta en Apple Silicon con MLX-VLM u oMLX y requiere `--trust-remote-code`; no es compatible con NVIDIA, AMD, LM Studio, Ollama ni llama.cpp.
- Cuantización a 3 bits: la coincidencia con el BF16 cae al 92,5 % en respuestas propias y al 85,6 % en documentos, con KL de 0,066 y 0,129; pueden aparecer degradaciones en tareas sensibles a precisión.
- Riesgo de alucinación inherente a modelos de lenguaje, amplificado por la cuantización agresiva en dominios de baja frecuencia.
- Idiomas soportados no documentados en esta ficha; el autor no proporciona lista de idiomas.
- Las métricas publicadas por el autor corresponden a una única máquina (MacBook Pro M5 Max, 128 GB) y a un conjunto propio de evaluación; el resultado de QuantMark está marcado como comunidad y no es comparable con la tabla del autor.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes; no se han documentado restricciones adicionales en la información disponible.
- Requiere descargar el decodificador personalizado incluido en el repositorio, lo que implica confiar en código de terceros (autor netprojects, no Meta).
- Las builds solo-texto (2,5-bit y 2-bit) no soportan imágenes sin el complemento de visión de 1,7 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Builds GGUF: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Complemento de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Documentación de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- QuantMark: https://kindlingai.github.io/quantmark/models/muse-glimmer-30b/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
