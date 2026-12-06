# NoxNotreve/LFM2.5-8B-A1B-QNN

## Resumen

LFM2.5-8B-A1B-QNN es una compilación del modelo LFM2.5-8B-A1B de Liquid AI, empaquetada por el usuario NoxNotreve para ejecutarse sobre la NPU Hexagon de los Qualcomm Snapdragon 8 Elite Gen 5 (SM8850). No se trata de un modelo nuevo, sino de una distribución del modelo base cuantizado y compilado con el runtime QAIRT 2.50.40 de Qualcomm, con el objetivo de acelerar la inferencia en dispositivos móviles Android. El modelo base es un transformer de tipo MoE con 8.000 millones de parámetros totales y aproximadamente 1.000 millones activos por token, orientado a generación de texto conversacional y multilingüe.

El interés de esta ficha radica en que demuestra una ruta práctica para ejecutar un modelo MoE de 8B en hardware móvil con un rendimiento de 114 tokens por segundo, frente a los 54,3 tok/s de llama.cpp Q4_0 sobre la misma NPU. El paquete incluye el modelo, el programa compilado para la NPU y la herramienta `omko` para su despliegue vía ADB. La ventana de contexto declarada es de 2.048 tokens, notablemente reducida respecto a la del modelo base.

La licencia del modelo base es LFM Open License v1.0, que impone restricciones para uso comercial en función de la facturación de la entidad. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 2,8 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base LFM2.5-8B-A1B) |
| Parámetros totales | 8.000 millones (8B) |
| Parámetros activos | aproximadamente 1.000 millones (1B) |
| Longitud de contexto | 2.048 tokens (según la model card de esta compilación) |
| Tipos de cuantización | HOQ-590 (2,73 GB) y HOQ-650 (3,23 GB); pesos compilados para NPU |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt, it |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | Programa compilado QNN para NPU Hexagon; runtime QAIRT 2.50.40 |

## Arquitectura y entrenamiento

El modelo base LFM2.5-8B-A1B es un transformer de mezcla de expertos (MoE) desarrollado por Liquid AI, con 8B parámetros totales y alrededor de 1B activos por token. La model card de esta compilación no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO; esa información corresponde a la ficha del modelo original de Liquid AI y no se reproduce aquí.

La innovación técnica de esta distribución es el formato HOQ (High-efficiency Optimized Quantization) y la compilación del grafo completo para la NPU Hexagon. Según los datos del autor, HOQ-590 lee 550 MB de pesos por token, frente a los 1.021 MB de Q4_0, y reduce el tiempo no dedicado a lectura de pesos a 1,5 ms (frente a 4,9 ms en Q4_0). La fidelidad de la NPU respecto a su referencia en CPU se mide con divergencia KL de 0,0021 y coincidencia top-1 del 98,4%, comparable a la variación entre dos ejecuciones en CPU.

## Capacidades

- Generación de texto conversacional multilingüe en diez idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano, español, portugués e italiano).
- Razonamiento y generación de texto de propósito general heredados del modelo base LFM2.5-8B-A1B.
- Ejecución local en dispositivo sin conexión a servidores externos.
- Inferencia acelerada por NPU con decodificación de 114 tok/s en el build HOQ-590.
- Soporte de prompts de hasta 2.048 tokens en esta compilación.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio para esta compilación concreta.

## Casos de uso

- Asistentes conversacionales en móvil sin conexión: el modelo se ejecuta íntegramente en la NPU del teléfono, lo que permite conversaciones multi-turno sin enviar datos a la nube y con una latencia de primer token de 132 ms para prompts de 128 tokens.
- Aplicaciones de accesibilidad en Android: un asistente de voz o texto que funcione en local sobre un Snapdragon 8 Elite Gen 5, con generación a 114 tok/s, adecuado para respuestas en tiempo real.
- Traducción y generación multilingüe en dispositivo: al cubrir diez idiomas, puede emplearse para reescritura o traducción de textos cortos sin depender de servicios externos.
- Prototipado de investigación en IA móvil: sirve para evaluar el rendimiento de un MoE de 8B en NPU Hexagon con métricas reproducibles de tokens por segundo, latencia y memoria pico (2,7 GB).
- Demostraciones y benchmarks de cuantización: el formato HOQ permite comparar calidad (divergencia KL de 0,163 a 2,73 GB) frente a otras cuantizaciones como Q4_0 o IQ3_XXS en el mismo hardware.
- Aplicaciones de privacidad sensible: al no requerir red, encaja en escenarios donde el texto del usuario no debe salir del dispositivo, como notas personales o asistencia en entornos corporativos con políticas estrictas.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento en inferencia, no de calidad en benchmarks académicos estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación las métricas publicadas por el autor.

