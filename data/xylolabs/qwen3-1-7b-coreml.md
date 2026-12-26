# Xylolabs/Qwen3-1.7B-CoreML

## Resumen

Qwen3-1.7B-CoreML es una conversión a Core ML de Qwen3-1.7B, el modelo de texto denso de 1.700 millones de parámetros de la familia Qwen3 de Alibaba, realizada por Xylolabs para ejecutarse sobre la Apple Neural Engine (ANE). El paquete incluye pesos cuantizados a 8 bits, ocupa 2,1 GB en el repositorio y limita la ventana de contexto a 2.048 tokens compartidos entre prompt y respuesta. Su propósito es ofrecer inferencia local acelerada por hardware en chips Apple Silicon con macOS 15 o superior, mediante el runtime xyloNPU de Xylolabs.

La relevancia de esta conversión está en el rendimiento en hardware de consumo: en un Mac mini con M4, el modelo produce el primer token en 90 ms con un prompt de 25 tokens, 315 ms con uno de 199 tokens, y genera a 19 tokens por segundo. Frente a la alternativa Qwen3-1.7B-ctx1024-CoreML, con 1.024 tokens de contexto, esta versión sacrifica velocidad (24 tokens/s y 68 ms de prefilling en la variante corta) a cambio de duplicar la ventana.

