# s1mply-parad0x1cal/Gemma-4-12B-IT-IDP-PDX

## Resumen

Gemma-4-12B-IT-IDP-PDX es un paquete de pesos cuantizados y convertidos del modelo Gemma 4 12B IT de Google junto con su asistente especulativo oficial (Gemma-4-12B-it-assistant), distribuido por el usuario s1mply-parad0x1cal bajo el formato propietario PDX del motor Paradox Engine. El paquete combina imagenes estaticas de GPU para el decodificador de texto (con el asistente especulativo de cuatro capas embebido) y un sidecar opcional en BF16 que proyecta imagenes y audio directamente al decodificador.

Su relevancia radica en que empaqueta en un unico artefacto el modelo base, el asistente de decodificacion especulativa y el proyector multimodal, con cuantizacion optimizada para GPUs de consumo (el autor cita una Radeon RX 6900 XT de 16 GiB con arenas de 262.144 posiciones). No obstante, no es un artefacto interoperable: requiere Paradox Engine v0.9.0 y no puede cargarse con Transformers, vLLM ni clientes GGUF.

El repositorio ocupa 9,1 GB y se publica con licencia Apache-2.0, heredada del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con asistente especulativo de 4 capas (segun model card) |
| Parametros totales | 12B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 posiciones (configurado con `--ctx-size 262144`) |
| Tipos de cuantizacion | Cuantizacion propia del formato PDX (no se detalla el esquema numerico); sidecar multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | PDX (imagenes estaticas de GPU) + PDXV (sidecar de vision/audio); no compatible con safetensors, GGUF ni Transformers |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B IT de Google, un transformer decoder-only de 12.000 millones de parametros afinado para instrucciones. Sobre el se anade el asistente especulativo oficial de Google (Gemma-4-12B-it-assistant), un modelo de cuatro capas que actua como draft model para decodificacion especulativa con K=4 tokens verificados por paso. El paquete incluye tambien un sidecar BF16 que proyecta directamente imagenes y audio al espacio del decodificador, habilitando entrada multimodal sin un encoder separado en el artefacto de texto.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base de Google y no se reproducen en la model card. La innovacion tecnica destacable del paquete es el formato PDX: imagenes estaticas de GPU con arenas de memoria pre-reservadas para texto (10.566.828.032 bytes en el caso de 262.144 posiciones) y medios (170.213.376 bytes), pensadas para reducir la fragmentacion y el overhead de carga en GPUs de consumo. El autor reporta una fidelidad de 0,022065 nats de KL medio frente al profesor BF16 en 16.384 posiciones retenidas, con cambio de top-1 en 520 posiciones (22 de ellas de alta confianza sobre 12.519) y coincidencia de salida greedy con la verificacion especulativa K=4 en 40.960 tokens.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional (modelo IT).
- Decodificacion especulativa integrada con asistente de 4 capas y K=4, lo que acelera la generacion greedy.
- Entrada multimodal: imagenes mediante data URLs en linea y audio en WAV base64 (PCM16 o float32 mono a 16 kHz).
- Seleccion configurable de tokens visuales por imagen: 70, 140, 280, 560 o 1120.
- Servidor compatible con el endpoint `/v1/chat/completions` de la API de OpenAI a traves de `paradox-run --serve`.
- Soporte de tool calling implicito del modelo base (la model card advierte de validar los argumentos de las herramientas antes de ejecutarlas).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en local: el paquete permite servir texto, imagenes y audio por el endpoint `/v1/chat/completions`, adecuado para prototipos de asistente de voz o analisis de imagenes en una unica GPU de 16 GiB.
- Generacion de texto con contexto muy largo: las arenas de 262.144 posiciones permiten resumir documentos extensos o mantener conversaciones multi-turno con historial amplio sin truncar.
- Aceleracion de inferencia en produccion: el asistente especulativo embebido con K=4 reduce el coste por token en generacion greedy, util en pipelines de generacion masiva donde la latencia importa.
- Analisis de audio en local: la entrada WAV mono a 16 kHz permite transcripcion o analisis de reuniones sin enviar datos a servicios externos, siempre que se incluya el sidecar `--vision`.
- Evaluacion de cuantizacion y fidelidad: el informe de qualification del autor facilita comparar la salida del paquete PDX frente al profesor BF16 en tareas de control, util para equipos que validan artefactos antes de desplegarlos.
- Investigacion sobre decodificacion especulativa: el empaquetado conjunto de modelo y asistente simplifica experimentos con distintos valores de K y configuraciones de contexto.
- Despliegue en estaciones de trabajo con GPU AMD: el autor valida explicitamente el paquete en una Radeon RX 6900 XT, un nicho poco cubierto por vLLM o TGI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion frente al profesor BF16: 0,022065 nats de KL medio en 16.384 posiciones retenidas, 520 cambios de top-1 (22 de alta confianza sobre 12.519) y coincidencia greedy con la verificacion especulativa K=4 en 40.960 tokens.

