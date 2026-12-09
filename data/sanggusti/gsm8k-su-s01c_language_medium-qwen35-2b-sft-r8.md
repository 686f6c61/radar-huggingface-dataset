# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r8` es un ajuste fino supervisado (SFT) publicado por el usuario sanggusti sobre una base de la familia Qwen 3.5, según indica el identificador del repositorio y la arquitectura declarada en los tags (`qwen3_5_text`). El modelo tiene 1.881.825.088 parámetros (aproximadamente 1,88 mil millones) según los pesos en safetensors, y está empaquetado en un repositorio de 3,9 GB. El nombre sugiere que el entrenamiento se ha realizado sobre una variante del dataset GSM8K (problemas matemáticos de primaria) con un condicionamiento de idioma "su" y dificultad "medium", y que el ajuste se ha aplicado con TRL en modo SFT.

La relevancia de esta ficha es limitada y hay que ser transparente: la model card es la plantilla automática de Hugging Face, sin información rellenada por el autor. No hay declaración de licencia, idiomas, datos de entrenamiento, hiperparámetros ni evaluación. El repositorio no tiene descargas ni likes en el momento de la consulta. Por tanto, esta ficha describe lo que se puede verificar técnicamente (arquitectura, tamaño, formato y pipeline) y marca explícitamente como "no disponible" todo lo que el autor no ha documentado.

Aun así, el modelo es interesante como ejemplo de ajuste fino pequeño orientado a razonamiento matemático: un transformer de ~1,9 B parámetros, con pesos en safetensors, librería transformers y pipeline de generación de texto conversacional. Es un candidato razonable para experimentación local, pero no para producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen 3.5 (`qwen3_5_text` según tags) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo; al ser safetensors, admite cuantización posterior con herramientas estándar (GGUF, AWQ, GPTQ), pero el autor no la publica |
| Idiomas soportados | no disponible (el tag del nombre sugiere "su", sin aclaración) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tipo de ajuste | SFT (supervised fine-tuning) con TRL |
| Tamano del repo | 3,9 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags es `qwen3_5_text`, lo que sitúa el modelo en la familia Qwen 3.5 de Alibaba, en su variante de texto. No hay información en la model card sobre el número de capas, dimensión oculta, número de cabezas de atención, vocabulario ni longitud de contexto nativa. El recuento de parámetros (1,88 B) es coherente con un modelo pequeño de la familia, pero no se puede confirmar la configuración exacta sin inspeccionar `config.json`.

El entrenamiento se describe únicamente mediante los tags `trl` y `sft`, y el nombre del repositorio (`gsm8k-su-s01c_language_medium-qwen35-2b-sft-r8`). Esto sugiere un ajuste fino supervisado con TRL sobre ejemplos derivados de GSM8K, con algún tipo de condicionamiento de idioma ("su") y dificultad ("medium"), y posiblemente un rango LoRA de 8 (`r8`). No se especifican tokens de entrenamiento, composición del dataset, uso de RLHF/DPO, precisión mixta ni hiperparámetros. No hay innovaciones técnicas documentadas (ni decodificación especulativa, ni atención lineal, ni modo thinking declarado).

## Capacidades

- Generación de texto conversacional: el pipeline declarado es `text-generation` y el tag `conversational` indica formato de chat.
- Razonamiento matemático elemental: el nombre del repositorio apunta a GSM8K, por lo que se espera cierta competencia en problemas aritméticos de varios pasos, aunque no hay evaluación publicada que lo confirme.
- Ajuste fino supervisado: el modelo es un checkpoint SFT, no una base; su comportamiento está condicionado al dataset de ajuste.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingües: no disponible; el identificador sugiere un condicionamiento de idioma concreto, pero el autor no lo aclara.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Experimentación con ajuste fino matemático: usar el checkpoint como punto de partida para reproducir o comparar recetas SFT sobre GSM8K en un modelo de ~2 B, útil en investigación de recetas de entrenamiento.
- Evaluación de robustez de SFT: comparar el comportamiento del modelo base Qwen 3.5 frente a este checkpoint para medir el efecto del ajuste sobre razonamiento aritmético y sobre la degradación de capacidades generales.
- Prototipado local de asistentes de resolución de problemas: desplegar el modelo en una GPU de consumo para probar flujos de resolución paso a paso en problemas de primaria, sin coste de API.
- Generación de datos sintéticos: usar el modelo para producir cadenas de razonamiento matemático que luego se filtren y se usen en pipelines de destilación o aumento de datos.
- Investigación sobre condicionamiento por idioma y dificultad: el nombre del checkpoint sugiere un control explícito de estas variables; sirve para estudiar cómo responde el modelo a distintos condicionamientos.
- Pruebas de integración con transformers y TRL: validar pipelines de carga, generación y evaluación con un checkpoint pequeño antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye sección de evaluación rellenada y el repositorio no adjunta métricas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~3,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 6-8 GB son suficientes para contextos moderados.
- VRAM estimada en cuantización de 8 bits: ~2 GB de pesos; en 4 bits, ~1 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) para fp16; A100/H100 no son necesarias para este tamaño, salvo para entrenamiento o evaluación a gran escala.
- Cabe en GPU de consumo: sí, con holgura en 8 GB en fp16 y en 4-6 GB con cuantización.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp/Ollama previa conversión a GGUF, y endpoints compatibles (el tag `endpoints_compatible` lo indica).
- Latencia y throughput estimados: no disponible; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen 3.5 2B SFT) | ~1,88 B | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint SFT sobre GSM8K, sin evaluación |
| Qwen 2.5 1.5B Instruct | ~1,5 B | 32k (según model card oficial) | Apache 2.0 (según versión) | Amplia | Base generalista con evaluación publicada |
| Qwen 2.5 3B Instruct | ~3 B | 32k (según model card oficial) | Apache 2.0 (según versión) | Amplia | Más capacidad, requiere algo más de VRAM |
| SmolLM2 1.7B Instruct | ~1,7 B | 8k (según model card oficial) | Apache 2.0 | Amplia | Alternativa pequeña con evaluación publicada |

La comparación es necesariamente desigual: los modelos de referencia tienen model cards completas y evaluaciones públicas, mientras que este checkpoint no. Para una decisión en producción, conviene partir de los modelos base oficiales y aplicar el ajuste propio.

## Limitaciones y advertencias

- La model card es la plantilla automática sin rellenar: no hay información sobre datos, sesgos, evaluación ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o inspeccionar el repo antes de cualquier despliegue.
- Idiomas no declarados: el identificador sugiere un condicionamiento de idioma ("su") que no está aclarado; el comportamiento multilingüe es incierto.
- Riesgo de alucinación: al ser un SFT sobre GSM8K, puede sobreajustarse al formato de problemas matemáticos y degradar su comportamiento en dominios generales.
- Sin benchmarks públicos: no hay evidencia de rendimiento frente al modelo base ni frente a alternativas.
- Contexto desconocido: no se puede planificar el uso con documentos largos sin verificar `config.json`.
- Repositorio sin tracción (0 descargas, 0 likes): no hay señales de validación por parte de la comunidad.
- El tag `arxiv:1910.09700` corresponde a la calculadora de impacto de ML citada en la plantilla, no a un paper del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r8
- Paper citado en la plantilla (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML: https://mlco2.github.io/impact
- Repositorio de TRL: https://github.com/huggingface/trl
- Documentación de transformers: https://huggingface.co/docs/transformers
