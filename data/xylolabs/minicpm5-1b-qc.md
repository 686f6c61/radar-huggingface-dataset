# Xylolabs/MiniCPM5-1B-QC

## Resumen

MiniCPM5-1B-QC es una cuantización del modelo openbmb/MiniCPM5-1B, un modelo de lenguaje de aproximadamente 1.000 millones de parámetros, preparada específicamente para ejecutarse en la NPU Hexagon de Qualcomm mediante el backend QNN de ONNX Runtime. La publica el usuario Xylolabs como proyecto comunitario independiente y no está afiliado a Qualcomm, aunque utilice su cadena de herramientas y su terminología (Hexagon, QNN, Dragonwing).

El problema que resuelve es la inferencia local de un LLM en hardware móvil y de borde con NPU Qualcomm: en lugar de distribuir los pesos en safetensors o GGUF, el repositorio contiene binarios de contexto QNN cuantizados en W4A16 (pesos de 4 bits, activaciones de 16 bits), con cabeza LM de 8 bits y caché KV de 8 bits, y una longitud de contexto configurada en 1024 tokens. El paquete ocupa 1,3 GB en disco y, según la model card, los binarios compilados pesan entre 350 y 549 MB según el modo de ejecución.

Su relevancia ahora es práctica: el soporte de NPUs Hexagon en ONNX Runtime permite latencias de decodificación de decenas de tokens por segundo en SoCs como el QCS6490 sin GPU dedicada. No obstante, el autor documenta un problema conocido de calidad (error aritmético y repetición en coreano) en el QCS6490, por lo que debe tratarse como un artefacto en investigación y no como un despliegue estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base openbmb/MiniCPM5-1B; detalles de arquitectura no disponibles en la información proporcionada) |
| Parametros totales | ~1.000 millones (derivado de la denominación MiniCPM5-1B; no confirmado en la model card) |
| Parametros activos | No aplica (no es un modelo MoE, según la información disponible) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en los binarios QNN); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cabeza LM de 8 bits, caché KV UINT8 |
| Idiomas soportados | Inglés, chino y coreano (en, zh, ko) |
| Licencia | Apache-2.0 (heredada de openbmb/MiniCPM5-1B) |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU (ONNX Runtime QNN); tamaño del repo 1,3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es openbmb/MiniCPM5-1B, un transformer de aproximadamente 1.000 millones de parámetros que la model card de esta cuantización no describe en detalle: no se indica la composición del dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF, DPO o supervisión fina. La ficha se apoya en la ruta de cuantización como única innovación claramente documentada.

Lo específico de este repositorio es la tubería de compilación a binarios QNN: pesos cuantizados a 4 bits con activaciones en 16 bits (W4A16), cabeza de lenguaje cuantizada a 8 bits y caché KV en UINT8, con una ventana fija de 1024 tokens. Se ofrecen dos binarios con distintas configuraciones de tamaño de bloque autoregresivo (`AR=1` de 549,6 MB y `AR=64` de 350,4 MB), orientados a distintos modos de agregación de tokens durante la decodificación. La ejecución se realiza mediante `run_qnn_llm.py` sobre `onnxruntime-qnn` en el backend Hexagon HTP v68.

## Capacidades

- Generación de texto en inglés, chino y coreano.
- Razonamiento y respuesta a preguntas de conocimiento general (la model card muestra la pregunta "What is the capital of France?" como ejemplo de uso).
- Decodificación autoregresiva con dos modos de agregación (`AR=1` y `AR=64`) sobre NPU Hexagon.
- Ejecución en modo `burst` sobre Hexagon HTP v68 con gestión de memoria reducida (RSS de 176 MB medidos).
- Soporte de tool calling, function calling, agentes, visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistentes embebidos en dispositivos con NPU Qualcomm (QCS6490 y familia Dragonwing): el modelo cabe en binarios de 350 a 549 MB y consume 176 MB de RSS, lo que permite integrar un generador de texto en firmware de borde con presupuesto de memoria estricto y sin GPU externa.
- Clasificación y resumen de texto corto en inglés y chino en aplicaciones móviles: con 1024 tokens de contexto y 22 tokens/s de generación, es adecuado para tareas de una sola pasada sobre entradas breves (descripciones, notas, mensajes).
- Prototipado de aplicaciones sobre NPU con ONNX Runtime: el script `run_qnn_llm.py` y las instrucciones de `pip install` permiten levantar un pipeline funcional en pocos comandos, útil para validar flujos de cuantización QNN antes de pasar a modelos mayores.
- Investigación sobre cuantización W4A16 para NPUs: el paquete, junto a `BENCHMARKS.md` y el repo `npu-benchmarks`, sirve de referencia reproducible para comparar precisión de cuantización y rendimiento en HTP v68.
- Evaluaciones de robustez y calidad en hardware de borde: el error conocido (23 × 17 = 371 en lugar de 391) y el caso de repetición en coreano lo convierten en un caso de prueba concreto para estudios de alucinación y truncado en modelos cuantizados.
- Integración en dispositivos IoT o cámaras inteligentes con SoC Qualcomm que requieran generación de texto corta o respuestas a comandos, donde el coste energético y el tamaño del binario priman sobre la calidad del modelo.
- Pruebas de conformidad de licencia y distribución en producto: al ser Apache-2.0 con aviso de marcas, es un artefacto apto para validar pipelines legales antes de adoptar el modelo base en un producto comercial.

