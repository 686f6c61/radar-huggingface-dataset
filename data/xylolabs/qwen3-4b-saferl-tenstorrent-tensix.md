# Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix

## Resumen

Qwen3-4B-SafeRL-Tenstorrent-Tensix es una versión cuantizada del modelo Qwen3-4B-SafeRL de Alibaba Qwen, adaptada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix mediante el stack tt-metal y la librería ttnn. El modelo base es una variante de Qwen3-4B alineada en seguridad mediante aprendizaje por refuerzo con señal de recompensa híbrida procedente de Qwen3Guard-Gen, que penaliza contenido inseguro sin caer en rechazos evasivos sistemáticos.

La contribución de Xylolabs no es un nuevo modelo de lenguaje, sino un pipeline de cuantización de punto flotante en bloque (block floating point, BFP) aplicado a los pesos del decoder, con dos formatos empaquetados en carpetas separadas: BFP4 (bfloat4_b) y BFP8 (bfloat8_b). El resto de componentes del modelo permanece en bf16. El objetivo es reducir la huella de memoria y habilitar la inferencia en hardware NPU de Tenstorrent, un ecosistema alternativo a las GPU convencionales.

El modelo conserva la arquitectura transformer de Qwen3-4B, con aproximadamente 4.000 millones de parámetros, licencia Apache 2.0 y soporte declarado para inglés y coreano. Su relevancia actual radica en que demuestra un flujo de cuantización reproducible (con scripts de empaquetado y verificación incluidos) para hardware Tensix, con métricas de divergencia KL frente a BF16 publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B base), pesos del decoder cuantizados a BFP4/BFP8 |
| Parametros totales | Aproximadamente 4.000 millones (heredados de Qwen3-4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en el decoder; resto en bf16 |
| Idiomas soportados | Ingles y coreano (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para ttnn/Tensix), con index JSON y metadatos quant4.json |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-SafeRL parte de Qwen3-4B y se alinea en seguridad mediante aprendizaje por refuerzo con una funcion de recompensa hibrida que combina tres objetivos: maximizacion de seguridad (deteccion de contenido inseguro por Qwen3Guard-Gen-4B), maximizacion de utilidad y, segun la model card upstream, un tercer objetivo orientado a evitar rechazos excesivos. Este esquema busca mantener garantias de seguridad sin degradar la experiencia de uso con respuestas evasivas.

Sobre esa base, Xylolabs aplica una cuantizacion de punto flotante en bloque. En BFP4, las matrices del decoder se almacenan en bfloat4_b y el resto del modelo queda en bf16, con un tamano empaquetado de 2,822 GB y una divergencia KL media frente a BF16 de 0,0672 sobre 16.240 posiciones evaluadas. En BFP8, el decoder usa bfloat8_b, ocupa 4,639 GB y presenta una KL media de 0,00115. La evaluacion KL se realizo sobre textos en ingles y coreano, tanto crudos como en formato chat, en cuatro fragmentos de cada uno. El repositorio incluye herramientas `pack_tensix.py` y `verify_grid.py` del proyecto tensix-bfp-gptq v0.1.0 para empaquetar matrices y verificar la ida y vuelta de valores empaquetados en dispositivo Tensix.

## Capacidades

- Generacion de texto en ingles y coreano, con plantilla de chat compatible con el tokenizador de Qwen3.
- Modo de razonamiento configurable: la plantilla admite `enable_thinking=False` para respuestas directas; el modelo base soporta etiquetas think para razonamiento extendido.
- Alineacion en seguridad reforzada mediante RL, orientada a reducir respuestas daninas sin rechazos sistematicos.
- Inferencia sobre hardware Tenstorrent Tensix mediante ttnn, con layouts TILE_LAYOUT y memoria DRAM.
- Ejecucion alternativa en PyTorch/Transformers 5.23.0 sobre GPU/CPU usando los pesos safetensors.
- Soporte de conversacion multi-turno a traves de `apply_chat_template`.
- No se declara soporte de tool calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el formato BFP4 o BFP8 permite ejecutar un modelo de 4B en NPU Tensix con menor huella de DRAM, util en entornos donde no se dispone de GPU NVIDIA.
- Asistentes conversacionales con requisitos de seguridad: la alineacion RL con Qwen3Guard reduce la probabilidad de respuestas daninas en atencion al cliente o moderacion asistida, manteniendo utilidad.
- Prototipado en ingles y coreano: adecuado para aplicaciones bilingues en mercados de habla inglesa y coreana, con plantilla de chat estandar.
- Investigacion en cuantizacion BFP: el repositorio sirve como referencia reproducible para medir divergencia KL de BFP4/BFP8 frente a BF16 en un transformer de 4B.
- Generacion de texto en entornos con memoria limitada: BFP4 ocupa 2,822 GB empaquetados, lo que facilita su carga en dispositivos con DRAM reducida.
- Evaluacion comparativa de hardware: permite contrastar latencia y fidelidad numerica entre ejecucion en Tensix y en PyTorch con los mismos pesos.
- Filtrado y reescritura de contenido sensible: el modelo puede emplearse como capa de reformulacion segura en pipelines de publicacion automatizada.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 (bfloat4_b) | 2,822 | 0,067215654 |
| BFP8 (bfloat8_b) | 4,639 | 0,001148298 |

La KL se calculo sobre 16.240 posiciones evaluadas con textos en ingles y coreano, crudos y en formato chat, cuatro fragmentos de cada uno. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP4 aproximadamente 2,8 GB empaquetados; BFP8 aproximadamente 4,6 GB; la version BF16 completa del repositorio ocupa 16,1 GB.
- Hardware objetivo: NPU Tenstorrent Tensix con soporte tt-metal y ttnn (por ejemplo, tarjetas Grayskull o Wormhole, segun disponibilidad del stack; no se especifica modelo concreto en la informacion).
- Ejecucion alternativa en GPU: al usar safetensors con pesos BFP, la carga en PyTorch requiere Transformers 5.23.0 y `dtype="bfloat16"`; cabe en GPU consumer con suficiente memoria para el formato elegido.
- Despliegue: ttnn para Tensix; Transformers con PyTorch para GPU/CPU. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix | ~4B | no disponible | BFP4 / BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3-4B-SafeRL | ~4B | no disponible | BF16 | Apache 2.0 | GPU/CPU |
| Qwen/Qwen3-4B | ~4B | no disponible | BF16 y otras | Apache 2.0 | GPU/CPU |

La diferencia principal frente a las alternativas es el empaquetado para Tensix y la cuantizacion BFP, que reduce el tamano de 16,1 GB a 2,8-4,6 GB a costa de una divergencia KL medible. No se dispone de comparativas de rendimiento en tareas downstream en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,067 frente a BF16, notablemente superior a la de BFP8 (0,00115); puede degradar la calidad en tareas sensibles.
- El modelo base es una version alineada en seguridad; aun asi persiste riesgo de alucinacion y de respuestas incorrectas, no eliminado por la alineacion RL.
- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no esta garantizado ni documentado.
- La longitud de contexto no se especifica en la informacion disponible; conviene verificar la model card upstream antes de usos con contextos largos.
- El pipeline de empaquetado y verificacion depende de ttnn y del stack tt-metal; cambios de version pueden romper la compatibilidad.
- Aunque la licencia es Apache 2.0, el uso comercial debe respetar las condiciones del modelo base y citar la release original de Qwen.
- El repositorio incluye pesos en multiples formatos; descargar solo la carpeta necesaria para evitar consumo innecesario de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Informe tecnico Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia: https://arxiv.org/abs/2510.14276