El modelo hereda la licencia Apache-2.0 del modelo original. La model card declara una divergencia KL de 0,0010 respecto al modelo FP32 de referencia en WikiText-2 y del 0,0009 en Wikipedia en coreano, con tasas de coincidencia del 98,6 % y el 98,2 % en el token más probable. No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), convertido a Core ML para Apple Neural Engine |
| Parametros totales | 1.700 millones (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (prompt y respuesta juntos) |
| Tipos de cuantizacion | Pesos de 8 bits |
| Idiomas soportados | No disponible (la model card incluye evaluacion en coreano; no se declara la lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete .mlmodel/.mlpackage), 2,1 GB en el repositorio |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer denso de Qwen3-1.7B, base de la familia Qwen3 de Alibaba, del que no se detallan en la información disponible ni la composición del dataset ni el proceso de entrenamiento (RLHF, DPO u otras etapas). Xylolabs no ha reentrenado el modelo: ha realizado una conversión y cuantización a 8 bits compatible con Core ML y la Apple Neural Engine, por lo que el comportamiento lingüístico y de razonamiento proviene del modelo original.

La innovación técnica documentada está en la conversión: los pesos de 8 bits se comparan contra la referencia original en FP32 en la propia Neural Engine, con una divergencia KL de 0,0010 en WikiText-2 y 0,0009 en Wikipedia en coreano, y una coincidencia en el token más probable del 98,6 % y el 98,2 % respectivamente. La model card indica que esta conversión se aproxima más al original que otras compilaciones de 8 bits o menos del archivo BENCHMARKS.md. El runtime xyloNPU ejecuta la inferencia sin el paso de razonamiento del modelo (modo think desactivado) y siempre selecciona el token más probable (decodificación greedy).

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas, según las capacidades del modelo Qwen3 base.
- Razonamiento y matemáticas en el rango propio de un modelo de 1,7B; no se documentan evaluaciones específicas.
- Generación de código y soporte de conversaciones multi-turno dentro del límite de 2.048 tokens.
- Servidor compatible con la API de chat de OpenAI (`/v1`) mediante `xylo-npu serve`.
- Ejecución local en hardware Apple Silicon, sin necesidad de GPU dedicada ni conexión a la nube.
- Decodificación greedy forzada: el runtime declara que siempre elige el token más probable.
- Modo think no disponible en esta conversión, según la model card.

## Casos de uso

- Asistentes conversacionales locales en macOS: el modelo se sirve en `http://127.0.0.1:8000/v1` con una interfaz compatible con la API de OpenAI, lo que permite integrarlo en aplicaciones de escritorio sin salida a Internet.
- Autocompletado y respuestas rápidas en Mac mini M4: con 90 ms hasta el primer token en prompts cortos, es adecuado para interfaces que requieren feedback casi inmediato.
- Resumen y extracción de información en documentos breves: la ventana de 2.048 tokens cubre correos, mensajes y párrafos de documentación, con inferencia a 19 tokens/s.
- Prototipado de agentes de código en local: la integración con coding agents mediante el prompt de arranque de xyloNPU y la API compatible con OpenAI permite exponer el modelo como endpoint local de bajo consumo.
- Evaluación de hardware Apple Silicon en investigación: útil como referencia para comparar latencias y tasas de tokens entre generaciones de chips (M4 y posteriores) con hardware de consumo.
- Aplicaciones multiplataforma Core ML en iOS/macOS: el formato Core ML permite empaquetar el modelo dentro de una aplicación de Apple y aprovechar la Neural Engine sin dependencias de Python en tiempo de ejecución.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Divergencia KL en WikiText-2 (vs. FP32) | 0,0010 |
| Divergencia KL en Wikipedia en coreano (vs. FP32) | 0,0009 |
| Coincidencia en el token más probable (WikiText-2) | 98,6 % |
| Coincidencia en el token más probable (coreano) | 98,2 % |
| Primer token, prompt de 25 tokens (Mac mini M4) | 90 ms |
| Primer token, prompt de 199 tokens (Mac mini M4) | 315 ms |
| Velocidad de generación (Mac mini M4) | 19 tokens/s |
| Arranque inicial con compilación de macOS | ~1 min 30 s |
| Arranques posteriores | ~3 s |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La comparación con la variante de contexto corto (Qwen3-1.7B-ctx1024-CoreML) da 68 ms y 225 ms de primer token y 24 tokens/s, con pesos y respuestas idénticos.

## Requisitos de hardware

- Apple Silicon con macOS 15 o superior; la inference se ejecuta en la Apple Neural Engine.
- Repositorio de 2,1 GB y aproximadamente 9,5 GB de espacio libre en disco para las copias que macOS compila.
- Dependencias de entorno: Python 3.14, uv, Rust 1.100 o superior y xyloNPU v0.3.0 o posterior.
- No cabe en GPU de consumo PC (no es un formato GPU); la ruta de despliegue es exclusivamente Core ML en hardware Apple.
- Despliegue: CLI `xylo-npu run`, servidor `xylo-npu serve` (API compatible con OpenAI en `127.0.0.1:8000/v1`).
- Rendimiento medido en Mac mini M4: 90 ms de primer token con prompt de 25 tokens, 315 ms con prompt de 199 tokens, 19 tokens/s de generación.
- No se dispone de datos de latencia o throughput para otros chips Apple (M1, M2, M3, M4 Pro/Max).

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-CoreML | 1,7B, pesos 8 bits (2,1 GB) | 2.048 tokens | 90 ms primer token, 19 tokens/s (M4); KL 0,0010 en WikiText-2 | Apache-2.0 | Hugging Face, requiere xyloNPU |
| Qwen3-1.7B-ctx1024-CoreML | 1,7B, pesos 8 bits | 1.024 tokens | 68 ms primer token, 24 tokens/s (M4); KL no indicado | Apache-2.0 | Hugging Face, requiere xyloNPU |
| Qwen/Qwen3-1.7B (original) | 1,7B | Contexto de Qwen3-1.7B (no detallado en la información disponible) | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Otras compilaciones de 8 bits o menos de Qwen3-1.7B | 1,7B | No disponible | Mencionadas en BENCHMARKS.md sin cifras publicadas en la info disponible | No disponible | No disponible |

No se dispone de datos comparativos frente a otros modelos de tamaño similar (Llama 3.2 1B, Gemma 2 2B) en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado: 2.048 tokens en total para prompt y respuesta, insuficiente para documentos largos o conversaciones extensas.
- El modo de razonamiento del modelo (step think) queda desactivado en xyloNPU, por lo que se pierde la capacidad de cadena de pensamiento de Qwen3.
- Decodificación siempre greedy: no hay control de temperatura ni muestreo, lo que reduce la diversidad de las respuestas.
- Solo funciona en Apple Silicon con macOS 15 o superior; no es portable a Linux, Windows ni GPU de PC.
- Requiere un proceso de compilación inicial de unos 90 segundos y ~9,5 GB de disco.
- No se documentan sesgos del modelo convertido; al ser una cuantización del original, hereda los sesgos de Qwen3-1.7B (no detallados en la información disponible).
- Riesgo de alucinación propio de un modelo de 1,7B, no evaluado en la model card.
- Licencia Apache-2.0 permite uso comercial; es necesario revisar el fichero NOTICE incluido en el repositorio para las atribuciones y avisos de terceros.
- La evaluación publicada mide fidelidad frente al FP32 original (KL y coincidencia de token), no calidad de tareas; no hay evidencia de rendimiento en benchmarks estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-CoreML
- Variante de contexto corto: https://huggingface.co/Xylolabs/Qwen3-1.7B-ctx1024-CoreML
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio xyloNPU: https://github.com/XylolabsInc/xyloNPU
- Repositorio de assets y referencia: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de uv: https://docs.astral.sh/uv/
- BENCHMARKS.md: referenciado en la model card sin URL directa disponible
- NOTICE: incluido en el repositorio, sin URL directa disponible
