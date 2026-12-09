# Soulfate24/LFM3-VL-2B-Paretrix-GGUF

## Resumen

LFM3-VL-2B-Paretrix-GGUF es una cuantización GGUF del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario independiente Soulfate24 bajo el paraguas de su suite Paretrix. El modelo base, desarrollado por Liquid AI, es un transformer híbrido de tipo Liquid Foundation Model (LFM3) orientado a despliegue en el borde (edge), con capacidades de imagen-texto a texto y un total de 1.728.801.600 parámetros reales (etiquetado comercialmente como "2B").

El problema que resuelve esta publicación es el de reducir el coste de memoria y cómputo del modelo base manteniendo la fidelidad respecto a los logits de referencia, mediante una estrategia de cuantización híbrida no uniforme. En lugar de aplicar un único tipo de cuantización a toda la red, Paretrix planifica cada nivel ("rung") midiendo el impacto de mover cada clase de tensor a cada tipo y resolviendo después un problema de mochila exacto, con un duelo final contra el campeón anterior. Se publican trece variantes con tamaños entre 738 MiB y 1761 MiB, además de un módulo de decodificación especulativa (Lite DSpark draft) que acelera la inferencia hasta ×2,12.

La relevancia actual reside en que permite ejecutar un modelo visión-lenguaje de 1,7B parámetros en GPUs de consumo (la model card reporta pruebas en una RTX 4060 de 8 GB) con decodificación especulativa integrada y soporte multilingüe en 16 idiomas, incluido el español. Todo el paquete está pensado para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido LFM3 (Liquid Foundation Model), multimodal imagen-texto; requiere custom_code |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el draft se entrena sobre una ventana de 32.768 tokens y las pruebas usan `-c 16384` |
| Tipos de cuantizacion | GGUF híbridos no uniformes Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc; además de referencias stock Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (llama.cpp); el repo también declara transformers y custom_code |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B es un transformer híbrido de la familia Liquid Foundation Models, con pipeline image-text-to-text, lo que implica un codificador visual acoplado a un decodificador de lenguaje. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información no está disponible en la documentación proporcionada. El modelo base incorpora mecanismos propios de la familia LFM que requieren `custom_code` en transformers, por lo que no es un transformer estándar de atención cuadrática pura.

La innovación principal de esta publicación no está en el modelo base sino en el proceso de cuantización. Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mueve cada clase de tensor de forma aislada a cada tipo de cuantización y mide la desviación respecto a los logits en BF16; con esas celdas resuelve una mochila exacta para planificar cada nivel y decide mediante un duelo en el régimen de veredicto (ctx 4096×8) si el plan sustituye al campeón. Adicionalmente se publica un draft Lite DSpark entrenado por `16_dspark-generator.py` a partir del draft Lite de LFM3-1.7B, ajustado sobre las propias respuestas del modelo a prompts de texto, con lectura sobre los 32.768 tokens más frecuentes (`d2t`). El draft ocupa 142 MiB y se usa con `--spec-type draft-dspark --spec-draft-n-max 5`.

## Capacidades

- Generación de texto conversacional multi-turno en 16 idiomas, con español entre ellos.
- Comprensión de imágenes y respuesta en texto (pipeline image-text-to-text).
- Razonamiento y respuesta a prompts de texto medidos en la propia model card (curvas de perplejidad sobre prompts de texto).
- Decodificación especulativa integrada mediante el draft Lite DSpark, con aceleración medida de ×1,95 (KV q8_0) y ×2,12 (KV q5_1).
- Compatibilidad con llama.cpp y llama-server, incluida la plantilla de chat aplicada en cada sonda de evaluación.
- Soporte de cuantización selectiva por clase de tensor, lo que permite elegir el nivel de fidelidad frente al tamaño.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes multi-paso, audio ni modo thinking.

## Casos de uso

