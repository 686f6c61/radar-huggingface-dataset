# ramachandrajoshi/Agent-Venus-35BA3B-NVFP4-Basalt

## Resumen

Agent-Venus-35BA3B-NVFP4-Basalt es un paquete de inferencia en formato `.basalt` del modelo Agent-Venus-35BA3B en cuantización NVFP4, publicado por el usuario de Hugging Face `ramachandrajoshi`. El modelo original lo desarrolla el equipo Venus de Ant Group (`inclusionAI/Agent-Venus-35BA3B`), la cuantización NVFP4 la realiza IteraCompute y el motor y formato los aporta Basalt. Está pensado para ejecución en una única GPU NVIDIA Blackwell (RTX 50-series en adelante) y no funciona en GPUs anteriores.

Se trata de un modelo multimodal de arquitectura MoE con 35B parámetros totales y aproximadamente 3B activos (según la nomenclatura A3B), orientado a agentes, uso de herramientas, computer use y comprensión de imagen y texto. Incluye un drafter MTP (multi-token prediction) propio para decodificación especulativa y un torre de visión de 27 bloques en BF16. El paquete pesa 33,8 GB en el repositorio y se distribuye en un único archivo de 31,51 GiB que contiene pesos, tokenizador, plantilla de chat, drafter, torre de visión y metadatos.

