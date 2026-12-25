# tuhoiisa/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-NVFP4-Basalt

## Resumen
Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-NVFP4-Basalt es una cuantización NVFP4 en formato de fichero único `.basalt` del modelo multimodal SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16, derivado a su vez de la familia Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del identificador). La publicación corre a cargo del usuario tuhoiisa y está pensada para servir el modelo mediante el motor Basalt en GPUs Blackwell (`sm_120`/`sm_121`) o en ports comunitarios para Ada y Ampere.

El modelo base agrega tres adaptaciones sobre Qwen4-35B-A3B: Unbound v2.0 (eliminación de rechazos o *uncensored*), ThinkingCap (traza de razonamiento aproximadamente un 29 % más corta) y los adaptadores Mako Pro destilados para código. El pack incluye además el proyector de visión (`vision/mmproj`), embeddings por capa (PLE) cuantizados y pesos de decodificación especulativa MTP y RadixArk DFlash-2.

Su relevancia radica en empaquetar un MoE multimodal de 35B con expertos en NVFP4 dentro de un único fichero de 33,59 GiB (variante IQ4_NL) o 43,12 GiB (variante Q8), lo que permite desplegarlo en configuraciones de 8–12 GB de VRAM con 32 GB de RAM o en 16 GB+ de VRAM con 32 GB+ de RAM, según indica el autor. El repositorio no tiene descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (etiquetas `qwen4_moe`, `dflash2`, `multimodal`) |
| Parametros totales | 35B (según identificador `Qwen4-35B-A3B`) |
| Parametros activos | 3B (según identificador `A3B`) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 para expertos routed (16,875 GiB); PLE en Q8_0 (23,10 GiB) o IQ4_NL (13,56 GiB); head en `head_i8`; `dense`/`hc8` |
| Idiomas soportados | Inglés (`en`) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (Basalt v2), fichero único; pesos BF16 originales en safetensors como base |

Detalles adicionales del empaquetado:

| Variante | Tamaño | Expertos routed | N-gram / PLE | Hardware recomendado por el autor |
|---|---|---|---|---|
| `…-NVFP4-Q8.basalt` | 43,12 GiB (46,3 GB) | NVFP4 (16,88 GiB) | Q8_0 (23,10 GiB) | 16 GB+ VRAM / 32 GB+ RAM |
| `…-NVFP4-IQ4_NL.basalt` | 33,59 GiB (36,1 GB) | NVFP4 (16,88 GiB) | IQ4_NL (13,56 GiB) | 8–12 GB+ VRAM / 32 GB+ RAM |

## Arquitectura y entrenamiento
El modelo base es un MoE multimodal de la familia Qwen4 con 35.000 millones de parámetros totales y 3.000 millones activos por token. Sobre esa base se han fusionado los adaptadores de tres proyectos: `nokeepai/Qwen4-35B-A3B-Unbound` (Unbound v2.0, orientado a reducir rechazos), `bottlecapai/ThinkingCap-Qwen4-35B-A3B` (ThinkingCap, que según el autor reduce las trazas de razonamiento en torno a un 29 %) y `SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16` (Mako Pro, destilado para código). La fusión resultante es `SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16`, que actúa como fuente BF16 en safetensors para la cuantización.

La conversión se realizó con `jesdga95/basalt` (`tools/convert/convert.py`) en una única pasada de redondeo (*single rounding pass*) directamente desde safetensors BF16, sin requantización intermedia en GGUF. Los expertos MoE routed se cuantizan a NVFP4 mediante RTN sin calibración de activaciones, lo que el autor advierte explícitamente como una limitación de precisión potencial. El pack incorpora, además del modelo principal, el proyector de visión (`vision/mmproj`), los pesos MTP (`mtp/dense`, `mtp/experts`, `mtp/draft_vocab`) y un dranter especulativo por bloques RadixArk DFlash-2 (`RadixArk/Qwen4-35B-A3B-Dflash2`). No se han publicado en la información disponible datos sobre número de tokens, composición del dataset ni etapas de RLHF o DPO de los modelos subyacentes.

## Capacidades
- Generación de texto y razonamiento multi-paso con modo *thinking* configurable: el parámetro `reasoning_effort` admite `xhigh`, `high` (valor por defecto), `low` y `off`.
- Razonamiento multimodal de imagen y texto (`pipeline: image-text-to-text`), con proyector de visión incluido en el pack.
- Programación y generación de código, respaldado por los adaptadores Mako Pro destilados para código.
- Decodificación especulativa mediante drafter RadixArk DFlash-2 y cabezales MTP incluidos, orientada a reducir latencia.
- Eliminación de rechazos (*uncensored*, Unbound v2.0), con menor probabilidad de rechazo ante instrucciones que otros modelos rechazarían.
- Capacidades multilingües declaradas en las etiquetas (`en`, `multilingual`), aunque la documentación disponible no concreta lista de idiomas.
- Compatibilidad con llamada a herramientas y agentes: no disponible en la información proporcionada (no se documenta explícitamente en la model card).

