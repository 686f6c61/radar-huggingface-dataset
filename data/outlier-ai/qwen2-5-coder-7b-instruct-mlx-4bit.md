# Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit

## Resumen

Qwen2.5-Coder-7B-Instruct-MLX-4bit es una conversion a formato MLX 4-bit del modelo Qwen2.5-Coder-7B-Instruct de Alibaba Qwen, publicada por Outlier-Ai. El modelo original es un transformer decoder-only de 7.000 millones de parametros especializado en generacion, completado y razonamiento sobre codigo, ademas de instrucciones conversacionales y uso de herramientas (tool calling). Esta version cuantizada reduce el peso en disco y memoria para ejecutarse en Apple Silicon mediante el framework MLX.

El repositorio no entrena ni modifica los pesos: solo cambia el formato en disco (safetensors con cuantizacion MLX de 4 bits, grupo de tamano 64 y simetria) y empaqueta el tokenizador y la plantilla de chat. Mantiene la licencia Apache 2.0 del modelo base. Con 731 descargas y un tamano de repositorio de 4,3 GB, es una opcion practica para desarrolladores que quieren un asistente de codigo local y sin dependencia de la nube en Macs con chips M1 a M4.

Su relevancia actual radica en que permite ejecutar un modelo de codigo de 7B con buena calidad en portatiles Apple, lo que facilita flujos de trabajo privados (codigo propietario que no debe salir de la maquina), integracion con herramientas de desarrollo y prototipado offline con tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7B (segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 4-bit, grupo de tamano 64, simetrico |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 4-bit), shards, config.json, tokenizer, chat_template.jinja |

## Arquitectura y entrenamiento

No se dispone de detalles propios de entrenamiento en la informacion proporcionada. El repositorio es una conversion de formato del modelo base Qwen/Qwen2.5-Coder-7B-Instruct, por lo que la arquitectura, los datos de entrenamiento, el corpus, el numero de tokens y las fases de alineacion (si las hubo) corresponden a la model card del modelo original de Alibaba Qwen, que no se incluye en los datos facilitados.

La unica innovacion tecnica documentada en esta ficha es la cuantizacion MLX 4-bit con grupo de 64 y simetria, orientada a Apple Silicon (Metal). El paquete es compatible con mlx-lm 0.31.x y se carga directamente mediante `mlx_lm.load`. No se documentan tecnicas como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion y completado de codigo en multiples lenguajes (el modelo base esta especializado en codigo).
- Conversacion instruccional (instruct) y respuesta a instrucciones en lenguaje natural.
- Tool calling / function calling, indicado por los tags `tool-use` y `function-calling`.
- Generacion de SQL, refactorizacion y depuracion de codigo, segun los ejemplos del widget de la model card.
- Multilingue en 15 idiomas (en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl).
- Ejecucion local y offline en Apple Silicon, sin conexion a la nube.
- Compatibilidad con pipelines de text-generation mediante mlx-lm.

## Casos de uso

- Asistente de codigo local en un MacBook: el modelo se ejecuta con mlx-lm directamente desde el repositorio, permitiendo completar funciones y explicar codigo sin enviar el codigo a un servicio externo.
- Repositorios privados: como el modelo corre en local y sin nube, es adecuado para empresas que necesitan analizar o generar codigo que no puede salir de la maquina.
- Generacion de consultas SQL: el widget incluye un ejemplo de consulta SQL para top 10 de usuarios por valor de compra en 90 dias, util para herramientas de BI asistidas.
- Refactorizacion y depuracion: el modelo puede recibir un fragmento de codigo y devolver una version refactorizada con un bug marcado, segun el ejemplo de la model card.
- Integracion en editores y linters locales: al soportar tool calling, puede integrarse en extensiones de editor que llamen a funciones del entorno (leer archivos, ejecutar tests) bajo un bucle de agente.
- Prototipado de agentes de codigo: combinando tool calling con ejecucion local, sirve para probar flujos multi-paso en portatiles sin depender de API remotas.
- Tareas multilingues complementarias: al soportar 15 idiomas, puede usarse para documentar codigo o explicar errores en espanol, frances, aleman, etc.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los tags incluyen `humaneval`, pero la model card no aporta cifras. Los numeros que menciona el autor son de "internal experiments, not our release tests" y no se detallan en el texto facilitado.

## Requisitos de hardware

- VRAM/memoria unificada: no disponible de forma oficial; el repo ocupa 4,3 GB en disco, por lo que el modelo en memoria de 4 bits se situa en ese orden de magnitud.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4), segun los tags y la orientacion del repo a Metal/MLX.
- Cabe en GPU de consumidor: si, en Mac con Apple Silicon; no hay informacion sobre GPUs NVIDIA en esta conversion.
- Opciones de despliegue: mlx-lm 0.31.x (comando `python -m mlx_lm.generate` o la API de Python `mlx_lm.load`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit | 7B | no disponible | MLX 4-bit safetensors | Apache 2.0 | Hugging Face, 731 descargas |
| Outlier-Ai/Qwen2.5-Coder-14B-Instruct-MLX-4bit | 14B | no disponible | MLX 4-bit safetensors | Apache 2.0 | Hugging Face, 816 descargas |
| Outlier-Ai/Qwen2.5-Coder-32B-Instruct-MLX-4bit | 32B | no disponible | MLX 4-bit safetensors | Apache 2.0 | Hugging Face, 650 descargas |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible | safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion facilitada.

## Limitaciones y advertencias

- Es una cuantizacion 4-bit: puede perder precision respecto al modelo base de 7B en tareas de razonamiento o generacion de codigo complejo; no se documentan metricas de degradacion.
- La model card indica que el contenido de la conversion no se envia en la app Outlier y que ciertas cifras provienen de experimentos internos, no de tests de release.
- Riesgo de alucinacion de APIs, librerias o sintaxis, comun en modelos de codigo; conviene validar el codigo generado con tests.
- La longitud de contexto no esta especificada en la informacion disponible, lo que limita el dimensionado de ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero la model card remite al modelo base para el texto canonico y posibles restricciones adicionales.
- Solo se documenta despliegue via mlx-lm; la compatibilidad con herramientas como llama.cpp, vLLM u Ollama no esta confirmada.
- La cuantizacion esta orientada a Apple Silicon; en otras plataformas no hay soporte documentado en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- App Outlier: https://outlier.host/
- Datos/benchmarks de Outlier: https://outlier.host/data/
- Conversiones relacionadas:
  - https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-14B-Instruct-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-32B-Instruct-MLX-4bit
  - https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