## Benchmarks y rendimiento

Resultados medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temperatura |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 549,6 MB / 350,4 MB | 611,27 | 22,04 | 176 MB / 59,8 °C |

No se han publicado en la información disponible resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K u otros) que comparen este modelo con alternativas. La única referencia de calidad es el problema conocido documentado en la model card.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm (QCS6490 DragonWing); no está pensado para GPU NVIDIA ni Apple Silicon.
- VRAM/VRAM equivalente: no aplica; la ejecución es sobre NPU. Huella de memoria medida: 176 MB de RSS en QCS6490.
- Tamaño en disco de los binarios: 549,6 MB (`AR=1`) y 350,4 MB (`AR=64`); el repositorio completo pesa 1,3 GB.
- Encaje en gráfica de consumo: no aplica, no es un formato ejecutable en GPU convencional (safetensors/GGUF no se distribuyen en este repo).
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con `numpy`, `tokenizers<1` y `huggingface-hub`; script `run_qnn_llm.py`. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput medidos: 611,27 tokens/s en prefill (`pp128`) y 22,04 tokens/s en generación (`tg32`), con temperatura de 59,8 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y destino | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-1B-QC | ~1.000 M | 1024 (config. QNN) | Binarios QNN para Hexagon NPU | Apache-2.0 | Cuantización W4A16 con cabeza y KV de 8 bits |
| openbmb/MiniCPM5-1B | ~1.000 M | No disponible | safetensors (modelo base) | Apache-2.0 | Modelo original; referencia de calidad frente al cuantizado |
| Alternativas de ~1B en formato GGUF | No disponible | No disponible | GGUF para CPU/GPU | No disponible | No se proporcionan datos comparativos en la información disponible |

La única comparativa admisible con los datos disponibles es la del modelo base frente a esta cuantización: el autor documenta que en QCS6490 el original responde 391 a 23 × 17 mientras el cuantizado devuelve 371, y que una respuesta larga en coreano puede quedarse repitiendo una palabra hasta el límite de tokens.

## Limitaciones y advertencias

- Problema conocido documentado el 2026-12-24: en QCS6490 el paquete puede fallar en multiplicaciones; en una prueba de 10 preguntas dio 23 × 17 = 371 frente a 391 del modelo original. También puede quedar en bucle repitiendo una palabra en respuestas largas en coreano hasta agotar el límite de tokens.
- Riesgo de alucinación: heredado del modelo base de 1B parámetros y acentuado por la cuantización W4A16; no hay evaluación de calidad publicada.
- Contexto limitado: 1024 tokens fijos en los binarios QNN, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Idiomas: solo inglés, chino y coreano; no hay soporte declarado de español.
- Licencia Apache-2.0 con obligación de mantener el archivo NOTICE; el proyecto es comunitario e independiente, no está afiliado ni patrocinado por Qualcomm, y las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Portabilidad: los artefactos son específicos de QNN/Hexagon; no se distribuyen pesos en safetensors ni GGUF para uso en CPU/GPU convencionales.
- Madurez: 267 descargas y 0 likes en el momento de la consulta, con un fallo de calidad sin resolver; no recomendable para producción sin evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-QC
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Guía de ejecución del model zoo: https://modelzoo.xylolabs.com/m/minicpm5-1b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantización (Xylolabs, tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia y avisos: LICENSE y NOTICE (en el repositorio de Hugging Face)