## Casos de uso
- Inferencia local de un MoE multimodal de 35B en GPU Blackwell: la variante IQ4_NL (33,59 GiB) está pensada para ejecutarse con 8–12 GB de VRAM y 32 GB+ de RAM mediante el motor Basalt, lo que permite razonamiento sobre imágenes en estaciones de trabajo de gama entusiasta.
- Asistente de código en local: la combinación de ThinkingCap y adaptadores Mako Pro produce trazas de razonamiento más cortas (~29 % según el autor), útil para autocompletar y revisar código con menor consumo de tokens.
- Análisis de documentos con figuras y diagramas: el pack integra el proyector de visión y el pipeline image-text-to-text, permitiendo extraer información de capturas de pantalla, esquemas técnicos o páginas escaneadas.
- Despliegue a bajo coste de hardware: usar la variante IQ4_NL (13,56 GiB de PLE) con `--head-i8` reduce el espacio de memoria frente a la Q8_0 (23,10 GiB), indicado para servidores con un único conjunto de memoria unificada.
- Reducción de latencia en servidores de inferencia interactiva: el drafter DFlash-2 y los pesos MTP incluidos habilitan decodificación especulativa por bloques, reduciendo el tiempo por token en tareas de generación larga.
- Experimentación con flujos sin rechazos (*uncensored*): el ajuste Unbound v2.0 permite casos de uso creativos o de investigación en los que otros modelos emitirían negativas, aunque deben evaluarse los riesgos de contenido.
- Evaluación de razonamiento con presupuesto variable: la opción `reasoning_effort` (`off`/`low`/`high`/`xhigh`) permite ajustar el tiempo de razonamiento por consulta en tareas de análisis de imágenes o de código.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor indica que no ha ejecutado inferencia real en GPU `sm_120` en local y solicita retroalimentación en la pestaña Community.

## Requisitos de hardware
- VRAM estimada para inferencia (según el tamaño de los packs):
  - Variante IQ4_NL: 33,59 GiB de pack; el autor indica 8–12 GB+ de VRAM con 32 GB+ de RAM.
  - Variante Q8_0: 43,12 GiB de pack; el autor indica 16 GB+ de VRAM con 32 GB+ de RAM.
- GPUs sugeridas: Blackwell con `sm_120`/`sm_121` de forma nativa; ports comunitarios `Basalt-Ada` (Ada Lovelace, p. ej. RTX 40) y `Basalt-Ampere` (Ampere, p. ej. A100/RTX 30). No se cita compatibilidad con GPUs anteriores ni con Apple Silicon.
- ¿Cabe en GPU consumer? Sí, según las cifras indicadas por el autor: 8–12 GB+ de VRAM con 32 GB+ de RAM para IQ4_NL y 16 GB+ de VRAM con 32 GB+ de RAM para Q8_0.
- Opciones de despliegue:
  - `basalt serve <pack>.basalt` (motor y convertidor jesdga95/basalt).
  - `hf download tuhoiisa/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-NVFP4-Basalt <fichero> --local-dir .`
  - Otras opciones (vLLM, llama.cpp, Ollama, TGI): no disponibles; el formato `.basalt` está ligado a ese motor.
- Latencia y throughput: no disponibles. Se espera mejora relativa gracias al drafter DFlash-2 y a los pesos MTP incluidos, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Balance params | Contexto | Licencia | Formato | Nota |
|---|---|---|---|---|---|
| Este pack (NVFP4-Basalt) | 35B totales / 3B activos | No disponible | Apache 2.0 | `.basalt` NVFP4 + PLE Q8/QI4_NL + vision/mmproj + DFlash-2 + MTP | Cuantizado NVFP4 RTN sin calibración de activaciones |
| SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16 | 35B totales / 3B activos | No disponible | Apache 2.0 (según metadatos upstream) | Safetensors BF16 | Base BF16, mayor huella en memoria |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Apache 2.0 | Safetensors | Modelo original sin ajustes |

No se dispone de datos de rendimiento (benchmarks o comparativas numéricas de calidad) para ninguno de estos modelos en la información proporcionada. Otras alternativas de tamaño similar: no disponibles en la información proporcionada.

## Limitaciones y advertencias
- Cuantización NVFP4 aplicada en modo RTN sin calibración de activaciones: puede degradar la calidad en tareas sensibles frente a NVFP4 con calibración; el autor recomienda validar.
- Inferencia real en `sm_120` no verificada en local por el autor; la compatibilidad con hardware concreto debe probarse.
- Formato `.basalt` exclusivo del motor jesdga95/basalt (o ports comunitarios): no es portable a vLLM, llama.cpp u Ollama sin converversión nuevo.
- Ajuste Unbound v2.0 (*uncensored*): puede generar contenido que otros modelos rechazan; se requiere evaluación de riesgos y moderación añadida en entornos de producción.
- ThinkingCap reduce trazas de razonamiento (~29 %) a costa de menor profundidad de razonamiento en casos límite; conviene usar `reasoning_effort=high` o `xhigh` cuando la precisión importe.
- Riesgo de alucinación no medido en la documentación proporcionada; no hay benchmarks ni evaluaciones de seguridad publicadas.
- Cobertura multilingüe declarada pero sin lista concreta de idiomas; se desconoce su rendimiento en español.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; la licencia upstream y los NOTICE se conservan sin modificar y deben respetarse.
- Repositorio recién creado (0 descargas, 0 likes) y conversión reciente; no existe validación de la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/tuhoiisa/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-NVFP4-Basalt
- Modelo base BF16: https://huggingface.co/SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16
- Motor y convertidor Basalt: https://github.com/jesdga95/basalt
- Drafter DFlash-2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Componentes upstream citados: `nokeepai/Qwen4-35B-A3B-Unbound`, `bottlecapai/ThinkingCap-Qwen4-35B-A3B`, `SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16`, `Qwen/Qwen4-35B-A3B` (enlazables como https://huggingface.co/<id>)
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
