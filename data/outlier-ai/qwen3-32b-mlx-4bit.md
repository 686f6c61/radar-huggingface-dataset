# Outlier-Ai/Qwen3-32B-MLX-4bit

## Resumen

Qwen3-32B-MLX-4bit es una conversión cuantizada a 4 bits del modelo Qwen/Qwen3-32B, publicada por Outlier-Ai para su ejecución local en Apple Silicon mediante el framework MLX. No se trata de un modelo entrenado desde cero, sino de una redistribución del checkpoint original de Alibaba Qwen adaptada al formato y a las rutinas de cuantización de mlx-lm, lo que permite cargarlo con la librería MLX en macOS sobre chips de la familia M (M1, M2, M3, M4).

El modelo base Qwen3-32B es un transformer denso de 32.762.123.264 parámetros (aproximadamente 32,8 mil millones) orientado a generación de texto, razonamiento y uso de herramientas, con soporte de modo de razonamiento (etiquetas think) y function calling. La conversión conserva la licencia Apache 2.0 del original y los 15 idiomas declarados en la model card.

Su relevancia práctica es que reduce el peso del repositorio a 18,4 GB, lo que permite ejecutar un modelo de 32B en equipos Apple con memoria unificada suficiente, sin depender de la nube ni de claves de API. Es una opción para desarrolladores que necesitan inferencia privada y offline en hardware de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-32B), pesos en formato MLX |
| Parametros totales | 32.762.123.264 (32,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (unica variante publicada en este repo) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3-32B: un transformer denso de aproximadamente 32,8B parametros. Esta publicacion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF, DPO u otras) del modelo original; esos datos deben consultarse en la model card de Qwen/Qwen3-32B.

La innovacion tecnica de esta ficha es la cuantizacion a 4 bits realizada con las herramientas de MLX y empaquetada en safetensors para su carga con mlx-lm. La model card no detalla el esquema exacto de cuantizacion (por ejemplo, tamano de grupo o calibracion), por lo que ese dato no esta disponible. El modelo base declara soporte de modo de razonamiento mediante etiquetas think y de uso de herramientas, capacidades que la conversion hereda.

## Capacidades

- Generacion de texto conversacional y de instrucciones (pipeline text-generation, tags chat e instruct).
- Razonamiento explicito en modo thinking, con etiquetas think en la salida, segun el modelo base.
- Function calling y tool use, indicado en los tags del repositorio.
- Capacidades multilingues en 15 idiomas: ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco.
- Ejecucion local y offline en Apple Silicon mediante MLX (tags no-cloud, offline, on-device, private-ai).
- No se declaran capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y explicar codigo en el portatil del desarrollador sin enviar el codigo a servicios externos, aprovechando el soporte de function calling para integrarse con herramientas locales.
- Atencion al cliente con datos sensibles: al ejecutarse en el dispositivo, permite procesar conversaciones multi-turno con informacion confidencial sin salida a la nube, lo que facilita el cumplimiento de politicas de privacidad.
- Razonamiento asistido en documentacion tecnica: el modo thinking permite obtener cadenas de razonamiento para tareas de analisis, depuracion o explicacion de conceptos complejos.
- Automatizacion de agentes en macOS: con tool use, puede orquestar llamadas a scripts y APIs locales en flujos de varios pasos dentro de un pipeline de escritorio.
- Traduccion y redaccion multilingue: los 15 idiomas declarados permiten tareas de traduccion, resumen y reescritura en entornos editoriales o de soporte internacional.
- Prototipado sin coste de API: investigadores y equipos pequenos pueden evaluar un modelo de 32B en un Mac Studio o MacBook Pro de gama alta antes de decidir un despliegue en servidor.
- Procesamiento por lotes nocturno: ejecucion de resumenes o clasificaciones sobre corpus locales en un Mac mini con memoria unificada amplia, sin cuotas de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras mencionadas en su texto provienen de experimentos internos y no de pruebas de release, y no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 18,4 GB; se recomienda al menos 24 GB de memoria unificada para cargar los pesos con margen para el contexto y el estado de inferencia, y 32 GB o mas para contextos largos.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4) mediante Metal y MLX; no esta pensado para CUDA.
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente (Mac mini, Mac Studio, MacBook Pro de gama alta); no es compatible con GPU NVIDIA ni AMD por el formato MLX.
- Opciones de despliegue: mlx-lm (CLI y API de Python), la app Outlier para macOS y cualquier herramienta basada en MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B-MLX-4bit (esta ficha) | 32,8B | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face, 116 descargas |
| Qwen/Qwen3-32B (original) | 32,8B | no disponible | BF16 (original) | Apache 2.0 | Hugging Face |
| Outlier-Ai/Qwen3-14B-MLX-4bit | 14B aprox. | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face, 466 descargas |
| Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit | 30B aprox. (MoE) | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face, 1.598 descargas |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo original en BF16, especialmente en tareas de razonamiento largo y generacion de codigo; no se aportan metricas de esa perdida.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones especificas de fidelidad en esta conversion.
- La longitud de contexto no se especifica en la informacion disponible, por lo que no puede garantizarse el comportamiento en conversaciones muy largas.
- Dependencia exclusiva del ecosistema Apple Silicon y MLX: no es desplegable en servidores con GPU NVIDIA ni en entornos Linux convencionales.
- La model card indica que esta conversion no se distribuye con la app Outlier y que las cifras citadas provienen de experimentos internos; conviene validar el modelo en el caso de uso concreto antes de produccion.
- Licencia Apache 2.0 heredada: permite uso comercial, pero deben conservarse los avisos de atribucion correspondientes al modelo base y a la conversion.
- El repositorio tiene un volumen de descargas bajo (116) y cero likes, lo que limita la evidencia de la comunidad sobre su estabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Qwen3-32B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- App Outlier para macOS: https://outlier.host/
- Qwen3-Coder-30B-A3B-Instruct (MLX 4-bit): https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Qwen3-14B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Qwen3-14B-MLX-4bit
- Qwen3-8B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Qwen3-8B-MLX-4bit
- Outlier-Core-27B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
