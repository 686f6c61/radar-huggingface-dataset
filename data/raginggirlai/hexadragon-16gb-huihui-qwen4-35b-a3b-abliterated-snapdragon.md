# RagingGirlAI/HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon

## Resumen

HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon es una cuantización GGUF de Huihui-Qwen4-35B-A3B-abliterated, una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen4-35B-A3B, desarrollada por RagingGirlAI. El objetivo declarado es ejecutar modelos grandes en equipos Snapdragon X con 16 GB de memoria, usando CPU y NPU en conjunto, aunque los ficheros son GGUF estándar compatibles con llama.cpp en cualquier plataforma.

La cuantización se realizó con una receta denominada RSI (recursive self-improvement), heredada de la build RSI16-486 de otro modelo de la misma familia (Qwen4-35B-A3B Chiseled). El paquete incluye el modelo principal en IQ2_S (11,6 GB), una tabla n-gram de 11,5 GB que permanece en SSD, un proyector de visión Q8_0 de 0,6 GB y un modelo borrador de 0,2 GB para decodificación especulativa en el motor propio HexaDragon.

Es relevante porque demuestra una vía para desplegar un MoE de 35B activando solo 3B parámetros en hardware ARM de consumo con 16 GB de RAM, algo poco habitual en modelos de este tamaño. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo es "uncensored" y carece de salvaguardas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), variante abliterated |
| Parámetros totales | 55.518.065.792 (según metadatos del Hub; el nombre comercial indica 35B) |
| Parámetros activos | 3B (según denominación A3B) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server; no se especifica el máximo nativo) |
| Tipos de cuantización | IQ2_S (modelo principal), Q8_0 (proyector de visión), 2.0 bits (modelo borrador) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13489 o superior) + formato propio .hd16 para el motor HexaDragon |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen4, en su variante 35B-A3B, es decir, 35.000 millones de parámetros totales con 3.000 millones activos por token. La versión de huihui-ai aplica "abliteration", una técnica de edición de pesos que elimina los mecanismos de rechazo del modelo original, produciendo un modelo sin censura. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La contribución de RagingGirlAI es exclusivamente la cuantización: aplica una receta obtenida mediante "recursive self-improvement" (un agente de IA construye una versión, la mide, aprende y construye la siguiente) heredada de la build RSI16-486 de Qwen4-35B-A3B Chiseled. El modelo incluye un proyector de visión para entrada image-text-to-text y un modelo borrador para decodificación especulativa en el motor HexaDragon, que combina CPU y NPU en Snapdragon X bajo Linux (Omarchy). La tabla n-gram (11,5 GB) se mantiene en SSD mediante `--lazy-mode on` para no consumir RAM.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Capacidad de visión (image-text-to-text) mediante el proyector mmproj Q8_0.
- Razonamiento y matemáticas (capacidades heredadas de Qwen4-35B-A3B; sin datos de benchmarks publicados).
- Generación de código y uso como backend de agentes de programación (la model card propone integrarlo con OpenCode, Claude Code o Codex).
- Decodificación especulativa con modelo borrador en el motor HexaDragon, que acelera la generación.
- Ejecución on-device en Snapdragon X con 16 GB de RAM, usando CPU y NPU.
- Modelo sin censura (abliterated): no aplica rechazos por contenido.
- No se menciona soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Asistente de programación local en un portátil Snapdragon X: el modelo actúa como backend de agentes como OpenCode o Claude Code, aprovechando la decodificación especulativa del motor HexaDragon para reducir la latencia en un equipo de 16 GB.
- Atención al cliente multilingüe (inglés/chino): conversaciones multi-turno con hasta 32.768 tokens de contexto, ejecutadas íntegramente en el dispositivo sin enviar datos a la nube.
- Análisis de imágenes en el borde: el proyector de visión permite describir capturas, diagramas o documentos escaneados en un portátil ARM sin GPU dedicada.
- Investigación sobre modelos sin censura: útil para estudiar comportamiento de modelos abliterated, sesgos y riesgos en entornos controlados.
- Procesamiento de documentos largos en local: resúmenes y extracción de información sobre textos de decenas de miles de tokens, con la tabla n-gram en SSD para no saturar la RAM.
- Prototipado de agentes autónomos en ARM64/Linux: el modelo sirve para validar pipelines de agentes multi-paso en hardware de consumo antes de escalar a servidores.
- Evaluación de cuantizaciones extremas (IQ2_S): referencia práctica para medir la degradación de calidad de un MoE de 35B comprimido a ~2 bits por parámetro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones completas se realizaron con el modelo Chiseled y que este modelo "solo se comprobó brevemente".

## Requisitos de hardware

- RAM: 3,1 GB fijos medidos bajo Linux, más el modelo principal (11,6 GB) que permanece en RAM en la medida en que haya espacio; el resto se lee desde SSD.
- Almacenamiento: 24,0 GB de repo (11,6 GB modelo principal + 11,5 GB tabla n-gram + 0,6 GB proyector de visión + 0,2 GB modelo borrador).
- GPU: no se requiere GPU dedicada; el motor HexaDragon usa CPU y NPU de Snapdragon X. Los GGUF son compatibles con llama.cpp en cualquier plataforma (b13489 o superior).
- Cabe en equipos de 16 GB de RAM (Snapdragon X u otros); para 32 GB existe la variante HexaDragon-32GB.
- Despliegue: llama.cpp (llama-server con `--mmproj` y `--lazy-mode on`), motor HexaDragon (engine-omarchy-v1 y v2 para Linux; engine-windows vacío), o motores de usuario como ToRc (recomendado por el autor).
- Latencia y throughput: no disponibles; el autor advierte que la lectura desde SSD es más lenta que desde RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated | 55,5B totales / 3B activos | 32.768 (ejemplo) | Apache 2.0 | GGUF en HF, motor propio Linux |
| Huihui-Qwen4-35B-A3B-abliterated (base) | 35B-A3B | no disponible | Apache 2.0 | HF, pesos completos |
| HexaDragon-16GB-Qwen4-35B-A3B-Chiseled | 35B-A3B | no disponible | Apache 2.0 | GGUF en HF, misma familia |
| HexaDragon-32GB (misma serie) | 35B-A3B | no disponible | Apache 2.0 | GGUF en HF, para 32 GB |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" y abliterated: no tiene salvaguardas; las respuestas pueden ser erróneas, ofensivas o dañinas, según advierte el propio autor.
- La cuantización IQ2_S (~2 bits) implica pérdida de calidad frente a los pesos completos; no hay benchmarks que cuantifiquen esa degradación.
- Idiomas limitados a inglés y chino; no se garantiza un buen rendimiento en castellano.
- La tabla n-gram de 11,5 GB debe permanecer en SSD con `--lazy-mode on`; si se carga en RAM, no cabe en equipos de 16 GB.
- El motor HexaDragon está pensado para Snapdragon X con Linux (Omarchy); la versión para Windows está vacía y el autor pide colaboradores.
- El autor no recomienda el motor HexaDragon para producción; sugiere ToRc como alternativa.
- La build RSI16-486 se heredó de otro modelo y solo se comprobó brevemente en esta variante.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin salvaguardas traslada la responsabilidad al operador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Variante Chiseled: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Variante 32GB: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon
- Motor ToRc: https://github.com/Rendeverance/ToRc
- Omarchy (Linux): https://omarchy.org
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/blob/main/LICENSE
- Créditos: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/blob/main/NOTICE
- Discusiones: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/discussions
