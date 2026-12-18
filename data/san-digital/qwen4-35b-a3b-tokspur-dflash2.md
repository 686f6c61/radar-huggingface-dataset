# san-digital/Qwen4-35B-A3B-tokspur-DFlash2

## Resumen

DFlash2 for Qwen4-35B-A3B es un modelo borrador (drafter) para decodificación especulativa, publicado por el usuario san-digital, que se empareja con los pesos del modelo base Qwen4-35B-A3B (una arquitectura MoE de 35B parámetros totales y 3B activos) para acelerar la generación de texto en entornos locales. No es un modelo generativo autónomo: su función es proponer hasta 7 tokens candidatos por paso que el modelo objetivo verifica en paralelo en la GPU, reduciendo la latencia de inferencia sin alterar la salida final.

El repositorio contiene dos artefactos: un checkpoint en BF16 (`model.safetensors` + `config.json`, 790 MB) para el runtime tokspur y un GGUF cuantizado en Q8_0 (431 MB) para llama.cpp. Según la model card, el drafter con vocabulario de borrador de 98K alcanzó 194,26 tokens/s en un M5 Max de 128 GB con pesos Q4_K del modelo objetivo, y multiplicó por 8,1 la velocidad de generación respecto a la inferencia sin drafter en 11 pruebas, con coincidencia exacta de los 484 tokens de salida.

Su relevancia actual radica en que permite ejecutar un MoE de 35B en Apple Silicon con memoria unificada de 32 GB o más, y en que se publica bajo licencia Apache 2.0 con soporte explícito para llama.cpp y tokspur. La model card también menciona una variante de drafter para japonés en una rama separada del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificación especulativa (DFlash2) sobre Qwen4-35B-A3B (MoE); arquitectura interna del drafter no disponible |
| Parametros totales | 395.158.784 (metadatos del Hub); el modelo objetivo Qwen4-35B-A3B es de 35B |
| Parametros activos | No disponible para el drafter; 3B en el modelo objetivo (según nomenclatura A3B) |
| Longitud de contexto | 65.536 tokens en la configuración de ejemplo de llama.cpp (`-c 65536`); cobertura de borrador de 248.320 tokens en modo completo |
| Tipos de cuantizacion | BF16 (safetensors) y Q8_0 (GGUF); el modelo objetivo se usa en Q4_K |
| Idiomas soportados | Inglés (etiqueta `en`); variante japonesa en rama separada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El drafter DFlash2 propone hasta 7 tokens candidatos por paso de decodificación, que el modelo objetivo Qwen4 verifica conjuntamente en la GPU. El vocabulario de borrador puede configurarse en 98K entradas (modo `--speed-preset`) o en 248.320 entradas para cobertura completa multilingüe. La arquitectura interna del drafter no se detalla en la información disponible.

El entrenamiento partió del checkpoint de RadixArk, adaptado por Chris0105 para Surgical Loop, y san-digital realizó un piloto de 256 pasos seguido de 1.536 pasos de entrenamiento usando el modelo Qwen4 en Q4_K como profesor (destilación). Se añadieron 576 conversaciones que cubren código, matemáticas, llamadas a herramientas, datos estructurados e instrucciones multilingües, manteniendo fuera del entrenamiento los 11 prompts de evaluación y la petición Rust cacheada. Los datos incluyeron preguntas adaptadas de MBPP (CC BY 4.0) y GSM8K (MIT).

## Capacidades

- Decodificación especulativa: propone hasta 7 tokens candidatos por paso para verificación paralela por el modelo objetivo.
- Aceleración de generación en Apple Silicon: integración con Metal 3.2 (M1-M4) y Metal 4 NAX (M5, macOS 27 o posterior).
- Compatibilidad con llama.cpp: soporte mediante `--spec-type draft-dflash2` en builds con DFlash2.
- Compatibilidad con tokspur: descarga y verificación automática de los 3 shards Q4_K y del drafter BF16.
- Vocabulario de borrador configurable: 98K para código e inglés, 248.320 para cobertura completa multilingüe.
- Caché de prefijo compartida (`--shared-prefix-cache`) para reutilizar prompts entre peticiones.
- Variante japonesa: drafter específico que mejora un 6,4% la velocidad en revisión de contratos en japonés (12 turnos) frente al drafter por defecto.
- Integración con agentes: conexión con Claude Code y Codex CLI; revisión de contratos con salida a DOCX con comentarios y cambios registrados.

