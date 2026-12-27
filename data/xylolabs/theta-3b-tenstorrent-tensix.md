# Xylolabs/theta-3b-Tenstorrent-Tensix

## Resumen

theta-3b-Tenstorrent-Tensix es una exportación cuantizada de weightspacelabs/theta-3b (revisión `9b4d99992ce2`) preparada por Xylolabs para hardware Tenstorrent Tensix. No es un modelo de lenguajes natural: Theta-3B es un transformer de espacio de pesos (weight-space autoencoder) de 3.000 millones de parámetros que codifica los pesos de otras redes neuronales en un latente compacto y diferenciable, y los decodifica de vuelta a redes funcionales. Se entrenó con 50.000 modelos de pesos abiertos curados a partir de más de 3,2 millones de modelos de Hugging Face.

Esta variante concreta empaqueta en formato tile-packed los 112 matrices lineales del transformer (encoder y decoder) en dos precisiones de bloque propietarias de Tensix: `bfloat8_b` (`bfp8-packed/`, 3,75 GB) y `bfloat4_b` (`bfp4-packed/`, 2,17 GB, aproximadamente 4,5 bits por peso). Las capas AdaLN, las proyecciones de E/S, las capas del sampler y la tabla LAPE de `preprocessing/lape.safetensors` quedan sin cuantizar.

