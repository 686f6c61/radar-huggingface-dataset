# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-all

## Resumen

Qwen3.8-Flash-Next-NInfer-all es un artefacto cuantizado en formato GGUF de un modelo de mezcla de expertos (MoE) de 125.000 millones de parámetros totales y unos 6.000 millones activos por token, procedente de la familia Qwen3.8-Flash-Next. La quantización es obra del usuario WaveCut sobre el release GSQ-RCO IQ3_S de ISTA-DASLab, y está específicamente empaquetada para NInfer-all, un fork del motor de inferencia NInfer. El modelo combina 36 capas Gated DeltaNet con 12 capas de atención dispersa (QSA) y 48 capas de 512 expertos enrutados con 10 activos por token.

Su relevancia inmediata es práctica: ofrece un MoE de gran tamaño a ~3,5 bits por peso (IQ3_S) con precisión mixta por tensor, pensado para ejecutarse en GPU de gama alta de consumo y profesional (RTX 3090, RTX 5090, RTX Pro 6000), algo que no es viable con pesos BF16. Incluye además torre de visión (image-text-to-text), bloque MTP, drafter DFlash2 para decodificación especulativa y soporte de reutilización de prefijo y salida estructurada en el motor.

Su uso está muy condicionado: no funciona con builds estándar de NInfer ni con llama.cpp, requiere compilar la rama `master` de iamwavecut/ninfer-all a partir del commit 5395ec30b o usar la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (cuda12.9 para Pascal y Volta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 48 capas, 36 Gated DeltaNet + 12 sparse-attention (QSA), 512 expertos enrutados por capa con 10 activos por token |
| Parametros totales | ~125.000 millones |
| Parametros activos | ~6.000 millones |
| Longitud de contexto | no disponible (la model card no declara ventana de contexto) |
| Tipos de cuantizacion | IQ3_S agregada (~3,50 bits por peso en los pesos del transformer); precisión mixta por tensor: experts gate/up IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS; down IQ4_NL y Q2_0; router BF16; hyper-connection Q8_0; salida Q6_K e IQ4_XS; vision tower BF16 (0,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (licencia "other") |
| Formato de pesos | GGUF para NInfer v3 (engine `ninfer`, no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido basado en mezcla de expertos. Cada una de las 48 capas contiene 512 expertos enrutados con 10 activos por token, lo que da ~6.000 millones de parámetros activos sobre un total de ~125.000 millones. Alterna 36 capas Gated DeltaNet (mecanismo recurrente de decodificación eficiente) con 12 capas de atención dispersa (QSA), lo que combina eficiencia de estado y capacidad de atención selectiva. Los pesos están organizados en expert-major, de modo que cada experto ocupa un rango contiguo de bytes. El checkpoint conserva un router en BF16, proyecciones de hiperconexión en Q8_0 y normales/convolution/A_log/dt_bias en BF16/FP32 restaurados según las convenciones del exportador de llama.cpp (value heads agrupadas, `w` en vez de `1 + w`, `A_log` de `-exp(A_log)`, query y gate intercaladas por cabecera).

El artefacto mantiene bloque a bloque los bloques ggml del GGUF original de ISTA-DASLab (GSQ-RCO, ~3,50 bits por peso), por lo que el motor multiplica los bloques in-place sin recalcular el formato. Se añade una torre de visión BF16 (`mmproj-Qwen3.8-Flash-Next-BF16.gguf`, 0,9 GB, 27 bloques de ancho 1152 con fusión 2×2 de parches sobre los 2.560 del modelo de texto) que proviene de la torre Qwen3.5/3.6. Incluye el bloque MTP y el drafter DFlash2 de incoai para decodificación especulativa. La tabla de n-gramas no está en este repositorio: se referencia `WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all` con las constantes de hash y las filas IQ4_NL.

No se dispone de datos públicos de entrenamiento, número de tokens, composición del dataset ni método de alineación (RLHF/DPO) en la información disponible. Las referencias arxiv de las tags (2604.18556, 2605.00649) apuntan a la técnica GSQ-RCO, pero su contenido no está detallado en la model card.

## Capacidades

- Generación de texto multimodal: pipeline `image-text-to-text` con torre de visión, imagen y vídeo mediante el preprocesador del checkpoint.
- Razonamiento y generación de texto a través de arquitectura híbrida Gated DeltaNet + QSA.
- Codificación y matemáticas: no documentado de forma explícita en la información disponible.
- Decodificación especulativa integrada mediante bloque MTP y drafter DFlash2 (con expertos en host, NInfer usa DFlash2 salvo que `--spec` indique otra cosa).
- Reutilización de prefijo de prompt (prompt-prefix reuse) en el motor NInfer.
- Salida estructurada (structured output) soportada por NInfer.
- Hasta 64 peticiones concurrentes servidas por NInfer con este artefacto.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Idiomas: no disponibles.

## Casos de uso

- Inferencia multimodal de imágenes en local en GPU de consumo: servir el modelo con la torre de visión BF16 (0,9 GB) en RTX 3090/5090 permite describir o analizar imágenes sin salida a la nube, gracias a que IQ3_S reduce el peso de los pesos del transformer a ~3,5 bits por peso.
- Servicio de chat con contexto largo mediante prefijo reutilizado: el soporte de prompt-prefix reuse y hasta 64 peticiones concurrentes en NInfer lo hace adecuado para escenarios con prompts sistémicos repetidos (asistentes con instrucciones fijas y knowledge base).
- Backend de salida estructurada (JSON, esquemas) en pipelines internos: NInfer ofrece structured output, útil para extracción de entidades, clasificación y parsing de documentos en producción.
- Aceleración de generación con decodificación especulativa: el bloque MTP y el drafter DFlash2 permiten reducir la latencia de generación cuando se usa NInfer y el modelo ejecuta expertos en host.
- Despliegue en RTX Pro 6000 / RTX 5090 para prototipado de servicios MoE de gran tamaño: el repo (58,2 GB) cabe en estos equipos a ~3,5 bits por peso, permitiendo evaluación y desarrollo antes de mover a hardware profesional.
- Experimentación en investigación con quantification schemes: al conservar bloque a bloque los formatos ggml del GGUF original (IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q2_0, Q6_K), sirve para reproducir y comparar el comportamiento de GSQ-RCO e IQ3_S frente a otras precisiones.
- Pruebas de rendimiento de motores alternativos a llama.cpp/vLLM: útil para quienes investigan el rendimiento de NInfer-all con MoE cuantizados en distintas GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 58,2 GB (pesos cuantizados ~3,5 bits por peso + torre de visión 0,9 GB + bloque MTP y drafter DFlash2).
- VRAM estimada para inferencia: alrededor de 58-60 GB de pesos más sobrecarga de KV cache y activaciones; no se publica una estimación exacta en la model card.
- GPU recomendadas: RTX 3090, RTX 5090 y RTX Pro 6000, según las etiquetas del autor.
- Compatibilidad con GPU de consumo: los 58,2 GB de pesos no caben en una dedicada de 24 GB; conviene distribución entre varias GPUs o uso de memoria del sistema con expertos en host.
- Opciones de despliegue: NInfer-all (rama `master` desde commit 5395ec30b) o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (cuda12.9 para Pascal y Volta). No compatible con llama.cpp, Ollama, vLLM ni TGI según la model card.
- Latencia y throughput: no disponibles. Se menciona decodificación especulativa con DFlash2 y MTP, y hasta 64 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-NInfer-all (este) | ~125B / ~6B | no disponible | qwen-community-license-1.0 | NInfer-all | Hugging Face: WaveCut/...-IQ3_S-NInfer-all |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | ~125B / ~6B | no disponible | no disponible en la información | llama.cpp y NInfer v3 | HF: ISTA-DASLab/... |
| WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all | componente de tabla n-gram | no aplica | no disponible | NInfer-all | HF: WaveCut/... |

Nota: la información disponible solo permite comparar con variantes del mismo modelo base; no se dispone de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Requisito de motor muy específico: solo funciona con NInfer-all (rama `master`, commit 5395ec30b o posterior) o el contenedor `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. Builds estándar de NInfer, llama.cpp, Ollama, vLLM y TGI rechazan o no soportan estos ficheros.
- Licencia "other" (qwen-community-license-1.0): no se detallan condiciones de uso comercial en la model card; convendría leer el archivo LICENSE del repositorio antes de producción.
- Tamaño de 58,2 GB: no cabe en GPU de consumo de 24 GB en una sola, lo que limita escenarios de inferencia local a equipos de gama profesional o distribución multi-GPU.
- Ausencia de especificaciones de contexto y de datos de benchmarks impide evaluar rendimiento frente a alternativas no MoE o MoEs de menor tamaño.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe sin pruebas.
- Precisión de cuantización IQ3_S con precisiones mixtas (incluido Q2_0 en los down projections de 9 capas y Q8_0 en hiperconexiones): es esperable una pérdida de calidad frente a BF16, especialmente en tareas sensibles a precisión (matemáticas, código), aunque el autor indica que IQ3_S es la opción recomendada y "la más fuerte de las cuatro".
- La tabla de n-gramas se gestiona como repositorio separado (WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all) con verificación por SHA-256 (dd55c289...6cc3); no incluirla o usar una tabla incorrecta deshabilita el componente n-gram.
- Riesgo de alucinación: no hay datos publicados sobre la tasa de alucinación de esta quantización.
- Autor no oficial del modelo base: este es un reempaquetado de terceros de un modelo de ISTA-DASLab, sin soporte oficial de Qwen sobre el artefacto cuantizado.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-all
- Repositorio base GGUF: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla n-gram separada: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Commit mínimo requerido: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- Commit de tabla n-gram: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (cuda12.9 para Pascal y Volta)
- Contacto/patrocinio: https://selit.ski/#contact
- Papers de referencia en tags (no verificados en la información): arxiv:2604.18556 y arxiv:2605.00649