## Casos de uso

- Inferencia local de Qwen4-35B-A3B en Mac con memoria unificada: el drafter reduce la latencia de generación de 42,59 a 343,93 tokens/s en pruebas de tokspur 0.7.0, lo que hace viable el uso interactivo de un MoE de 35B en equipos de 32 GB o más.
- Asistentes de programación en terminal: con la caché de prefijo compartida, una petición Rust de 2.059 tokens ya cacheada devuelve el primer payload en 38 ms y los 256 tokens completos en 0,71 s en un M5 Max de 128 GB.
- Integración con agentes autónomos (Claude Code, Codex CLI): el drafter acelera las respuestas multi-turno donde el modelo objetivo encadena llamadas a herramientas y razonamiento en varios pasos.
- Revisión de contratos y documentos: la variante japonesa mejora la velocidad en revisiones de contratos de 12 turnos, y tokspur puede generar un DOCX nuevo con comentarios y cambios registrados a partir de un original de Word.
- Servicio HTTP local con llama.cpp: el ejemplo oficial levanta `llama-server` en 127.0.0.1:8080 con contexto de 65.536 tokens y un solo slot (`-np 1`), adecuado para entornos de desarrollo y pruebas.
- Evaluación de prompts largos: en la prueba del 17 de diciembre, Qwen4 leyó un prompt nuevo de 65.447 tokens y devolvió la respuesta correcta de 3 tokens en 72,3 segundos con un límite de worker de 25 GiB.
- Benchmarking y comparación de runtimes: el drafter permite medir el impacto de la decodificación especulativa en distintos chips Apple (M1 a M5) con condiciones reproducibles documentadas por el autor.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad en Anubis (mejor ejecución) | 194,26 tokens/s | M5 Max 128 GB, tokspur 0.11.0, vocabulario 98K, pesos Q4_K, 14 dic 2026 |
| Velocidad en Anubis (media de 5 ejecuciones) | 195,42 tokens/s | Incluye tokens de razonamiento |
| Aceleración frente a sin drafter | 8,1x | 11 pruebas en el mismo Mac; 484 tokens de salida idénticos |
| Velocidad con vocabulario 98K | 343,93 tokens/s | tokspur 0.7.0, solo generación |
| Velocidad sin drafter | 42,59 tokens/s | tokspur 0.7.0, solo generación |
| Velocidad en los 6 prompts puntuados | 405 tokens/s | Vocabulario 98K |
| Primer payload con prompt cacheado | 38 ms | Prompt Rust de 2.059 tokens, M5 Max 128 GB |
| Tiempo total de 256 tokens con caché | 0,71 s | Mismo entorno |
| Primer payload con prompt nuevo | 2,10 s | Mismo entorno |
| Prompt largo de 65.447 tokens | 72,3 s hasta respuesta de 3 tokens | Límite de worker de 25 GiB, M5 Max 128 GB |
| Mejora de la variante japonesa | +6,4% | Revisión de contrato de 12 turnos frente al drafter por defecto |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; las métricas publicadas son de velocidad y latencia.

## Requisitos de hardware

