# shafire/AgentZero-F16-GGUF

## Resumen
AgentZero-F16-GGUF es la conversión a formato GGUF (F16) del adaptador LoRA AgentZero, desarrollado por el usuario shafire sobre el modelo base google/gemma-2-9b-it. No es un modelo completo: el repositorio contiene únicamente el adaptador (588 tensores en F16, 108.076.832 bytes) que debe cargarse junto a los pesos del Gemma 2 9B IT original.

El adaptador se entrenó con AutoTrain y cubre 42 capas con 7 proyecciones y 2 factores cada una (rango LoRA 16, alpha 32), lo que supone 54.018.048 valores escalares. La propuesta es un ajuste fino ligero que modifica el comportamiento del modelo base sin redistribuir los pesos originales, reduciendo la huella del artefacto a unos 0,11 GB y facilitando su uso con llama.cpp mediante el parámetro `--lora`.

Es relevante ahora porque el repositorio ha sido corregido el 15 de diciembre de 2026: las revisiones anteriores servían tensores F32 aunque se anunciaban como F16, y esta versión se reconstruyó desde la fuente con verificación de digest y de las 294 actualizaciones efectivas (error de Frobenius relativo del 0,0276 %).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Gemma 2 9B IT; no es un modelo independiente |
| Parametros totales | No disponible (el adaptador contiene 54.018.048 valores escalares; el modelo base no se incluye) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base) |
| Tipos de cuantizacion | F16 para el adaptador; el base admite GGUF (en la prueba se usó Q4_K_M) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | other (Zero Public Licence v1.0, con términos de Gemma 2 heredados del base) |
| Formato de pesos | GGUF (adaptador LoRA F16, `AgentZero-f16.gguf`) |
| Rango / alpha LoRA | 16 / 32 |
| Cobertura del adaptador | 42 capas × 7 proyecciones × 2 factores |
| Tamaño del archivo | 108.076.832 bytes (~0,11 GB) |
| SHA-256 | `f5b6e5d8e8c8ddb7fd57ad474bab183c307d00ded19bdd2e8488d0c4d233b2ab` |
| Biblioteca | llama.cpp / llama-cpp |

## Arquitectura y entrenamiento
No se trata de una arquitectura propia, sino de un adaptador LoRA de bajo rango (rank 16, alpha 32) entrenado con AutoTrain sobre google/gemma-2-9b-it. El adaptador modifica 42 capas del transformer del modelo base en 7 proyecciones, con dos factores (A y B) por proyección, sumando 588 tensores. El modelo subyacente sigue siendo Gemma 2 9B IT, por lo que la arquitectura efectiva de inferencia, el tamaño y el contexto son los del base y no se redistribuyen en este repositorio.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni sobre si se aplicó RLHF o DPO. El único dato de proceso publicado es la conversión a GGUF: todos los tensores se almacenan en F16 y cada valor decodificado coincide con el origen redondeado a binary16. La validación publicada por el autor indica que, en llama.cpp build b13335 sobre CPU, la versión F16 acordó en 122 de 124 elecciones de token top con el adaptador F32 original, frente a 113 del modelo base sin adaptador, y que la comparación de las 294 actualizaciones efectivas arroja un error de Frobenius relativo del 0,0276 %. Esa prueba verifica fidelidad de conversión en una entrada fija pequeña, no la precisión general.

## Capacidades
- Generación de texto en línea con el comportamiento del modelo base Gemma 2 9B IT más el ajuste del adaptador.
- Razonamiento y resolución de instrucciones en la medida en que las proporciona el base; no se documentan capacidades adicionales específicas del adaptador.
- Carga selectiva del adaptador en llama.cpp mediante `--lora`, sin fusionar los pesos.
- Compatibilidad con conversiones GGUF del base en distintas cuantizaciones (el autor probó Q4_K_M).
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni modo de razonamiento.
- Idiomas y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- Pruebas de ajuste fino ligero con llama.cpp: cargar el adaptador junto a una copia local de Gemma 2 9B IT Q4_K_M y comparar respuestas con y sin `--lora` para evaluar el efecto del ajuste antes de invertir en un fine-tuning completo.
- Distribución de artefactos pequeños: al ocupar unos 0,11 GB frente a los pesos completos del base, el adaptador se puede versionar por BitTorrent o magnet URI y despliegue offline, manteniendo el base en un almacén común.
- Reproducibilidad de conversiones LoRA a GGUF: usar los ficheros de validación (`VALIDATION.md`, `validation.json`) y el digest SHA-256 como referencia para auditar que una conversión F16 no altera los tensores respecto al PEFT original.
- Evaluación de fidelidad numérica en pipelines de cuantización: el método de comparar elecciones de token top y el error de Frobenius sobre las actualizaciones efectivas sirve como plantilla para validar otros adaptadores convertidos.
- Entornos con memoria de GPU limitada: al mantener el adaptador separado en F16, se puede reemplazar el base por una cuantización inferior sin tocar el adaptador.
- Investigación sobre ajuste de bajo rango en modelos de 9B: el repositorio documenta rango, alpha, capas y proyecciones cubiertas, lo que permite replicar la configuración LoRA sobre Gemma 2 9B IT.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta métricas de fidelidad de la conversión: coincidencia en 122 de 124 elecciones de token top frente al adaptador F32, error de Frobenius relativo del 0,0276 % sobre las 294 actualizaciones efectivas, y 113 de 124 tokens top coincidentes para el modelo base sin adaptador en la misma prueba.

