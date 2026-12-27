# Renesas/RWKV-7-World-1.5B-GGUF

## Resumen

RWKV-7-World-1.5B-GGUF es una conversión a formato GGUF del modelo fla-hub/rwkv7-1.5B-world, publicada por Renesas para ejecutar inferencia de modelos de lenguaje sobre la NPU NPX6 integrada en el SoC Renesas R-Car X5H, orientado al sector de automoción. El repositorio incluye dos artefactos: un GGUF en FP16 generado sin modificaciones respecto a los pesos originales y un GGUF cuantizado en W8A8 (Q8_0 con escala por fila y `ffn_down` en FP16) producido por Renesas.

El modelo base pertenece a la familia RWKV-7, una arquitectura lineal de tipo recurrent/RNN con expresión matricial generalizada (RWKV-7 "Goose"), que se caracteriza por coste de atención lineal y estado constante durante la decodificación, lo que la hace adecuada para despliegue en hardware embebido con memoria limitada. El modelo tiene 1.527.799.808 parámetros (aproximadamente 1,5B) y está pensado para generación de texto conversacional en inglés y otros idiomas, aunque la ficha no detalla la composición multilingüe.

Su relevancia actual radica en que demuestra la ejecución de un LLM de 1,5B directamente en una NPU de borde (12 núcleos a 1066 MHz) mediante NPX_Toolkit, una distribución de llama.cpp con backend de NPU, alcanzando 12,7 tok/s en FP16 y 17,6 tok/s en W8A8 en decodificación con batch 1. Esto lo convierte en una referencia práctica para quien necesite evaluar inferencia en hardware automotriz con presupuesto térmico y de energía restringidos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (lineal, tipo recurrente con atención lineal matricial generalizada) |
| Parametros totales | 1.527.799.808 (aprox. 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no especificada en la ficha; la prueba de rendimiento usa contexto de 2048 tokens y el SDK admite `-c 4096` en los ejemplos |
| Tipos de cuantizacion | FP16 y W8A8 (Q8_0 con escala por fila, `ffn_down` en FP16) |
| Idiomas soportados | no disponibles en la ficha |
| Licencia | Apache 2.0 (heredada del modelo base fla-hub/rwkv7-1.5B-world) |
| Formato de pesos | GGUF (`RWKV-7-World-1.5B-F16.gguf` y `RWKV-7-World-1.5B-Q8_0-rowscale.gguf`) |

## Arquitectura y entrenamiento

El modelo base fla-hub/rwkv7-1.5B-world emplea la arquitectura RWKV-7, que sustituye la atención cuadrática habitual por un mecanismo recurrente lineal con matrices de transición dependientes del token. En la práctica esto implica un coste de memoria constante por paso de decodificación (estado recurrente frente a caché KV creciente) y un coste de prefill lineal en la longitud del prompt. El modelo tiene 1.527.799.808 parámetros en total, sin componentes MoE, y está etiquetado como `text-generation` y `conversational`.

Los detalles del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO o datos de instrucción) no están recogidos en la ficha proporcionada. La conversión a GGUF FP16 se realizó con `convert_hf_to_gguf.py` de llama.cpp sin cambios adicionales; la variante W8A8 se generó con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16` del SDK de Renesas, manteniendo la capa `ffn_down` en FP16 para preservar precisión. La ficha menciona `x5h`, `NPX_Toolkit` y `Renesas` como etiquetas, lo que contextualiza el despliegue en el SoC R-Car X5H.

## Capacidades

- Generación de texto en modo conversacional (`conversational`, `text-generation`).
- Ejecución con llama.cpp y con la distribución NPX_Toolkit (llama-cli, llama-server con API compatible con OpenAI, llama-bench).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Inferencia en NPU NPX6 del R-Car X5H y en CPU (usada como referencia F32 para la medida de divergencia KL).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistente de voz a bordo en vehículos: el modelo puede gestionar diálogos conversacionales en la unidad de infoentretenimiento aprovechando la ejecución en la NPU NPX6 del R-Car X5H, sin depender de conectividad a la nube.
- Generación de respuestas en dominios acotados (manuales de usuario, navegación, diagnósticos) sobre una plataforma automotriz: la ventana de contexto de 2048-4096 tokens demostrada en las pruebas del SDK permite mantener varias interacciones recientes en el estado recurrente.
- Servicio local de completado de texto vía `llama-server` con API compatible con OpenAI: útil para prototipos en el propio vehículo o en equipos de desarrollo con NPU, integrando aplicaciones existentes sin cambiar el cliente.
- Clasificación y enrutado de consultas (intent detection) en pipelines embebidos: con 1,5B parámetros y 17,6 tok/s en W8A8, es viable para tareas de baja latencia con prompts cortos.
- Evaluación de rendimiento de NPU en laboratorio: `llama-bench` con `pp512`/`tg64` permite medir throughput y divergencia KL frente a la CPU F32, útil para validar cuantizaciones antes de desplegar.
- Prototipado de asistentes en hardware de borde con presupuesto de memoria de 18 GB configurado por `NPX_MEMORY_MB=18432`: la combinación de estado recurrente constante y cuantización Q8_0 reduce la huella de memoria frente a transformers de tamaño similar.
- Investigación sobre modelos RWKV en producción embebida: los artefactos FP16 y W8A8 con SHA-256 público permiten reproducir las medidas (12,7 tok/s FP16; 17,6 tok/s W8A8; divergencia KL 4,5e-05 y 0,044 respectivamente) y comparar con futuras versiones en el AI Dashboard de Renesas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. La ficha sí incluye medidas de rendimiento de inferencia en el R-Car X5H con una instancia NPU NPX6 (12 núcleos, 1066 MHz, batch 1) mediante NPX_Toolkit 1.0-rc5:

| Precisión | Decode (tok/s) | Prefill, prompt de 512 tokens (tok/s) | Divergencia KL frente a CPU F32 | Mismo token top-1 |
|---|---:|---:|---:|---:|
| FP16 | 12,7 | 124 | 4,5e-05 | 99,9% |
| W8A8 | 17,6 | 132 | 0,044 | 92,5% |

Con 2048 tokens en caché: FP16 registro prefill de 123 y decode de 12,8 tok/s; W8A8 registro prefill de 133 y decode de 17,4 tok/s. Las medidas se obtuvieron con `llama-bench` (`pp512` y `tg64`) y la precisión con `llama-perplexity --kl-divergence` frente a la CPU en F32 sobre 6 x 256 tokens. La variante W8A8 generada a partir del archivo GGUF Q8_0 rowscale presenta una perplejidad dentro del 2% o inferior respecto a la cuantización en carga con `NPX_W8A8=1`.

## Requisitos de hardware

- NPU NPX6 del Renesas R-Car X5H (12 núcleos a 1066 MHz): entorno validado para ambas variantes, con `NPX_MEMORY_MB=18432` en los ejemplos del SDK.
- Memoria: el tamaño del repositorio es de 4,8 GB; los archivos GGUF FP16 y W8A8 ocupan una fracción de ese total. El SDK reserva hasta 18 GB de memoria en la configuración de ejemplo, aunque la huella real del modelo de 1,5B es mucho menor.
- GPU de consumo: la ficha no documenta ejecución en GPU; el GGUF es compatible con llama.cpp en CPU y con backend de NPU de Renesas. La ejecución en RTX 4090, A100 o H100 no está verificada en la información disponible.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (llama-cli, llama-server con API compatible OpenAI, llama-bench) sobre xOS v4.32 en R-Car X5H; llama.cpp estándar en CPU u otras plataformas no está documentado en la ficha.
- Latencia y throughput: 12,7 tok/s (FP16) y 17,6 tok/s (W8A8) en decodificación con batch 1; prefill de 124-133 tok/s para prompts de 512 tokens, según la tabla del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue destacado |
|---|---:|---|---|---|
| Renesas/RWKV-7-World-1.5B-GGUF | 1,53B | no especificado (pruebas con 2048, SDK con `-c 4096`) | Apache 2.0 | NPU NPX6 en R-Car X5H vía NPX_Toolkit |
| fla-hub/rwkv7-1.5B-world | 1,53B | no disponible | Apache 2.0 | Modelo base en safetensors; conversión a GGUF con llama.cpp |
| Otros modelos de 1,5B en GGUF (p. ej. Qwen, Llama, Gemma) | ~1,5B | no disponible en esta ficha | variable | llama.cpp en CPU/GPU; ejecución en NPU no verificada |

No se dispone de datos de benchmarks comparativos entre esta variante y otros modelos de 1,5B en la información proporcionada. La ficha menciona que se pueden comparar resultados en el [Renesas AI Dashboard](https://huggingface.co/spaces/Renesas/AI-Dashboard), pero no incluye cifras.

## Limitaciones y advertencias

- La ficha no documenta los idiomas soportados ni la composición del dataset de entrenamiento; el sufijo "-world" del modelo base sugiere cobertura multilingüe, pero no se confirma.
- La longitud máxima de contexto no está especificada en la ficha; las pruebas usan 2048 tokens y los ejemplos del SDK pasan `-c 4096`. No debe asumirse una ventana mayor sin verificación.
- El modelo base es de 1,5B parámetros: es esperable una capacidad de razonamiento y conocimiento factual limitada en comparación con modelos de mayor tamaño, con mayor riesgo de alucinación en dominios especializados. No se han publicado tasas de alucinación.
- La variante W8A8 sacrifica precisión (divergencia KL 0,044 frente a 4,5e-05 en FP16 y 92,5% de coincidencia en token top-1); para tareas sensibles a la exactitud debe validarse el impacto.
- La ejecución en NPU requiere descargar NPX_Toolkit desde el portal seguro de Renesas con login myRenesas, lo que añade una dependencia de acceso y distribución.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el texto de la licencia y los avisos de atribución del modelo base.
- Las revisiones concretas de los archivos (`2fb62071c9bd9700534c35de00f4b452401a9d6e` para FP16 y `a00f239318319f24130422fd1eb5e811efab3c6d` para W8A8) y sus SHA-256 deben verificarse; la ficha advierte de que se use la revisión probada.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/RWKV-7-World-1.5B-GGUF
- Modelo base: https://huggingface.co/fla-hub/rwkv7-1.5B-world
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Documentación de inicio de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro de Renesas (Gen5 R-Car X5x SW AI): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