- Asistente visual en el borde: desplegar la variante Nano-27pc (927 MiB) o Pico-24pc (832 MiB) en una GPU de consumo para describir imágenes, extraer texto de capturas o responder preguntas sobre documentos escaneados, con un coste de VRAM inferior a 1 GB de pesos.
- Chat multi-turno con contexto largo: usar Quality-36pc (1210 MiB) junto con el draft Lite DSpark y una ventana de 16.384 tokens para conversaciones de atención al cliente donde se arrastra historial extenso; la decodificación especulativa reduce la latencia percibida.
- Servicio de inferencia en llama-server para equipos pequeños: el comando documentado (`llama-server -m ... -md draft... --spec-type draft-dspark --spec-draft-n-max 5`) permite levantar un endpoint compatible con la API de llama.cpp en hardware modesto.
- Prototipado de pipelines multimodal en investigación: la familia de trece niveles permite barajar el compromiso fidelidad/tamaño sin cambiar de modelo, midiendo KLD y RMS Δp frente al BF16 en cada nivel.
- Evaluación comparativa de cuantizaciones: el repositorio sirve como referencia para estudiar el efecto de la cuantización híbrida no uniforme sobre un modelo visión-lenguaje pequeño, con métricas publicadas por nivel.
- Despliegue multilingüe ligero: cubre 16 idiomas (incluidos árabe, hindi, tailandés, vietnamita, coreano y japonés) en un paquete de menos de 2 GB, útil para aplicaciones de traducción o atención en mercados múltiples con recursos limitados.
- Aceleración de demos interactivas: el draft DSpark de 142 MiB permite duplicar el throughput en una RTX 4060 de 8 GB, adecuado para demos en vivo donde la latencia importa más que la fidelidad absoluta.

## Benchmarks y rendimiento

La model card publica métricas de cuantización (PPL, ΔPPL, KLD, RMS Δp, top-p) por nivel, no benchmarks de tareas estándar como MMLU o HumanEval. Se reproducen a continuación los datos disponibles.

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Q8_0 (stock) | 1761 | 72,5538 | −0,2753 | 0,0023 | 1,01% | 97,6% |
| Fidelity-48pc | 1586 | 72,3604 | −0,4688 | 0,0037 | 1,24% | 96,8% |
| Precision-42pc | 1397 | 72,7719 | −0,0572 | 0,0067 | 1,70% | 95,6% |
| Q6_K-imx (stock) | 1362 | 71,6176 | −1,2116 | 0,0105 | 2,06% | 94,9% |
| Quality-36pc | 1210 | 72,6525 | −0,1766 | 0,0174 | 2,70% | 93,2% |
| Q5_K_M-imx (stock) | 1200 | 74,2463 | +1,4172 | 0,0292 | 3,58% | 91,7% |
| Compact-33pc | 1116 | 70,1715 | −2,6577 | 0,0304 | 3,67% | 91,4% |
| Mini-30pc | 1021 | 71,9673 | −0,8619 | 0,0559 | 4,86% | 88,4% |
| IQ4_XS-imx (stock) | 957 | 81,4097 | +8,5806 | 0,1524 | 7,95% | 82,0% |
| Nano-27pc | 927 | 68,1664 | −4,6627 | 0,0879 | 6,24% | 85,4% |
| Pico-24pc | 832 | 69,7715 | −3,0576 | 0,1687 | 8,71% | 80,3% |
| IQ3_M-imx (stock) | 829 | 77,6518 | +4,8226 | 0,2685 | 10,71% | 75,6% |
| Femto-21pc | 738 | 68,7865 | −4,0426 | 0,2755 | 10,74% | 74,3% |

Rendimiento del draft Lite DSpark contra Quality-36pc:

| Objetivo | Draft | Modulo | KV q8_0 | KV q5_1 |
| :--- | :--- | ---: | ---: | ---: |
| LFM3-VL-2B Quality-36pc | draft-lite32K (entrenado desde el de LFM3-1.7B) | 142 MiB | 222,3 t/s · ×1,95 | 229,3 t/s · ×2,12 |

