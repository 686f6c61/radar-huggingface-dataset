# Tiendat88/Qwen3-4B-VietNamese-Legal-Chat-mlx-8bit

## Resumen

Qwen3-4B-VietNamese-Legal-Chat-mlx-8bit es una cuantización en 8 bits del modelo luanngo/Qwen3-4B-VietNamese-Legal-Chat, un ajuste fino de Qwen3-4B orientado a conversación legal en vietnamita. La conversión la ha realizado el usuario Tiendat88 de forma comunitaria, no está afiliada a los autores originales y está pensada para ejecutarse en Mac con chip Apple mediante mlx-lm.

El modelo resuelve el problema de desplegar un asistente conversacional especializado en dominio legal vietnamita en hardware de consumo, reduciendo el tamaño de 8,04 GB del original a 4,27 GB con una deriva mínima respecto al modelo de referencia (perplejidad idéntica, 18,79, y un 96,7 % de acuerdo top-1 en 13.797 tokens de vietnamita del conjunto de test de FLEURS).

Es relevante ahora porque permite ejecutar localmente un modelo de 4B especializado en legal con cuantización MLX de 8 bits en equipos Apple Silicon, manteniendo licencia Apache 2.0 y soporte de vietnamita e inglés. La arquitectura subyacente es la de Qwen3 (transformer denso), aunque la model card no detalla parámetros activos ni contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, según modelo base) |
| Parametros totales | 4B (según nomenclatura del modelo base; no verificado en la ficha) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit MLX (existe también una variante 6-bit del mismo autor) |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8-bit) |

## Arquitectura y entrenamiento

El modelo es una cuantización de 8 bits en formato MLX del checkpoint luanngo/Qwen3-4B-VietNamese-Legal-Chat, que a su vez deriva de Qwen3-4B. La model card de esta conversión no describe la arquitectura interna, los datos de entrenamiento originales ni si hubo RLHF o DPO; esos detalles se remiten a la ficha del modelo base.

La innovación técnica de esta conversión es la cuantización MLX a 8 bits realizada con mlx-lm, que reduce el tamaño de 8,04 GB a 4,27 GB. Según las mediciones del autor sobre 13.797 tokens de vietnamita (frases del test de FLEURS), la perplejidad se mantiene en 18,79 (idéntica al original), la divergencia KL es de 0,0031 y el acuerdo top-1 es del 96,7 %. Además, se ha corregido la configuración original añadiendo `<|im_end|>` a `eos_token_id`, ya que el config del modelo base lo omitía y la generación no se detenía al terminar la respuesta.

## Capacidades

- Generación de texto conversacional en vietnamita e inglés, orientada a consultas legales.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Especialización de dominio: ajuste fino sobre Qwen3-4B para temática legal vietnamita.
- Ejecución local en Apple Silicon con mlx-lm.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente legal local en Mac: un abogado o estudiante puede ejecutar el modelo con `mlx_lm.chat` para consultas sobre normativa vietnamita sin enviar datos a la nube, gracias a la cuantización de 4,27 GB que cabe en memoria unificada de Apple Silicon.
- Prototipado de chatbots legales en vietnamita: integración vía `mlx_lm.load` y `generate` en scripts Python para validar respuestas conversacionales antes de pasar a producción.
- Investigación sobre cuantización: uso del modelo como caso de estudio de deriva de cuantización 8-bit frente al original, con métricas reproducibles (perplejidad, KL, acuerdo top-1) sobre FLEURS.
- Educación y formación jurídica: generación de explicaciones conversacionales en vietnamita para apoyar el estudio de conceptos legales, con la advertencia de que las respuestas requieren revisión humana.
- Evaluación comparativa de cuantizaciones: comparar la variante 8-bit (4,27 GB) con la 6-bit (3,27 GB) del mismo autor para elegir el equilibrio entre tamaño y fidelidad al original.
- Despliegue offline en entornos con restricciones de conectividad: al ejecutarse íntegramente en local con MLX, permite asistencia legal básica en escenarios sin acceso a internet.
- Análisis de textos legales en vietnamita dentro de pipelines de procesamiento de lenguaje natural, siempre que se validen las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización medidas sobre 13.797 tokens de vietnamita (FLEURS):

| Modelo | Tamaño | Perplejidad ↓ | KL ↓ | Acuerdo top-1 ↑ |
|---|---|---|---|---|
| Original | 8,04 GB | 18,79 | – | – |
| 8-bit (este modelo) | 4,27 GB | 18,79 | 0,0031 | 96,7 % |
| 6-bit | 3,27 GB | 19,08 | 0,0175 | 92,8 % |

Estas cifras miden la deriva respecto al original, no la calidad de las respuestas, y solo se han medido en vietnamita.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 4,3 GB en disco (pesos de 4,27 GB en 8 bits), por lo que se necesita al menos esa cantidad de memoria unificada más el margen para el contexto y el tokenizador.
- GPU recomendadas: orientado a Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no está pensado para GPU NVIDIA.
- Cabe en hardware de consumo: sí, en Macs con Apple Silicon equipados con al menos 8 GB de memoria unificada; con 16 GB o más el margen para contexto es amplio.
- Opciones de despliegue: mlx-lm (`mlx_lm.chat`) y la API Python de MLX (`mlx_lm.load`/`generate`). No está en formato GGUF, por lo que no es directamente compatible con llama.cpp u Ollama sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la generación del chip Apple Silicon y del contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MLX 8-bit) | 4B (base) | No disponible | Fidelidad frente al original: perplejidad 18,79, KL 0,0031, acuerdo 96,7 % | Apache 2.0 | Hugging Face, formato MLX |
| luanngo/Qwen3-4B-VietNamese-Legal-Chat (original) | 4B | No disponible | Referencia (8,04 GB) | Apache 2.0 | Hugging Face |
| Variante MLX 6-bit del mismo autor | 4B (base) | No disponible | Perplejidad 19,08, KL 0,0175, acuerdo 92,8 % | Apache 2.0 | Hugging Face, formato MLX |

## Limitaciones y advertencias

- Es una conversión comunitaria, no oficial; el autor original no está afiliado a esta cuantización.
- Los números de fidelidad de cuantización solo se han medido en vietnamita; el comportamiento en inglés no está evaluado.
- Riesgo de alucinación inherente a un modelo de 4B en dominio legal: las respuestas jurídicas deben revisarse por profesionales y no constituyen asesoramiento legal.
- La model card remite las limitaciones detalladas, sesgos y detalles de entrenamiento a la ficha del modelo base, que no se incluye en la información disponible.
- El modelo original tenía un `eos_token_id` incompleto que provocaba que la generación no se detuviera; esta conversión lo corrige, pero conviene verificar el comportamiento en otros formatos derivados.
- Contexto máximo no documentado: no se puede garantizar el comportamiento en conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero con las obligaciones habituales de atribución y aviso de licencia.
- Requiere Apple Silicon: no es ejecutable directamente en GPU NVIDIA ni mediante llama.cpp/Ollama sin reconversión.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/Qwen3-4B-VietNamese-Legal-Chat-mlx-8bit
- Modelo base: https://huggingface.co/luanngo/Qwen3-4B-VietNamese-Legal-Chat
- Variante 6-bit: https://huggingface.co/Tiendat88/Qwen3-4B-VietNamese-Legal-Chat-mlx-6bit
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
