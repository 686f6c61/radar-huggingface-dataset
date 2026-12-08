# Outlier-Ai/Phi-4-mini-instruct-MLX-4bit

## Resumen

Phi-4-mini-instruct (MLX 4-bit) es una conversión cuantizada a 4 bits del modelo microsoft/Phi-4-mini-instruct, publicada por Outlier-Ai para su ejecución local en chips de Apple Silicon mediante el framework MLX. Se trata de un modelo de lenguaje de tipo transformer denso con 3.836.021.760 parámetros (aproximadamente 3,8 mil millones), diseñado para tareas de generación de texto, conversación y uso de herramientas (function calling) en entornos de borde.

El modelo original lo desarrolla Microsoft y esta conversión mantiene la licencia MIT del modelo base, lo que permite uso comercial sin restricciones adicionales. La cuantización a 4 bits reduce el peso del repositorio a 2,2 GB, lo que lo hace viable en equipos Mac con memoria unificada modesta (MacBook Air, Mac mini, MacBook Pro de gama base).

Su relevancia actual radica en la combinación de tamano reducido, soporte multilingüe (ingles, aleman, frances, español, italiano, portugues, neerlandes y polaco) y capacidad de function calling, todo ejecutable sin conexión ni claves de API. Es una opción practica para prototipos de agentes locales, asistentes privados y pipelines de inferencia en macOS donde la latencia y la privacidad son críticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3/Phi-4, tipo decoder-only) |
| Parametros totales | 3.836.021.760 (aprox. 3,8 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (MLX), pesos en safetensors |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repositorio | 2,2 GB |
| Modelo base | microsoft/Phi-4-mini-instruct |
| Cuantizado por | Outlier-Ai |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso, herencia de la familia Phi-3/Phi-4 de Microsoft, con 3,8 mil millones de parametros. La model card de esta conversión no detalla la composición del dataset de entrenamiento ni el numero de tokens utilizados; esa informacion corresponde al modelo base de Microsoft y no se incluye en la informacion disponible. Tampoco se documentan en esta ficha detalles sobre RLHF, DPO u otras fases de alineacion.

La innovacion tecnica de esta publicacion es la cuantizacion a 4 bits realizada con el framework MLX de Apple, que aprovecha la memoria unificada y la GPU integrada de los chips de la serie M (M1, M2, M3, M4) mediante Metal. El resultado es un modelo de 2,2 GB que puede cargarse y ejecutarse con la libreria mlx-lm sin necesidad de GPU dedicada ni servicios en la nube.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct/chat.
- Razonamiento basico y respuesta a preguntas generales.
- Soporte de function calling / tool use (etiquetado explicitamente en el modelo).
- Capacidades multilingües en ocho idiomas: ingles, aleman, frances, español, italiano, portugues, neerlandes y polaco.
- Ejecucion local y offline en Apple Silicon (sin claves de API ni conexion).
- Inferencia en el dispositivo (on-device) orientada a privacidad.
- Integracion con la app Outlier para macOS como cliente de inferencia MLX.

## Casos de uso

- Asistente local de escritorio en macOS: el modelo se carga con mlx-lm y responde conversaciones multi-turno en local, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Automatizacion de tareas con function calling: al soportar tool use, puede integrarse en agentes locales que invoquen scripts o APIs internas (por ejemplo, consultas a una base de datos local o control de ficheros) sin depender de servicios externos.
- Prototipado rapido de aplicaciones de IA en MacBook Air o Mac mini: con 2,2 GB de pesos, cabe en equipos de gama base y permite iterar en desarrollo sin coste de API.
- Asistencia de redaccion y resumen multilingüe: util para resumir documentos o redactar correos en español, frances, aleman o portugues dentro de flujos de trabajo ofimaticos.
- Chatbot de soporte en intranet: desplegado como servicio local, gestiona consultas frecuentes en varios idiomas sin exponer datos de clientes a terceros.
- Educacion y experimentacion: modelo ligero para docencia e investigacion sobre cuantizacion, inferencia en el borde y tecnicas de MLX en Apple Silicon.
- Clasificacion y extraccion de informacion en pipelines locales: procesamiento de texto por lotes en el propio equipo para tareas de etiquetado o extraccion de entidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras mencionadas en su texto provienen de experimentos internos y no de pruebas de release, pero no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparables.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 2,2 GB en 4 bits; con overhead de ejecucion (KV cache, buffers de MLX) se recomienda al menos 4-6 GB de memoria unificada libre.
- GPU compatibles: chips de Apple Silicon de la serie M (M1, M2, M3, M4) con GPU integrada y Metal; no requiere GPU dedicada NVIDIA o AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con chip M1 o superior; los modelos con 8 GB de memoria unificada pueden ejecutarlo, aunque con margen limitado para contextos largos.
- Opciones de despliegue: mlx-lm (libreria oficial), la app Outlier para macOS (instalable via `brew install --cask outlier-host/tap/outlier`) y cualquier runtime compatible con MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/plataforma |
|---|---|---|---|---|
| Phi-4-mini-instruct MLX 4-bit (este) | 3,8 B | no disponible | MIT | MLX safetensors (Apple Silicon) |
| microsoft/Phi-4-mini-instruct (original) | 3,8 B | no disponible | MIT | safetensors (FP16/BF16) |
| Outlier-Nano-4B MLX 4-bit | 4 B (aprox.) | no disponible | no disponible | MLX safetensors (Apple Silicon) |
| Qwen2.5-Coder-7B MLX 4-bit | 7 B | no disponible | no disponible | MLX safetensors (Apple Silicon) |

La comparativa se limita a datos de tamano, licencia y plataforma; no hay datos de rendimiento publicados en la informacion disponible para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad de las respuestas frente al modelo original en precision completa; no se documentan metricas de esa perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, especialmente en tareas de razonamiento complejo o conocimiento factual actualizado.
- La longitud de contexto no se especifica en la informacion disponible; conviene verificar la model card del modelo base antes de usarlo con documentos largos.
- Sesgos conocidos: no se documentan en la informacion proporcionada; deben asumirse los del modelo base de Microsoft.
- Restricciones de licencia: licencia MIT, permite uso comercial, pero conviene revisar los terminos del modelo base para confirmar condiciones adicionales.
- Solo funciona en plataformas Apple Silicon con MLX; no es portable a CUDA, ROCm ni CPU x86 sin reconversion.
- La model card indica que esta conversion no se distribuye en la app Outlier y que las cifras citadas provienen de experimentos internos, no de pruebas de release.
- El autor es un tercero (Outlier-Ai) y no Microsoft; la calidad de la cuantizacion no esta avalada por el desarrollador original.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Phi-4-mini-instruct-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- App Outlier: https://outlier.host/
- Conversiones relacionadas:
  - https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