- Memoria unificada mínima: 32 GB en Apple Silicon según la model card; el perfil más pequeño probado usó un límite de worker de 25 GiB en un M5 Max de 128 GB.
- Espacio para modelo y drafter en llama.cpp: 33,33 GB (pesos Q4_K de Qwen4-35B-A3B más drafter Q8_0).
- Tamaño del drafter: 431 MB (GGUF Q8_0) o 790 MB (BF16 safetensors + config.json).
- Chips compatibles: M1 a M4 con Metal 3.2; M5 con Metal 4 NAX y macOS 27 o posterior. Requiere macOS 26 o posterior para tokspur.
- Opciones de despliegue: tokspur (`tokspur --model qwen4 serve --speed-preset`) y llama.cpp (revisión 8e86d543 o posterior con soporte DFlash2).
- No se dispone de datos de VRAM ni de rendimiento para GPU NVIDIA o AMD en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2 for Qwen4-35B-A3B (este) | 395M (drafter); objetivo 35B/3B activos | 65.536 en ejemplo; borrador hasta 248.320 | 194,26 tokens/s en M5 Max; 8,1x frente a sin drafter | Apache 2.0 | Hugging Face, tokspur, llama.cpp |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | No disponible | No disponible | Hugging Face (checkpoint base del entrenamiento) |
| Chris0105/Qwen4-35B-A3B-Loop-DFlash2 | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base declarado) |
| Variante japonesa del drafter | No disponible | No disponible | +6,4% frente al drafter por defecto en japonés | Apache 2.0 | Rama `japanese` del mismo repositorio |

No se dispone de datos de otros drafters comparables (por ejemplo, EAGLE o Medusa) en la información proporcionada.

## Limitaciones y advertencias

- El drafter no es un modelo autónomo: requiere emparejarse con los pesos de Qwen4-35B-A3B y un runtime con soporte DFlash2; no genera texto por sí solo.
- Cobertura lingüística limitada: la etiqueta de idioma es únicamente inglés; el japonés requiere la variante específica y el resto de idiomas solo se cubren con el vocabulario completo de 248.320 tokens.
- Dependencia de hardware Apple Silicon: las instrucciones y métricas publicadas son para Metal y macOS 26 o posterior; no hay datos de funcionamiento en GPU NVIDIA, AMD o CPU.
- Requisito de memoria elevado para el modelo objetivo: 32 GB de memoria unificada como mínimo y 33,33 GB de espacio para pesos Q4_K más drafter en llama.cpp.
- La aceleración depende de la tasa de aceptación del modelo objetivo: la ganancia de 8,1x se midió en condiciones concretas (11 pruebas, pesos Q4_K, M5 Max) y puede variar según el chip y el tipo de prompt.
- Riesgo de alucinación heredado del modelo objetivo Qwen4-35B-A3B; el drafter no corrige errores semánticos, solo acelera la decodificación.
- El repositorio tiene 2.310 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- La licencia Apache 2.0 permite uso comercial, pero los pesos del modelo objetivo deben obtenerse por separado del repositorio ggml-org/Qwen4-35B-A3B-GGUF y respetar su propia licencia.
- Los datos de entrenamiento incluyen conjuntos con licencias CC BY 4.0 (MBPP) y MIT (GSM8K), lo que exige mantener la atribución correspondiente en usos derivados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2
- Rama japonesa: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2/tree/japanese
- Checksums: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2/blob/main/LICENSE
- Pesos Qwen4-35B-A3B (GGUF): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Modelo base (Chris0105): https://huggingface.co/Chris0105/Qwen4-35B-A3B-Loop-DFlash2/tree/523cc924254c86bb46b2121e6866880edf221029
- Checkpoint RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
- tokspur (instalación): https://tokspur.com/get-started/
- tokspur (resultados Qwen4): https://tokspur.com/results/#qwen4-native
- tokspur (resultados Anubis): https://tokspur.com/results/#anubis
- tokspur (contexto): https://tokspur.com/results/#qwen4-context
- tokspur (metodología): https://tokspur.com/results/methodology/#qwen4-clocks
- tokspur (integraciones con agentes): https://tokspur.com/docs/integrations/agents/
- tokspur (guía de revisión de contratos): https://tokspur.com/guides/review-a-contract/
- Leaderboard Anubis: https://devpadapp.com/leaderboard.html#q=qwen4-35b-a3b
- llama.cpp (commit con soporte DFlash2): https://github.com/ggml-org/llama.cpp/commit/8e86d543c8aa4eec47596480d769102894ec3e05
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
