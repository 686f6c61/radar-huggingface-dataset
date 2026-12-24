# shafire/AgentZero-Q8_0-GGUF

## Resumen

AgentZero-Q8_0-GGUF es un adaptador LoRA en formato GGUF publicado por el usuario shafire para el modelo base google/gemma-2-9b-it. No se trata de un modelo completo, sino de un fichero de pesos de adaptador (0,09 GB) que debe cargarse por separado junto con una copia GGUF del modelo base Gemma 2 9B IT. El adaptador se distribuye en cuantización mixta Q8_0/F16 y fue convertido a partir de los pesos PEFT originales del proyecto AgentZero.

El problema que resuelve es la distribución ligera y verificable de un ajuste LoRA sobre Gemma 2 9B IT sin necesidad de descargar un modelo completo duplicado. El fichero incluye sumas SHA-256, pruebas de paridad frente al adaptador F32 original y una corrección documentada de una revisión anterior defectuosa (que contenía 588 tensor F32 idénticos en los repos Q8_0 y F16). Es relevante ahora porque ejemplifica buenas prácticas de reproducibilidad y auditoría en la publicación de adaptadores GGUF, un formato poco estandarizado para LoRA.

El modelo base subyacente es Gemma 2 9B IT (arquitectura transformer densa de Google), con ventana de contexto de 8192 tokens según la documentación pública de Gemma 2. Los datos de contexto y arquitectura no se detallan en la información proporcionada para el adaptador.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer denso (Gemma 2 9B IT) |
| Parametros totales | No disponible (adaptador: 54.018.048 valores escalares; base: no disponible en la info) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (base Gemma 2: 8192 tokens según documentación pública) |
| Tipos de cuantizacion | Mixta: tensores A en Q8_0 (bloques de 32), tensores B en F16; base GGUF en Q4_K_M en el ejemplo del autor |
| Idiomas soportados | No disponibles |
| Licencia | other (Zero Public Licence v1.0, con secciones 1, 2 y 3) |
| Formato de pesos | GGUF (adaptador LoRA), base en GGUF |

Datos adicionales del fichero:

| Propiedad | Valor |
|---|---|
| Fichero | AgentZero-q8_0.gguf |
| Bytes | 85.175.104 (0,09 GB) |
| SHA-256 | f088ab86d6efeec9c6ec6686f381111969e2eedcb82a418b8ae6c462419e2b31 |
| Rango / alpha LoRA | 16 / 32 |
| Cobertura | 42 capas × 7 proyecciones × 2 factores (294 tensores A + 294 B) |
| Error Frobenius relativo | 0,3694 % frente al adaptador F32 |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 sobre 42 capas y 7 proyecciones de Gemma 2 9B IT, lo que suma 588 tensores (294 factores A y 294 factores B). Los tensores A se cuantizan en Q8_0 con bloques de 32 valores; los B se mantienen en F16 porque sus filas contiguas tienen solo 16 valores de ancho y no encajarían en bloques Q8_0 de 32 sin añadir columnas ficticias. Este diseño mixto preserva el rango y el escalado originales del entrenamiento.

Los detalles del entrenamiento del adaptador (datos, número de tokens, método de ajuste, posible RLHF o DPO) no están disponibles en la información proporcionada. La tarjeta solo documenta la conversión desde los pesos PEFT originales, la verificación de paridad frente al adaptador F32 y la corrección de una revisión anterior que servía bytes F32 con extensión Q8_0.

Como innovación destacable, el autor incluye pruebas de fidelidad de la conversión: en llama.cpp build b13335 sobre CPU, el adaptador sustituido coincidió con el adaptador F32 original en 122 de 124 elecciones de top-token en una entrada corta fija; una segunda ejecución F32 coincidió en 124 y el modelo base solo en 113.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Gemma 2 9B IT.
- Ajuste específico del proyecto AgentZero (no se detallan las tareas exactas en la información disponible).
- Soporte de chat multi-turno heredado del base instruct.
- Capacidades multilingües: no disponibles en la información del adaptador (dependen del base Gemma 2).
- Compatible con llama.cpp mediante carga separada de `--lora`.
- No se documentan tool calling, agentes, visión, audio ni modo de razonamiento explícito para este adaptador.

## Casos de uso

- Distribución ligera de adaptadores LoRA: el fichero de 0,09 GB permite compartir un ajuste sobre Gemma 2 9B IT sin duplicar los pesos base, adecuado para flujos de trabajo con múltiples adaptadores sobre un mismo modelo.
- Inferencia local con llama.cpp: se carga con `llama-cli -m gemma-2-9b-it-Q4_K_M.gguf --lora AgentZero-q8_0.gguf`, lo que permite probar el adaptador en CPU o GPU con un binario estándar.
- Auditoría de reproducibilidad en IA: el hash SHA-256, las pruebas de paridad y la corrección de la revisión previa sirven como caso práctico de verificación de artefactos de modelos en entornos de investigación.
- Despliegue en entornos con ancho de banda limitado: el tamaño reducido del adaptador facilita su descarga y sincronización mediante BitTorrent o web seed desde Hugging Face.
- Experimentación con cuantización de LoRA: la mezcla Q8_0/F16 documentada permite evaluar cómo afecta la cuantización selectiva de rangos a la fidelidad frente al F32.
- Base para ajustes derivados: al partir de pesos PEFT originales y preservar rango y escalado, el adaptador se puede usar como referencia para comparar futuras cuantizaciones en proyectos de investigación.
- Evaluación comparativa de adaptadores: el ejemplo del autor compara tres configuraciones (Q8_0, F32 y base sin adaptador) en una entrada fija, útil para diseñar pruebas de regresión en pipelines de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta pruebas de fidelidad de la conversión: coincidencia de top-token en 122 de 124 en llama.cpp build b13335 (CPU) frente al F32, 124 de 124 en una segunda ejecución F32 y 113 de 124 con el modelo base sin adaptador. El error Frobenius relativo sobre las 294 actualizaciones efectivas es de 0,3694 %. Estas cifras validan la conversión, no la calidad del modelo en tareas generales.