## Requisitos de hardware

- VRAM estimada: el autor indica 10.566.828.032 bytes para las arenas de texto a 262.144 posiciones y 170.213.376 bytes para medios, mas espacio adicional para driver y escritorio. El repositorio ocupa 9,1 GB en disco.
- GPU recomendadas: Radeon RX 6900 XT de 16 GiB (validada por el autor). No se especifican modelos NVIDIA, pero el requisito de 16 GiB sugiere RTX 4080, RTX 4090, A100 o H100 como candidatos.
- GPU de consumo: cabe en una RX 6900 XT de 16 GiB; el autor confirma que una GTX 1070 de 8 GiB no es suficiente.
- Opciones de despliegue: exclusivamente Paradox Engine v0.9.0 con `paradox-run --serve`. No hay soporte para vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: no disponibles; el autor solo confirma la coincidencia de la salida greedy con la verificacion especulativa K=4, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Gemma-4-12B-IT-IDP-PDX | 12B | 262.144 | PDX + PDXV | Apache-2.0 | Solo Paradox Engine v0.9.0 |
| google/gemma-4-12B-it | 12B | no disponible en esta ficha | safetensors | Apache-2.0 | Transformers, vLLM, TGI |
| google/gemma-4-12B-it-assistant | 4 capas (asistente) | no disponible | safetensors | Apache-2.0 | Transformers, vLLM |

No se dispone de datos de rendimiento comparativo entre el paquete PDX y el modelo base en safetensors; la unica referencia cuantitativa es la fidelidad de cuantizacion reportada por el autor.

## Limitaciones y advertencias

- Dependencia total de Paradox Engine v0.9.0: el artefacto no es interoperable con el ecosistema estandar (Transformers, vLLM, llama.cpp, Ollama). Un fallo o abandono del proyecto deja los pesos inutilizables.
- Cuantizacion con perdida: el autor reporta 520 cambios de top-1 frente al profesor BF16, incluidos 22 en posiciones de alta confianza; en tareas sensibles conviene validar la salida.
- Riesgo de alucinacion propio de un modelo de 12B: la model card advierte explicitamente de validar los argumentos de las herramientas antes de ejecutarlas.
- Idiomas soportados no documentados en la ficha; no se puede asumir cobertura multilingue sin verificar el modelo base.
- Requisito minimo de 16 GiB de VRAM para el contexto completo; contextos mas cortos podrian reducir el consumo, pero no se documentan configuraciones alternativas.
- El audio requiere el sidecar `--vision` y un formato muy concreto (WAV mono 16 kHz PCM16 o float32); no hay soporte de otros contenedores.
- El repositorio tiene 0 descargas y 0 likes y fue publicado en diciembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Aunque la licencia es Apache-2.0, el paquete deriva de pesos de Google y del asistente oficial; conviene revisar LICENSE y NOTICE del repositorio antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/s1mply-parad0x1cal/Gemma-4-12B-IT-IDP-PDX
- Modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- Asistente oficial: https://huggingface.co/google/gemma-4-12B-it-assistant/tree/3b0b0a4a3b31b5556516329227fb55f275c23c9f
- Informe de qualification: https://github.com/s1mply-parad0x1cal/paradox-engine/blob/v0.9.0/docs/v0.9/p2-results.md
- Repositorio Paradox Engine: https://github.com/s1mply-parad0x1cal/paradox-engine
