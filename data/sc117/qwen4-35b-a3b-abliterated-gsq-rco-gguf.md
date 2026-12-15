# SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. La publica el usuario SC117 sobre el modelo base ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, aplicando una modificacion conocida como "abliteration" que elimina o reduce los mecanismos de rechazo del modelo original, dando lugar a una variante sin censura ("uncensored").

La relevancia de esta ficha radica en que combina tres tecnicas: cuantizacion de precision mixta GSQ (probablemente "Group-wise Scaled Quantization"), reordenacion de canales RCO y un transplante de tensores ("tensor-transplant") para producir una version abliterated del modelo. El modelo esta orientado a generacion de texto en ingles y chino, se distribuye bajo licencia Apache-2.0 y esta pensado para su uso con llama.cpp y otras herramientas compatibles con GGUF.

Con 442.248 descargas y 174 "likes" en el momento de la consulta, el modelo ha tenido una adopcion notable dentro de la comunidad de modelos locales, probablemente por su tamano manejable (3B activos) y su naturaleza sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; incluye MTP (multi-token prediction) segun tags |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (A3B, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones mixtas GSQ; se mencionan IQ3_XXS e IQ2_S en la model card |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 58,8 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts (MoE) de tipo transformer, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Los tags de la model card mencionan explicitamente "moe", "mixture-of-experts", "mixed-precision" y "mtp" (multi-token prediction), lo que sugiere que el modelo base incorpora prediccion multi-token como innovacion de decodificacion. El modelo base es ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, y esta version concreta anade la modificacion "abliterated" y un "tensor-transplant".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. Tampoco se detallan las caracteristicas tecnicas de GSQ (cuantizacion de precision mixta) ni de RCO (reordenacion de canales), mas alla de lo que indican los nombres y los tags. La modificacion "abliterated" se aplica tipicamente mediante tecnicas de ortogonalizacion de direcciones de rechazo en los pesos, pero la model card no proporciona detalles del procedimiento concreto empleado.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo (capacidades esperables en un modelo Qwen4, aunque no se detallan en la model card).
- Soporte de decodificacion con prediccion multi-token (MTP) segun los tags.
- Variante "uncensored": el proceso de abliteration elimina o reduce los rechazos del modelo, permitiendo generar contenido que el modelo original rechazaria.
- Compatible con llama.cpp y el ecosistema GGUF.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de texto creativo sin restricciones: la variante abliterated permite generar narrativa, dialogos o contenido que el modelo original rechazaria por politicas de seguridad, util en proyectos de escritura creativa o investigacion sobre comportamiento de modelos.
- Investigacion sobre seguridad y alineamiento: comparar el comportamiento del modelo abliterated frente al original permite estudiar como la eliminacion de direcciones de rechazo afecta a la utilidad, la coherencia y la tendencia a generar contenido danino.
- Despliegue local en equipos de consumo: al ser un MoE con 3B parametros activos y cuantizaciones GGUF de baja precision (IQ2_S, IQ3_XXS), el modelo puede ejecutarse en GPUs consumer con VRAM limitada mediante llama.cpp.
- Procesamiento de texto bilingue ingles-chino: el soporte nativo de ambos idiomas lo hace adecuado para tareas de traduccion, resumen o generacion en entornos donde se mezclan ambos idiomas.
- Evaluacion de tecnicas de cuantizacion: la combinacion GSQ + RCO + tensor-transplant permite estudiar el impacto de estas tecnicas en la calidad del modelo frente a cuantizaciones estandar.
- Prototipado rapido de aplicaciones de generacion de texto: la disponibilidad en GGUF y su integracion con llama.cpp facilitan la experimentacion en local sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. Con cuantizaciones IQ2_S o IQ3_XXS de un modelo de 35B parametros, el peso en disco y en VRAM se situa aproximadamente entre 12 y 16 GB, aunque la model card no proporciona cifras exactas por archivo.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo, cabria esperar que quepa en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) en cuantizaciones bajas, y en GPUs de datacenter (A100, H100) sin problema, pero no hay datos confirmados.
- Cabe en consumer GPU: probablemente si en cuantizaciones IQ2_S/IQ3_XXS, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp (mencionado en los tags), y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio, etc.).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B | 3B | no disponible | Apache-2.0 | GGUF en Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (base) | 35B | 3B | no disponible | Apache-2.0 (segun base) | GGUF en Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B | 3B | no disponible | Apache-2.0 | GGUF en Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-Strata | 35B | 3B | no disponible | Apache-2.0 | Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-Basalt | 35B | 3B | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina o reduce los mecanismos de rechazo del modelo original, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; no es adecuada para aplicaciones en produccion orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar informacion falsa con apariencia de veracidad; no hay datos especificos sobre su tasa de alucinacion.
- La modificacion abliterated puede degradar la calidad general del modelo respecto al original, aunque no hay datos cuantitativos que lo confirmen.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y las tecnicas de abliteration pueden tener implicaciones eticas y legales que el usuario debe evaluar.
- La cuantizacion de baja precision (IQ2_S, IQ3_XXS) puede degradar la calidad de las respuestas frente a pesos en precision completa.
- No se documentan limitaciones de contexto porque la longitud de contexto no esta disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante UD: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF/blob/main/README.zh-CN.md