## Requisitos de hardware

- VRAM para el adaptador: 0,09 GB en disco; en carga ocupa el equivalente a 294 tensores A en Q8_0 y 294 B en F16 (unos 85 MB de pesos).
- VRAM del modelo base: no disponible en la información proporcionada; el ejemplo del autor usa Gemma 2 9B IT en Q4_K_M (tamaño no indicado en la ficha).
- GPU recomendadas: no disponibles en la información; el autor probó en CPU con llama.cpp build b13335.
- Cabe en GPU de consumo: no verificado por el autor; el adaptador por sí solo sí, el modelo base depende de la cuantización elegida.
- Despliegue: llama.cpp (comando `llama-cli` con `-m` y `--lora`); no se documentan otros runtimes como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Formato | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentZero-Q8_0-GGUF | Gemma 2 9B IT | LoRA GGUF (mixto Q8_0/F16) | 42 capas × 7 proyecciones, rango 16 | other (Zero Public Licence v1.0) | Hugging Face, BitTorrent, Academic Torrents |
| Adaptador AgentZero original (PEFT) | Gemma 2 9B IT | PEFT (F32) | Igual | other | Hugging Face (enlace en la tarjeta) |
| gemma-2-9b-it-GGUF (bartowski) | Gemma 2 9B IT | GGUF completo | N/A (base) | Gemma terms | Hugging Face |
| No disponible | — | — | — | — | — |

No hay más modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: requiere una copia GGUF compatible de gemma-2-9b-it-Q4_K_M.gguf; no funciona por sí solo.
- La licencia "other" corresponde a la Zero Public Licence v1.0: la sección 1 exige mantener intacta la capa de seguridad, la sección 2 restringe la exportación a estados bajo embargo del Reino Unido y la sección 3 declara que el autor no respalda forks que eliminen las secciones 1 o 2. Hay que revisar compatibilidad con uso comercial.
- La revisión anterior del fichero (previa a la corrección del 15 de diciembre de 2026) contenía 588 tensor F32 idénticos en los repos Q8_0 y F16; si se había cacheado, hay que descargar la revisión actual y verificar el digest indicado.
- Las pruebas de fidelidad se hicieron con una entrada fija corta y en una versión concreta de llama.cpp (b13335) sobre CPU; no establecen exactitud general ni compatibilidad con otros runtimes.
- No se documentan idiomas soportados, sesgos ni tasas de alucinación del adaptador; dependen del modelo base Gemma 2 9B IT.
- Se deben conservar los términos y avisos de Gemma incluidos con los pesos.
- No hay datos de benchmarks, latencia ni throughput, por lo que no se puede recomendar producción sin evaluación previa.

## Enlaces

- Ficha del modelo en Hugging Face: https://huggingface.co/shafire/AgentZero-Q8_0-GGUF
- Descarga directa del GGUF (release 5333db7a): https://huggingface.co/shafire/AgentZero-Q8_0-GGUF/resolve/5333db7a4a58888b4dc4d961269159c914269265/AgentZero-q8_0.gguf
- Torrent: https://huggingface.co/shafire/AgentZero-Q8_0-GGUF/resolve/main/AgentZero-q8_0.gguf.torrent?download=true
- Magnet URI: https://huggingface.co/shafire/AgentZero-Q8_0-GGUF/raw/main/AgentZero-q8_0.magnet.txt
- Academic Torrents: https://academictorrents.com/details/ded36614e328a4f2f20a9d5cab1deb1e924a51c7
- Pesos PEFT originales: https://huggingface.co/shafire/AgentZero/tree/1fb34817e57ebd763a13ba56d7fe4358fff43237
- Modelo base Gemma 2 9B IT: https://huggingface.co/google/gemma-2-9b-it
- GGUF base de ejemplo (bartowski): https://huggingface.co/bartowski/gemma-2-9b-it-GGUF/blob/d731033f3dc4018261fd39896e50984d398b4ac5/gemma-2-9b-it-Q4_K_M.gguf
- Build de llama.cpp b13335: https://github.com/ggml-org/llama.cpp/releases/tag/b13335
- Auditoría del fichero anterior (Zenodo): https://doi.org/10.5281/zenodo.25247752
- Revisión anterior del fichero (blob 41fa7e88): https://huggingface.co/shafire/AgentZero-Q8_0-GGUF/blob/41fa7e88f27670f7e9bbd0d83b1b0cac996fd085/AgentZero-q8_0.gguf
- Detalles de validación: VALIDATION.md y validation.json en el repositorio del modelo.