Su relevancia radica en empaquetar un modelo agéntico multimodal grande en un formato optimizado para hardware Blackwell de consumo y estaciones de trabajo, permitiendo inferencia local con API compatible con OpenAI. No obstante, el autor indica que este pack es una conversión comunitaria y no lo ha evaluado con benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, hyper-connections y capa MTP; torre de visión de 27 bloques; familia Qwen4 MoE |
| Parametros totales | 35B (según nomenclatura 35BA3B) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | 32768 tokens (valor configurado en el ejemplo de despliegue con `--max-context 32768`) |
| Tipos de cuantizacion | Expertos enrutados: NVFP4 (E2M1 + UE4M3 por cada 16, escala FP32 de matriz); proyecciones de atención, Gated DeltaNet y expertos compartidos: int8 con una escala FP32 por fila; cabeza de salida: int8; hyper-connections: FP8 E4M3; tabla n-gram (PLE): IQ4_NL; visión: BF16; KV cache: int8 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (archivo único de 31,51 GiB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de la familia Qwen4 con 40 capas y 256 expertos enrutados por capa, complementada con módulos Gated DeltaNet, hyper-connections y una capa de multi-token prediction (MTP) que actúa como drafter especulativo. El paquete incluye además una torre de visión de 27 bloques en BF16 para la tarea image-text-to-text. Los expertos enrutados conservan la cuantización NVFP4 del checkpoint de IteraCompute bit a bit (códigos E2M1 y escalas de bloque UE4M3 cada 16, con escala de matriz FP32), mientras que el resto de proyecciones y la cabeza de salida se redondearon una sola vez a int8 desde BF16, las hyper-connections a FP8 E4M3 y la tabla PLE a IQ4_NL.

La conversión se realizó con `tools/convert/convert.py` de Basalt siguiendo la receta de Qwen4-35B-A3B, sin drafter DFlash 2 (no existe para este modelo, por lo que MTP es el único drafter especulativo) y sin estadísticas de calibración, por lo que los expertos no se volvieron a redondear. Durante la conversión se verificó la dequantización de un experto frente a los pesos BF16 originales, obteniendo un error relativo de 0,094–0,095 en gate, up y down, consistente con el RMSE del 9,47 % reportado por IteraCompute. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni técnicas de alineación (RLHF/DPO) del modelo original.

## Capacidades

- Generación de texto y razonamiento, incluido modo de pensamiento según las etiquetas think mencionadas en la información de la model card.
- Comprensión multimodal image-text-to-text mediante la torre de visión de 27 bloques.
- Capacidades agénticas orientadas a tool-use y computer-use, con razonamiento multi-paso.
- Soporte de function calling / tool calling, expuesto a través de la API compatible con OpenAI del servidor Basalt.
- Multilingüe, limitado a inglés y chino.
- Decodificación especulativa con drafter MTP propio.
- Memoria de contexto mediante tabla n-gram (PLE) leída por defecto desde SSD.
- Cuantización de KV cache a int8 para reducir huella de memoria en contexto largo.

## Casos de uso

- Aplicaciones de agentes de escritorio y computer use: el modelo puede controlar interfaces y ejecutar acciones multi-paso en entornos interactivos mediante tool calling, usando los 32768 tokens de contexto para mantener el historial de acciones y observaciones.
- Automatización de flujos de trabajo con herramientas externas: integración en pipelines donde el modelo decide qué función invocar, interpreta resultados y encadena llamadas gracias a su diseño orientado a agentes y la API compatible con OpenAI.
- Asistentes multimodales locales: análisis de capturas de pantalla, documentos o imágenes en equipos con GPU Blackwell de consumo, combinando la torre de visión y la generación de texto en un único archivo.
- Chat de soporte en inglés y chino: conversaciones multi-turno con detalles complejos usando los 32768 tokens de contexto y la decodificación especulativa MTP para reducir latencia.
- Investigación sobre cuantización NVFP4: este paquete sirve como material de referencia para estudiar el impacto de NVFP4 en expertos MoE y de las conversiones int8/FP8 en cabezas de atención, con los errores relativos medidos publicados en la model card.
- Despliegue on-premise con requisitos de privacidad: inferencia local en una única GPU Blackwell sin envío de datos a terceros, manteniendo la n-gram table opcionalmente en SSD para acotar el consumo de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que este pack comunitario no ha sido evaluado con benchmarks y que su calidad debe ser la del checkpoint NVFP4 más los redondeos int8/FP8 descritos. Como referencia indirecta, la model card cita un RMSE del 9,47 % reportado por IteraCompute para el checkpoint NVFP4 y un error relativo medido de 0,094–0,095 en un experto dequantizado frente a BF16.

## Requisitos de hardware

- GPU: exclusivamente NVIDIA Blackwell (RTX 50-series y posteriores). El motor Basalt no funciona en GPUs anteriores.
- VRAM estimada: el archivo de pesos ocupa 31,51 GiB, por lo que se necesita una GPU con al menos 32 GB para cargar los pesos completos; con KV cache int8 y contexto de 32768 tokens, la huella será mayor. No se dispone de cifras exactas de VRAM total en la información disponible.
- Opciones de GPU: RTX 50-series de gama alta (32 GB o más), estaciones de trabajo Blackwell o GPUs de datacenter Blackwell. No cabe en GPUs de consumo con menos de 32 GB.
- Despliegue: motor Basalt (`bin/basalt serve`), que expone API compatible con OpenAI en `http://127.0.0.1:8080/v1`; flags de ejemplo `--kv int8 --max-context 32768 --drafter mtp --ple-io direct --vision dynamic`. Basalt dispone de builds para Linux y Windows (`bin\basalt.exe`).
- Lectura de la tabla PLE: por defecto desde SSD (`--ple-io direct`), lo que reduce el uso de VRAM a cambio de I/O.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ramachandrajoshi/Agent-Venus-35BA3B-NVFP4-Basalt | 35B MoE (~3B activos) | 32768 | `.basalt` NVFP4/int8/FP8 | Apache-2.0 | Pack comunitario para Basalt, solo Blackwell, multimodal y agéntico |
| IteraCompute/Agent-Venus-35BA3B-NVFP4 | 35B MoE (~3B activos) | no disponible | NVFP4 (compressed-tensors) | Apache-2.0 | Checkpoint NVFP4 upstream del que deriva este pack |
| inclusionAI/Agent-Venus-35BA3B | 35B MoE (~3B activos) | no disponible | BF16 (formato original) | Apache-2.0 | Modelo base del equipo Venus de Ant Group, multimodal y agéntico |
| Qwen4-35B-A3B | 35B MoE (~3B activos) | no disponible | GGUF/safetensors (según guía de Basalt) | no disponible | Misma forma que Agent-Venus; existe guía de despliegue en Basalt |

## Limitaciones y advertencias

- Solo funciona en GPUs NVIDIA Blackwell (RTX 50-series y posteriores); no es compatible con arquitecturas anteriores.
- Este pack no ha sido evaluado con benchmarks; el rendimiento debe suponerse igual al del checkpoint NVFP4 más el impacto de los redondeos int8, FP8 e IQ4_NL.
- No incluye estadísticas de calibración y los expertos no se volvieron a redondear; el error relativo medido ronda el 9,5 % respecto a BF16 en los expertos.
- Idiomas limitados a inglés y chino; el rendimiento en castellano u otros idiomas no está documentado y no se recomienda su uso sin evaluar.
- Al ser un modelo orientado a agentes y computer use, presenta riesgo de ejecutar acciones erróneas en entornos mal aislados; conviene aplicar sandboxing y validación de acciones.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero este paquete es una conversión comunitaria sin garantía de soporte ni mantenimiento.
- El uso de la tabla PLE desde SSD introduce dependencia de I/O en tiempo de inferencia.
- No existe drafter DFlash 2 para este modelo; MTP es la única opción de decodificación especulativa.

## Enlaces

- Hugging Face del pack: https://huggingface.co/ramachandrajoshi/Agent-Venus-35BA3B-NVFP4-Basalt
- Modelo base NVFP4: https://huggingface.co/IteraCompute/Agent-Venus-35BA3B-NVFP4
- Modelo original: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Motor Basalt: https://github.com/jesdga95/basalt
- Releases de Basalt: https://github.com/jesdga95/basalt/releases/latest
- Guía de Qwen4-35B-A3B en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Web de IteraCompute: https://iteracompute.com/
