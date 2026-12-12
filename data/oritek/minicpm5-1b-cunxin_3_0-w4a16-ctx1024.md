# oritek/MiniCPM5-1B-Cunxin_3_0-W4A16-CTX1024

## Resumen

MiniCPM5-1B-Cunxin_3_0-W4A16-CTX1024 es una conversión cuantizada del modelo base openbmb/MiniCPM5-1B, publicada por el usuario oritek. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: el MiniCPM5-1B original ha sido convertido mediante la herramienta Cunxin 3.0 a un formato "OfflineModel" y cuantizado con un esquema W4A16 (pesos de 4 bits, activaciones de 16 bits), con una longitud de contexto fijada en 1024 tokens.

El interés de esta ficha es acotado y muy específico: este repositorio no está pensado para inferencia convencional en GPU con PyTorch, vLLM o llama.cpp, sino para ejecutarse en plataformas de chips soportadas por la toolchain Cunxin 3.0 a través de un binario `openai_server` que expone una API compatible con OpenAI. Es, por tanto, material de interés para desarrolladores que integren modelos en hardware embebido o aceleradores NPU concretos.

Dado que la model card no documenta la arquitectura interna, el dataset de entrenamiento ni resultados de benchmarks, esta ficha se limita a describir el artefacto de cuantización y remite al modelo base para las características del modelo original. Cualquier dato no presente en la información disponible se marca explícitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de openbmb/MiniCPM5-1B; no documentada en esta ficha) |
| Parametros totales | no disponible (el nombre indica 1B para el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (fijada en la conversión) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | OfflineModel generado por la toolchain Cunxin 3.0 (no safetensors ni GGUF estándar) |
| Modelo base | openbmb/MiniCPM5-1B |
| Herramienta de conversión | Cunxin 3.0 (`omg`) |
| Frameworks declarados | PyTorch |
| Tarea | text-generation |
| Tamaño del repositorio | 1,6 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base MiniCPM5-1B en la documentación proporcionada: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni el número exacto de capas, dimensiones ocultas o cabezas de atención. El nombre del repositorio sugiere un tamaño de aproximadamente 1000 millones de parámetros, pero este dato no está confirmado en la model card.

Respecto al entrenamiento, esta publicación no aporta ningún detalle sobre el corpus utilizado, el número de tokens, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La única información técnica relevante es el proceso de posentrenamiento aplicado por el autor: conversión del checkpoint original mediante la herramienta `omg` de Cunxin 3.0, cuantización W4A16 y fijación del contexto a 1024 tokens. El repositorio incluye además ramas de release por versión de driver, lo que indica que el artefacto está acoplado a versiones concretas del runtime del chip.

## Capacidades

- Generación de texto en chino e inglés, según los idiomas declarados en la model card.
- Servicio de inferencia mediante `openai_server` en dos modos: modo prompt (una pregunta, una respuesta) y modo servidor HTTP compatible con el protocolo OpenAI chat-completion.
- Integración con clientes de terceros compatibles con OpenAI, como ChatBox, según recomienda el autor.
- Ejecución en plataformas de chips soportadas por Cunxin 3.0 (NPU y aceleradores equivalentes).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en esta model card.

## Casos de uso

- Despliegue en hardware embebido con NPU: el artefacto está diseñado para ejecutarse mediante `openai_server` en las plataformas de chip soportadas por Cunxin 3.0, lo que permite llevar un modelo de ~1B parámetros a dispositivos con recursos limitados sin depender de una GPU dedicada.
- Asistente conversacional local de baja latencia: con un contexto de 1024 tokens y cuantización W4A16, es adecuado para turnos cortos de pregunta-respuesta en dispositivos de borde, como paneles de control o terminales industriales.
- Integración en aplicaciones de escritorio mediante API compatible con OpenAI: el modo servidor permite conectar clientes existentes (por ejemplo, ChatBox) apuntando al endpoint del dispositivo, sin reescribir la capa de integración.
- Pruebas de concepto de IA generativa en chino e inglés sobre silicio específico: útil para equipos que evalúan la viabilidad de la toolchain Cunxin 3.0 antes de comprometerse con un despliegue mayor.
- Sustitución de servicios en la nube en entornos con requisitos de privacidad: al ejecutarse en local sobre el chip de destino, los datos no salen del dispositivo, lo que encaja en escenarios con datos sensibles y conectividad limitada.
- Automatización de tareas de texto breve en pipelines internos: clasificación, resumen de una frase o generación de respuestas plantilla donde el límite de 1024 tokens es suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplicable en el sentido convencional; el modelo se ejecuta sobre plataformas de chip soportadas por Cunxin 3.0, no sobre GPU genérica.
- GPU recomendadas: no disponible; la model card no menciona despliegue en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el formato OfflineModel no es un checkpoint estándar de PyTorch ni GGUF, por lo que no se puede cargar directamente en llama.cpp, Ollama o vLLM sin reconversión.
- Opciones de despliegue documentadas: binario `openai_server` en modo prompt o modo servidor HTTP (puerto configurable, por ejemplo 8000).
- Herramienta de conversión: `omg` de Cunxin 3.0, con parámetros `--model`, `--hf_config`, `--tokenizer`, `--config` y `--target`.
- Latencia y throughput: no disponibles.
- Tamaño del artefacto: 1,6 GB en el repositorio, coherente con una cuantización de 4 bits sobre un modelo de ~1B parámetros más metadatos de la toolchain.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| oritek/MiniCPM5-1B-Cunxin_3_0-W4A16-CTX1024 | ~1B (no confirmado) | 1024 | W4A16 | Apache 2.0 | OfflineModel Cunxin 3.0, `openai_server` |
| openbmb/MiniCPM5-1B (modelo base) | ~1B (no confirmado) | no disponible | Full precision (por defecto) | Apache 2.0 | safetensors, PyTorch |
| Alternativas de ~1B en formato GGUF (por ejemplo, variantes Llama o Qwen de tamaño similar) | ~1B | variable, habitualmente 4K-32K | Q4_K_M, Q5_K_M, etc. | variable | GGUF, llama.cpp, Ollama |

La comparación con alternativas de la misma categoría (modelos de ~1B parámetros para despliegue en borde) es limitada porque este artefacto no compite en el mismo eje: su valor no está en el rendimiento bruto del modelo, sino en la compatibilidad con la toolchain Cunxin 3.0 y con chips específicos. Para inferencia en GPU de consumo, el modelo base en formato estándar o una cuantización GGUF serían opciones más directas.

## Limitaciones y advertencias

- Contexto muy reducido: 1024 tokens limita drásticamente el tamaño de los documentos, historiales de conversación y prompts que se pueden procesar; no es apto para tareas de contexto largo.
- Formato propietario: el OfflineModel no es un checkpoint estándar, por lo que no se puede usar con vLLM, TGI, llama.cpp u Ollama sin pasar por la toolchain Cunxin 3.0.
- Acoplamiento a versión de driver: la model card advierte de que, si el driver no es la última versión, debe descargarse la rama de release correspondiente en lugar del artefacto de la rama por defecto; usar una combinación incorrecta puede provocar fallos en tiempo de ejecución.
- Idiomas limitados a chino e inglés; no se declara soporte de castellano ni de otras lenguas.
- Sin datos de benchmarks ni evaluación de calidad: no hay evidencia publicada sobre MMLU, HumanEval, GSM8K ni métricas equivalentes para este artefacto.
- Riesgo de alucinación y sesgos: no evaluado en la documentación disponible; aplican los riesgos habituales de un modelo de ~1B parámetros, con mayor propensión a errores factuales que modelos de mayor tamaño.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la toolchain Cunxin 3.0 y del runtime del chip, que son productos separados y pueden tener sus propias restricciones.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la validación comunitaria y el soporte disponible.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oritek/MiniCPM5-1B-Cunxin_3_0-W4A16-CTX1024
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Documentación de la toolchain NPU (`npu_toolchain_doc`): referenciada en la model card, sin URL pública disponible en la información proporcionada.
- Descarga vía ModelScope: `modelscope download 'oritek/MiniCPM5-1B-Cunxin_3_0-W4A16-CTX1024'`