Su relevancia es doble: por un lado permite ejecutar Theta-3B en aceleradores Tenstorrent (Wormhole, Blackhole) sin pasar por FP16/BF16; por otro, sirve como caso de estudio de cuantización de bloque con preservación de fidelidad de pesos (PCC mínimo de 0,999933 en bfp8 frente a 0,988268 en bfp4). El repo ocupa 7,7 GB e incluye ambos paquetes más el material de preprocesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder-decoder de espacio de pesos, 112 matrices lineales cuantizadas) |
| Parametros totales | 3B (checkpoint base theta-3b) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfp8-packed (bfloat8_b, 3,75 GB) y bfp4-packed (bfloat4_b, ~4,5 bits, 2,17 GB) |
| Idiomas soportados | No disponibles (el modelo opera sobre pesos, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | safetensors con empaquetado tile-packed Tensix (require unpack a BF16; repo 7,7 GB) |

## Arquitectura y entrenamiento

theta-3b-Tenstorrent-Tensix es una cuantización del checkpoint weightspacelabs/theta-3b, un transformer de espacio de pesos entrenado por Weight Space Labs para reconstruir redes neuronales completas a partir de sus pesos. El modelo codifica las matrices de pesos en un latente compacto y diferenciable, y las decodifica en redes funcionales. El modelo base alcanza 3B de parámetros y se entrenó sobre 50.000 modelos de pesos abiertos extraídos de más de 3,2 millones disponibles en Hugging Face. La información proporcionada no detalla el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO (cabe esperar que no, dado que no es un modelo de lenguaje). Las matrices cuantizadas son las 112 matrices lineales del encoder y decoder del transformer; las capas AdaLN, proyecciones de E/S, sampler y la tabla LAPE (`preprocessing/lape.safetensors`) se mantienen sin cuantizar.

La parte específica de esta distribución es la cuantización. Se aplica GPTQ en el espacio de pesos con formatos de bloque nativos de Tenstorrent Tensix: `bfloat8_b` (empaquetado en tiles, 3,75 GB) y `bfloat4_b` (4,5 bits efectivos, 2,17 GB). El proceso lo implementa la herramienta tensix-bfp-gptq (`tensix_bfp.packed verify` / `unpack`), que permite verificar y desempaquetar los pesos a BF16 antes de usarlos con PyTorch o para pasarlos a otro formato. En `BENCHMARKS.md` y `quant_report.json` del repo se recoge el desglose por subsistema y comparaciones con cuantización RTN. No hay datos de decodificación especulativa, atención lineal ni otras optimizaciones de inferencia aplicadas a este export.

## Capacidades

- Codificación y decodificación de pesos neuronales en un latente compacto de dimensión reducida.
- Reconstrucción funcional de redes (ResNet-18, ResNet-50, ViT-S y CNNs pequeñas de CIFAR-10/CIFAR-100) con precisión competitiva, según los números del modelo base.
- Optimización latente: descenso en el espacio latente como alternativa a Adam sobre los pesos, con aceleración medida de 1,46x sobre tres redes (CNN CIFAR-10, ViT pequeño, MLP de Higgs ML) en el modelo base.
- Refinamiento iterativo: 10 pasos de refinamiento latente mejoran la precisión top-1 de la reconstrucción en todos los casos reportados (por ejemplo, ResNet-50 ImageNet pasa de 60,4% a 67,4%).
- Comparación de modelos en el espacio latente: redes relacionadas quedan agrupadas; útil para similitud de arquitecturas y family detection.
- Cuantización de pesos de precisión reducida (bfp8 y bfp4) compatible con aceleradores Tenstorrent Tensix.
- No dispone de tool calling, generación de texto, capacidades multilingües, visión, audio ni modo thinking: la información disponible no los menciona y el modelo no es de lenguaje natural.

## Casos de uso

- Compresión y almacenamiento de checkpoints en la infraestructura de Tenstorrent: sustituir pesos BF16/FP16 por los paquetes `bfp8-packed/` o `bfp4-packed/` reduce el espacio en disco y el ancho de banda de memoria (de ~6 GB de BF16 a 3,75 o 2,17 GB), manteniendo la fidelidad estructural de los pesos (PCC ≥ 0,988 en bfp4 y ≥ 0,9999 en bfp8) para su posterior desempaquetado a BF16.
- Despliegue en aceleradores Wormhole/Blackhole: usar directamente el formato tile-packed nativo evita imponer una conversión en el pipeline de inferencia en hardware Tensix.
- Evaluación de la fidelidad de cuantización: el par de exportaciones bfp8 y bfp4 permite comparar PCC, rel-L2 y desglose por subsistema (`BENCHMARKS.md`, `quant_report.json`) antes de decidir una precisión de producción.
- Búsqueda y agrupación de arquitecturas: codificando modelos con el encoder y comparando latentes, se pueden identificar familias de checkpoints derivados (fine-tunes, destilaciones) sin inferencia funcional.
- Optimización de pesos por descenso latente: aplicar el modelo en un bucle de puesta a punto sobre redes pequeñas (CNNs de CIFAR-10, ViT pequeños, MLPs tabulares) puede reducir el número de pasos frente a optimizadores clásicos según el propio informe del modelo base (hasta 1,46x menos pasos).
- Investigación en meta-aprendizaje: el latente actúa como representación diferenciable de una red, adecuado para estudiar transferencia entre arquitecturas y degradación bajo cuantización de bloque.
- Validación reproducible: usar `tensix_bfp.packed verify` en CI para verificar la integridad de los paquetes antes de desplegarlos en un pipeline de entrenamiento o evaluación.

## Benchmarks y rendimiento

Del modelo base (weightspacelabs/theta-3b), según la información de la model card del export. La tabla mide la precisión top-1 de seis redes decodificadas a partir de los latentes (originales: 77,7% de media) y tras 10 pasos de refinamiento latente, además de la aceleración en pasos de optimización latente frente a Adam.

| Modelo | Reconstruccion, top-1 | Tras 10 pasos de refinamiento, top-1 | Aceleracion latente vs Adam |
|---|---:|---:|---:|
| Theta-200M | 37,9% | 44,6% | 1,33x |
| Theta-1B | 47,7% | 55,1% | 1,23x |
| Theta-3B | 55,0% | 65,3% | 1,46x |

Desglose por red para Theta-3B frente al original:

| Red | Original | Theta-3B reconstruido → refinado |
|---|---:|---:|
| ResNet-18, CIFAR-10 (unseen) | 86,3% | 83,0% → 84,4% |
| ResNet-18, CIFAR-100 (unseen) | 69,6% | 60,3% → 65,4% |
| ViT-S, CIFAR-10 (unseen) | 85,1% | 73,3% → 81,8% |
| ResNet-18, ImageNet | 69,7% | 52,3% → 62,4% |
| ResNet-50, ImageNet | 76,3% | 60,4% → 67,4% |
| ViT-S, ImageNet | 79,4% | 0,8% → 30,6% |

Fidelidad de la propia cuantización (frente al checkpoint upstream, en CPU con PyTorch 2.15.0):

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo | PCC medio | Rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| bfp8-packed | 3,75 GB | 112 | 0,999933 | 0,999970 | 0,00763 |
| bfp4-packed | 2,17 GB | 112 | 0,988268 | 0,993310 | 0,11491 |

No se han publicado resultados de benchmarks de lenguajes del tipo MMLU, HumanEval o GSM8K en la información disponible; el modelo no es de lenguajes natural.

## Requisitos de hardware

- VRAM de inferencia: no disponible como cifra medida. Como orientación del tamaño de pesos, el paquete bfp8 ocupa 3,75 GB y el bfp4 2,17 GB; el modelo base en BF16 está en torno a 6 GB (el repo completo ocupa 7,7 GB incluyendo ambos paquetes).
- GPU recomendadas para el modelo base en BF16: cualquiera con ≥8 GB de VRAM (RTX 3070/4060 Ti 16 GB, RTX 4090, L40S, A100, H100) para inferencia con los pesos desempaquetados; no hay datos específicos de rendimiento en GPU para este export.
- En consumer GPU: sí, el modelo base de 3B cabe en tarjetas de 8 GB en BF16 y en 4 GB si se cuantiza a int8/int4 con herramientas externas. Los paquetes Tensix en sí no se ejecutan en GPU hasta ser desempaquetados.
- Hardware objetivo del export: aceleradores Tenstorrent Tensix (Wormhole, Blackhole), que usan los formatos `bfloat8_b` y `bfloat4_b` de forma nativa.
- Opciones de despliegue: el export se verifica y desempaqueta con tensix-bfp-gptq (`python -m tensix_bfp.packed verify` y `unpack`); una vez desempaquetado a safetensors BF16 se carga en PyTorch. No están documentadas integraciones con vLLM, llama.cpp, Ollama o TGI, y no son aplicables porque el modelo no es de generación de texto con tokenizador estándar.
- Latencia y throughput: no disponibles.
- CPU: la verificación y cuantización se ha hecho en CPU con PyTorch 2.15.0; el propio export puede validarse en CPU sin GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| theta-3b-Tenstorrent-Tensix (este) | 3B (112 matrices lineales empaquetadas) | No aplica | Autoencoder de espacio de pesos, cuantizado bfp8/bfp4 para Tensix | MIT | safetensors tile-packed; Tensix |
| weightspacelabs/theta-3b | 3B | No aplica | Autoencoder de espacio de pesos, BF16 | MIT | safetensors BF16; GPU/CPU |
| weightspacelabs/theta-1B | 1B | No aplica | Autoencoder de espacio de pesos, BF16 | MIT | safetensors BF16; GPU/CPU |
| weightspacelabs/theta-200M | 200M | No aplica | Autoencoder de espacio de pesos, BF16 | MIT | safetensors BF16; GPU/CPU |

No hay comparativas con modelos de lenguajes o con otros autoencoders de pesos en la información proporcionada; las alternativas listadas son las variantes de tamaño del mismo modelo base. Los tres checkpoints de la familia mantienen licencia MIT y difieren en fidelidad de reconstrucción (55,0% / 47,7% / 37,9% en top-1 medio), y este export añade la capa de cuantización bfp8/bfp4 específica de Tensix.

## Limitaciones y advertencias

- No es un modelo de lenguajes natural: no genera texto, no comprende instrucciones en lenguaje natural y no tiene capacidades de tool calling, agentes ni visión. No busques usos tipo chat o generación de código.
- El export es una cuantización del checkpoint base: la bfp8 preserva fidelidad de pesos (PCC mínimo 0,999933) pero la bfp4 degrada notablemente las matrices (PCC mínimo 0,988268, rel-L2 medio 0,115). Para tareas sensibles a la fidelidad usa bfp8 o valida el rendimiento antes de aplicar bfp4 en producción.
- La calidad de la reconstrucción de redes originales varía mucho por arquitectura: los ViT-S de ImageNet caen a 0,8% top-1 sin refinamiento y solo suben a 30,6% tras 10 pasos; no es adecuado para reconstruir arquitecturas grandes sin verificación.
- Los pesos tile-packed requieren desempaquetado explícito (tensix_bfp.packed unpack) antes de usarse con PyTorch estándar; no son consumibles directamente por ecosistemas estándar como Transformers o llama.cpp.
- Marcas y afiliación: proyecto comunitario independiente de Xylolabs, no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- La versión de revisión fijada del base es `9b4d99992ce2`; cualquier cambio en weightspacelabs/theta-3b requiere re-exportar los paquetes.
- Riesgos de sesgo y alucinación: no aplicables en su concepción habitual (no hay generación de texto). El riesgo relevante es de fidelidad de cuantización, que puede amplificarse en arquitecturas fuera de la distribución de entrenamiento.
- Licencia MIT: permite uso comercial, modificación y redistribución siempre que se conserve el aviso de licencia y se cumplan los términos de la licencia original del modelo base (también MIT).

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/theta-3b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/weightspacelabs/theta-3b
- Modelo base, revisión fijada: https://huggingface.co/weightspacelabs/theta-3b/tree/9b4d99992ce291f616db9218e8b4ba546d3dd9f2
- Herramienta de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog del modelo Theta: https://weightspacelabs.ai/theta/?utm_source=huggingface&utm_medium=readme&utm_campaign=theta-release
- Paper arXiv theta-3b: https://arxiv.org/abs/2612.25075
- Código de Weight Space Labs: https://github.com/weightspacelabs/theta
- Notebook de inicio rápido: https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Otros papers citados en los tags de la model card: https://arxiv.org/abs/2406.09997 , https://arxiv.org/abs/2603.23408 , https://arxiv.org/abs/2510.02096 , https://arxiv.org/abs/2607.03551 , https://arxiv.org/abs/2409.04434 , https://arxiv.org/abs/2303.04143 , https://arxiv.org/abs/2603.10090 (no se describe su contenido en la información disponible)
- Informes internos del repo: BENCHMARKS.md, quant_report.json, MANIFEST, LICENSE, NOTICE (disponibles en la raíz del repo de Hugging Face)
