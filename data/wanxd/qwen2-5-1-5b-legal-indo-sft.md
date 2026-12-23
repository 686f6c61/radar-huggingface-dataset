# WanXD/qwen2.5-1.5b-legal-indo-sft

## Resumen

`WanXD/qwen2.5-1.5b-legal-indo-sft` es un ajuste fino (SFT) del modelo Qwen2.5-1.5B, publicado por el usuario WanXD en Hugging Face. Segun el nombre del repositorio, el ajuste se ha orientado a dominio legal en indonesio, aunque la model card no documenta el corpus de entrenamiento ni el procedimiento seguido; la unica informacion tecnica del autor es que el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face. El modelo base declarado es la version cuantizada en 4 bits de Unsloth (`unsloth/Qwen2.5-1.5B-bnb-4bit`), y los pesos publicados tienen 1.543.714.304 parametros en formato safetensors.

El interes de esta ficha es limitado pero claro: se trata de un experimento de ajuste fino de bajo coste sobre un modelo pequeno (1.5B) con licencia Apache 2.0, lo que facilita su inspeccion y reproduccion. No obstante, la documentacion es practicamente inexistente (sin datos de entrenamiento, sin benchmarks, sin ejemplos de uso y con el idioma declarado como `en` pese al sufijo `legal-indo` del nombre), por lo que debe tratarse como un artefacto de investigacion no validado y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2 (heredada del modelo base Qwen2.5-1.5B) |
| Parametros totales | 1.543.714.304 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B soporta hasta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible (los pesos publicados son safetensors; el base_model es una version bnb-4bit) |
| Idiomas soportados | `en` segun la model card (el nombre del repo sugiere indonesio, pero no esta declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2, un transformer decoder-only con atencion completa y normalizacion RMSNorm, en su variante de 1.5B parametros. El ajuste se realizo mediante SFT (supervised fine-tuning) partiendo de `unsloth/Qwen2.5-1.5B-bnb-4bit`, una version cuantizada en 4 bits del Qwen2.5-1.5B original. Segun la model card, el entrenamiento se ejecuto con Unsloth y TRL, lo que permite un entrenamiento aproximadamente 2x mas rapido y con menor huella de memoria que un fine-tuning estandar.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF o DPO, ni hiperparametros (learning rate, epochs, LoRA vs. full fine-tuning). Tampoco se documenta si el ajuste se aplico sobre pesos cuantizados o si se fusionaron adaptadores antes de exportar los safetensors. Esta ausencia de trazabilidad es la principal carencia tecnica del repositorio.

## Capacidades

- Generacion de texto conversacional en ingles (idioma declarado en la model card).
- Hereda las capacidades del Qwen2.5-1.5B base: razonamiento basico, generacion de codigo y matematicas de complejidad baja-media, aunque no hay evaluacion que lo confirme tras el ajuste.
- Soporte de tool calling / function calling: no documentado en esta ficha (el base Qwen2.5 lo soporta, pero no se ha verificado en el ajuste).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card; el sufijo `legal-indo` del nombre sugiere entrenamiento en indonesio, pero no hay evidencia en la documentacion.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado de asistentes legales en indonesio: el nombre del repositorio indica un ajuste orientado a dominio legal en indonesio; podria usarse como base para experimentos de generacion de borradores o resumenes de documentos legales, siempre que se valide el idioma y la calidad reales con un conjunto de prueba propio.
- Investigacion sobre SFT de bajo coste: sirve como ejemplo reproducible de fine-tuning con Unsloth y TRL sobre un modelo de 1.5B, util para estudiar el impacto del ajuste en modelos pequenos.
- Evaluacion comparativa de ajustes comunitarios: al ser un modelo pequeno y con licencia Apache 2.0, puede integrarse en pipelines de evaluacion de modelos open source para medir deriva respecto al base Qwen2.5-1.5B.
- Generacion de texto en entornos con recursos limitados: con 1.5B parametros cabe en GPUs de consumo, lo que permite desplegarlo en portatiles o estaciones de trabajo para tareas de generacion de texto de baja latencia.
- Base para ajustes posteriores (continual fine-tuning): al estar en safetensors y transformers, puede servir como punto de partida para nuevos SFT o DPO en dominios especificos.
- Clasificacion y extraccion de informacion en textos legales: si el ajuste ha sido efectivo, podria emplearse para tareas de extraccion de clausulas o resumen, aunque requiere validacion previa por la falta de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3-4 GB para los pesos mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M o similar): aproximadamente 1-1.5 GB, mas overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4070); para cuantizacion 4 bits basta con GPUs de 4 GB o incluso CPU con llama.cpp.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de gama media; tambien en Apple Silicon via MLX o llama.cpp.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama tras conversion a GGUF, y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WanXD/qwen2.5-1.5b-legal-indo-sft | 1.5B | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Ajuste comunitario sin documentacion ni benchmarks |
| Qwen2.5-1.5B (base) | 1.5B | 32.768 tokens (segun documentacion oficial de Qwen) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo oficial con benchmarks publicados |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 | Hugging Face | Version oficial ajustada para instrucciones, con evaluacion publicada |
| Llama 3.2 1B Instruct | 1.2B | 128K tokens | Llama 3.2 Community License | Hugging Face | Alternativa de tamano similar con licencia mas restrictiva |

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no hay datos de entrenamiento, hiperparametros, composicion del dataset ni evaluacion.
- El idioma declarado es `en`, pero el nombre del repositorio sugiere indonesio; esta discrepancia debe resolverse antes de cualquier uso en produccion.
- Riesgo alto de alucinacion en dominio legal: los modelos de 1.5B parametros tienen capacidad limitada de razonamiento y el ajuste no esta validado.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Qwen2.5-1.5B y del corpus de ajuste, que se desconoce.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base cuantizado de Unsloth puede tener condiciones adicionales que no se detallan en la model card.
- El modelo base es una version cuantizada en 4 bits (`bnb-4bit`); si el ajuste se realizo sobre pesos cuantizados, la calidad final puede verse degradada respecto al Qwen2.5-1.5B original.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- No apto para asesoramiento legal real sin supervision humana y sin validacion exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/WanXD/qwen2.5-1.5b-legal-indo-sft
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-1.5B-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
