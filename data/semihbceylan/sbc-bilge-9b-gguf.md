# semihbceylan/SBC-Bilge-9B-GGUF

## Resumen

SBC-Bilge-9B-GGUF es una cuantización en formato GGUF de Bilge-9B-Base, un modelo base de 9.031.693.312 parámetros (aproximadamente 9B) desarrollado por TÜBİTAK BİLGEM con enfoque principal en turco. Esta versión, publicada por el usuario semihbceylan, empaqueta el modelo en ficheros GGUF listos para ejecutarse con llama.cpp en local, sin conexión a internet, y con soporte nativo del tokenizador original de Bilge.

El modelo resuelve el problema de desplegar un modelo de lenguajes turco de 9B en hardware modesto: ofrece tres cuantizaciones (Q4_K_M, Q8_0 y BF16) que abarcan desde ~6 GB de memoria hasta ~19 GB. Su relevancia actual radica en que es uno de los pocos modelos base de tamaño medio con tokenizador optimizado para turco (no fragmenta los sufijos aglutinantes) y con integración en llama.cpp mediante un pull request específico.

Es un modelo base (no instruct), por lo que no mantiene conversaciones: continúa texto a partir de un prefijo. La licencia es bilge-community-1.0, con una Acceptable Use Policy asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla en la informacion disponible) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16 |
| Idiomas soportados | tr (turco), en (ingles) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Bilge-9B-Base más allá de que es un transformer de 9B parámetros. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se distribuye como modelo base, sin ajuste de instrucciones.

La innovación técnica destacable de esta versión GGUF es el soporte del tokenizador original de Bilge en llama.cpp, añadido mediante el pull request #34408. El pre-tokenizador de Bilge es similar al de Llama 3 pero elimina las reglas de apóstrofo específicas del inglés (`'s`, `'t`, `'d`), que en turco producen segmentaciones incorrectas. Según el autor, con el tokenizador `bilge` el modelo predice el texto aproximadamente un 7% mejor que con `llama-bpe` (perplejidad de 12,65 frente a 14,67 sobre 6 artículos de Wikipedia turca, medido en log-likelihood sobre el texto completo). Los ficheros se generaron convirtiendo `BILGEM-AI/Bilge-9B-base` (commit `80a1afc`) a BF16 con `convert_hf_to_gguf.py` y cuantizando después con `llama-quantize` sin imatrix.

## Capacidades

- Generación de texto en turco e inglés (modelo base, continúa texto a partir de un prefijo).
- Razonamiento aritmético básico y resolución de problemas verbales sencillos (el ejemplo de la model card resuelve correctamente un problema de pasajeros en un tren).
- Conocimiento factual general, incluyendo historia turca (por ejemplo, la conquista de Estambul en 1453).
- Generación de código en Python (el ejemplo de la model card produce una función de media aritmética correcta).
- Traducción entre inglés y turco con un ejemplo en el prompt.
- No soporta tool calling ni function calling (es un modelo base sin ajuste para ello).
- No soporta modo agente ni razonamiento multi-paso estructurado.
- No dispone de capacidades de visión ni audio.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Generación de texto en turco en local: el modelo puede ejecutarse sin conexión en un portátil con 6 GB de RAM usando Q4_K_M, lo que lo hace adecuado para aplicaciones de escritura asistida o autocompletado en entornos con requisitos de privacidad.
- Traducción inglés-turco con ejemplos en el prompt: el modelo traduce frases cuando se le proporciona un ejemplo de par traducido, útil para prototipos de traducción sin depender de APIs externas.
- Resolución de problemas aritméticos y verbales: el ejemplo de la model card muestra que resuelve correctamente problemas de suma y resta encadenadas, adecuado para tareas educativas o de validación de razonamiento básico.
- Generación de código Python: el modelo produce funciones correctas a partir de una descripción en turco, útil para asistentes de programación en entornos turcohablantes.
- Respuestas factuales sobre historia y cultura turca: el modelo responde correctamente a preguntas como la fecha de la conquista de Estambul, adecuado para sistemas de preguntas y respuestas de dominio turco.
- Investigación sobre tokenización turca: el modelo y su tokenizador sirven como referencia para estudiar el impacto de la segmentación de sufijos aglutinantes en modelos de lenguajes, con métricas de perplejidad publicadas.
- Despliegue en CPU sin GPU: según el autor, el modelo alcanza ~19,3 token/s en un M4 Mac solo con CPU (Q4_K_M), lo que lo hace viable para entornos sin acelerador gráfico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de velocidad y de perplejidad del tokenizador:

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Velocidad en M4 Mac (Metal, GPU) | 19,0 token/s | 11,6 token/s |
| Velocidad en M4 Mac (solo CPU) | 19,3 token/s | 12,1 token/s |

| Tokenizer | Token count | Perplexity (por token) |
|---|---|---|
| `bilge` | ~75.800 | 12,65 |
| `llama-bpe` | ~76.800 | 14,67 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~6 GB para Q4_K_M, ~10,5 GB para Q8_0, ~19 GB para BF16.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el autor menciona soporte CUDA en la compilación de llama.cpp (`-DGGML_CUDA=ON`) para NVIDIA.
- Cabe en GPU de consumo: sí, Q4_K_M (~6 GB) cabe en GPUs de 8 GB o más; Q8_0 (~10,5 GB) requiere 12 GB o más.
- Opciones de despliegue: llama.cpp (requiere la rama `master` hasta que se publique una release con el soporte del tokenizador), `llama-completion`, `llama-bench`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: ~19 token/s en M4 Mac (16 GB) con Q4_K_M, tanto en Metal como en CPU; ~11,6-12,1 token/s con Q8_0.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas con otros modelos en la información proporcionada. Como referencia estructural, el modelo base es Bilge-9B-Base de TÜBİTAK BİLGEM; no se indican alternativas comparables en la model card.

## Limitaciones y advertencias

- Es un modelo base: no mantiene conversaciones ni sigue instrucciones; el autor recomienda el patrón `Soru: ... Cevap:` para obtener respuestas.
- Riesgo de alucinación: el propio autor advierte de que el modelo puede generar información incorrecta o inventada y recomienda verificar los temas importantes.
- El parámetro `--repeat-penalty` debe fijarse a 1.0; el valor 1.1 incluido en el fichero, según el autor, rompe los cálculos.
- La licencia bilge-community-1.0 incluye una Acceptable Use Policy; es necesario revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Esta versión GGUF es un trabajo comunitario independiente, sin relación ni aprobación de TÜBİTAK BİLGEM.
- La longitud de contexto no está especificada en la información disponible.
- El soporte en llama.cpp requiere la rama `master` hasta que se publique una release que incluya el PR #34408.
- El modelo está orientado principalmente al turco; el inglés está soportado pero no es el idioma principal.

## Enlaces

- Hugging Face: https://huggingface.co/semihbceylan/SBC-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34408
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero Q4_K_M: https://huggingface.co/semihbceylan/SBC-Bilge-9B-GGUF/blob/main/SBC-Bilge-9B-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/semihbceylan/SBC-Bilge-9B-GGUF/blob/main/SBC-Bilge-9B-Q8_0.gguf
- Fichero BF16: https://huggingface.co/semihbceylan/SBC-Bilge-9B-GGUF/blob/main/SBC-Bilge-9B-BF16.gguf