## Requisitos de hardware
- No incluye los pesos del base: la VRAM y la memoria RAM dependen de la copia local de Gemma 2 9B IT que se use para `-m`.
- El adaptador en F16 ocupa unos 0,11 GB, despreciable respecto al base, y se carga con `--lora AgentZero-f16.gguf`.
- En la validación se ejecutó en CPU con llama.cpp build b13335 usando un base GGUF Q4_K_M; con la cuantización del base se requiere aproximadamente el espacio correspondiente a un modelo de 9B en Q4_K_M, pero no se publican cifras de VRAM.
- GPU recomendadas, encaje en GPU de consumo, latencia y throughput: no disponible en la información proporcionada.
- Opciones de despliegue: llama.cpp (cliente `llama-cli` documentado en la model card, y por extensión los runtimes basados en llama.cpp que admitan carga de LoRA). No se documenta compatibilidad con vLLM, TGI, Ollama u otros motores.

## Comparativa con modelos similares
No disponible. No se proporcionan datos de modelos comparables en la información consultada; como referencia del propio ecosistema, este adaptador se compara internamente con el adaptador F32 original (122 de 124 tokens top coincidentes) y con el Gemma 2 9B IT sin adaptador (113 de 124).

| Elemento | AgentZero-F16-GGUF | Adaptador F32 previo | Gemma 2 9B IT sin adaptador |
|---|---|---|---|
| Formato | GGUF F16 (~0,11 GB) | GGUF F32 | Base GGUF (Q4_K_M en la prueba) |
| Carga | `--lora` | `--lora` | `-m` |
| Tokens top coincidentes | 122 / 124 | 124 / 124 (referencia) | 113 / 124 |

## Limitaciones y advertencias
- No es un modelo autónomo: sin los pesos correctos de google/gemma-2-9b-it no funciona. La model card especifica que requiere el base Gemma 2 9B IT.
- Revisiones anteriores del repositorio contenían 588 tensores F32 en lugar de F16; hay que descargar la revisión actual y verificar el SHA-256 indicado si se guardó en caché.
- La validación publicada es acotada (una entrada fija en CPU, 124 tokens top) y no establece precisión general ni compatibilidad con todos los runtimes.
- Licencia "other" basada en Zero Public Licence v1.0 con tres secciones (integridad de la capa de seguridad, restricción de exportación a estados bajo embargo del Reino Unido y descargo del autor sobre forks que eliminen las secciones 1 o 2) más los términos de Gemma heredados del base; conviene revisar las condiciones antes de uso comercial.
- Riesgo de alucinación y sesgos: no documentados para este adaptador; los del base no se detallan en la información disponible.
- Idiomas, contexto efectivo y limitaciones de uso en producción no están documentados.
- El recuento de parámetros del repositorio aparece sin verificar; no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/shafire/AgentZero-F16-GGUF
- Pesos PEFT originales: https://huggingface.co/shafire/AgentZero/tree/1fb34817e57ebd763a13ba56d7fe4358fff43237
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Base GGUF utilizado en las pruebas: https://huggingface.co/bartowski/gemma-2-9b-it-GGUF/blob/d731033f3dc4018261fd39896e50984d398b4ac5/gemma-2-9b-it-Q4_K_M.gguf
- Archivo del adaptador (revisión acdc05a): https://huggingface.co/shafire/AgentZero-F16-GGUF/resolve/acdc05a321fd95958d58d89486be229c8432809c/AgentZero-f16.gguf
- Descarga BitTorrent: https://huggingface.co/shafire/AgentZero-F16-GGUF/resolve/main/AgentZero-f16.gguf.torrent?download=true
- Magnet URI (texto): https://huggingface.co/shafire/AgentZero-F16-GGUF/raw/main/AgentZero-f16.magnet.txt
- Ficha en Academic Torrents: https://academictorrents.com/details/32ad04a43a901bcdda61ad20597cfd8b7804ebf6
- Validación y pasos de reproducción: https://huggingface.co/shafire/AgentZero-F16-GGUF/blob/main/VALIDATION.md
- Resultados legibles por máquina: https://huggingface.co/shafire/AgentZero-F16-GGUF/blob/main/validation.json
- Auditoría del archivo anterior: https://doi.org/10.5281/zenodo.25247752
- llama.cpp build b13335: https://github.com/ggml-org/llama.cpp/releases/tag/b13335
