# SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF es una cuantizacion GGUF de la familia Qwen4, concretamente de la variante 35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token). El modelo base original es Qwen/Qwen4-35B-A3B, distribuido por ISTA-DASLab en formato GSQ-RCO, y esta version la publica el usuario SC117 en Hugging Face bajo licencia Apache 2.0.

La particularidad de esta ficha es que se trata de una version "abliterated": se han modificado quirurgicamente 78 tensores de las capas residuales intermedias (L8-L33) para eliminar los mecanismos de rechazo del modelo original, manteniendo el resto de los 911 tensores byte-identicos al modelo base. Ademas, incorpora dos cuantizaciones de baja VRAM (IQ3_XXS a 14,03 GB y IQ2_S a 11,88 GB) pensadas para tarjetas graficas de 16 GB y 12 GB respectivamente, lo que la hace accesible en hardware de consumo.

El modelo conserva la capa de decodificacion especulativa MTP (Multi-Token Prediction) de Qwen4, sincronizada con la actualizacion oficial del 7 de diciembre de 2026. Su relevancia actual radica en ofrecer una variante sin censura de un MoE de ultima generacion en un tamano manejable para GPU de consumo, con auditoria criptografica (blake2b) de los tensores no modificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con capa MTP de decodificacion especulativa |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo) |
| Parametros activos | A3B (aproximadamente 3B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (14,03 GB), IQ2_S (11,88 GB); el repo UD-GGUF asociado ofrece 4-bit o superior |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un denso equivalente. Incluye una capa MTP (Multi-Token Prediction) de 30 tensores en Q4_K que actua como borrador para decodificacion especulativa, acelerando la generacion. La cuantizacion GSQ-RCO del modelo base combina precision mixta con una recodificacion exacta por tensor (RCO) para preservar la calidad en tipos GGML de baja precision.

El proceso de abliteration de esta version modifica exactamente 78 tensores escritores de residuos en las capas L8-L33 (26 capas x 3 escritores) mediante una receta Rank-2 denominada P3, proyectandolos desde BF16 sin perdida y recodificandolos a tipos RCO exactos. Los 833 tensores restantes (incluyendo pesos GSQ fuera de L8-L33, el token_embd en BF16 y la capa MTP) permanecen byte-identicos al modelo base, con verificacion blake2b documentada. No se dispone de informacion sobre el dataset de entrenamiento original de Qwen4-35B-A3B ni sobre el proceso de RLHF/DPO aplicado por el desarrollador original.

## Capacidades

- Generacion de texto en ingles y chino con calidad de modelo de gran escala.
- Razonamiento multi-paso y cadenas de pensamiento (el modelo base Qwen4 soporta modo thinking con etiquetas think).
- Generacion de codigo y matematicas, herencia de la familia Qwen4.
- Decodificacion especulativa mediante capa MTP para acelerar la inferencia.
- Sin mecanismos de rechazo (abliterated): responde a peticiones que el modelo original rechazaria.
- Compatibilidad con llama.cpp y ecosistema GGUF (Ollama, LM Studio, etc.).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta variante.
- Capacidades de agente y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un MoE de 35B sin capas de rechazo, comparando respuestas con el modelo base para analizar que tensores codifican la negativa.
- Despliegue en GPU de consumo de 12-16 GB: la cuantizacion IQ2_S (11,88 GB) o IQ3_XXS (14,03 GB) permite ejecutar un MoE de 35B en tarjetas como RTX 4060 Ti 16 GB o RTX 4070, algo inviable con el modelo en BF16.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido adulto donde los filtros del modelo original resultan limitativos, con la advertencia legal correspondiente.
- Procesamiento de texto en ingles y chino: traduccion, resumen y analisis de documentos bilingues aprovechando el soporte nativo de ambos idiomas.
- Prototipado rapido con llama.cpp: integracion en pipelines locales de generacion de texto mediante la libreria GGUF, sin dependencia de APIs en la nube.
- Experimentacion con decodificacion especulativa: la capa MTP sincronizada permite medir el speedup de la generacion especulativa en hardware modesto.
- Fine-tuning ligero sobre la base abliterated: punto de partida para adaptaciones especificas (estilo, dominio) sin tener que neutralizar primero los rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,88 GB para IQ2_S y 14,03 GB para IQ3_XXS, segun la model card (valores "On-GPU").
- GPU de 12 GB: IQ2_S cabe en RTX 3060 12 GB, RTX 4070, RTX 4070 Ti.
- GPU de 16 GB: IQ3_XXS cabe en RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080.
- GPU profesionales: A100, H100 y RTX 4090 soportan ambas cuantizaciones con margen amplio para contexto largo y KV cache.
- Despliegue: llama.cpp es el runtime nativo del formato GGUF; tambien compatible con Ollama y LM Studio. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles en la informacion proporcionada; la capa MTP deberia reducir la latencia frente a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF (IQ2_S, IQ3_XXS) | Abliterated, baja VRAM, MTP |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Modelo base sin abliteration |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original con alineacion |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF 4-bit+ | Variante abliterated de mayor precision |

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtro. No apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion, especialmente en las cuantizaciones IQ2_S e IQ3_XXS, donde la perdida de precision puede degradar la coherencia en comparacion con el modelo en BF16.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por una variante sin censura puede vulnerar normativas locales (por ejemplo, en la UE) y exime al autor de responsabilidad.
- Las cuantizaciones de 2-3 bits sacrifican calidad frente al modelo original; para produccion con requisitos de fidelidad se recomienda la variante UD-GGUF de 4 bits o superior.
- No se dispone de informacion sobre el contexto maximo soportado ni sobre el rendimiento en tool calling o tareas de agente.
- La sincronizacion MTP se verifico el 7 de diciembre de 2026; actualizaciones posteriores del modelo base Qwen4 podrian no estar reflejadas.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base (cuantizado): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante UD-GGUF (4-bit+): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF/blob/main/README.zh-CN.md
- Paper referenciado (arxiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arxiv:2605.00649): https://arxiv.org/abs/2605.00649
