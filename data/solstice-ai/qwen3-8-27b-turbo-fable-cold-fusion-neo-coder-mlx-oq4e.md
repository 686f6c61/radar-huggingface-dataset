# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ4e

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER es una cuantización de precisión mixta en formato Apple MLX (oQ4e) del modelo base de DavidAU, un merge de la familia Qwen3.8 de 27B orientado a razonamiento, código y uso de agentes. La publica Solstice-AI como release de servicio para Apple Silicon, con el objetivo de comprimir la red completa de 27B en unos 17 GB de RAM para que funcione en MacBook de 16 GB y 24 GB mediante los runtimes Anvil y MLX-LM.

El modelo hereda del base una arquitectura híbrida de atención lineal (Gated Delta Recurrent Network en el 75 % de las capas) combinada con GQA global en el 25 % restante, lo que reduce la complejidad de memoria del contexto largo. Declara 262 144 tokens de contexto nativo y un total de 27 781 427 952 parámetros según los pesos en safetensors.

Su relevancia actual reside en dos factores: por un lado, la posibilidad de ejecutar un modelo de razonamiento de 27B con contexto de 262K en hardware de consumo Apple; por otro, el empaquetado «uncensored» (Project Heretic) que elimina los vectores de rechazo, algo que interesa a equipos de seguridad y desarrollo de sistemas pero que conlleva riesgos de alineación importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 75 % capas de atención lineal GDN (Gated Delta Recurrent Network) + 25 % GQA global; merge GAIN de pesos |
| Parametros totales | 27 781 427 952 (~27,8B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 262 144 tokens (262K) nativo |
| Tipos de cuantizacion | oQ4e (4 bits de precisión mixta calibrada con importance matrix); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato Apple MLX (oQ4e); repositorio de 17,0 GB |
| Pipeline | image-text-to-text |
| Libreria | mlx |
| Modelo base | DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU |

## Arquitectura y entrenamiento

El modelo parte de un transformer híbrido en el que el 75 % de las capas emplean atención lineal del tipo Gated Delta Recurrent Network, con complejidad de memoria O(1) respecto a la longitud de secuencia, y el 25 % restante usa Grouped-Query Attention global. Esta combinación busca mantener la calidad de recuperación de la atención completa en las capas críticas mientras se abarata el coste del contexto de 262K tokens. Sobre esa base, DavidAU aplica un merge de pesos denominado Cold Fusion GAIN (Guided Activation Interleaved Normalization), que combina checkpoints de razonamiento sin degradación declarada, y una abliteración de alineación (Project Heretic) que elimina los vectores de rechazo del modelo original.

La cuantización de Solstice-AI es una oQ4e no uniforme: los pesos se distribuyen en 4 bits salvo cabezas de atención y proyecciones de router seleccionadas, que se mantienen a mayor profundidad de bits según el informe de importance matrix (`oq_imatrix_report.json`). El resultado ocupa 17,02 GB y preserva, según el autor, 719 puntos en ARC-C frente a los 735 de la versión de 8 bits. También se integra una cabeza de decodificación especulativa (MTP, Multi-Token Prediction) de doble flujo que genera dos tokens por pasada, con una aceleración declarada de 1,72x a 2,20x en Apple Silicon. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de varios pasos, con modo de cadena de pensamiento (etiquetas think) según los tags del modelo.
- Generación y depuración de código, incluyendo tareas de repositorio completo (tags swe-bench y swe-bench-pro).
- Razonamiento científico y abstracción de nivel avanzado (resultados declarados en ARC-C y ARC-E).
- Seguimiento de restricciones complejas en instrucciones (IFBench) y flujos de trabajo multiarchivo de largo horizonte (CoWorkBench).
- Control de sistemas operativos y autonomía en entornos de escritorio y móviles (OSWorld-Verified, AndroidWorld).
- Capacidades multimodales de entrada imagen-texto según el pipeline declarado (image-text-to-text).
- Soporte de tool calling y function calling implícito en los escenarios de agentes evaluados (no se detalla el esquema exacto en la información disponible).
- Multilingüe limitado a inglés y chino.
- Decodificación especulativa con MTP para acelerar la inferencia en Metal.

## Casos de uso

- Agente de ingeniería de software: el modelo puede resolver incidencias sobre repositorios completos y ejecutar parches en pipelines de CI/CD, aprovechando su contexto de 262K para cargar árboles de proyecto y trazas de error sin truncar.
- Asistente de programación en local para desarrolladores con MacBook: al ocupar 17 GB, cabe en equipos de 24 GB y permite autocompletado, revisión de código y explicación de diffs sin enviar código a la nube.
- Automatización de tareas de escritorio: con los resultados declarados en OSWorld-Verified y AndroidWorld, puede emplearse en agentes que operan interfaces gráficas, rellenan formularios o gestionan flujos administrativos repetitivos.
- Análisis de documentos largos: informes técnicos, expedientes o bases de código de gran extensión caben en la ventana de 262K tokens, lo que permite resumir y extraer conclusiones sin fragmentar el material.
- Investigación en seguridad ofensiva y análisis de sistemas: el carácter «uncensored» del modelo permite explorar escenarios de explotación y hardening sin los rechazos del modelo original, siempre bajo un marco de uso autorizado.
- Razonamiento científico asistido: la puntuación declarada en ARC-C (735 en 8 bits, 719 en esta cuantización) lo hace adecuado para preguntas de abstracción científica en entornos educativos o de investigación.
- Generación de documentación técnica multilingüe inglés-chino: útil para equipos con documentación en ambos idiomas, aunque no cubre castellano de forma nativa.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y no han sido verificados de forma independiente. Se presentan tal cual, con la advertencia de que las cifras de ARC-C y ARC-E se expresan en puntuación absoluta y no en porcentaje.

| Suite | Enfoque | Modelo (esta cuantización) | Claude Opus 4.6 Max | Diferencia |
|---|---|---|---|---|
| SWE-bench Pro | Ingeniería de software agéntica | 61,7 % | 53,4 % | +8,3 |
| LiveCodeBench v6 | Resolución de problemas en tiempo real | 90,3 % | 88,8 % | +1,5 |
| QwenSWEBench | Depuración de repositorio completo | 79,0 % | 63,8 % | +15,2 |
| OSWorld-Verified | Control de SO de escritorio | 84,3 % | 72,7 % | +11,6 |
| AndroidWorld | Autonomía en SO móvil | 81,9 % | 62,0 % | +19,9 |
| IFBench | Seguimiento de restricciones complejas | 79,5 % | 62,5 % | +17,0 |
| CoWorkBench | Flujos multiarchivo de largo horizonte | 70,7 % | 68,2 % | +2,5 |
| ARC-C | Abstracción científica | 735 (8 bits) / 719 (4 bits) | ~710-720 | Nivel frontier |
| ARC-E | Razonamiento de sentido común | 882 | ~870 | Superior |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras suites estándar de conocimiento general.

## Requisitos de hardware

- VRAM/RAM estimada: 17,02 GB para los pesos en oQ4e; el contexto de 262K requiere memoria adicional para la caché KV, aunque la atención lineal GDN reduce su crecimiento respecto a un transformer clásico.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor indica funcionamiento en MacBook de 16 GB y 24 GB. No se declara soporte para GPU NVIDIA o AMD en esta cuantización concreta.
- Cabe en GPU de consumo: sí, en equipos Apple con 16 GB o más de memoria unificada; no se garantiza en GPU discretas de consumo por el formato MLX.
- Opciones de despliegue: Anvil Runtime (Metal, recomendado por el autor, con API y gestión de registro), MLX-LM; llama.cpp, Ollama, vLLM y TGI no se mencionan como compatibles con este checkpoint.
- Latencia y throughput: el autor declara una aceleración de 1,72x a 2,20x gracias a la decodificación especulativa MTP en Apple Silicon, sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TURBO-Fable-Cold-Fusion (esta cuantización) | ~27,8B | 262K | Apache 2.0 | MLX oQ4e, 17 GB | Orientado a código y agentes, sin rechazos |
| Modelo base DavidAU (sin cuantizar) | ~27,8B | 262K | Apache 2.0 | Safetensors completo | Mayor precisión, más memoria |
| Claude Opus 4.6 Max | no disponible | no disponible | Propietaria | API | Referencia de comparación del autor; los márgenes declarados no están verificados |
| Qwen3 estándar de tamaño similar | no disponible | no disponible | Apache 2.0 | Múltiples formatos | Alternativa sin merge ni abliteración |

La comparación con modelos de la familia Qwen3 originales no puede cuantificarse porque la información disponible no incluye sus especificaciones exactas.

## Limitaciones y advertencias

- Los benchmarks declarados proceden del autor y no se han replicado de forma independiente; deben tomarse con cautela, especialmente las comparaciones con Claude Opus 4.6 Max.
- El modelo está abliterado (Project Heretic): no rechaza peticiones potencialmente dañinas, lo que exige controles de uso y revisión legal antes de desplegarlo en producción.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de 27B, agravado por la eliminación de mecanismos de rechazo que podrían haber filtrado respuestas inseguras.
- La cuantización de 4 bits puede degradar tareas de razonamiento fino; el propio autor reconoce una caída de 735 a 719 en ARC-C respecto a 8 bits.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay soporte declarado para CUDA ni ROCm en este checkpoint.
- El pipeline image-text-to-text sugiere capacidades multimodales, pero la información disponible no detalla el codificador visual ni su calidad.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los checkpoints fusionados antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ4e
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Repositorio de reproducción: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ4e/tree/main/reproduce
- Runtime Anvil: https://github.com/Solstice-Labs/anvil
- Instalador de Anvil: https://anvil-llm.github.io/anvil/install.sh
