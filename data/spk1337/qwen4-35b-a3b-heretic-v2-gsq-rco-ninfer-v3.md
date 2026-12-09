# SPK1337/Qwen4-35B-A3B-Heretic-V2-GSQ-RCO-NInfer-v3

## Resumen

Qwen4-35B-A3B Heretic V2 GSQ-RCO NInfer v3 es una conversión de formato del modelo base OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF, publicada por el usuario SPK1337. No se trata de un modelo entrenado desde cero ni de un ajuste fino: el autor indica explícitamente que no se realizaron ediciones de alineamiento ni entrenamiento adicional durante la conversión. El interés de esta ficha radica en el formato de despliegue, el runtime NInfer v3, y en las mediciones de rendimiento publicadas sobre una RTX 4090.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según se deduce de la nomenclatura A3B. Incorpora capacidades de visión (proyector BF16), un drafter de decodificación especulativa DFlash2 en Q8_0 y un descriptor Engram externo que se distribuye como artefacto separado. El contexto máximo configurado en el ejemplo de despliegue es de 204.800 tokens, con caché KV en INT8.

La relevancia de esta publicación es fundamentalmente práctica: demuestra un perfil de inferencia de un MoE de 35B en una única GPU de consumo con cuantización IQ3_S, alcanzando medias de 9.172 tok/s en prefill y 606 tok/s en decodificación sobre RTX 4090. Es un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a usuarios del runtime NInfer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con proyector de visión y drafter especulativo DFlash2 |
| Parámetros totales | 35B (según nomenclatura del modelo) |
| Parámetros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 204.800 tokens configurados en el perfil de despliegue |
| Tipos de cuantización | IQ3_S para el modelo de texto, Q8_0 para el drafter DFlash2 y para el Engram, BF16 para el proyector de visión, caché KV en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 nativo (.ninfer); no es GGUF ni checkpoint de Transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos, heredada del modelo base Qwen4-35B-A3B en su variante "Uncensored-Heretic-v2" de OS-Software. Esta conversión concreta no aporta entrenamiento nuevo: el autor declara que se parte del GGUF GSQ-RCO upstream y que no se aplicaron ediciones de alineamiento ni ajustes posteriores. Por tanto, los datos de entrenamiento, el número de tokens y la composición del dataset corresponden al modelo base y no se detallan en la información disponible.

La innovación técnica de esta publicación está en el empaquetado y el runtime. El artefacto principal integra el modelo de texto cuantizado a IQ3_S, el proyector de visión en BF16 y el drafter DFlash2 en Q8_0, mientras que los pesos Engram se distribuyen por separado en Q8_0 (21,76 GB). El despliegue usa decodificación especulativa con DFlash2 (6 tokens de draft, umbral de probabilidad mínima 0,6) y búsqueda n-grama sobre el Engram (lookup de 8, 7 tokens de draft). El runtime NInfer permite residencia selectiva de expertos en dispositivo, caché KV en INT8, troceado de prefill de 4096 tokens y grafos CUDA. MTP no está incluido en este artefacto.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento configurable mediante el parámetro de esfuerzo (xhigh en el perfil probado).
- Generación de código: el autor reporta pruebas de renombrado de identificadores en C++ y ejecución de la suite de tests del proyecto Qwen Code.
- Capacidades de visión: pipeline image-text-to-text con proyector BF16 y residencia en overlay; se validó con una imagen de color sólido.
- Tool calling / function calling: mencionado entre las comprobaciones de calidad superadas.
- Salida estructurada (structured output) soportada por el runtime.
- Decodificación especulativa integrada mediante DFlash2 y búsqueda n-grama sobre Engram.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con presupuesto de tokens de salida que incluye el razonamiento (32K por defecto en el perfil).

## Casos de uso

- Asistencia de código en local sobre GPU de consumo: el artefacto cabe en una RTX 4090 con unos 22,7 GB de VRAM pico y ofrece 606 tok/s medios de decodificación, adecuado para autocompletado e iteración rápida en un IDE sin depender de la nube.
- Refactorización asistida de bases de código: el autor valida tareas de renombrado de identificadores en C++ y ejecución de tests de proyecto, lo que encaja en flujos de refactor con verificación automática.
- Procesamiento de documentos largos: con 204.800 tokens de contexto y caché KV INT8, permite resumir o consultar repositorios, expedientes o corpus extensos en una sola pasada.
- Análisis de imágenes con texto: el pipeline image-text-to-text con proyector BF16 sirve para descripción de capturas, extracción de información de diagramas o soporte a tareas de documentación técnica con imágenes.
- Agentes con tool calling: la combinación de salida estructurada, function calling y contexto largo permite construir agentes multi-paso que consulten APIs o ejecuten herramientas en local.
- Despliegue de endpoint compatible con OpenAI: el runtime expone /v1 con ID de modelo qwen4-35b-a3b, lo que facilita integrar el modelo en aplicaciones existentes que ya hablan el protocolo OpenAI.
- Evaluación de runtimes alternativos: útil para investigadores que quieran comparar NInfer frente a llama.cpp o vLLM en un MoE de 35B con cuantización agresiva.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre RTX 4090 desbloqueada a 450 W, Ryzen 9 9950X3D, 64 GB DDR5-6000, Windows y NInfer v0.1.20. Tres mediciones en frío por celda, generación greedy de 256 tokens, sin razonamiento.

