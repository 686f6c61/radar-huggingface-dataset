# Plus-Ten/Muse-Glimmer-1.5-Uncensored-Edit

## Resumen

Muse-Glimmer-1.5-Uncensored-Edit es un parche de pesos publicado por el usuario Plus-Ten que implementa, en tiempo de ejecución, la edición de rechazos ("abliteration") de OpenUncensored sobre el modelo base Meta Muse-Glimmer-1.5-30B. No es un modelo completo: el repositorio contiene únicamente un fichero `abliteration_edit.safetensors` (el tamaño del repo figura como 0,0 GB) con los vectores de dirección y las fuerzas necesarias para eliminar la dirección de rechazo del flujo residual en cada capa, sin modificar los pesos originales en disco.

La relevancia técnica reside en que el parche se aplica sobre el checkpoint NVFP4 oficial de Meta (`meta-models/Muse-Glimmer-1.5-30B-NVFP4`) sin recuantizar nada, y se ha verificado que la dirección calculada a partir de las ganancias del checkpoint NVFP4 coincide con la del fichero (coseno ≥ 0,999999 en los 104 escritores). El modelo base es un transformer de 30 000 millones de parámetros con 52 capas y dimensión oculta de 6656, licenciado bajo Apache 2.0.

El interés para desarrolladores e investigadores es doble: por un lado, permite servir el modelo sin rechazos manteniendo el formato NVFP4; por otro, el fichero expone la dirección de rechazo (`r`), las ganancias de normalización y los coeficientes por capa, lo que lo convierte en material de estudio sobre interpretabilidad y edición de comportamiento en modelos de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas, dimensión oculta 6656; inferida de los tensores del parche) |
| Parámetros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El parche es compatible con BF16 y NVFP4 (checkpoint oficial de Meta); no se recuantiza |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `abliteration_edit.safetensors` (parche); pesos base en BF16 y NVFP4 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros con 52 capas (índices 0 a 51) y dimensión de flujo residual de 6656. El parche actúa sobre los dos escritores del flujo residual de cada capa: la salida de atención (`o_proj`) y la proyección descendente del MLP (`down_proj`). Para cada uno de los 104 escritores se almacena un vector unitario `v` en FP32 de forma `[6656, 1]` y una fuerza `s` con valor 1,0 en todas las capas.

La operación aplicada en tiempo de ejecución es una proyección ortogonal que elimina la componente en la dirección `v`: `x ← x − s · v · (vᵀ x)`, equivalente a `W' = (I − s v vᵀ) W`, aplicada a la salida de cada escritor antes de su normalización posterior. El vector se construye como `v = (1 + w) ⊙ r / ‖(1 + w) ⊙ r‖`, donde `r` es la dirección de rechazo leída en la capa 28 y `1 + w` es la ganancia de la normalización posterior. El fichero incluye además `direction` (`r`), `gain.<l>.<attn|mlp>` y `layers.<l>.{B,s}` con fines de estudio; para aplicar la edición solo se necesitan `V` y `s`.

