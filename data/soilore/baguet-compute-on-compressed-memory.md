# soilore/baguet-compute-on-compressed-memory

## Resumen

BAGUET 1.0 (identificador `baguet>=1.0`) no es un modelo de lenguaje en sentido estricto, sino un motor de memoria binaria y compresión de checkpoints de IA determinista, sin pérdida y bit-exacto. Lo desarrolla el autor soilore y se distribuye a través del repositorio `soilore/baguet-compute-on-compressed-memory` en Hugging Face. Su propuesta central es permitir almacenar, indexar, buscar, transmitir y computar directamente sobre tensores comprimidos sin deriva de cuantización: cada restauración es verificable criptográficamente hasta el último bit, con un error absoluto máximo declarado de 0.0.

El motor se presenta como una capa de infraestructura para flujos de trabajo de IA más que como un modelo generativo. Cubre casos como búsqueda vectorial para RAG sobre embeddings comprimidos, offloading de la caché KV en contextos largos, fine-tuning diferencial con LoRA, streaming progresivo de precisión y auditoría forense mediante recibos Ed25519. La librería se distribuye como SDK de Python (`baguet_sdk`) con una aplicación de escritorio asociada, Baguet Studio.

Es relevante ahora porque aborda dos cuellos de botella recurrentes en despliegues de IA: el coste de memoria en inferencia de contexto largo y el almacenamiento de checkpoints y deltas de fine-tuning. El repositorio, sin embargo, tiene 0 descargas y 0 likes en el momento de la consulta, con un tamaño de 0.0 GB, lo que sugiere que los artefactos publicados son mínimos o de demostración. No se dispone de información sobre arquitectura de modelo, parámetros ni contexto, porque el objeto publicado es el motor de compresión, no una red neuronal.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de compresión binaria y memoria para checkpoints de IA (no es un transformer ni un modelo generativo) |
| Parametros totales | no disponible (no aplica: no es un modelo de parámetros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (soporta offloading de caché KV para contextos largos, sin cifra publicada) |
| Tipos de cuantizacion | No aplica cuantización con pérdida; compresión sin pérdida bit-exacta sobre FP32, FP16 y PCM16 |
| Idiomas soportados | no disponible |
| Licencia | baguet-eula-1.0 (license_name: baguet-eula-1.0; license: other) |
| Formato de pesos | `.bgtt` (SafeTensors indexado), `.bgtd` (delta LoRA), `.bgtp` (streaming progresivo), `.bgtpr` (checkpoints de prior de dominio), `.receipt.json` (recibo de auditoría BGTR-AUDIT-1.0) |

## Arquitectura y entrenamiento

BAGUET 1.0 no entrena una red neuronal: es un motor de compresión y gestión de memoria. Su arquitectura se organiza en torno a contenedores binarios especializados por tipo de carga de trabajo. El contenedor `.bgtt` indexa SafeTensors y permite `mmap` selectivo por tensor, además de ejecutar capas lineales de PyTorch directamente desde almacenamiento comprimido mediante `BaguetCompressedLinear`. El contenedor `.bgtd` almacena únicamente deltas exactos de pesos, vinculados criptográficamente al SHA-256 del checkpoint base. El contenedor `.bgtp` implementa streaming por planos de bits de precisión gruesa a exacta, y `.bgtpr` guarda checkpoints de prior de dominio.

La innovación técnica declarada se apoya en tres pilares: búsqueda vectorial sublineal para RAG con recuperación exacta (100% Recall@10) sin materializar la matriz completa en RAM; offloading de bloques de caché KV con atención Flash-SDPA online sobre memoria comprimida; y un sistema de auditoría forense que emite recibos Ed25519 a prueba de manipulación. El motor es determinista y bit-exacto, con error absoluto máximo declarado de 0.0 en las restauraciones. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO porque no aplica a un motor de compresión.

## Capacidades

- Compresión sin pérdida bit-exacta de pesos SafeTensors con ratios declarados de 1.45x a 4.26x y `mmap` selectivo de aproximadamente 1.2 ms por tensor.
- Ejecución de capas lineales de PyTorch directamente sobre almacenamiento comprimido mediante `BaguetCompressedLinear`.
- Búsqueda vectorial exacta para RAG sobre archivos de embeddings FP16/FP32 comprimidos, con 4.00x de compresión en FP32, más del 78% de RAM ahorrada y 100% Recall@10.
- Offloading de caché KV para contexto largo con Flash-SDPA online, 2.71x o más de compresión, más del 85% de RAM ahorrada y error Flash-SDPA inferior a 1e-4.
- Fine-tuning diferencial LoRA: almacenamiento de deltas en `.bgtd` con reducción del 96.88% y vinculación SHA-256 al checkpoint base.
- Streaming progresivo de precisión por planos de bits (`.bgtp`) y sincronización distribuida AllReduce con un 64.9% menos de ancho de banda.
- Checkpoints de prior de dominio (`.bgtpr`) con reducción del 98.66% (ratio 74.5x).
- Códecs multimodales sin pérdida para RGB y PCM16, con reducciones del 94.09% y 95.58% respectivamente.
- Compresión de datasets tabulares y de features de hasta 55.89x.
- Auditoría forense con recibos Ed25519 (BGTR-AUDIT-1.0) que certifican la integridad de cada contenedor.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling propias; opera sobre los artefactos de otros modelos.

## Casos de uso

- Búsqueda vectorial en RAG de producción: el motor permite ejecutar top-k exacto sobre archivos de embeddings comprimidos sin cargar la matriz completa en RAM, lo que reduce el coste de memoria de un índice vectorial de gran escala manteniendo el 100% de recall.
- Inferencia de contexto largo con memoria limitada: el offloader de caché KV comprime bloques de clave/valor y calcula la atención Flash-SDPA online sobre ellos, lo que permite servir ventanas de contexto largas en GPUs con VRAM ajustada.
- Fine-tuning eficiente en almacenamiento: los deltas LoRA se guardan en contenedores `.bgtd` con reducción superior al 95%, vinculados al SHA-256 del checkpoint base, lo que simplifica la trazabilidad de experimentos y el versionado de adaptadores.
- Distribución de checkpoints en clústeres: el streaming progresivo `.bgtp` y el AllReduce comprimido reducen el ancho de banda de red en un 64.9%, útil para sincronizar gradientes o distribuir pesos entre nodos.
- Auditoría y cumplimiento de artefactos de IA: los recibos Ed25519 permiten certificar que un checkpoint o delta no ha sido manipulado, adecuado para pipelines regulados que exigen procedencia verificable.
- Compresión de datasets multimodales: los códecs RGB y PCM16 sin pérdida reducen el almacenamiento de datasets de imagen y audio con restauración bit-exacta, útil en pipelines de entrenamiento que requieren fidelidad total.
- Almacenamiento de datasets tabulares y features: la compresión de hasta 55.89x permite archivar conjuntos de features manteniendo la exactitud de los valores originales.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a métricas de compresión y fidelidad del motor, no a benchmarks de modelos de lenguaje.

| Carga de trabajo | Compresión / eficiencia | Fidelidad / precisión |
|---|---|---|
| Pesos LLM SafeTensors (`.bgtt`) + `BaguetCompressedLinear` | 1.45x–4.26x (-56.57% en FP32); `mmap` selectivo ~1.2 ms | Bit-exacto (0.0 de deriva) |
| Búsqueda vectorial RAG | 4.00x (FP32); >78% de RAM ahorrada | 100% Recall@10 (exacto) |
| Caché KV de contexto largo y Flash-SDPA | 2.71x+; >85% de RAM ahorrada | Error Flash-SDPA < 1e-4 (restauración de bloque bit-exacta) |
| Deltas LoRA de fine-tuning (`.bgtd`) | -96.88% (>95%–99% de reducción) | Bit-exacto; vinculado a SHA-256 base |
| AllReduce progresivo (`.bgtp`) | -64.9% de ancho de banda de red | Sincronización de gradientes distribuida exacta |
| Checkpoints de prior de dominio (`.bgtpr`) | -98.66% (ratio 74.5x) | Bit-exacto (0.0 de deriva) |
| Códecs multimodales sin pérdida (RGB + PCM16) | -94.09% RGB (16.9x); -95.58% PCM16 (22.6x) | Bit-exacto (0.0 de deriva) |
| Datasets tabulares y de features | Hasta 55.89x | Bit-exacto (0.0 de deriva) |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- No aplica VRAM para pesos de modelo, ya que BAGUET es un motor de compresión y memoria, no una red neuronal.
- El SDK de Python (`baguet` y `numpy`) se ejecuta en CPU; el offloading de caché KV y la atención Flash-SDPA online pueden aprovechar GPU, aunque no se especifican modelos concretos.
- No se documenta si cabe en GPU de consumo; el motor está pensado precisamente para reducir la presión de memoria en hardware existente.
- Opciones de despliegue: SDK de Python (`pip install baguet numpy`), aplicación de escritorio Baguet Studio (macOS, Windows, Linux) y scripts `quickstart.py` y `reproduce.py` del repositorio.
- Latencia y throughput: se declara un `mmap` selectivo de aproximadamente 1.2 ms por tensor; no se publican cifras de throughput de inferencia.

## Comparativa con modelos similares

| Herramienta | Enfoque | Compresión | Fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAGUET 1.0 | Motor de memoria y compresión de checkpoints | 1.45x–4.26x en pesos; hasta 55.89x en tabular | Bit-exacta (0.0 de deriva) | baguet-eula-1.0 | Hugging Face, SDK Python, Studio |
| SafeTensors | Formato de serialización de tensores | Sin compresión | Exacta | Apache 2.0 | Estándar de facto |
| GGUF / llama.cpp | Formato y runtime de cuantización para inferencia | Cuantización con pérdida (Q4, Q8, etc.) | Con pérdida | MIT | Amplia |
| PyTorch `torch.save` | Serialización de checkpoints | Sin compresión | Exacta | BSD | Estándar |

La comparación con cuantizadores como GGUF no es directa: BAGUET preserva la exactitud bit a bit mientras que la cuantización introduce pérdida controlada. No se dispone de modelos comparables dentro de la misma categoría de motor de compresión con auditoría criptográfica.

## Limitaciones y advertencias

- El repositorio presenta 0 descargas y 0 likes, y un tamaño de 0.0 GB, lo que indica que los artefactos publicados son mínimos o de demostración; la validación independiente es limitada.
- Los ratios de compresión y las métricas de fidelidad proceden exclusivamente de la model card del autor; no se han verificado de forma independiente en la información disponible.
- La licencia baguet-eula-1.0 es de tipo "other" y remite a los términos del sitio oficial; la descompresión y verificación se declaran gratuitas y perpetuas, pero la codificación comercial y Pro requiere plan, lo que condiciona el uso en producción.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma porque no es un modelo generativo; esas advertencias aplican a los modelos cuyos artefactos procesa.
- El offloading de caché KV y la atención Flash-SDPA online declaran un error inferior a 1e-4, no exactitud bit-exacta en ese componente concreto, a diferencia de las restauraciones de tensores.
- La dependencia de un SDK propietario (`baguet_sdk`) y de formatos binarios propios (`.bgtt`, `.bgtd`, `.bgtp`, `.bgtpr`) introduce riesgo de bloqueo tecnológico.
- No se especifican requisitos de hardware, latencias de extremo a extremo ni límites de tamaño de contenedor, lo que dificulta planificar despliegues a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/soilore/baguet-compute-on-compressed-memory
- Sitio oficial y planes: https://baguet.soilore.com
- Términos de licencia: https://baguet.soilore.com/legal/terms
- Repositorio GitHub y releases firmados: https://github.com/soilore/baguet/releases/latest
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/soilore/baguet-ai-showcase
- Litepaper técnico: https://bagu (enlace truncado en la información proporcionada)
