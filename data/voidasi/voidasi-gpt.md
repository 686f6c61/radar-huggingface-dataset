# VOIDASI/voidasi-gpt

## Resumen

VOIDASI GPT Tiny (Facets and Transformers) es un checkpoint de un transformer decoder entrenado desde cero por VOIDASI, con 0,9 millones de parámetros y un entrenamiento de 150 pasos en CPU. Se publica como prueba de concepto de la canalización completa del proyecto: tokenizador de bytes, arquitectura RoPE/RMSNorm/SwiGLU, entrenamiento, evaluación, servidor compatible con OpenAI y exportación a Transformers. El repositorio incluye pesos nativos en PyTorch, configuración, código del modelo y del tokenizador, y una carpeta `transformers/` cargable con `AutoModelForCausalLM`.

El modelo no es un asistente conversacional útil ni el modelo de producción del proyecto: la propia model card aclara que el build completo de 8B-20B con QLoRA se ejecuta en flujos de trabajo internos y que aquí no se publican pesos de producción. La relevancia de este repositorio es metodológica: documenta un pipeline reproducible de extremo a extremo con verificación de paridad de logits entre la implementación nativa y la exportación a Transformers, además de un servidor local sin dependencia de proveedores externos.

La licencia es GPL-3.0, lo que condiciona su uso en productos propietarios. El contexto, los idiomas soportados y los formatos de cuantización no están especificados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con RoPE, RMSNorm y SwiGLU |
| Parametros totales | 0,9 M (configuracion tiny) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`) y exportacion a Transformers en `transformers/` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de tipo GPT con normalización RMSNorm, codificación posicional rotatoria (RoPE) y capas feed-forward con activación SwiGLU. El tokenizador es de bytes (`tokenizer.json`), lo que evita un vocabulario BPE entrenado y permite codificar cualquier secuencia de bytes, aunque con secuencias más largas que un tokenizador subword convencional.

El entrenamiento se realizó en CPU durante 150 pasos sobre un corpus compuesto por documentación del propio repositorio, un currículo de coherencia y conversaciones semilla revisadas que cubren MNIST, NIST, ingeniería de transformers y autosuficiencia. La model card indica que no se usaron datos privados de usuarios, credenciales ni salidas de modelos cerrados, y que no se empleó salida de la API de OpenAI como datos de entrenamiento. No se especifica el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La evaluación registrada en `eval.json` incluye recuento de parámetros, recuento de tokens, perplejidad, generación determinista, recarga del checkpoint y paridad de logits entre la implementación nativa y la exportación a Transformers. La propia model card advierte que una perplejidad baja en un modelo tiny demuestra que la canalización funciona, no la calidad conversacional.

## Capacidades

- Generación de texto autoregresiva con tokenizador de bytes.
- Exportación estándar a Transformers mediante `AutoModelForCausalLM` y `AutoTokenizer` con `trust_remote_code=True`.
- Servidor local compatible con la API de OpenAI (`serve.py`) sin clave de proveedor.
- Carga y recarga determinista del checkpoint verificada en evaluación.
- Paridad de logits verificada entre la implementación nativa y la de Transformers.
- La model card enumera 18 "facets" de capacidad del proyecto (chat, investigación, código, visión, generación de imágenes, voz, operaciones de bot, proteínas, cuántica, predicción, visuales en movimiento, continuidad, seguridad, dígitos MNIST/NIST, metrología NIST, ingeniería de transformers, autosuficiencia y operaciones de release), pero se refieren al sistema VOIDASI en su conjunto, no a capacidades demostradas por este checkpoint de 0,9 M de parámetros.
- No hay evidencia en la información disponible de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en este checkpoint.

## Casos de uso

- Verificación de canalizaciones de entrenamiento desde cero: el repositorio sirve para validar que un pipeline completo (tokenizador, modelo, entrenamiento, evaluación, exportación y servidor) funciona de extremo a extremo antes de escalar a modelos mayores.
- Pruebas de paridad numérica entre implementaciones: la comprobación de paridad de logits entre la versión nativa y la exportación a Transformers es un caso de uso directo para equipos que necesitan garantizar que una reimplementación produce las mismas salidas.
- Desarrollo de servidores locales compatibles con OpenAI: `serve.py` expone un endpoint local sin clave de proveedor, útil como banco de pruebas para clientes que consumen la API de OpenAI antes de conectar un modelo mayor.
- Integración continua de modelos: el checkpoint es lo bastante pequeño para ejecutarse en CPU en pruebas de CI que verifiquen carga, generación determinista y recarga de pesos.
- Referencia didáctica de arquitectura: al incluir `model.py` con RoPE, RMSNorm y SwiGLU en un modelo de 0,9 M de parámetros, sirve como material de estudio de una implementación completa de transformer decoder.
- Banco de pruebas de cuantización y despliegue: por su tamaño reducido, es adecuado para probar herramientas de inferencia (llama.cpp, servidores locales) antes de aplicarlas a modelos de mayor escala.
- Validación de tokenizadores de bytes: permite comprobar el comportamiento de un tokenizador byte-level en tareas de codificación y decodificación sin el coste de un modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluación documentada se limita a perplejidad, generación determinista, recarga de checkpoint y paridad de logits nativa frente a Transformers, sin valores numéricos concretos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado que el modelo tiene 0,9 M de parámetros; los pesos en float32 ocupan aproximadamente 3,6 MB.
- GPU recomendadas: no se requiere GPU; el entrenamiento documentado se realizó en CPU.
- Cabe en cualquier GPU consumer, incluida una RTX 4090, y también en CPU sin aceleración.
- Opciones de despliegue: servidor propio `serve.py` compatible con OpenAI y carga mediante `AutoModelForCausalLM` de Transformers con `trust_remote_code=True`. No hay información sobre soporte de vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VOIDASI GPT Tiny | 0,9 M | no disponible | GPL-3.0 | Pesos publicados en Hugging Face |
| VOIDASI GPT 0.6B preview | 0,6 B (fine-tune LoRA de Qwen3-0.6B) | no disponible | Apache-2.0 (base) | Pesos fusionados en bfloat16 y adaptador en Hugging Face |
| Qwen3-0.6B | 0,6 B | no disponible en esta ficha | Apache-2.0 | Público en Hugging Face |

La comparación relevante es interna al proyecto: el checkpoint tiny sirve como comprobación de la canalización, mientras que el preview de 0,6 B es un fine-tune LoRA sobre Qwen3-0.6B con pesos fusionados en bfloat16. No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo tiene 0,9 M de parámetros y 150 pasos de entrenamiento en CPU: no produce respuestas conversacionales de calidad y su perplejidad solo valida la canalización.
- La model card indica explícitamente que no es el modelo de producción y que no se publican pesos de producción en este repositorio.
- La licencia GPL-3.0 impone obligaciones de copyleft que pueden impedir su integración en productos propietarios sin liberar el código derivado.
- Riesgo de alucinación alto y esperable en un modelo de este tamaño; no debe usarse en producción para generación de contenido factual.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto.
- La model card incluye advertencias del autor: el modelo no es sintiente, consciente ni AGI, no es un dispositivo médico y no constituye una medición física; el "God-Code Vortex" es geometría simbólica, no física.
- Los dígitos MNIST y NIST se usan solo como referencias de evaluación; el modelo no identifica escritores ni rostros, y una foto no es una medición.
- La autosuficiencia declarada se refiere a inferencia y entrenamiento locales, no a capacidad de frontera ni a conocimiento offline ilimitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VOIDASI/voidasi-gpt
- Preview de 0,6 B: https://huggingface.co/VOIDASI/voidasi-gpt-0.6b
- Demo de chat: https://huggingface.co/spaces/VOIDASI/voidasi-gpt
- VOIDASI BOT: https://huggingface.co/spaces/VOIDASI/voidasi-bot
- Mapa del sistema: https://huggingface.co/spaces/VOIDASI/voidasi-system
- Código fuente: https://github.com/jvoidial/void-ai-apk
- Receta Astra: https://github.com/jvoidial/void-ai-apk/blob/main/.github/workflows/build-astra.yml
- Build de GPT: https://github.com/jvoidial/void-ai-apk/blob/main/.github/workflows/build-voidai-gpt.yml
- Documentación de facets: https://github.com/jvoidial/void-ai-apk/blob/main/docs/FACETS.md
