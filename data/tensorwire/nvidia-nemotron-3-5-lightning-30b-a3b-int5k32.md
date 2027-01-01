# tensorwire/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-int5k32

## Resumen

`tensorwire/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-int5k32` es una cuantización a 5 bits del modelo `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, realizada por el usuario tensorwire y publicada en Hugging Face. El modelo original lo desarrolla NVIDIA y, por su nombre y sus etiquetas (`nemotron_h`, `nemotron-3`), se trata de un modelo de lenguaje conversacional con arquitectura híbrida que combina capas Mamba y atención, con un total de 52 capas y variantes MoE (los ficheros incluyen "expertos" y "router").

Esta versión concreta no es un modelo nuevo: es una reformateo y cuantización del modelo base a un formato propietario denominado `int5k32` (5,5 bits por peso), con un diseño de bloques similar al Q5_K de llama.cpp pero con orden de bytes propio. El repositorio ocupa 22,72 GB y no es directamente cargable por transformers ni vLLM; requiere el motor Tensorwire.

Su relevancia es práctica: permite ejecutar un modelo de la familia Nemotron 3.5 en entornos con menos memoria que el BF16 original, a costa de perder la compatibilidad con el ecosistema estándar y de introducir diferencias numéricas frente a los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Nemotron-H (Mamba + atención); el nombre indica MoE con 30B totales y 3B activos (sin verificar en la ficha) |
| Parametros totales | 30B según el nombre del modelo base; no verificado en la model card |
| Parametros activos | 3B según el nombre del modelo base; no verificado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5,5 bits por peso), FP16 y FP32 para tensores auxiliares |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors con diseño propio por capas (52 ficheros `L00000`–`L00051.safetensors` más `skeleton.safetensors`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Nemotron-H de NVIDIA (etiqueta `nemotron_h`), con 52 capas según la organización de los ficheros de esta cuantización. La model card menciona explícitamente "capas Mamba", "expertos" y "router", lo que confirma una arquitectura híbrida con bloques de estado espacial (Mamba) combinados con atención y capas MoE con enrutado. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La cuantización de tensorwire aplica `int5k32` a las capas lineales, los expertos, el router y la cabeza de salida: cada fila de una matriz de pesos se divide en grupos de 256 pesos, y cada grupo en 8 bloques de 32; cada peso es un entero de 5 bits, cada bloque tiene una escala y un mínimo de 6 bits, y cada grupo dos factores FP16 (5,5 bits por peso efectivos). La estructura de bloques equivale al Q5_K de llama.cpp, pero con un orden de bytes propio. La embedding, las normas y el sesgo del router se guardan en FP16 (el sesgo del router se rebajó de FP32 a FP16), y seis tensores pequeños de cada capa Mamba permanecen en FP32. Se eliminaron las capas draft del original (`mtp.layers.*`, 270 tensores), aunque `config.json` sigue declarando `num_nextn_predict_layers`.

## Capacidades

- Generación de texto y modo conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código: no confirmado en la información disponible.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas aparece vacío en la ficha de Hugging Face).
- Capacidades especiales: el modelo base incluye capas draft MTP (multi-token prediction), pero han sido eliminadas en esta cuantización, por lo que no están disponibles aquí.
- Ejecución restringida: solo operativo con el motor Tensorwire; no es cargable por transformers ni vLLM en este formato.

## Casos de uso

- Despliegue en GPU de memoria reducida: la cuantización a 5,5 bits reduce el peso de los pesos frente al BF16 original (22,72 GB en total), lo que permite servir el modelo en aceleradores con menos VRAM usando el motor Tensorwire.
- Investigación sobre cuantización de modelos híbridos MoE/Mamba: este repositorio documenta con precisión el esquema de bloques, las precisiones por tensor y las pérdidas introducidas (rebajado de FP16, sesgo del router), lo que lo hace útil como objeto de estudio de la degradación con cuantización de 5 bits.
- Evaluación comparativa frente al original BF16: por la advertencia explícita de la model card de que los benchmarks del modelo base no aplican a esta forma, el repositorio sirve como base para medir la brecha de calidad entre pesos BF16 e int5k32.
- Uso interno en entornos ya basados en Tensorwire: equipos que despliegan varios modelos a través de este motor pueden servir Nemotron 3.5 Lightning sin cambiar de infraestructura.
- Prototipado de asistentes conversacionales de baja latencia: si se confirman los 3B parámetros activos del MoE, el modelo sería adecuado para chats interactivos donde se prioriza el coste por token sobre la precisión máxima.
- Verificación de integridad de artefactos: el repositorio incluye `MANIFEST.md5` y un índice de tensores por fichero, útil en pipelines de distribución de modelos que requieren comprobación de integridad por capa.
- No se recomienda su uso en producción sin el motor Tensorwire ni como sustituto directo del modelo original en pipelines basados en transformers o vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte de que las puntuaciones de benchmark de la ficha original corresponden a los pesos originales y al software de NVIDIA, no a esta cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 22,72 GB en disco (21,55 GB de tensores int5k32, 0,70 GB FP16 y menos de 0,01 GB FP32); la VRAM necesaria será igual o superior a los pesos más la caché KV y las activaciones, en función de la longitud de contexto (no disponible).
- GPU recomendadas: no disponible; el modelo base de 30B con 3B activos apunta a aceleradores profesionales con ≥24 GB de VRAM, pero la información proporcionada no lo confirma.
- Encaje en GPU de consumo: no disponible; con 22,72 GB de pesos, una GPU de 24 GB quedaría muy justa antes de contar con caché KV y overhead.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No es compatible con llama.cpp (no es GGUF), transformers ni vLLM para este layout. Para dichos entornos debe usarse `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Parametros | Contexto | Licencia | Compatibilidad de despliegue |
|---|---|---|---|---|---|
| tensorwire/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-int5k32 | int5k32, safetensors por capas | 30B (3B activos, sin verificar) | no disponible | OpenMDW-1.1 | Solo motor Tensorwire |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | BF16, safetensors estándar | 30B (3B activos, sin verificar) | no disponible | OpenMDW-1.1 | transformers, vLLM y ecosistema estándar |
| Otras cuantizaciones del mismo modelo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otras alternativas cuantizadas con las que comparar directamente en la búsqueda realizada.

