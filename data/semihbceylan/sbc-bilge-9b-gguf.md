# semihbceylan/SBC-Bilge-9B-GGUF

## Resumen
SBC-Bilge-9B-GGUF es una cuantización en formato GGUF del modelo base BILGEM-AI/Bilge-9B-base, un transformer de 9.031.693.312 parámetros desarrollado por TÜBİTAK BİLGEM con foco principal en turco. La adaptación a GGUF la firma el usuario semihbceylan y su objetivo es permitir inferencia local completamente sin conexión mediante llama.cpp, incluyendo soporte nativo del tokenizador original de Bilge que evita la fragmentación incorrecta de sufijos turcos. La licencia aplicada es bilge-community-1.0, sujeta además a una Acceptable Use Policy.

El modelo se distribuye en tres variantes (Q4_K_M, Q8_0 y BF16) y está pensado para generación de texto en turco e inglés. No es un modelo de chat: es un modelo base que continúa texto, por lo que requiere plantillas de prompt manuales como el patrón "Soru: … Cevap:". Su relevancia actual radica en que ofrece una alternativa de precisión razonable (perplejidad de 12,65 en turco con Q4_K_M) ejecutable en CPU y en equipos de consumo, con aproximadamente 19 tokens/s en un M4 Mac con 16 GB de memoria.

La información disponible está centrada en la cuantización, la integración con llama.cpp, mediciones de velocidad y ejemplos de salida; los datos de arquitectura interna, longitud de contexto y entrenamiento del modelo original no están detallados en la documentación proporcionada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama, no detallada en la información disponible) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,5 GB), Q8_0 (9,6 GB), BF16 (18,1 GB) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License + Acceptable Use Policy) |
| Formato de pesos | GGUF (convertido desde safetensors de BILGEM-AI/Bilge-9B-base mediante convert_hf_to_gguf.py) |

## Arquitectura y entrenamiento
El repositorio contiene exclusivamente cuantizaciones derivadas del checkpoint `BILGEM-AI/Bilge-9B-base` (revisión `80a1afc`). El proceso de conversión consistió en transformar primero el modelo original a BF16 con `convert_hf_to_gguf.py` y después aplicar `llama-quantize` sin matriz de importancia (imatrix). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni las fases de ajuste (RLHF/DPO).

La innovación principal de esta ficha reside en la integración del tokenizador propio de Bilge en llama.cpp, añadida mediante el pull request #34408 y disponible desde la build b13209. A diferencia de `llama-bpe`, el pre-tokenizador de Bilge no aplica las reglas de apóstrofo específicas del inglés (`'s`, `'t`, `'d`), de modo que los sufijos turcos se mantienen íntegros: `Ankara'dan` se divide como `Ankara` + `'dan` en lugar de `Ankara` + `'d` + `an`. Sobre 6 artículos de Wikipedia turca y con Q4_K_M se midió una perplejidad por token de 12,65 con el tokenizador Bilge frente a 14,67 con `llama-bpe`, con unos 75.800 y 76.800 tokens respectivamente, lo que supone una mejora de aproximadamente el 7 % en log-verosimilitud sobre el texto completo.

## Capacidades
- Generación de texto autoregresiva en turco e inglés (modelo base, no instruct).
- Razonamiento aritmético básico y resolución de problemas verbales: el ejemplo de la model card resuelve correctamente 120 − 35 + 18 = 103.
- Conocimiento factual básico sobre historia y ciencia en turco (por ejemplo, la conquista de Estambul en 1453 por Fatih Sultan Mehmet).
- Generación de código en Python a partir de instrucciones en turco, con explicación posterior del resultado.
- Traducción inglés-turco mediante few-shot (un ejemplo previo en el prompt).
- Manipulación de texto y tokenización específica para turco gracias a su tokenizador propio.
- Soporte nativo en llama.cpp mediante la build b13209 o superior; sin requisito de imatrix para las cuantizaciones publicadas.
- Ejecución opcional con decodificación determinista (`--temp 0 --repeat-penalty 1.0`).
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso agéntico, visión ni audio.

## Casos de uso
- Generación de texto en turco con diseño de prompts base: usar plantillas de estilo `Soru: … Cevap:` para obtener respuestas directas sobre temas generales, aprovechando que el modelo no requiere conexión a internet.
- Traducción inglés-turco en pipelines de contenidos: incluir uno o dos ejemplos de traducción en el prompt para guiar el estilo antes de traducir lotes de texto, como demuestra el ejemplo de la model card con la frase "I will meet my friends in Istanbul next week".
- Resolución de problemas matemáticos simples: problemas de aritmética verbal que requieran seguir una consigna y mostrar el cálculo, como muestra el ejemplo del tren con 120 pasajeros.
- Asistente de programación offline: generación de funciones básicas en Python (por ejemplo, cálculo de la media de una lista) en entornos sin red, usando la plantilla de pregunta-respuesta.
- Continuación y completado de texto en turco: el tokenizador evita la rotura errónea de sufijos, lo que resulta adecuado para completar documentos administrativos o escolares con formato controlado.
- Prototipado educativo sobre LLM locales: el repositorio documenta el comando exacto de llama.cpp, los checksums SHA256 y los ficheros `quantize.sh`, lo que facilita reproducir el proceso completo de conversión y cuantización en un aula o laboratorio.
- Experimentación con cuantizaciones en CPU: comparar Q4_K_M, Q8_0 y BF16 en máquinas sin GPU usando `llama-bench` y los comandos del repositorio original.

