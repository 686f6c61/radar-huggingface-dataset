# Xylolabs/KORMo-Web-11B-MLX-4bit

## Resumen

KORMo-Web-11B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo de lenguaje KORMo-Web-11B, desarrollado originalmente por KORMo-VL y convertido por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. Se trata de un decoder de estilo Llama con 10.756.624.384 parámetros (10,76B), entrenado para generación de texto conversacional en coreano e inglés. La conversión elimina la torre de visión y el proyector de imágenes del modelo original multimodal, por lo que esta variante es exclusivamente de texto.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 11B en Macs con memoria unificada, manteniendo una fidelidad razonable respecto al modelo en BF16: la model card reporta una divergencia KL de 0,048169 en WikiText-2 y un acuerdo top-1 del 90,309%, con un tamaño de repositorio de 6,6 GB. Está publicada bajo licencia Apache 2.0, lo que facilita su uso comercial, y su enfoque bilingüe coreano-inglés la hace útil para aplicaciones dirigidas al mercado coreano.

El modelo base es KORMo-VL/KORMo-Web-11B, del que esta versión hereda la arquitectura y el conocimiento, pero no las capacidades multimodales. La cuantización está pensada para `mlx-lm` 0.32.2 y no es directamente portable a otros runtimes sin conversión previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de estilo Llama (modelo base multimodal con torre de visión eliminada en esta conversión) |
| Parametros totales | 10.756.624.384 (10,76B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128K según la tabla de hardware de la model card (64K en configuraciones de 36 GB) |
| Tipos de cuantizacion | 4-bit (esta versión); existe una variante 8-bit del mismo autor |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx-lm`), tamaño de repo 6,6 GB |

## Arquitectura y entrenamiento

El modelo base KORMo-Web-11B es un decoder de estilo Llama de 10,76B parámetros. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron fases de RLHF o DPO; esa información correspondería a la model card del modelo original, que no está incluida en la información proporcionada. Lo que sí se documenta es que el modelo original es multimodal (incluye torre de visión y proyector de imágenes), y que esta conversión a MLX deja fuera ambos componentes, conservando únicamente los pesos del modelo de lenguaje.

La innovación técnica de esta ficha no está en el entrenamiento sino en la cuantización: Xylolabs aplica un esquema de cuantización de 4 bits para MLX y publica métricas de fidelidad frente a BF16. Según la model card, la revisión del 2 de diciembre de 2026 sustituyó los pesos de 4 bits, mejorando la KL en WikiText-2 de 0,0907 a 0,0482 y la KL de chat de 0,1341 a 0,1016. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y respuesta a instrucciones en formato chat (pipeline `text-generation`, tag `conversational`).
- Procesamiento de textos largos gracias a una ventana de contexto de hasta 128K en configuraciones de memoria amplia.
- No incluye capacidades de visión en esta conversión: la torre de visión y el proyector fueron eliminados expresamente.
- No se documenta en la información disponible soporte de tool calling, function calling ni modos de agente multi-paso.
- No se documenta un modo de razonamiento explícito (thinking mode) ni etiquetas think en la model card.
- Capacidades multilingües limitadas a los dos idiomas declarados (ko, en).

## Casos de uso

- Asistentes conversacionales en coreano para atención al cliente: el modelo puede mantener diálogos multi-turno con contexto largo (hasta 128K en equipos con memoria suficiente), lo que permite arrastrar historial de conversación e información del cliente sin truncar.
- Generación y resumen de documentación técnica bilingüe coreano-inglés: útil para equipos que trabajan con documentación en ambos idiomas y necesitan traducción o síntesis con coherencia terminológica.
- Prototipado local en Mac: al ejecutarse con `mlx-lm` sobre Apple Silicon, permite desarrollar y probar aplicaciones de texto sin depender de GPUs dedicadas ni de servicios en la nube.
- Herramientas internas de redacción asistida para mercados de habla coreana: borradores de correos, informes y respuestas, con la ventaja de que los datos no salen del equipo del usuario.
- Investigación en cuantización: sirve como caso de estudio reproducible de cómo una cuantización de 4 bits afecta a la fidelidad (KL y top-1) frente a BF16, con métricas publicadas y comparación con la variante de 8 bits.
- Educación y experimentación con modelos de 11B en hardware de consumo: adecuado para cursos y talleres donde se quiera mostrar el ciclo completo de descarga, ejecución y evaluación de un modelo cuantizado en un portátil o Mac de sobremesa.
- Chat de soporte para comunidades coreanas: integrable en bots de Discord o foros mediante `mlx_lm.chat`, con la limitación de que solo cubre coreano e inglés.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al modelo en BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Metrica | MLX 4-bit | MLX 8-bit |
|---|---:|---:|
| Tamano | 6,56 GB | 11,43 GB |
| WikiText-2 KL | 0,048169 | 0,000651 |
| WikiText-2 top-1 | 90,309% | 98,740% |
| Chat KL | 0,101587 | 0,001227 |
| Chat top-1 | 90,059% | 98,804% |
| Texto largo KL | 0,037632 | 0,000587 |
| Texto largo top-1 | 91,113% | 98,900% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia en formato MLX, por lo que requiere hardware Apple Silicon (Mac con chip M-series); no es ejecutable en GPUs NVIDIA ni en CPU x86 sin conversión previa.
- VRAM/memoria unificada estimada: 6,56 GB de pesos en 4 bits; la model card recomienda la variante de 8 bits (11,4 GB) para equipos con 36 GB o más, pero la versión de 4 bits es la adecuada para Macs con menos memoria.
- Equipos de referencia citados en la model card: Mac Studio M5 Max (32 o 40 núcleos de GPU, 36-128 GB unificados) y Mac Studio M5 Ultra (96-512 GB unificados).
- Contexto según memoria: 64K en configuraciones de 36 GB y 128K en configuraciones de 48 GB o superiores.
- Despliegue: `mlx-lm` 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KORMo-Web-11B-MLX-4bit (esta ficha) | 10,76B | hasta 128K | MLX safetensors 4-bit | Apache 2.0 | Hugging Face, 305 descargas |
| KORMo-Web-11B-MLX-8bit (mismo autor) | 10,76B | hasta 128K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| KORMo-VL/KORMo-Web-11B (modelo base) | 10,76B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (11B bilingües coreano-inglés) en la documentación proporcionada.

## Limitaciones y advertencias

- Solo cubre coreano e inglés; no se declaran otros idiomas.
- Esta conversión ha eliminado la torre de visión y el proyector, por lo que no puede procesar imágenes aunque el modelo base sea multimodal.
- La cuantización de 4 bits introduce una degradación medible: acuerdo top-1 de aproximadamente el 90% frente a BF16, con divergencia KL de 0,048 en WikiText-2 y 0,102 en chat. Para tareas que exijan máxima fidelidad, la variante de 8 bits es preferible.
- No se documentan en la información disponible sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad del modelo base.
- Dependencia de hardware Apple Silicon y de `mlx-lm` 0.32.2; no hay soporte documentado para otros runtimes, lo que limita su despliegue en servidores con GPU.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y las condiciones del modelo base original para confirmar que la conversión no añade restricciones adicionales.
- El número de descargas (305) y la ausencia de likes sugieren una adopción todavía limitada; no hay evidencia de uso en producción a gran escala.
- Las fechas de creación y actualización del repositorio (noviembre y diciembre de 2026) y las referencias a hardware M5 deben tomarse tal cual figuran en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Variante 8-bit: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit/blob/main/LICENSE
- Repositorio de mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de MLX: https://github.com/ml-explore/mlx
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