| Tokens de entrada | Prefill IQ4_XS (tok/s) | Prefill GSQ-RCO (tok/s) | Decode IQ4_XS (tok/s) | Decode GSQ-RCO (tok/s) | Cambio en decode |
|---:|---:|---:|---:|---:|---:|
| 10.000 | 8.717,2 | 8.355,9 | 401,4 | 501,0 | +24,8% |
| 50.000 | 9.259,5 | 9.757,1 | 315,5 | 632,4 | +100,4% |
| 100.000 | 8.400,1 | 9.448,9 | 638,0 | 676,4 | +6,0% |
| 150.000 | 8.916,5 | 9.096,6 | 574,0 | 602,2 | +4,9% |
| 200.000 | 8.384,8 | 9.200,7 | 463,9 | 617,9 | +33,2% |
| Media | 8.735,6 | 9.171,9 | 478,6 | 606,0 | +26,6% |

Otras métricas reportadas por el autor:

| Métrica | Valor |
|---|---|
| Artefacto del modelo | 17,52 GB |
| VRAM pico muestreada | 22.685 MiB |
| Memoria libre al arranque | 1.429–1.567 MiB |
| Casos de test de código superados (8K + 32K) | 162/187 |
| Tests del proyecto Qwen Code | 27/29 |
| Perplejidad (391.000 tokens evaluados) | 5,2664 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 22,7 GB pico muestreados en RTX 4090 con el perfil probado; el artefacto completo son 39,28 GB entre los dos ficheros, pero no se cargan íntegros en VRAM.
- GPU recomendadas: RTX 4090 validada por el autor; no se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, en RTX 4090 con 24 GB, dejando 1,4–1,6 GB libres al arranque según el motor.
- Memoria de sistema: se usó un equipo con 64 GB de RAM; el Engram reside en RAM (ngram-residency ram) con caché de host de 13.000 MiB.
- Opciones de despliegue: runtime NInfer v0.1.20 o superior con CUDA 13.4; no es compatible con llama.cpp, Ollama, vLLM ni TGI, al ser formato nativo .ninfer.
- Latencia y throughput: prefill medio de 9.172 tok/s y decode medio de 606 tok/s en el perfil medido; en Windows WDDM parte de la memoria fijada de host computa contra el presupuesto de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Heretic V2 GSQ-RCO NInfer v3 (este) | 35B totales / 3B activos | 204.800 | .ninfer (NInfer v3) | Apache 2.0 | Hugging Face, 0 descargas |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF (base) | 35B totales / 3B activos | no disponible | GGUF | Apache 2.0 (según este derivado) | Hugging Face |
| synthetic0x Heretic V2 UD-IQ4_XS (referencia del autor) | 35B totales / 3B activos | no disponible | NInfer con Vision, MTP1207 Q5_K y DFlash2 Q8_0 | no disponible | no disponible |

La comparación de rendimiento entre este artefacto y la referencia IQ4_XS del propio autor se recoge en la sección de benchmarks: el GSQ-RCO IQ3_S es un 20,2% más pequeño y mejora la decodificación media un 26,6%, aunque la diferencia de componentes (ausencia de MTP) impide atribuir la mejora solo a la cuantización. No se dispone de datos de benchmarks estándar para comparar con otras familias de modelos.

## Limitaciones y advertencias

- El modelo base está etiquetado como "Uncensored" y "Heretic", lo que implica un alineamiento de seguridad reducido; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad factual.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la procedencia del modelo base no está verificada más allá de lo indicado por el autor.
- Formato no estándar: no es GGUF ni Transformers; requiere el runtime NInfer, lo que limita la portabilidad y la integración con ecosistemas habituales.
- El Engram se distribuye como fichero separado y no está embebido; es necesario descargar ambos artefactos para reproducir el perfil probado.
- MTP no está incluido en este artefacto, a diferencia del modelo de referencia del autor.
- El rendimiento se midió en una RTX 4090 desbloqueada a 450 W; el autor no midió el rendimiento con GPU de serie.
- En Windows WDDM, parte de la memoria de host fijada computa contra el presupuesto de GPU, lo que puede reducir el margen disponible.
- El límite de contexto incluye los tokens generados; hay que reservar espacio para la salida (32K por defecto, incluyendo razonamiento).
- Modelo con cero descargas y cero likes: sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Heretic-V2-GSQ-RCO-NInfer-v3
- Modelo base (GGUF): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Runtime y releases de NInfer: https://github.com/spk-c/ninfer-all-rtx4090
- Documentación de NInfer: https://spk-c.github.io/ninfer-all-rtx4090/