## Limitaciones y advertencias

- Los pesos de 5 bits se aproximan a los originales pero no son iguales; las respuestas pueden diferir de las del modelo BF16.
- Las puntuaciones de benchmark de la ficha original no son válidas para esta cuantización.
- El sesgo del router (`e_score_correction_bias`) se rebajó de FP32 a FP16, lo que altera ligeramente sus valores y puede afectar al enrutado de expertos.
- Los tensores FP16 originales en BF16 pierden bits al convertirse; los valores muy pequeños se ven afectados.
- Se han eliminado las capas draft MTP (270 tensores), mientras `config.json` sigue declarándolas; esto puede provocar discrepancias en herramientas que lean la configuración.
- El modelo no es cargable por transformers ni vLLM en este formato; solo funciona con el motor Tensorwire.
- Las limitaciones, riesgos y consejos de uso de la model card original de NVIDIA son aplicables también a esta versión.
- La cuantización es trabajo de Tensorwire y NVIDIA no la ha revisado.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponible en la información proporcionada.
- La licencia OpenMDW-1.1 se mantiene, con el fichero LICENSE original de NVIDIA; deben revisarse las condiciones concretas de uso comercial en dicho texto, no detallado aquí.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tensorwire/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-int5k32
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Revisión del modelo base citada: `a9904d24bcc1d289a1950fa9d2b978c47cf903b9`
- Licencia OpenMDW-1.1: fichero `LICENSE` en el repositorio (no se proporciona URL externa)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
