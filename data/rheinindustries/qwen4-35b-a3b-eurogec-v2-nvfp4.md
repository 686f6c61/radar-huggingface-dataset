# RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2-NVFP4

## Resumen

Qwen4-35B-A3B-EuroGEC-v2-NVFP4 es una especialización europea del modelo Qwen4-35B-A3B de Alibaba, publicada por RheinIndustries. Se trata de un modelo MoE (mixture of experts) con 56.800 millones de parámetros totales y 35.000 millones activos, cuantizado en formato NVFP4 con ModelOpt y fusionado quirúrgicamente con adaptadores rsLoRA y un "rewarded soup" para convertirse en un corrector gramatical multilingüe de 12 lenguas europeas (checo, alemán, griego, inglés, español, francés, italiano, neerlandés, polaco, portugués, sueco y ucraniano). Además conserva capacidades de traducción entre 66 pares de lenguas y retiene competencias generales de código, hechos, lógica y matemáticas.

La relevancia de esta ficha es doble. Por un lado, muestra un caso real de fine-tuning especializado sobre un modelo base grande y su empaquetado en NVFP4 para caber en una única GPU de consumo como la RTX 5090 (32 GB GDDR7, sm_120a). Por otro, introduce técnicas poco habituales en el ecosistema abierto: fusión selectiva de shards cuantizados preservando byte a byte los expertos NVFP4, adaptadores rsLoRA, "rewarded soup" sin coste adicional de entrenamiento, decodificación especulativa MTP3 NEXTN y un sistema de offload de la tabla PLE (N-gram) a memoria host fijada.

