# SC117/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantización GGUF "abliterated" (sin rechazo) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario SC117. Se trata de un modelo de mezcla de expertos (MoE) de 35B parámetros totales con unos 3B activos por token, que además incorpora un módulo de visión y un mecanismo MTP (multi-token prediction), empaquetado en formato GGUF para su uso con llama.cpp y otras herramientas compatibles.

La modificación principal consiste en una "abliteración" por trasplante de tensores: se han alterado exactamente 78 proyecciones de escritura del flujo residual en las capas L8–L33, mientras que los 834 tensores restantes (de 912 totales) permanecen byte-idénticos al modelo oficial. El objetivo es eliminar los mecanismos de rechazo del modelo base, produciendo una variante "uncensored" orientada a red-teaming y usos sin restricciones de contenido.

El modelo se distribuye bajo licencia Apache-2.0, soporta inglés y chino, y está pensado para despliegue local en cuantizaciones dinámicas. Su relevancia actual radica en que combina un MoE eficiente, contexto largo, capacidades multimodales y una ventana de contexto extensa en un paquete GGUF de fácil ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con módulo de visión y MTP (multi-token prediction) |
| Parametros totales | 35B (34.531.328 según safetensors del dato real) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible (etiquetado como "long-context") |
| Tipos de cuantizacion | GGUF dinámico (UD, 9 tiers); también GSQ-RCO (12–16 GB) y NVFP4 en repos derivados |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama-cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia frente a un denso equivalente. Incorpora un módulo de visión (pipeline image-text-to-text), un componente adicional descrito como "20.5B per-layer n-gram PLE" y un mecanismo MTP (multi-token prediction) que permite decodificación especulativa y generación más rápida. El modelo base fue desarrollado por Alibaba Qwen; los detalles de composición del dataset de entrenamiento, número de tokens y proceso de alineación (RLHF/DPO) no están disponibles en la información proporcionada.

La variante abliterated de SC117 aplica un trasplante de tensores directo sobre BF16 sin pérdida: se modifican 78 proyecciones de escritura del flujo residual en las capas L8–L33 (26 capas × 3 escritores) y se recuantizan con la imatrix oficial de Unsloth a los tipos GGML originales por capa. El resto de tensores (834 de 912) permanecen byte-idénticos al modelo oficial, con auditoría blake2b que reporta 0 errores y un delta de tamaño de ±0 B. El 2026-12-07 se sincronizaron sin pérdida los pesos MTP oficiales mediante injerto in-place de `blk.40.*` (30/30 MTP coincidentes).

## Capacidades

- Generación de texto y razonamiento multi-paso (etiquetado como "reasoning").
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Generación de código y matemáticas (heredadas del modelo base Qwen4).
- Soporte de contexto largo (etiquetado "long-context"; longitud exacta no disponible).
- Multilingüe limitado a inglés y chino.
- Modo "uncensored": ausencia de mecanismos de rechazo por abliteración, orientado a red-teaming.
- Decodificación con MTP (multi-token prediction) para acelerar la generación.
- Compatibilidad con llama.cpp y ecosistema GGUF.

## Casos de uso

- Red-teaming y evaluación de seguridad: la variante abliterated permite probar la robustez de filtros y salvaguardas sin que el modelo rechace peticiones, útil para auditar sistemas de moderación.
- Investigación sobre alineación: comparar el comportamiento del modelo abliterated frente al oficial permite estudiar qué representaciones internas codifican el rechazo en las capas L8–L33.
- Despliegue local en estaciones de trabajo: el formato GGUF con cuantización dinámica permite ejecutar un MoE de 35B (3B activos) en hardware de consumo, con llama.cpp u Ollama.
- Asistentes multimodales: el pipeline image-text-to-text permite describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas en entornos locales.
- Generación de código en pipelines internos: integrable vía llama.cpp en flujos de CI/CD o asistentes de IDE autoalojados, sin dependencia de API externa.
- Procesamiento de documentos largos en inglés o chino: gracias al contexto largo y al soporte bilingüe, adecuado para resumen y extracción sobre corpus extensos.
- Experimentación con decodificación especulativa: el MTP permite medir ganancias de throughput en inferencia local frente a decodificación autoregresiva estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo derivado GSQ-RCO ocupa 12–16 GB, lo que da una referencia para cuantizaciones agresivas. Las cuantizaciones UD de mayor calidad requerirán más memoria (el repo completo pesa 488,6 GB por incluir todos los tiers).
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del MoE (3B activos), cuantizaciones bajas podrían caber en GPUs de consumo con suficiente VRAM.
- ¿Cabe en GPU de consumo? Probable en cuantizaciones de 12–16 GB (según el repo GSQ-RCO); el resto de tiers depende del nivel de cuantización elegido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; el MTP puede mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD (este) | 35B | ~3B | no disponible | apache-2.0 | GGUF |
| Qwen4-35B-A3B (oficial) | 35B | ~3B | no disponible | apache-2.0 | safetensors/GGUF |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | ~3B | no disponible | apache-2.0 | GGUF |

La diferencia principal frente al oficial y a la versión de Unsloth es la abliteración (78 tensores modificados) y la cuantización dinámica; el rendimiento en benchmarks de los tres no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, sesgado o inapropiado; no es apto para producción orientada al público sin moderación externa.
- Riesgo de alucinación inherente al modelo base; la modificación no lo mitiga.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- La longitud de contexto exacta no está documentada en la información disponible.
- Aunque la licencia es Apache-2.0, el uso comercial de una variante "uncensored" conlleva riesgos legales y reputacionales según jurisdicción y caso de uso.
- El repo completo pesa 488,6 GB por incluir 9 tiers de cuantización; conviene descargar solo el archivo GGUF necesario.
- La auditoría blake2b y la sincronización MTP son afirmaciones del autor; no verificadas de forma independiente en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
