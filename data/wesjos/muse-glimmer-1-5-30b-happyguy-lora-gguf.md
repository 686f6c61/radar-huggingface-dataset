# wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF

## Resumen

Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF es un adaptador LoRA en formato GGUF (f16) publicado por el usuario wesjos para el modelo base Muse-Glimmer-1.5-30B, en su variante cuantizada de 4 bits de unsloth. No es un modelo completo, sino un delta de pesos de 235 MB que se monta sobre el modelo base mediante la opción `--lora` de llama.cpp, sin necesidad de fusionar pesos, lo que permite ajustar la escala del adaptador en tiempo de ejecución.

El adaptador corresponde a la versión GGUF del PEFT original "HappyGuy" y está pensado para sesiones de agente en herramientas como opencode, con soporte de modos de razonamiento (etiquetas think), escritura y ejecución de shell. El modelo base es multimodal (incluye proyector `mmproj` para visión) y maneja inglés y chino. La relevancia de esta ficha es limitada: se trata de un artefacto derivado con 0 descargas y 0 likes en el momento de la consulta, y la información disponible sobre el modelo base es escasa.

La licencia declarada es Apache-2.0, heredada del modelo base. El repositorio ocupa 0,2 GB, coherente con un adaptador LoRA y no con un modelo completo de 30B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer-1.5-30B; detalles de arquitectura no disponibles) |
| Parametros totales | 30B en el modelo base (según el nombre); el adaptador LoRA contiene 520 tensores (416 `lora_a`/`lora_b` en 52 capas × q/k/v/o, más 104 tensores sintéticos de normalización) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 32768 tokens (configuración de ejemplo en llama-server con KV cache q8_0) |
| Tipos de cuantizacion | El adaptador se distribuye en f16; el modelo base GGUF referenciado usa UD-Q4_K_XL y el proyector multimodal Q8_0 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA f16 para llama.cpp); el PEFT original está en formato PEFT; el modelo base en GGUF y bnb-4bit |

## Arquitectura y entrenamiento

El adaptador se monta sobre Muse-Glimmer-1.5-30B, un modelo de 30B parámetros con capacidades multimodales (el repositorio incluye un `mmproj` para visión) y soporte de razonamiento mediante etiquetas think. La conversión a GGUF se realizó con `llama.cpp/convert_lora_to_gguf.py --outtype f16`, aplicando el conversor oficial de Glimmer 1.5, que gestiona el reordenamiento del layout RoPE de Q/K y la síntesis de `qk_norm`. Las entradas perezosas de `vision_tower` del adaptador de entrenamiento se descartan automáticamente por la arquitectura de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el adaptador se entrenó con RLHF o DPO. El nombre "HappyGuy" sugiere un ajuste de estilo o personalidad, pero no hay documentación técnica que lo confirme.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento con modo thinking (etiquetas think), según los ejemplos de demo en opencode.
- Capacidades de agente: escritura de código, generación de SVG, creación de páginas web y ejecución de comandos shell en sesiones de agente.
- Capacidades multimodales a través del proyector `mmproj` del modelo base (visión).
- Ajuste de comportamiento mediante escala LoRA configurable en tiempo de ejecución.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Sesiones de agente en terminal (opencode): el adaptador se monta con `--lora` en llama-server y permite ejecutar tareas de razonamiento, escritura y shell con un modelo de 30B en una sola GPU de 24 GB, ajustando la intensidad del estilo "HappyGuy" sin reentrenar.
- Generación de código y artefactos web: los ejemplos de la model card muestran la creación de una animación SVG y una página web de presentación, lo que lo hace adecuado para prototipado rápido de front-end.
- Asistente bilingüe inglés-chino: el modelo base cubre ambos idiomas y el adaptador conserva esa capacidad, útil para equipos con documentación mixta.
- Experimentación con LoRA en llama.cpp: el adaptador sirve como ejemplo práctico de conversión PEFT a GGUF y de montaje en caliente con `--lora`, útil para desarrolladores que quieran replicar el flujo.
- Despliegue en hardware de consumo: con el base en Q4_K_XL, el proyector y el draft de decodificación especulativa suman unos 21 GB, cabe en una GPU de 24 GB con contexto de 32768 tokens y KV cache q8_0.
- Evaluación de adaptadores de personalidad: permite comparar el comportamiento del modelo base con y sin el adaptador variando la escala LoRA, sin tocar los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: según la model card, base + mmproj + draft de decodificación especulativa (dflash) ocupan aproximadamente 21 GB; con el LoRA, unos 21,2 GB, con contexto de 32768 tokens y KV cache q8_0.
- GPU recomendadas: una GPU de 24 GB es suficiente según las pruebas del autor (por ejemplo, RTX 4090, RTX 3090 o A5000). No se documentan pruebas en A100/H100.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con el base en Q4_K_XL.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`, `-ngl 999`, `-fa on`, `-ctk q8_0`, `-ctv q8_0`, `--ctx-size 32768`, `--jinja`). No se documentan otras opciones como vLLM, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF (este) | Adaptador sobre base 30B | 32768 (config. ejemplo) | Apache-2.0 | GGUF LoRA f16 | Delta de 235 MB, montaje con `--lora` |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B | No disponible | Apache-2.0 (heredada) | GGUF (UD-Q4_K_XL) | Modelo base sin adaptador |
| wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA | Adaptador sobre base 30B | No disponible | Apache-2.0 | PEFT | Versión original del adaptador antes de convertir a GGUF |
| unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit | 30B | No disponible | Apache-2.0 (heredada) | bnb-4bit | Base cuantizada en 4 bits usada para el entrenamiento |

No se dispone de datos de rendimiento para comparar cualitativamente con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere el modelo base GGUF de unsloth y, para visión, el `mmproj` correspondiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni evidencia de robustez en producción.
- No hay benchmarks publicados que respalden mejoras de rendimiento frente al modelo base.
- El alcance del recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre "30B".
- Idiomas limitados a inglés y chino; no se documenta soporte de español.
- Los tensores `blk.*.attn_q_norm/attn_k_norm.weight` sintéticos son ignorados por llama-adapter (el autor lo califica de inocuo), pero conviene verificar la compatibilidad con la versión de llama.cpp utilizada.
- Riesgo de alucinación y sesgos: no documentados; al tratarse de un ajuste de estilo sin evaluación publicada, el comportamiento puede desviarse del base.
- Licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribución y las condiciones del modelo base deben respetarse.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF
- PEFT original del adaptador: https://huggingface.co/wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA
- Modelo base GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo base bnb-4bit: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit
- Demo SVG: https://huggingface.co/wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF/resolve/main/demo/pelican-svg.png
- Demo webui: https://huggingface.co/wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF/resolve/main/demo/glimmer-webui.png
- Demo estado del sistema: https://huggingface.co/wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF/resolve/main/demo/system-status-zh.png