El modelo resuelve el problema de la corrección gramatical y estilística multilingüe de alta precisión con bajo índice de sobre-edición (2,22% en frases limpias), algo crítico en producción editorial, y lo hace con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con capa PLE N-gram de 20.500 millones de parámetros y Mamba SSM en BF16 |
| Parámetros totales | 56.823.261.843 (56,8 mil millones) |
| Parámetros activos | 35 mil millones (aproximado, según nombre A3B) |
| Longitud de contexto | 8.192 tokens (configuración de servicio verificada) |
| Tipos de cuantización | NVFP4 (expertos MoE enrutados), FP8 (tabla PLE), BF16 (matrices rsLoRA fusionadas y módulos Mamba SSM); cuantización vía NVIDIA ModelOpt |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk (12 lenguas europeas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 46,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que incorpora además una capa PLE (N-gram) de 20.500 millones de parámetros y módulos Mamba SSM. La especialización EuroGEC-v2 se construyó fusionando adaptadores rsLoRA sobre el modelo base y aplicando un "rewarded soup": una combinación lineal de pesos entre el checkpoint SFT (0,65) y un checkpoint PGuard-CPO (0,35), sin coste adicional de entrenamiento. Esta receta se eligió tras comparar tres candidatos sobre 1.036 filas de test públicas, y el resultado (Soup35) obtuvo el mejor F0.5 (0,7779) y el menor índice de sobre-edición (2,22%).

La cuantización NVFP4 se aplicó con NVIDIA ModelOpt sobre el modelo base RadixArk/Qwen4-35B-A3B-NVFP4, y la fusión posterior preservó byte a byte (verificado con SHA-256, 0% de error de cuantización) 6 de los 11 shards cuantizados de expertos MoE y la tabla PLE en FP8. Las 134 matrices rsLoRA y 62 módulos BF16 se fusionaron en tensores BF16 puros con un delta relativo medio de 0,046468. El modelo soporta decodificación especulativa MTP3 NEXTN con KV en BF16 y Mamba SSM en BF16, receta verificada como sin pérdida de calidad (297,4 tok/s en GEC con concurrencia 1).

## Capacidades

- Corrección gramatical y ortográfica multilingüe en 12 lenguas europeas, con modo de salida JSON explicado (99,2% de JSON válido en el benchmark).
- Traducción directa entre 66 pares de lenguas europeas (132 direcciones), incluyendo pares sin inglés intermedio.
- Generación de texto general, razonamiento lógico, matemáticas y código (retención del 97,5% en el set público de 40 preguntas).
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base multimodal.
- Soporte de decodificación especulativa MTP3 NEXTN para acelerar la inferencia.
- Capacidad de voto por mayoría de ediciones (n=4, T=0,35) para reducir la sobre-edición sin reentrenamiento.
- No se documenta explícitamente soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Corrección editorial automatizada: el modelo corrige gramática, ortografía y estilo en 12 lenguas europeas con un índice de sobre-edición del 2,22% en frases ya correctas, lo que lo hace adecuado para pipelines de publicación donde no se toleran cambios innecesarios.
- Traducción intraeuropea directa: con 66 pares y chrF++ de 59,56 en pares no ingleses, se puede desplegar como servicio de traducción entre lenguas como polaco-checo o sueco-finés sin pasar por inglés.
- Localización de documentación técnica: combinando corrección y traducción, se puede integrar en flujos de localización de manuales, contratos o interfaces de usuario para mercados europeos.
- Revisión de textos académicos y administrativos: el modo JSON explicado (F0.5 de 0,7606) permite devolver correcciones estructuradas con justificación, útil en herramientas de asistencia a la escritura.
- Moderación y normalización de contenido generado por usuarios: el bajo índice de sobre-edición permite limpiar reseñas, tickets o mensajes sin alterar el significado original.
- Servicio en una sola GPU de consumo: con ~29,69 GiB de VRAM en una RTX 5090, se puede ofrecer corrección gramatical en producción sin infraestructura de centro de datos, usando SGLang con offload de la tabla PLE a memoria host fijada.
- Asistencia a traductores humanos: el modelo puede generar borradores de traducción y correcciones en paralelo, con voto por mayoría (n=4) para reducir falsos positivos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 1.036 filas de test públicas:

| Benchmark | Métrica | Valor |
|---|---|---|
| EuroGEC-Real-12L (480 filas, 12 lenguas) | Edit F0.5 | 0,7779 |
| EuroGEC-Real-12L | Precisión | 85,54% |
| EuroGEC-Real-12L | Recall | 57,1% |
| EuroGEC-Real-12L | Exact Match | 71,5% |
| EuroGEC-Real-12L (180 filas limpias) | Clean Over-Edit Rate | 2,22% |
| Explained JSON GEC (120 filas) | F0.5 | 0,7606 |
| Explained JSON GEC | JSON válido | 99,2% |
| EuroMT-Clean-12L (396 filas) | chrF++ 66 pares | 60,67 |
| EuroMT-Clean-12L | chrF++ X↔Y directo | 59,56 |
| EuroMT-Clean-12L | chrF++ EN↔X | 66,43 |
| General Retention (40 preguntas) | Accuracy | 97,5% |

Comparativa interna de candidatos EuroGEC-v2 (NVFP4, 1.036 filas):

| Candidato | F0.5 | Precisión | Recall | Clean OE | JSON F0.5 | Retención |
|---|---|---|---|---|---|---|
| EuroGEC_v2_SFT | 0,7445 | 77,9% | 63,3% | 9,44% | 0,7260 | 95,0% |
| EuroGEC_v2_Soup35 (elegido) | 0,7779 | 85,5% | 57,1% | 2,22% | 0,7606 | 97,5% |
| EuroGEC_v2_RewardSoup | 0,7727 | 85,8% | 55,2% | 2,22% | 0,7465 | 92,5% |

Rendimiento de inferencia verificado en RTX 5090 (MTP3 NEXTN, KV BF16, Mamba SSM BF16): 297,4 tok/s en GEC con concurrencia 1 (p50 305,2), 261,7 tok/s en traducción automática, 189,3 tok/s agregados con concurrencia 16.

## Requisitos de hardware

- VRAM estimada: ~29,69 GiB en RTX 5090 (32 GB GDDR7) con offload de la tabla PLE a memoria host fijada (`--ple-offload-embedding --ple-offload-backend pinned`).
- GPU verificada: 1× NVIDIA GeForce RTX 5090 (sm_120a). No se documentan pruebas en A100, H100 ni otras GPU de centro de datos.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB. En GPU con menos VRAM no se garantiza el despliegue sin cuantización adicional.
- Opciones de despliegue: SGLang (main) con FlashInfer >= 0.7.5.post1, transformers >= 5.26.0. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Ajuste crítico: definir `export MAX_JOBS=4 FLASHINFER_JIT_MAX_JOBS=4` antes de lanzar SGLang en hosts con <=128 GB de RAM para evitar el OOM killer durante la compilación paralela de CUTLASS `fused_moe_120`.
- Latencia y throughput: 297,4 tok/s (GEC, C=1), 261,7 tok/s (traducción, C=1), 189,3 tok/s agregados (C=16).
- Advertencia: no activar FP8 KV (pierde 1,09 puntos de F0.5) ni el modo `PLE+NGRAM` desenrollado (paridad greedy del 58,3% por desincronización del historial de anillo PLE).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EuroGEC-v2-NVFP4 | 56,8B totales / 35B activos | 8.192 | Corrección gramatical y traducción en 12 lenguas europeas, cuantizado NVFP4 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales / 35B activos | No disponible | Modelo generalista multimodal | Apache 2.0 | Hugging Face |
| RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2 | 56,8B totales / 35B activos | No disponible | Corrección gramatical europea en BF16 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,8B totales / 35B activos | No disponible | Base cuantizada NVFP4 sin especializar | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El recall de corrección es del 57,1%, notablemente inferior a la precisión (85,5%): el modelo tiende a ser conservador y puede dejar pasar errores reales.
- El índice de sobre-edición del 2,22% implica que, en frases ya correctas, todavía introduce cambios no deseados en aproximadamente 1 de cada 45 casos.
- La ventana de contexto verificada es de 8.192 tokens; textos más largos requieren fragmentación.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El despliegue está verificado únicamente en RTX 5090 con SGLang y versiones muy concretas de transformers y FlashInfer; otros entornos pueden requerir ajustes no documentados.
- El modo FP8 KV y el modo PLE+NGRAM desenrollado degradan la calidad de forma medible; deben evitarse en producción.
- No se documentan evaluaciones de sesgo, toxicidad ni robustez frente a entradas adversarias.
- Aunque la licencia es Apache 2.0, el modelo base Qwen4-35B-A3B puede tener términos adicionales que conviene revisar antes de uso comercial.
- El pipeline declarado es image-text-to-text, pero no se detallan capacidades de visión específicas ni benchmarks multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2-NVFP4
- Modelo base especializado (BF16): https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2
- Modelo base cuantizado NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de corrección gramatical: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset de traducción: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