Condiciones de medida: draft cuantizado Paretrix-Balanced, KV del draft q8_0, build 13024 (b13024 fusionado con PR #31372), prefijo de 16.000 tokens (`-c 16384`), plantilla de chat en cada sonda, `--spec-draft-n-max 5`, RTX 4060 8 GB; cada celda es la media de dos barridos y cada aceleración se mide contra el objetivo solo con el mismo tipo de KV.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: entre 738 MiB (Femto-21pc) y 1761 MiB (Q8_0 stock); añadir la caché KV según contexto y tipo (q8_0 o q5_1) y, si se usa, los 142 MiB del draft.
- GPU recomendadas: RTX 4060 de 8 GB es la referencia reportada por el autor; cualquier GPU consumer con 6-8 GB debería alojar los niveles pequeños y medianos. Para los niveles superiores con contexto largo conviene 12-16 GB.
- Cabe en GPU de consumo: sí, en todas las variantes; el nivel Quality-36pc con draft se midió en una RTX 4060 de 8 GB.
- Opciones de despliegue: llama.cpp y llama-server (comando documentado con `-md` y `--spec-type draft-dspark`); el repo también declara transformers con `custom_code`.
- Latencia y throughput: 222,3 t/s con KV q8_0 y 229,3 t/s con KV q5_1 en el escenario medido (RTX 4060, prefijo de 16.000 tokens, `--spec-draft-n-max 5`), frente al objetivo solo. No hay datos de throughput absoluto del modelo sin draft.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
| :--- | :--- | :--- | :--- | :--- | :--- |
| LFM3-VL-2B-Paretrix-GGUF (esta ficha) | 1,73B reales | no disponible | Sí (imagen-texto) | lfm1.0 | GGUF en HF, llama.cpp |
| LiquidAI/LFM3-VL-2B (base) | 1,73B reales | no disponible | Sí (imagen-texto) | lfm1.0 | Pesos originales en HF |
| LFM3-1.7B (familia, solo texto) | ~1,7B | no disponible | No | lfm1.0 | HF; usado como origen del draft Lite |
| Cuantizaciones GGUF stock del mismo base (Q8_0, Q6_K-imx, IQ4_XS-imx, IQ3_M-imx) | 1,73B reales | no disponible | Sí | lfm1.0 | Incluidas como referencia en este repo |

La comparación con modelos de otros fabricantes (por ejemplo, familias VLM de 2B de otros proveedores) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La licencia lfm1.0 no es de código abierto permisivo; es responsabilidad del usuario revisar el archivo LICENSE del repositorio antes de un uso comercial.
- El modelo base requiere `custom_code` en transformers; la integración fuera de llama.cpp puede no ser directa.
- Los niveles de cuantización agresivos (Femto-21pc, Pico-24pc, Nano-27pc) presentan KLD y RMS Δp elevados (hasta 0,2755 y 10,74% en Femto-21pc), lo que implica degradación medible de la distribución de salida.
- El draft Lite DSpark está entrenado sobre respuestas del propio modelo a prompts de texto; su ganancia de velocidad está medida solo en ese régimen y no se garantiza en prompts de imagen.
- No se documentan en la información disponible sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad del modelo base.
- El rendimiento reportado se midió en una única configuración (RTX 4060 8 GB, build 13024, prefijo de 16.000 tokens); extrapolar a otros contextos o GPUs puede no ser válido.
- No hay datos publicados de benchmarks de tareas estándar, lo que dificulta comparar calidad frente a otras alternativas.
- El repositorio ocupa 19,6 GB por acumular trece niveles más el draft; descargar el repo completo no es necesario para usar una sola variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soulfate24/LFM3-VL-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Script generador del draft DSpark: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite (referencia a `16_dspark-generator.py`)
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request de llama.cpp citado (PR #31372): no disponible como enlace directo en la información proporcionada