| Build | Runtime | Tamaño (GB) | tok/s | ms/token (prompt 512) | ms/token (prompt 1.024) |
|---|---|---:|---:|---:|---:|
| LiquidAI Q4_0 | llama.cpp | 4,84 | 54,3 | 18,42 | 18,71 |
| RemySkye Q2_K_S | llama.cpp | 2,96 | 67,2 | 14,88 | 15,16 |
| RemySkye IQ2_XXS | llama.cpp | 2,32 | 50,4 | 19,85 | 20,13 |
| omko HOQ-590 (esta build) | omko | 2,73 | 114 | 8,77 | 9,01 |
| omko HOQ-650 | omko | 3,23 | 101 | 9,86 | 10,04 |
| Original BF16 | — | 16,9 | — | — | — |

Calidad (divergencia KL respecto a BF16 sobre 192 documentos):

| Build | Tamaño (GB) | KL media | KL p99.9 | Coincidencia top-1 |
|---|---:|---:|---:|---:|
| LiquidAI Q4_0 | 4,84 | 0,064 | 1,84 | 91,50% |
| Unsloth UD-IQ3_XXS | 3,27 | 0,124 | 2,99 | 88,26% |
| omko HOQ-650 | 3,23 | 0,124 | 2,90 | 88,11% |
| Unsloth UD-Q2_K_XL | 2,93 | 0,213 | 4,54 | 84,55% |
| omko HOQ-590 | 2,73 | 0,163 | 3,54 | 86,56% |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Dispositivo: teléfono Android con SoC Qualcomm SM8850 (Snapdragon 8 Elite Gen 5), probado en Xiaomi 17 Ultra con Android 16.
- Runtime: QAIRT 2.50.40.260831 de Qualcomm, con cuenta gratuita en el software center.
- Memoria: 2,7 GB de memoria pico en teléfono para HOQ-590 (frente a 5,6 GB de llama.cpp Q4_0 en la misma NPU); se recomiendan 4 GB libres.
- Almacenamiento: descarga de 2,8 GB (modelo, programa NPU y paquete `omko`); instalación en `/data/local/tmp/omko` de aproximadamente 1,5 minutos.
- Herramientas en el host: `adb`, `pipx`, `huggingface_hub`.
- Despliegue: paquete `omko` (versión 0.2.0) mediante `omko chat`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta compilación.
- Latencia: primer token de 132, 310 y 627 ms para prompts de 128, 512 y 1.024 tokens, respectivamente.
- Throughput: 114 tok/s en HOQ-590 y 101 tok/s en HOQ-650, medidos en generación de 256 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en NPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-QNN (esta build) | 8B totales, ~1B activos | 2.048 | 114 tok/s (HOQ-590) | LFM 1.0 | Hugging Face, 0 descargas |
| LFM2.5-8B-A1B Q4_0 (LiquidAI) | 8B totales, ~1B activos | no disponible | 54,3 tok/s | LFM 1.0 | Hugging Face |
| LFM2.5-8B-A1B IQ2_XXS (RemySkye) | 8B totales, ~1B activos | no disponible | 50,4 tok/s | LFM 1.0 | Hugging Face |
| LFM2.5-8B-A1B UD-Q2_K_XL (Unsloth) | 8B totales, ~1B activos | no disponible | no disponible | LFM 1.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la información disponible no incluye otros modelos comparables en el mismo formato de compilación para NPU.

## Limitaciones y advertencias

- Contexto reducido a 2.048 tokens, muy inferior al del modelo base original; no apto para tareas que requieran ventanas largas.
- Uso restringido al hardware SM8850 con QAIRT 2.50.40; no es portable a otras NPU ni a GPU sin recompilación.
- La licencia LFM Open License v1.0 impone condiciones para uso comercial; debe revisarse el texto completo antes de integrarlo en productos.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 5 de diciembre de 2026; no hay evidencia de uso en producción ni validación independiente.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de robustez para esta compilación.
- La calidad medida (KL 0,163, top-1 86,56%) es inferior a Q4_0 (KL 0,064, top-1 91,50%), por lo que la ganancia de velocidad implica una pérdida de fidelidad respecto al modelo en BF16.
- No se documentan capacidades de tool calling, agentes ni multimodalidad en esta compilación.
- El proceso de instalación requiere depuración USB activa y un runtime propietario de Qualcomm, lo que añade fricción operativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NoxNotreve/LFM2.5-8B-A1B-QNN
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Cuantizaciones GGUF de LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-GGUF
- Rama HOQ-650: https://huggingface.co/omko-ai/LFM2.5-8B-A1B-QNN/tree/hoq-650
- Qualcomm Software Center (QAIRT): https://softwarecenter.qualcomm.com/
- Licencia LFM 1.0: incluida en el repositorio como LICENSE
