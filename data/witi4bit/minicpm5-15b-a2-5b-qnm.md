# WiTi4Bit/MiniCPM5-15B-A2.5B-qnm

## Resumen

MiniCPM5-15B-A2.5B-qnm es una versión cuantizada del modelo MoE openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario WiTi4Bit en formato propietario QNM1 v3 para inferencia local en CPU mediante el runtime `qnm_chat`. El modelo conserva la arquitectura y el contenido informativo de los pesos originales, con la única diferencia de una cuantización con pérdida por bloques (INT4 Q4_0 para los pesos y INT8 Q8_0 para las normas). El repositorio ocupa 8,4 GB y se distribuye en un único fichero `model.qnm` que empaqueta configuración, tokenizador y tensores cuantizados.

El modelo base es un transformer de mezcla de expertos (MoE) con 15B parámetros totales y 2,5B activos por token, enrutamiento top-16 sobre 160 expertos más un experto compartido, atención con compuertas (gated attention) y una ventana de contexto máxima de 524.288 tokens. Está orientado a generación de texto en inglés y chino bajo licencia Apache 2.0.

Su relevancia radica en que permite ejecutar un MoE de 15B parámetros en CPU sin GPU, gracias a la combinación de cuantización INT4 y un runtime en C puro con servidor compatible con la API de OpenAI. Es una opción interesante para entornos sin acelerador gráfico, pruebas locales y despliegues de bajo coste, aunque el formato QNM no es compatible con `transformers` ni con safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con gated attention |
| Parametros totales | 15B (según nombre del modelo base) |
| Parametros activos | 2,5B por token (enrutamiento top-16 de 160 expertos + experto compartido) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | Pesos INT4 Q4_0 (bloque 32, escala f16 + nibbles empaquetados); normas INT8 Q8_0 (bloque 32, escala f16 + int8) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | QNM1 v3 (fichero único `model.qnm`, ~8,45 GB); no compatible con safetensors ni `transformers` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base MiniCPM5-15B-A2.5B de OpenBMB: un transformer de mezcla de expertos con 15B parámetros totales y 2,5B activos, enrutamiento top-16 sobre 160 expertos más un experto compartido, y atención con compuertas. La ventana de contexto máxima es de 524.288 tokens. La model card de esta derivada indica que todos los detalles de arquitectura son idénticos al modelo base.

La cuantización se realizó con la herramienta `qnm_quant`, que busca escalas por bloque minimizando el error cuadrático medio tras la deconvolución (MSE de dequantización) y almacena la escala en float16. Los pesos se cuantizan a INT4 Q4_0 con bloques de 32 elementos (escala f16 + nibbles empaquetados) y las normas a INT8 Q8_0 con bloques de 32 (escala f16 + int8). No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, ni sobre si el modelo base empleó RLHF o DPO, ya que la model card de esta derivada no lo detalla.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y conversación multi-turno gracias a la ventana de contexto de 524.288 tokens.
- Enrutamiento MoE con 2,5B parámetros activos, lo que reduce el coste computacional por token frente a un modelo denso de 15B.
- Servidor local compatible con la API de OpenAI (`--serve 8080`), lo que permite integrarlo con clientes que hablen el protocolo `/v1`.
- Modo chat interactivo y modo one-shot desde línea de comandos.
- Inferencia exclusivamente en CPU mediante el runtime `qnm_chat` en C puro.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Inferencia local en CPU sin GPU: el modelo se ejecuta con `qnm_chat` en Linux o Windows, lo que permite desplegar un MoE de 15B en máquinas sin acelerador gráfico usando el fichero `model.qnm` de 8,45 GB.
- Asistente conversacional en inglés o chino: el modo interactivo (`./qnm_chat MiniCPM5-15B-A2.5B-QNM`) permite mantener conversaciones multi-turno aprovechando la ventana de 524.288 tokens.
- Servidor local compatible con OpenAI: el flag `--serve 8080` expone un endpoint `/v1` que puede conectarse a clientes como OpenCode u otras herramientas que esperen la API de OpenAI.
- Procesamiento por lotes de prompts one-shot: el modo `-p "..."` permite ejecutar consultas puntuales desde scripts sin levantar un servidor.
- Evaluación y experimentación con modelos MoE cuantizados: útil para investigadores que quieran probar el comportamiento de un MoE de 15B/2,5B activos en INT4 sin necesidad de infraestructura GPU.
- Despliegue en entornos con restricciones de red o privacidad: al ser un fichero único y un runtime local, el modelo puede ejecutarse completamente offline sin dependencias de servicios en la nube.
- Integración en pipelines de texto en inglés y chino: generación de resúmenes, respuestas o borradores en esos dos idiomas con coste de hardware reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica, el runtime `qnm_chat` es CPU-only. El fichero de pesos ocupa ~8,45 GB en disco.
- GPU recomendadas: no aplica; el modelo no está pensado para GPU en este formato. No se documenta soporte de CUDA ni de otros backends GPU.
- Cabe en consumer GPU: no aplica en este formato QNM; para GPU habría que usar el modelo base openbmb/MiniCPM5-15B-A2.5B en su formato original (no disponible en esta información).
- Opciones de despliegue: únicamente el runtime `qnm_chat` (C puro, CPU-only) con compilación para Linux y Windows. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato QNM1 v3 no es safetensors ni GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-qnm (este) | 15B totales / 2,5B activos | 524.288 tokens | QNM1 v3, CPU-only | Apache 2.0 | Hugging Face (WiTi4Bit) |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B totales / 2,5B activos | 524.288 tokens | Formato original del base (no detallado aquí) | Apache 2.0 | Hugging Face (OpenBMB) |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada. La única alternativa documentada es el modelo base del que deriva esta cuantización, con la misma arquitectura y contexto, pero sin la conversión a QNM para CPU.

## Limitaciones y advertencias

- El formato QNM1 v3 no es compatible con `transformers`, safetensors ni GGUF; solo puede cargarse con el runtime `qnm_chat`.
- El runtime `qnm_chat` está licenciado bajo CC BY-NC 4.0 (uso no comercial), a diferencia del modelo, que es Apache 2.0. Esto restringe el uso comercial del conjunto modelo + runtime.
- La cuantización INT4 introduce pérdida de precisión respecto al modelo base; no se han publicado métricas de degradación.
- Solo se soportan inglés y chino; no hay soporte documentado de otros idiomas.
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- No hay benchmarks publicados que permitan evaluar el rendimiento real tras la cuantización.
- Esta derivada no está avalada por OpenBMB ni por ModelBest, según indica la propia model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.
- Riesgo de alucinación: no se documenta explícitamente, pero es inherente a los modelos de lenguaje generativos; no hay datos específicos para este modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WiTi4Bit/MiniCPM5-15B-A2.5B-qnm
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Runtime `qnm_chat`: https://github.com/WiTi4Bit/runtime-openbmb-MiniCPM5-15B-A2.5B
