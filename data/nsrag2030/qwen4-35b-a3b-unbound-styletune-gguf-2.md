# nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-StyleTune-GGUF es una recopilación de cuantizaciones GGUF publicada por el usuario nsrag2030 a partir de un merge de dos modelos derivados de la familia Qwen4: nokeepai/Qwen4-35B-A3B-Unbound (v1.4) y Gryphe/Qwen4-35B-A3B-StyleTune. El merge aplica un blend del 0,80 sobre la matriz `lm_head` del segundo modelo sobre el primero, una técnica habitual para trasladar el estilo de escritura de un fine-tune sin alterar el resto de los pesos. El resultado se orienta a escritura creativa, roleplay y generación de texto sin censura, y se distribuye exclusivamente en formato GGUF con shards divididos y proyectores de visión separados.

El modelo sigue una arquitectura MoE (Mixture of Experts) con 35B de parámetros totales y 3B activos por token, según la nomenclatura del identificador, aunque los metadatos del Hub registran 56.376.690.560 parámetros en los pesos completos. El repositorio ocupa 268,5 GB e incluye múltiples niveles de cuantización (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), tablas de engram independientes y proyectores multimodales `mmproj` para entrada de imagen. La licencia declarada es Apache 2.0.

Su relevancia radica en que permite ejecutar un modelo de 35B con activación de 3B en hardware de consumo mediante cuantización agresiva y offloading de la tabla de engram a SSD, algo poco habitual en modelos de este tamaño. No obstante, la información pública disponible es muy limitada: no hay datos de entrenamiento, benchmarks ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; nomenclatura Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos Hub); 35B segun nomenclatura del modelo |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; engram independientes IQ4_NL, Q5_0, Q8_0; proyectores mmproj BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards divididos en dos partes) y mmproj GGUF para visión |

## Arquitectura y entrenamiento

El modelo es un merge de dos derivados de Qwen4-35B-A3B. La receta combina nokeai/Qwen4-35B-A3B-Unbound v1.4 con un blend del 0,80 de la matriz `lm_head` de Gryphe/Qwen4-35B-A3B-StyleTune. Este tipo de merge de cabeza de salida transfiere el sesgo estilístico del modelo StyleTune (orientado a prosa y roleplay) manteniendo intacto el cuerpo del modelo Unbound (orientado a respuestas sin censura). La arquitectura subyacente es MoE con 35B totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en los modelos base. La model card menciona una tabla de engram cuantizada separada (el segundo shard), lo que sugiere el uso de mecanismos de memoria o lookup tipo engram propios de la familia Qwen4, pero no se detalla su funcionamiento. Tampoco se documenta decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto orientada a escritura creativa y roleplay, con estilo afinado mediante el merge de `lm_head`.
- Modo de razonamiento con etiquetas think, recomendado en esfuerzo bajo para roleplay y escritura creativa según la model card.
- Entrada multimodal imagen-texto mediante los proyectores `mmproj` incluidos (BF16 y Q8_0).
- Conversación multi-turno con plantilla ChatML.
- Preset de SillyTavern incluido (`sillytavern_qwen4_unbound_v1_4.json`) y plantilla de Ollama (`Modelfile`).
- Comportamiento "uncensored" heredado del modelo Unbound, orientado a reducir rechazos en contenido creativo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas.

## Casos de uso

- Roleplay conversacional en local: el modelo está afinado específicamente para roleplay y escritura creativa, con preset de SillyTavern incluido. Se usaría con el shard Q4_K_M en una GPU de 12-16 GB más RAM del sistema, aprovechando la plantilla ChatML y el modo think en esfuerzo bajo.
- Escritura creativa asistida: generación de ficción, diálogos y narrativa con estilo transferido por el merge de `lm_head`. La cuantización Q5_K_M o Q6_K en 24 GB de VRAM ofrece calidad cercana a la original para textos largos.
- Despliegue con presupuesto de VRAM reducido: la variante IQ4_XS (~28,5 GB) con 8-10 GB de VRAM y 32 GB de RAM permite ejecutar el modelo en equipos de consumo, usando offloading de la tabla de engram a SSD mediante `--load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU`.
- Análisis de imágenes con texto: los proyectores `mmproj-BF16.gguf` (~882 MB) o `mmproj-Q8_0.gguf` (~600 MB) permiten entrada de imagen en llama.cpp, útil para describir imágenes o mantener conversaciones sobre contenido visual.
- Experimentación con merges y cuantizaciones: el repositorio incluye tablas de engram independientes (IQ4_NL, Q5_0, Q8_0) para combinar con `--ple`, lo que lo convierte en una base para probar configuraciones híbridas de precisión.
- Integración en KoboldCpp o LM Studio: al apuntar el backend al primer shard, la carga del segundo es automática, lo que simplifica el despliegue en entornos de escritorio sin configuración manual de shards.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (datos de la model card):
  - IQ4_XS (~28,5 GB): 8-10 GB de VRAM + 32 GB de RAM.
  - Q4_K_M (~36,1 GB, opción por defecto): 12-16 GB de VRAM + 32-64 GB de RAM.
  - Q5_K_M (~41,5 GB): 24 GB de VRAM + 64 GB de RAM o Apple Silicon.
  - Q6_K (~51,5 GB): 24-32 GB de VRAM + 64 GB de RAM (casi sin pérdida).
  - Q8_0 (~60,0 GB): 64 GB o más de memoria unificada o multi-GPU.
- Proyector de visión adicional: ~882 MB (BF16) o ~600 MB (Q8_0).
- GPU recomendadas: no se especifican modelos concretos; las cifras de VRAM permiten inferir RTX 3060/4060 Ti de 16 GB para Q4_K_M, RTX 3090/4090 de 24 GB para Q5_K_M y Q6_K, y configuraciones multi-GPU o Apple Silicon con memoria unificada de 64 GB para Q8_0.
- Cabe en GPU de consumo: sí, desde IQ4_XS en 8-10 GB de VRAM con apoyo de RAM del sistema.
- Opciones de despliegue: llama.cpp, KoboldCpp, LM Studio y Ollama (con Modelfile incluido).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-StyleTune-GGUF | 35B (3B activos) | no disponible | Apache 2.0 | GGUF | Merge de Unbound v1.4 y StyleTune; orientado a roleplay |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B (3B activos) | no disponible | no disponible | no disponible | Modelo base sin merge; orientado a respuestas sin censura |
| Gryphe/Qwen4-35B-A3B-StyleTune | 35B (3B activos) | no disponible | no disponible | no disponible | Modelo base con estilo de escritura afinado |

No se dispone de datos de benchmarks ni de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el ajuste "uncensored" puede producir contenido sensible sin filtros, lo que exige moderación en producción.
- Riesgo de alucinación: no cuantificado; al ser un merge de fine-tunes orientados a creatividad, la fidelidad factual puede degradarse respecto al modelo base original.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos base podrían tener condiciones adicionales no documentadas en esta ficha.
- Caveats para producción: el repositorio ocupa 268,5 GB y requiere descargar shards emparejados; el segundo shard debe cargarse automáticamente o mediante offloading a SSD. La model card recomienda esfuerzo de razonamiento bajo para roleplay, lo que puede limitar tareas que requieran razonamiento profundo.
- El modelo se distribuye solo en GGUF; no hay pesos safetensors en este repositorio, lo que limita su uso con frameworks que no soporten GGUF (vLLM, TGI).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune-GGUF
- Modelo base 1: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo base 2: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Versión sin cuantizar del merge: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune
