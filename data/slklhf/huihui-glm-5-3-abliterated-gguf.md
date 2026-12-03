# slklhf/Huihui-GLM-5.3-abliterated-GGUF

## Resumen

Huihui-GLM-5.3-abliterated-GGUF es una versión "abliterated" (sin censura) del modelo zai-org/GLM-5.3, publicada por el usuario slklhf y derivada del trabajo original de huihui-ai. La abliteración se ha realizado íntegramente sobre los pesos en formato GGUF mediante la herramienta cvector-generator de llama.cpp, sin depender de Transformers, y se distribuye como un parche que el usuario debe aplicar sobre las cuantizaciones oficiales de unsloth/GLM-5.3-GGUF.

El modelo base GLM-5.3 es un transformer de tipo Mixture-of-Experts (MoE) con aproximadamente 9.135 millones de parámetros totales, según los safetensors del repositorio, y una longitud de contexto que el ejemplo de uso de llama.cpp fija en 262.144 tokens. La propuesta de esta ficha es ofrecer una variante con los mecanismos de rechazo y alineación de seguridad reducidos, pensada para entornos de investigación y pruebas controladas.

La relevancia de esta publicación radica en su enfoque técnico: en lugar de publicar pesos completos ablacionados (lo que multiplicaría el tamaño del repositorio), el autor distribuye parches de 6,45 GB y 102,23 GB que modifican selectivamente capas de atención y capas de expertos, permitiendo al usuario controlar qué capas y qué pesos se ablacionan mediante los parámetros `--start-layer`, `--end-layer` y `--ablate-experts`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según el modelo base GLM-5.3 y la presencia de pesos `ffn_down_exps` y `ffn_down_shexp` |
| Parámetros totales | 9.135.194.112 (dato de safetensors del repo) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuración de ejemplo en llama.cpp con `-c 262144`) |
| Tipos de cuantización | UD-IQ1_M, UD-IQ1_S, UD-IQ2_M, UD-Q2_K_XL (soportadas por el parche); los pesos se obtienen aplicando el parche sobre las cuantizaciones de unsloth |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (parches en GGUF); el repositorio declara librería transformers pero el contenido es GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del GLM-5.3 original de zai-org, un transformer con capas de mezcla de expertos (MoE). La evidencia en la model card lo confirma: el parche distingue entre pesos de atención (`attn_output`), pesos de experto compartido (`ffn_down_shexp`) y pesos de expertos (`ffn_down_exps`), y el script de parcheo recorre las capas 0 a 77 (`--start-layer 0 --end-layer 77`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovación técnica de esta publicación no está en el entrenamiento, sino en el método de abliteración. Se utiliza la herramienta cvector-generator de llama.cpp para calcular direcciones de rechazo y restarlas de los pesos, operando directamente sobre GGUF en lugar de sobre safetensors. El resultado se empaqueta como un parche que el script `patch-unsloth-GLM-5.3-all.py` aplica sobre las cuantizaciones de unsloth, seleccionando automáticamente los pesos ablacionados según la cuantización de entrada. El parámetro `--ablate-experts` controla la intensidad: 0 ablaciona solo `attn_output` (con warnings), 1 añade `ffn_down_shexp` (menos warnings) y 2 añade también `ffn_down_exps` (sin warnings, solo con el parche de 102,23 GB).

## Capacidades

- Generación de texto en inglés y chino, heredadas del modelo base GLM-5.3.
- Razonamiento y conversación multi-turno con ventanas de contexto de hasta 262.144 tokens.
- Capacidad de mezcla de expertos, lo que en el modelo base suele asociarse a buen rendimiento en tareas diversas (código, matemáticas, razonamiento), aunque no se documentan evaluaciones específicas en esta ficha.
- Funcionamiento sin las capas de rechazo del modelo original, lo que permite generar contenido que el modelo base filtraría.
- Compatibilidad con llama.cpp (se indica explícitamente el uso de la última release).
- Soporte de ablación selectiva por capas y por tipo de peso, lo que permite ajustar el grado de modificación.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteración afecta a la distribución de salidas y a los mecanismos de rechazo, comparando con el GLM-5.3 original en un entorno controlado.
- Evaluación de robustez de filtros: sirve para probar sistemas de moderación de contenido frente a modelos sin censura y medir su tasa de detección.
- Generación de datos sintéticos en dominios sensibles: en investigación lingüística o de sesgos, permite obtener corpus que el modelo base rechazaría, siempre con revisión humana.
- Pruebas de cuantización extrema: las variantes UD-IQ1_S e IQ1_M permiten estudiar la degradación de calidad en cuantizaciones de 1 bit en un MoE de ~9.000 millones de parámetros.
- Desarrollo de pipelines de parcheo reproducibles: el script y los parches sirven como referencia para aplicar abliteración sobre otros MoE en GGUF con llama.cpp.
- Experimentación local con llama.cpp: al ejecutarse con `llama-cli` y contexto de 262.144 tokens, es adecuado para prototipos en máquinas con suficiente memoria.
- Análisis comparativo de idiomas: al soportar en y zh, permite estudiar diferencias de comportamiento entre el modelo original y el ablacionado en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; depende de la cuantización elegida. Las variantes UD-IQ1_S e IQ1_M son las más ligeras, mientras que UD-Q2_K_XL requiere más memoria. El parche de expertos pesa 102,23 GB, lo que da una idea del volumen de pesos implicados.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del modelo base (~9.135 millones de parámetros) y las cuantizaciones de 1-2 bits sugieren que las variantes IQ1 podrían caber en GPU de consumo de gama alta, pero no hay datos oficiales.
- Despliegue: llama.cpp (última release), con `llama-cli`. No se documenta soporte de vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-GLM-5.3-abliterated-GGUF | 9.135.194.112 | 262.144 | MIT | GGUF con parche | Sin censura, parche selectivo |
| zai-org/GLM-5.3 (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo original con alineación de seguridad |
| unsloth/GLM-5.3-GGUF | no disponible | no disponible | no disponible | GGUF | Cuantizaciones oficiales sobre las que se aplica el parche |
| Otras variantes abliterated de huihui-ai | no disponible | no disponible | MIT (según esta ficha) | GGUF | Misma metodología de abliteración |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- El filtrado de seguridad está significativamente reducido: puede generar contenido sensible, controvertido o inapropiado.
- No es apto para todos los públicos ni para aplicaciones que requieran alta seguridad.
- El autor recomienda uso exclusivo en investigación, pruebas o entornos controlados, evitando producción o aplicaciones comerciales de cara al público.
- Se recomienda monitorización en tiempo real y revisión manual de las salidas.
- No hay garantías de seguridad por defecto; huihui.ai declina responsabilidad sobre las consecuencias de su uso.
- El proceso de parcheo requiere ejecutar comandos manualmente y descargar las cuantizaciones de unsloth, lo que añade complejidad y espacio en disco.
- La abliteración con `--ablate-experts 0` y `1` produce warnings; solo el nivel 2 (parche de 102,23 GB) elimina los warnings.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- La licencia MIT se declara en el repositorio, pero conviene verificar la licencia del modelo base GLM-5.3 antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/slklhf/Huihui-GLM-5.3-abliterated-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/GLM-5.3-GGUF
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-GLM-5.3-abliterated-GGUF
- Herramienta cvector-generator (llama.cpp): https://github.com/ggml-org/llama.cpp/blob/master/tools/cvector-generator/README.md
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Directorio de parches: https://huggingface.co/huihui-ai/Huihui-GLM-5.3-abliterated-GGUF/tree/main/patch-unsloth-Q2
- Ko-fi de huihui-ai: https://ko-fi.com/huihuiai
