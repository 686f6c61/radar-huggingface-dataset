# richardyoung/gemma-4-31B-it-MPOA-heretic-GGUF

## Resumen

`richardyoung/gemma-4-31B-it-MPOA-heretic-GGUF` es una cuantización en formato GGUF de un modelo derivado de la familia Gemma 4 de Google, concretamente una variante de 31B parámetros ajustada por el usuario richardyoung bajo la denominación MPOA-heretic. El modelo base es `richardyoung/gemma-4-31B-it-MPOA-heretic`, un checkpoint instruction-tuned que ha sido modificado mediante técnicas de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) para reducir los mecanismos de censura y negativa del modelo original. El resultado es un modelo orientado a investigación sobre alineación y comportamiento de modelos, con capacidad de generar contenido que el modelo base rechazaría.

La relevancia de esta ficha radica en que documenta una cuantización GGUF lista para su uso con llama.cpp, Ollama y otros runtimes locales, lo que permite ejecutar un modelo de ~30.700 millones de parámetros en hardware de consumo o en servidores con GPU única. El repositorio ocupa 98,4 GB, lo que indica que incluye múltiples niveles de cuantización (probablemente desde Q2 hasta Q8_0 y posiblemente F16). El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

El modelo está etiquetado únicamente para inglés (`en`), con licencia Apache 2.0 declarada en los metadatos del Hub, y se distribuye como pesos GGUF para inferencia local. No se dispone de información detallada sobre la arquitectura interna, el dataset de entrenamiento ni los resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Gemma 4, transformer decoder-only presumiblemente) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (múltiples niveles, repo de 98,4 GB; niveles concretos no disponibles) |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

No se ha proporcionado información detallada sobre la arquitectura interna del modelo en la información disponible. Por la nomenclatura (`gemma-4-31B-it`), se trata presumiblemente de un transformer decoder-only de la familia Gemma 4 de Google en su variante instruction-tuned de 31B parámetros, aunque no se confirma el tipo exacto de atención, la presencia de capas MoE ni innovaciones como atención lineal o decodificación especulativa.

El modelo ha sido sometido a un proceso de "abliteration" (etiquetas `abliterated`, `uncensored`, `heretic`) que consiste en identificar y eliminar las direcciones de activación asociadas con el rechazo de peticiones, de modo que el modelo deja de negarse a generar contenido que el checkpoint original bloquearía. La etiqueta `MPOA` no se explica en la información disponible. El repositorio referencia el paper `arxiv:2611.17846`, presumiblemente relacionado con la metodología de abliteración aplicada, pero no se dispone de su contenido. No hay datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO adicional tras la modificación.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones heredadas del modelo base instruction-tuned.
- Capacidad de generar contenido sin las restricciones de rechazo típicas del modelo original (comportamiento "uncensored").
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Soporte de cuantización mediante `imatrix` (importancia matrix) para preservar calidad en niveles bajos de GGUF.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.
- Multilingüe: limitado a inglés según los metadatos.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo cambia el comportamiento de un LLM al eliminar direcciones de rechazo, comparando respuestas frente al checkpoint original de Gemma 4 31B-it.
- Evaluación de técnicas de abliteración: útil para reproducir y medir el impacto de métodos como MPOA o abliteración estándar sobre benchmarks de utilidad y seguridad.
- Red teaming y pruebas de robustez: sirve como modelo "sin censura" para generar casos adversarios y evaluar filtros de contenido en pipelines propios.
- Inferencia local en GPU única: al estar en GGUF, puede desplegarse con llama.cpp u Ollama en una RTX 4090 (24 GB) usando cuantizaciones Q4/Q5, o en A100/H100 con cuantizaciones mayores.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido sensible donde el modelo base aplicaría rechazos, en entornos de investigación controlados.
- Benchmarking de cuantizaciones: el repositorio con 98,4 GB y múltiples niveles GGUF permite comparar calidad frente a tamaño entre Q2, Q4, Q8 y F16.
- Fine-tuning posterior: al ser Apache 2.0, puede servir como base para ajustes específicos en inglés en dominios donde se requiera baja tasa de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (30,7B parámetros):
  - Q4_K_M: ~18-20 GB de VRAM.
  - Q5_K_M: ~22-24 GB.
  - Q8_0: ~33-35 GB.
  - F16: ~62 GB.
- GPU recomendadas:
  - Consumer: RTX 4090 (24 GB) para Q4/Q5; RTX 3090 (24 GB) similar.
  - Profesional: A100 40/80 GB, H100 80 GB para Q8/F16.
  - Multi-GPU: 2× RTX 4090 para Q8.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4 y Q5 en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF (koboldcpp, LM Studio); no se menciona vLLM ni TGI (no soportan GGUF de forma nativa).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/gemma-4-31B-it-MPOA-heretic-GGUF | ~30,7B | no disponible | Apache 2.0 | GGUF | Abliterado, solo inglés, gated |
| Gemma 4 31B-it (original de Google) | ~31B | no disponible | Gemma Terms | safetensors/GGUF | Modelo base con alineación estándar |
| Modelos abliterados de la comunidad (p. ej. variantes Llama 3 70B abliterated) | 70B | 8k-128k | Llama license | GGUF | Mayor tamaño, requiere más VRAM |
| Mistral 7B abliterated | 7B | 32k | Apache 2.0 | GGUF | Mucho menor, cabe en 8 GB |

La comparativa se basa únicamente en la categoría (modelos abliterados/uncensored en GGUF); no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- La abliteración puede degradar capacidades de razonamiento, seguir instrucciones y coherencia frente al modelo original; no hay benchmarks que cuantifiquen esta pérdida.
- Riesgo elevado de generar contenido dañino, ilegal o sensible al haberse eliminado los mecanismos de rechazo; no debe desplegarse en producción orientada a usuarios sin filtros adicionales.
- Sesgos heredados del modelo base de Google, no mitigados por la modificación.
- Solo inglés: no se garantiza calidad en castellano ni otros idiomas.
- Licencia Apache 2.0 declarada, pero al derivar de Gemma 4 conviene verificar la compatibilidad con los términos originales de Google antes de uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su distribución automatizada.
- Repositorio de 98,4 GB: descarga pesada y almacenamiento considerable.
- No hay información sobre longitud de contexto efectiva ni sobre el impacto de las cuantizaciones bajas en la calidad.
- El tag `research` sugiere que el autor lo publica con fines de investigación, no como modelo listo para producción.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/richardyoung/gemma-4-31B-it-MPOA-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/gemma-4-31B-it-MPOA-heretic
- Paper referenciado (arxiv:2611.17846): https://arxiv.org/abs/2611.17846