La verificación reportada por el autor indica que el `o_proj` ya horneado en BF16 de OpenUncensored coincide con `bf16(W − s v (vᵀW))` calculado en FP32 a partir del release BF16 de Meta y este fichero: en la capa 28 difieren 120 de 27 262 976 valores (en el último bit, por el orden de la suma en GPU) y en la capa 0 difieren 79. No se documentan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) ni innovaciones de decodificación en la información disponible.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Muse-Glimmer-1.5-30B (no se detallan capacidades específicas en la información disponible).
- Eliminación de rechazos: el parche suprime la dirección de rechazo, de modo que el modelo responde a peticiones que el original declina.
- Aplicación en tiempo de ejecución sin modificar los pesos en disco ni recuantizar.
- Compatibilidad con el checkpoint NVFP4 oficial de Meta y con el release BF16.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servicio de inferencia en NVFP4 sin rechazos: aplicar el parche sobre `meta-models/Muse-Glimmer-1.5-30B-NVFP4` en el motor Plus (`[model] ablit = "on"`) para servir el modelo con la cuantización oficial intacta y sin recuantizar, manteniendo el rendimiento del checkpoint NVFP4.
- Investigación en interpretabilidad: el fichero expone la dirección de rechazo `r`, las ganancias de normalización y los coeficientes por capa, lo que permite estudiar cómo se representa el rechazo en el flujo residual y validar hipótesis sobre edición de comportamiento.
- Evaluación de robustez de salvaguardas: servir el modelo con y sin el parche (`ablit = "on"` frente a `off`) para medir el impacto de la edición en tasas de rechazo, calidad y alucinación, con la ventaja de que el forward sin parche queda inalterado.
- Integración en stacks propios: aplicar `x − s v vᵀ x` a la salida de `o_proj` y `down_proj` de cada capa antes de su normalización posterior en frameworks personalizados, usando solo los tensores `V` y `s`.
- Generación de contenido sin restricciones de rechazo en entornos controlados: casos de redacción creativa, análisis de contenido sensible o simulación de escenarios donde el modelo original declina responder, asumiendo la responsabilidad legal y de política de uso.
- Auditoría de cuantización: comparar el comportamiento del parche sobre BF16 y sobre NVFP4, dado que las ganancias del checkpoint NVFP4 difieren ligeramente de las del release BF16 pero producen direcciones con coseno ≥ 0,999999 en los 104 escritores.
- Reproducibilidad de artefactos: el motor Plus descarga el fichero con verificación sha256 en `ablit/`, lo que facilita despliegues reproducibles del parche en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que las mediciones de OpenUncensored no se han repetido y solo reporta verificaciones numéricas de equivalencia del parche (diferencias en el último bit en 120 de 27 262 976 valores en la capa 28 y 79 en la capa 0; coseno ≥ 0,999999 entre direcciones calculadas con las ganancias del checkpoint NVFP4 y las del fichero en los 104 escritores).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del formato del checkpoint base (BF16 o NVFP4) y de la longitud de contexto.
- GPU recomendadas: no disponible. El parche se aplica en FP32 sobre los 104 escritores, lo que añade un coste computacional marginal frente al forward del modelo base.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: motor Plus para Muse Glimmer 1.5 (`[model] ablit = "on"`, descarga con verificación sha256 en `ablit/`); en otros stacks, aplicar manualmente `x − s v vᵀ x` a la salida de `o_proj` y `down_proj` antes de la normalización posterior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Edición de rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plus-Ten/Muse-Glimmer-1.5-Uncensored-Edit | 30B (parche sobre base) | No disponible | Sí, en tiempo de ejecución (104 escritores) | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | No disponible | Sí, horneada en BF16 | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | 30B | No disponible | No | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | No disponible | No | Apache 2.0 | Hugging Face |

La diferencia clave frente a la versión horneada de OpenUncensored es que este repositorio no redistribuye pesos completos: aplica la misma edición (el fichero es byte a byte el de OpenUncensored en el commit `c3dfca9f`) en tiempo de ejecución, lo que permite servir el checkpoint NVFP4 oficial sin recuantizar y desactivar la edición sin cambiar el forward.

## Limitaciones y advertencias

- La edición elimina los rechazos del modelo: responderá a peticiones que el original declina. El uso y el contenido generado son responsabilidad del usuario y deben cumplir la legislación aplicable, la licencia Apache 2.0 y la política de uso de Meta (`USAGE_POLICY.md`).
- Sesgos conocidos: no disponibles en la información proporcionada; al eliminar salvaguardas es esperable un aumento de contenido sensible o sesgado, pero no se documentan mediciones.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la política de uso de Meta se incluye sin modificar y debe respetarse.
- Caveat de producción: el parche debe aplicarse en FP32 a la salida de `o_proj` y `down_proj` antes de la normalización posterior; aplicarlo en otro punto o en otra precisión puede degradar la calidad. Las ganancias del checkpoint NVFP4 difieren ligeramente de las del release BF16, aunque la dirección resultante coincide con coseno ≥ 0,999999.
- El repositorio tiene 0 descargas y 0 likes y un tamaño de 0,0 GB en el momento de la consulta; no incluye pesos completos, por lo que requiere descargar aparte el modelo base.
- Las mediciones de OpenUncensored no han sido repetidas por el autor del parche.

## Enlaces

- Repositorio del parche: https://huggingface.co/Plus-Ten/Muse-Glimmer-1.5-Uncensored-Edit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint NVFP4 oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Versión horneada de OpenUncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (commit `c3dfca9f`)
- Licencia Apache 2.0: https://huggingface.co/Plus-Ten/Muse-Glimmer-1.5-Uncensored-Edit/blob/main/LICENSE
- Política de uso de Meta: https://huggingface.co/Plus-Ten/Muse-Glimmer-1.5-Uncensored-Edit/blob/main/USAGE_POLICY.md