## Benchmarks y rendimiento
| Metrica | Valor | Contexto |
|---|---|---|
| Perplejidad (Q4_K_M, tokenizador Bilge) | 12,65 | 6 artículos de Wikipedia turca, ~75.800 tokens |
| Perplejidad (Q4_K_M, `llama-bpe`) | 14,67 | Misma muestra, ~76.800 tokens |
| Velocidad Q4_K_M, Metal (GPU) | 19,0 token/s | M4 Mac, 16 GB |
| Velocidad Q4_K_M, solo CPU | 19,3 token/s | M4 Mac, 16 GB |
| Velocidad Q8_0, Metal (GPU) | 11,6 token/s | M4 Mac, 16 GB |
| Velocidad Q8_0, solo CPU | 12,1 token/s | M4 Mac, 16 GB |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: Q4_K_M alrededor de 6 GB; Q8_0 alrededor de 10,5 GB; BF16 alrededor de 19 GB, según la tabla de la model card.
- GPU recomendadas: no se enumeran modelos concretos en la información disponible; el autor mide sobre Apple Silicon M4 con Metal.
- Cabe en GPU de consumo: no disponible (no se especifican GPU de escritorio).
- Despliegue: llama.cpp (build b13209 o superior, con soporte oficial del tokenizador de Bilge añadido en el PR #34408). No se documentan vLLM, Ollama, TGI ni otras opciones.
- Latencia y throughput: aproximadamente 19 token/s en Q4_K_M en un M4 Mac de 16 GB, tanto con Metal como con CPU; el rendimiento con GPU dedicada no está documentado.

## Comparativa con modelos similares
No se han publicado comparativas frente a modelos similares en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SBC-Bilge-9B-GGUF | 9,03 B | no disponible | bilge-community-1.0 | GGUF en Hugging Face |
| BILGEM-AI/Bilge-9B-base | no disponible | no disponible | no disponible en la información proporcionada | safetensors en Hugging Face |
| Alternativas de 9B en GGUF | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Es un modelo base: no sigue instrucciones de chat ni usa un formato conversacional. Requiere construir el prompt manualmente, por ejemplo con la plantilla `Soru: … Cevap:`.
- El parámetro `--repeat-penalty` incluido en el fichero es 1.1 y, según el autor, rompe los cálculos; hay que sobrescribirlo con `--repeat-penalty 1.0`.
- El modelo puede generar información incorrecta o inventada; el propio autor recomienda verificar los datos en materias importantes.
- La cobertura de idiomas se limita a turco e inglés; no se documenta un comportamiento fiable en otros idiomas.
- La licencia `bilge-community-1.0` es una licencia "other" con condiciones de uso comunitario y una Acceptable Use Policy (en `LICENSE` y `NOTICE`); conviene revisar sus términos antes de cualquier uso comercial.
- No se dispone de datos sobre longitud de contexto, arquitectura interna ni composición del entrenamiento, lo que limita la planificación de despliegues con prompts largos.
- Las cuantizaciones se han generado sin imatrix, por lo que el rendimiento en precisión reducida no está validado más allá de la perplejidad medida en una muestra reducida de Wikipedia.
- El soporte en llama.cpp requiere una versión igual o superior a b13209; versiones anteriores pueden no procesar correctamente el tokenizador de Bilge.
- El repositorio original está incompleto en la información disponible: la sección final de la model card queda truncada y no se incluyen todos los ficheros y enlaces asociados.

## Enlaces
- Hugging Face: https://huggingface.co/semihbceylan/SBC-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Pull request de llama.cpp con el tokenizador Bilge: https://github.com/ggml-org/llama.cpp/pull/34408
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Licencia TÜBİTAK Bilge: https://bilge.gov.tr/license
- Fichero Q4_K_M: https://huggingface.co/semihbceylan/SBC-Bilge-9B-GGUF/blob/main/SBC-Bilge-9B-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/semihbceylan/SBC-Bilge-9B-GGUF/blob/main/SBC-Bilge-9B-Q8_0.gguf
- Fichero BF16: https://huggingface.co/semihbceylan/SBC-Bilge-9B-GGUF/blob/main/SBC-Bilge-9B-BF16.gguf
