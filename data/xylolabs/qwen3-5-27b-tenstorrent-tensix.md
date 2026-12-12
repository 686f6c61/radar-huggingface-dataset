# Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix

## Resumen

Qwen3.5-27B-Tenstorrent-Tensix es una versión cuantizada del modelo multimodal Qwen3.5-27B de Qwen Team, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). La desarrolla Xylolabs, que aplica su propio esquema de cuantización de bloque en coma flotante (block-floating-point, BFP4) sobre los pesos originales para reducir el peso del checkpoint a 20,6 GB y hacer viable la inferencia en NPUs de Tenstorrent en lugar de GPUs convencionales.

El modelo base es un transformer multimodal (pipeline image-text-to-text) de 27.000 millones de parámetros con capacidades de razonamiento y agentes nativos, según la nomenclatura del blog de Qwen. La cuantización afecta a DeltaNet, atención y MLP en formato bfloat4_b, mientras que el resto de tensores se mantienen en bf16 o float32. El resultado empaquetado en tiles Tensix conserva una divergencia media de KL frente a BF16 de 0,0254, un dato relevante para evaluar la pérdida de calidad respecto al modelo original.

Su relevancia actual radica en que demuestra un flujo completo de cuantización de bajo nivel (4 bits por bloque) orientado a hardware no-GPU, con herramientas propias de empaquetado y ejecución (tensix-bfp-gptq y tensix-runner). Está pensado para investigadores y equipos que despliegan modelos de gran tamaño en infraestructura Tenstorrent y necesitan reducir huella de memoria sin salir del ecosistema tt-metal/ttnn.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Qwen3.5-27B); pesos empaquetados como tiles Tensix (TT-NN) |
| Parámetros totales | 27 000 millones (heredados del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 (bfloat4_b) en DeltaNet, atención y MLP; resto en bf16/float32 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado en tiles Tensix (`tensix_pack.json`, `quant4.json`); desempacable a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B es un transformer multimodal con capacidades de agente nativo, según la cita del blog oficial de Qwen Team ("Towards Native Multimodal Agents"). La model card no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original y no se reproduce aquí.

La innovación de esta ficha es el proceso de cuantización: Xylolabs aplica un esquema de block-floating-point de 4 bits (bfloat4_b) sobre las capas DeltaNet, atención y MLP, dejando el resto de tensores en bf16 o float32. Los pesos se almacenan como bytes de tiles Tensix mediante `tensix_pack.json` y `quant4.json`, y se cargan con tensix-runner (versión e4361257 o posterior). El empaquetado conserva los valores idénticos a la rejilla sin empaquetar salvo por el signo del cero (-0.0 se carga como +0.0). La carpeta `bfp4-packed/` ocupa 20,616 GB y presenta una KL media de 0,0254 frente a BF16. El repositorio incluye además un procedimiento de desempacado a bf16 para su uso con Transformers mediante `tensix_bfp.packed`.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.5-27B.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Capacidades de agente nativo y razonamiento multi-paso, según la descripción del modelo base.
- Soporte multilingüe limitado a inglés y coreano según los metadatos del repositorio.
- Ejecución sobre NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante tensix-runner.
- Desempacado a bf16 para su uso con Transformers y el ecosistema Hugging Face.
- No se documentan en la información disponible capacidades específicas de tool calling, function calling, visión detallada, audio ni modo thinking.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: equipos con aceleradores Wormhole o Blackhole pueden ejecutar un modelo de 27B en 4 bits sin depender de GPUs NVIDIA, usando tensix-runner como runtime.
- Investigación en cuantización de bajo nivel: el esquema BFP4 con KL media de 0,0254 sirve como referencia para estudiar el impacto de la cuantización por bloques en modelos multimodales de 27B.
- Evaluación comparativa de hardware: permite medir latencia y throughput de un modelo de 27B en NPUs Tensix frente a alternativas en GPU, con un checkpoint de 20,6 GB fácil de transportar.
- Prototipado de asistentes multimodales: al conservar la pipeline image-text-to-text, se puede integrar en demos de descripción de imágenes y diálogo sobre contenido visual en inglés o coreano.
- Flujos de investigación con Transformers: el desempacado a bf16 permite reutilizar el checkpoint en pipelines estándar de Hugging Face para tareas de evaluación o fine-tuning ligero.
- Docencia y laboratorio: el tamaño contenido del repositorio (20,6 GB) y la licencia Apache 2.0 facilitan su uso en entornos académicos con hardware Tenstorrent.
- Benchmarking de cuantización: comparar la calidad del modelo cuantizado frente al BF16 original usando la métrica KL publicada y las pruebas de BENCHMARKS.md.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL media frente a BF16 para la carpeta `bfp4-packed/`:

| Métrica | Valor |
|---|---|
| KL media a BF16 (BFP4) | 0,0254 |
| Tamaño empaquetado | 20,616 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El archivo BENCHMARKS.md del repositorio contiene la comparación completa según la model card, pero sus cifras no se incluyen en la información proporcionada.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole.
- VRAM estimada: no aplica en el sentido tradicional; el checkpoint empaquetado ocupa 20,616 GB y debe residir en la memoria del acelerador Tensix.
- GPUs recomendadas: no disponible; el modelo está pensado para Tensix, no para CUDA.
- Compatibilidad con GPU de consumo: no disponible para el formato empaquetado; el desempacado a bf16 requeriría memoria suficiente para un modelo de 27B en bf16 (aproximadamente 54 GB), fuera del alcance de GPUs de consumo habituales.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para el formato empaquetado; Transformers tras desempacar a bf16 con `tensix_bfp.packed`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix | 27B | no disponible | BFP4 empaquetado Tensix | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3.5-27B (base) | 27B | no disponible | safetensors bf16 | Apache 2.0 | GPU / CPU |
| Otras cuantizaciones de Qwen3.5-27B | 27B | no disponible | no disponible | Apache 2.0 (presumible) | GPU |

La comparativa se limita al modelo base y a variantes de cuantización del mismo; no se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia media de KL de 0,0254 frente a BF16; puede degradar tareas sensibles a precisión numérica.
- Solo se declaran idiomas inglés y coreano; el rendimiento en castellano no está garantizado.
- El formato empaquetado requiere tensix-runner y versiones concretas (e4361257 o posterior); no es portable a otros runtimes sin desempacar.
- El desempacado a bf16 genera un checkpoint de gran tamaño que puede no caber en GPUs de consumo.
- No se documentan sesgos específicos ni tasas de alucinación; deben evaluarse empíricamente antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE por los cambios respecto al modelo base.
- El modelo base es multimodal y de 27B; su despliegue en Tensix requiere planificación de memoria y validación de la calidad tras la cuantización.
- Los datos de benchmarks estándar no están publicados en la información disponible; no se pueden comparar cifras de MMLU o HumanEval.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix/blob/main/LICENSE
