# Xylolabs/Qwen3.5-2B-QC

## Resumen

Qwen3.5-2B-QC es un paquete de binarios cuantizados para el NPU Hexagon de Qualcomm derivado de Qwen/Qwen3.5-2B, publicado por Xylolabs como proyecto comunitario independiente (sin afiliación con Qualcomm). No es un modelo nuevo: es una adaptación de inferencia del modelo base de 2.000 millones de parámetros a ONNX Runtime con el execution provider QNN, orientada a placas con procesador Qualcomm (en concreto la QCS6490 DragonWing con Hexagon HTP v68).

La relevancia de esta ficha reside en que habilita la ejecución local del modelo de 2B en hardware de bajo consumo y sin GPU dedicada, con binarios de contexto cuantizados con GPTQ (W4A16 y cabeza LM W8A16), estado recurrente en UINT16 y caché KV en UINT8, repartidos en tres dominios de protección FastRPC y con un contexto configurado de 1.024 tokens. El modelo base es un decodificador híbrido de 24 capas que combina 18 capas de Gated DeltaNet con 6 capas de atención GQA con Partial-RoPE.

Es relevante ahora porque la model card reporta 9,34 tok/s en decodificación y hasta 55,26 tok/s en prefill sobre una QCS6490, con un pico de memoria residente de 521 MB, además de una batería de 92 preguntas cortas en inglés y coreano donde el paquete conserva 75 frente a las 81 del original en BF16. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: decodificador de 24 capas con 18 capas de Gated DeltaNet y 6 capas de atención GQA con Partial-RoPE |
| Parametros totales | 2B (modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | GPTQ W4A16 con protección per-channel W8 en proyecciones sensibles; cabeza LM W8A16 en dos partes; estado recurrente UINT16; caché KV UINT8 |
| Idiomas soportados | en, zh, ko, multilingual (el modelo base declara soporte para 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (onnxruntime-qnn) con dos binarios de contexto compartidos de pesos con AR=8 y AR=1; librería onnxruntime; tamaño del repo 2,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura causal de 24 capas en la que 18 son Gated DeltaNet (capa recurrente con estado) y 6 son capas de atención estándar de tipo GQA con Partial-RoPE. El paquete QC conserva esa topología y la cuantiza para el Hexagon NPU mediante GPTQ en configuración W4A16, manteniendo pesos en W8 por canal en las proyecciones consideradas sensibles. Los binarios de contexto se dividen en dos variantes con ratios de autoregresión AR=8 y AR=1 compartiendo el mismo repositorio de pesos, y la cabeza de lenguaje se reparte en dos partes en W8A16. El estado recurrente de las capas DeltaNet se almacena en UINT16 y la caché KV en UINT8, lo que explica que el conjunto de binarios (fragmentos más cabeza) ocupe 1.285,3 MB.

La model card no detalla el proceso de entrenamiento del paquete cuantizado más allá de indicar que se utilizaron prompts de calibración (cuatro de las 96 preguntas de evaluación se excluyeron porque su contenido aparecía en los prompts de calibración). Para el modelo base, la ficha de Qwen menciona preentrenamiento y postentrenamiento, entrenamiento multimodal con fusión temprana y generalización mediante RL escalado a entornos multiagente, pero no aporta cifras de tokens ni composición del dataset en la información disponible. La documentación también indica que el paquete se apoya en tres dominios de protección FastRPC y que requiere FastRPC 1.0.7 (con `fastrpc-dev`) en la placa para funcionar.

## Capacidades

- Generación de texto en inglés, chino, coreano y multilingüe según los metadatos declarados; el modelo base amplía la cobertura a 201 idiomas y dialectos.
- El modelo base Qwen3.5 incorpora una base unificada de visión y lenguaje según su model card, aunque esta ficha no documenta que el paquete QNN conserve capacidades de visión.
- Inferencia local en el NPU Hexagon de Qualcomm, con ejecución sobre QCS6490 DragonWing y modo `burst`.
- Dos modos de prefill: token a token por defecto y prefill en bloques de 8 tokens mediante `--use-ar-prefill`, con impacto distinto en precisión y velocidad.
- Soporte de contexto de 1.024 tokens, adecuado para tareas de pregunta-respuesta corta, copia de líneas, sumas y conocimiento general.
- Capacidades de tool calling, agentes y razonamiento multi-paso no disponibles de forma explícita en la información del paquete QC; el modelo base las documenta de forma genérica.

## Casos de uso

- Inferencia local en dispositivos embebidos con NPU: el paquete permite ejecutar un modelo de 2B en una placa QCS6490 sin GPU, con 521 MB de memoria residente y 58,3 °C de temperatura, lo que lo hace viable en dispositivos con presupuesto térmico y de memoria reducido.
- Asistentes de voz o interfaz en dispositivos industriales: la ventana de 1.024 tokens y los 9,34 tok/s de decodificación cubren interacciones cortas de comando y respuesta en inglés, chino o coreano dentro del propio dispositivo.
- Prototipado y pruebas de OEM: el modelo base está pensado para prototipado y ajuste específico; este paquete permite validar el pipeline QNN/QNN-EP en hardware Qualcomm antes de invertir en un modelo mayor.
- Evaluación y benchmarking de NPU: el repo enlaza XylolabsInc/npu-benchmarks y el propio paquete sirve como caso de prueba reproducible para medir prefill, decodificación, temperatura y memoria en placas Hexagon.
- Clasificación o respuesta a preguntas cortas en kioscos y paneles: las 92 preguntas de la evaluación (sumas, conocimiento general, copia de una línea) reflejan un caso realista de QA breve con decodificación greedy.
- Pruebas de cuantización GPTQ sobre arquitecturas DeltaNet: el paquete documenta el efecto de la cuantización W4A16 con protección W8 frente al BF16 original (75/92 frente a 81/92), lo que resulta útil para investigar técnicas de cuantización en capas recurrentes.
- Despliegue de borde en entornos sin conectividad: al ejecutarse completamente en local con `onnxruntime-qnn`, evita el envío de datos a la nube en aplicaciones de campo.

## Benchmarks y rendimiento

Los datos publicados en la model card incluyen una tabla de rendimiento en hardware y una comparativa de precisión sobre 92 preguntas cortas en inglés y coreano con decodificación greedy.

| Medición | Valor |
|---|---|
| Hardware | QCS6490 DragonWing, Hexagon HTP v68, modo burst, un núcleo Cortex-A78 (`taskset -c 4`) |
| Configuración | pp128 / tg32, ctx_len=1024, 3-PD |
| Binarios (fragmentos + cabeza) | 1.285,3 MB |
| Prefill pp128, un token a la vez | 12,77 tok/s |
| Prefill pp128 con `--use-ar-prefill` | 55,26 tok/s |
| Decodificación tg32 | 9,34 tok/s |
| Memoria residente / temperatura | 521 MB / 58,3 °C |

| Modelo | Correctas |
|---|---|
| Qwen/Qwen3.5-2B, BF16 | 81 de 92 |
| Este paquete, QCS6490 DragonWing | 75 de 92 |
| Este paquete con `--use-ar-prefill` | 73 de 92 |

De las 96 preguntas originales, cuatro se excluyeron porque su contenido aparecía en los prompts de calibración. El paquete produce exactamente el mismo texto que el original en 63 de las 92 respuestas (65 con `--use-ar-prefill`).

## Requisitos de hardware

- Hardware objetivo: placa QCS6490 DragonWing con NPU Hexagon HTP v68; no se documenta soporte en otras plataformas.
- Memoria: pico de 521 MB de memoria residente y 1.285,3 MB de binarios en disco (repo de 2,3 GB).
- GPU dedicada: no se requiere GPU; la inferencia se ejecuta en el NPU Hexagon mediante ONNX Runtime QNN. No cabe en GPU consumer porque el paquete está compilado para QNN, no para CUDA o ROCm.
- CPU: se recomienda fijar un núcleo Cortex-A78 con `taskset -c 4`; la model card no da más detalles de asignación.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con dependencias `numpy`, `tokenizers<1` y `huggingface-hub`; en placa, FastRPC 1.0.7 y `fastrpc-dev`.
- Latencia y throughput: prefill de 12,77 tok/s (token a token) o 55,26 tok/s (prefill en bloques de 8) y decodificación de 9,34 tok/s con 3-PD en la configuración medida.
- El script de ejecución es `run_qwen3_5_qcs6490.py`; la model card advierte de que las versiones anteriores a 2026-12-29 podían colgar la placa y recomienda redescargar los ficheros de pesos anteriores a 2026-12-27.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-QC | 2B | 1.024 tokens | Apache 2.0 | Hugging Face, binarios QNN | 75/92 en QA corta; 9,34 tok/s en QCS6490 |
| Qwen/Qwen3.5-2B | 2B | no disponible en la información proporcionada | Apache 2.0 | Hugging Face, formato Transformers | Referencia BF16: 81/92 en la misma prueba |
| Alternativas cuantizadas para llama.cpp/Ollama (GGUF) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos sobre Qwen3.5-2B en GGUF en la información proporcionada |
| Modelos QNN de otros autores para Hexagon | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativa pública en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica con alternativas de otros autores en el mismo formato QNN ni con cuantizaciones GGUF.

## Limitaciones y advertencias

- La ventana de contexto está fijada en 1.024 tokens; el paquete no sirve para conversaciones largas ni documentos extensos.
- La precisión cae respecto al BF16 original: 75/92 frente a 81/92, y el modo `--use-ar-prefill` empeora la puntuación de 75 a 73.
- La evaluación disponible consta solo de 92 preguntas cortas en inglés y coreano con decodificación greedy; no hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.
- Los prompts de calibración contenían el contenido de cuatro de las 96 preguntas de evaluación, lo que supone una posible contaminación en la medición.
- El paquete solo funciona en hardware Qualcomm compatible con QNN y FastRPC; no es portable a otras GPU o CPU sin una reconversión.
- La model card del paquete no documenta capacidades de tool calling, agentes ni visión, aunque el modelo base declare capacidades de visión y agentes; no se debe asumir que estas sobrevivan a la conversión QNN.
- El modelo base de 2B está declarado por Qwen como pensado para prototipado, ajuste específico e investigación, no como modelo de producción genérico.
- La licencia Apache 2.0 se hereda del modelo base; el paquete incluye ficheros LICENSE y NOTICE propios.
- Es un proyecto comunitario independiente, sin afiliación, respaldo ni patrocinio de Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad registrada de Qualcomm Incorporated.
- Existen riesgos generales de sesgo y alucinación propios de un modelo de 2B cuantizado en W4A16, aunque no se documentan sesgos específicos en la información proporcionada.
- Los scripts de ejecución publicados con anterioridad al 29 de diciembre de 2026 podían colgar la placa; hay que usar las版本 actuales y redescargar los pesos anteriores al 27 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-QC
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c1636
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-2b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de tensix-bfp-gptq (referenciado en los logotipos de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
- Fichero BENCHMARKS.md y sección de ficheros reemplazados: se menciona en la model card como enlace relativo dentro del repositorio
