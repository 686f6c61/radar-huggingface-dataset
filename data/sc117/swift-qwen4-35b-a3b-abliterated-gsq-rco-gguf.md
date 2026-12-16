# SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF

## Resumen

Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF es una cuantización GGUF de tipo experimental publicada por el usuario SC117 (Scorpio117) sobre el modelo base `ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF`. Se trata de una variante "abliterated" de un modelo Qwen4 de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según indica el propio nombre del repositorio (35B-A3B). El sufijo GSQ-RCO hace referencia a un esquema de cuantización de precisión mixta propio del autor, con tensor transplant y soporte de MTP (multi-token prediction) en el ecosistema llama.cpp.

El modelo está orientado a generación de texto en inglés y chino, con licencia Apache-2.0 y un tamaño de repositorio de 54,5 GB, lo que sugiere la presencia de múltiples ficheros GGUF con distintos niveles de cuantización. Su relevancia actual radica en que permite ejecutar un modelo MoE de 35B con solo 3B de parámetros activos en hardware de consumo, algo viable gracias al diseño MoE y a las cuantizaciones de baja precisión. No obstante, la model card no documenta detalles de entrenamiento, benchmarks ni hiperparámetros, y el propio autor etiqueta el modelo como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con soporte MTP (multi-token prediction) segun tags |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en esquema GSQ-RCO de precision mixta; se observa al menos IQ3_XXS en los ficheros publicados |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. Los tags del repositorio indican el uso de tensor transplant (trasplante de tensores) y MTP (multi-token prediction), técnicas habituales en el ecosistema llama.cpp para acelerar la decodificación especulativa. La variante "abliterated" implica que se ha aplicado una técnica de ablación de direcciones de rechazo en los pesos, orientada a eliminar comportamientos de negativa del modelo base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de las mencionadas en los tags. El modelo base es `ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF`, y esta ficha corresponde a una cuantización GGUF derivada de él.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y conversación multi-turno (capacidad esperada en un modelo Qwen4, aunque no documentada explícitamente).
- Soporte de decodificación especulativa mediante MTP (multi-token prediction), según los tags del repositorio.
- Compatibilidad con llama.cpp para inferencia local.
- Variante abliterated: el modelo ha sido modificado para reducir rechazos, lo que puede afectar a su comportamiento en dominios sensibles.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Inferencia local en hardware de consumo: gracias a su arquitectura MoE con solo 3B parámetros activos, el modelo puede ejecutarse en GPUs de gama alta para consumidores (por ejemplo, RTX 4090) usando cuantizaciones GGUF de baja precisión como IQ3_XXS, manteniendo un throughput razonable.
- Despliegue en entornos con VRAM limitada: las cuantizaciones GSQ-RCO de precisión mixta permiten reducir el tamaño del modelo por debajo de los 54,5 GB del repositorio completo, facilitando su carga en GPUs de 24 GB o menos según el nivel de cuantización elegido.
- Experimentación con modelos abliterated: investigadores interesados en estudiar el efecto de la ablación de direcciones de rechazo sobre el comportamiento del modelo pueden usar esta variante como punto de comparación frente al modelo base.
- Generación de texto bilingüe inglés-chino: el modelo declara soporte para ambos idiomas, lo que lo hace adecuado para tareas de traducción o generación en contextos bilingües.
- Prototipado con llama.cpp: al estar en formato GGUF, puede integrarse directamente en pipelines de inferencia local basados en llama.cpp, Ollama o servidores compatibles.
- Evaluación de cuantizaciones experimentales: el esquema GSQ-RCO y el tensor transplant son técnicas experimentales del autor, por lo que el modelo sirve como banco de pruebas para medir la degradación de calidad frente al modelo base en distintos niveles de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, un modelo MoE de 35B con cuantización IQ3_XXS ocupa aproximadamente 15-18 GB en disco, pero la VRAM necesaria depende de si se descargan todos los expertos o se usa offloading.
- GPU recomendadas: no documentadas por el autor. Por el tamaño del modelo y la cuantización, se espera que funcione en GPUs con 24 GB o más (RTX 4090, A6000) y en GPUs de datacenter (A100, H100) con mayor margen.
- Cabe en consumer GPU: probablemente sí en RTX 4090 (24 GB) con cuantizaciones bajas como IQ3_XXS, aunque no está confirmado por el autor.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama y servidores compatibles con GGUF. El tag `llama-cpp` confirma compatibilidad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Variante abliterated experimental de SC117 |
| Qwen4-35B-A3B-abliterated-UD-GGUF (SC117) | 35B / 3B activos | no disponible | Apache-2.0 | GGUF | Misma familia, cuantización UD en lugar de GSQ-RCO |
| Qwen4-35B-A3B-abliterated-Strata (SC117) | 35B / 3B activos | no disponible | Apache-2.0 | GGUF | Misma familia, esquema Strata |
| Qwen4-35B-A3B-abliterated-Basalt (SC117) | 35B / 3B activos | no disponible | Apache-2.0 | GGUF | Misma familia, esquema Basalt |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo etiquetado como experimental por el propio autor; no se recomienda su uso en producción sin validación previa.
- La variante abliterated elimina direcciones de rechazo, lo que puede incrementar la probabilidad de generar contenido inapropiado o no alineado con políticas de seguridad.
- No se documentan benchmarks ni evaluaciones de calidad, por lo que se desconoce la degradación introducida por la cuantización GSQ-RCO y por la ablación.
- La longitud de contexto no está especificada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Solo se declaran idiomas inglés y chino; el rendimiento en castellano no está garantizado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y las técnicas de ablación pueden estar sujetas a condiciones adicionales no documentadas en la ficha.
- El tamaño del repositorio (54,5 GB) sugiere múltiples ficheros GGUF; es necesario seleccionar el nivel de cuantización adecuado según el hardware disponible.
- Riesgo de alucinación no cuantificado; al no haber benchmarks, no se puede estimar su fiabilidad en tareas factuales.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/SC117
- Sitio del autor: https://sc117.org/zh/
- Página de soporte del autor: https://sc117.org/support/
- Variante UD del mismo modelo: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Estadísticas del modelo en OpenModelStats: https://openmodelstats.com/models/sc117/qwen4-35b-a3b-abliterated-ud-gguf
