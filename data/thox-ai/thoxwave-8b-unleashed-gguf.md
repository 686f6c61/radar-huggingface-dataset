# Thox-ai/ThoxWave-8B-Unleashed-GGUF

## Resumen
ThoxWave-8B-Unleashed-GGUF es una cuantizacion GGUF en formato Q4_K_M del modelo Thox-ai/thox-wave-8b-unleashed, un merge de 8.030.277.632 parametros (8,03 mil millones) construido sobre la arquitectura Llama 3. Lo publica la organizacion Thox-ai y se distribuye bajo la licencia comunitaria de Meta Llama 3. El modelo se describe como "Unleashed", lo que segun la propia model card implica una reduccion deliberada de los rechazos (refusals), no una mejora de la veracidad factual.

El paquete ocupa 4,9 GB en el repositorio del Hub y contiene pesos en un unico archivo Q4_K_M de aproximadamente 4,58 GiB. La arquitectura declara 32 capas, dimension oculta de 4096, 32 cabezas de atencion con 8 cabezas KV (GQA) y una dimension intermedia de FFN de 14336, con una longitud maxima de contexto de 8192 tokens y un valor por defecto en tiempo de ejecucion de 4096. El modelo esta etiquetado unicamente para ingles (`en`).

Es relevante para desarrolladores porque ilustra el patron de un modelo afinado para reducir negativas y distribuido en GGUF para inferencia local, pero acompanado de advertencias explicitas de uso: la propia ficha lo marca como "host-only" (no cabe en los tiers de dispositivo de THOX), no publica resultados de evaluacion y recomienda no exponerlo a usuarios finales sin una capa de seguridad. El repositorio paso a ser publico el 23 de diciembre de 2026, segun la nota de visibilidad anadida a la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only con GQA) |
| Parametros totales | 8.030.277.632 (8,03 B); 32 capas, hidden size 4096, 32 cabezas de atencion, 8 cabezas KV, FFN 14336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens maximo; 4096 por defecto en tiempo de ejecucion |
| Tipos de cuantizacion | Q4_K_M (archivo ~4,58 GiB; repo 4,9 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3 Community License (Meta Llama 3) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Llama: transformer decoder-only de 32 capas con atencion GQA de 32 cabezas de consulta y 8 cabezas KV, hidden size de 4096 y FFN de 14336, lo que concuerda con la configuracion de un Llama 3.1 8B. La plantilla de chat es ChatML, con los marcadores `<|im_start|>` y `<|im_end|>` y los roles `system`, `user` y `assistant`.

No se han publicado en la informacion disponible datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Lo unico que indica la model card es que el modelo procede de un "THOX 'Wave Unleashed' adapter" fusionado (merged) en un merge Q4_K_M. El calificativo "Unleashed" se define explicitamente como una reduccion del comportamiento de rechazo, no como un incremento de la factibilidad verificada. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). Tampoco hay resultados de evaluacion tipo GATE49 publicados para este modelo.

## Capacidades
- Generacion de texto conversacional en ingles, con plantilla ChatML y soporte de turns system/user/assistant.
- Razonamiento y generacion de codigo: al estar construido sobre Llama 3, se esperan capacidades genericas de ese linaje, pero no hay evaluaciones publicadas que las cuantifiquen.
- Tool calling / function calling: no disponible en la informacion proporcionada; la model card no lo menciona.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: limitado al ingles (`en`).
- Modo thinking: no disponible; no se menciona etiqueta think alguna.
- Vision o audio: no disponible; el pipeline es solo text-generation.
- Comportamiento "Unleashed": reduce las negativas por diseno, lo que amplia el tipo de solicitudes que el modelo atiende pero no garantiza veracidad.

## Casos de uso
- Evaluacion interna en la pila THOX: es el uso declarado por el autor, que lo marca como "host-only" para pruebas dentro de su infraestructura y no para dispositivo.
- Generacion de texto asistido en local: con 8,03 mil millones de parametros en Q4_K_M y 4,58 GiB de pesos, encaja en GPU de consumo de 8-12 GB para experimentacion y prototipado con llama.cpp.
- Investigacion sobre alineacion y rechazo: sirve para estudiar como cambia el comportamiento de negativas tras un merge de adapter, comparandolo con el modelo Llama 3 base.
- Pipelines de texto en segundo plano: generacion de borradores, resumenes o reescritura en tareas de bajo riesgo donde se aplica filtrado posterior.
- Benchmarking de cuantizacion: util como punto de referencia para medir la perdida de precision entre un modelo merge sin cuantizar y su version Q4_K_M.
- Pruebas de integracion CI/CD de stacks GGUF: permite validar cargas de modelo, ChatML y endpoints compatibles antes de pasar a modelos en produccion.
- Generacion de datos sinteticos con revision humana: el contexto de 8192 (4096 por defecto) admite prompts largos, pero cada salida debe filtrarse por su tendencia a mengurangi negativas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica literalmente que no hay ningun resultado "THOX GATE49" publicado para este modelo y no aporta cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware
- VRAM estimada: con pesos Q4_K_M de ~4,58 GiB, la inferencia requiere aproximadamente 6-8 GB de VRAM contando cache KV y overhead; con contexto maximo de 8192 y 8 cabezas KV de 128 dimensiones se recomienda margen adicional.
- GPU recomendadas: RTX 4070 / RTX 4080 / RTX 4090 para uso de consumo; A100, H100 o L40S para despliegue multiusuario con vLLM.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas a cuantizacion Q4_K_M, siempre que el contexto por defecto se mantenga en 4096.
- Opciones de despliegue: llama.cpp y llama-cli (comando documentado en la model card), endpoints compatibles con la API del Hub. vLLM, Ollama y TGI no estan confirmados como soportados en la informacion disponible.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Evaluacion |
|---|---|---|---|---|---|---|
| ThoxWave-8B-Unleashed-GGUF | 8,03 B | 8192 (4096 por defecto) | Ingles | Llama 3 Community | GGUF Q4_K_M | No publicada |
| Llama 3.1 8B Instruct | 8,03 B | 128 000 | Multilingue | Llama 3 Community | safetensors, GGUF | Publicada por Meta |
| Mistral 7B Instruct | 7,24 B | 32 000 | Ingles | Apache 2.0 | safetensors, GGUF | Publicada por Mistral |

El linaje es identico al de Llama 3.1 8B Instruct en arquitectura, pero el contexto maximo declarado de 8192 frente a los 128 000 tokens del modelo original, junto con la restriccion al ingles, lo hacen menos flexible para aplicaciones de contexto largo. Frente a Mistral 7B Instruct, la licencia Apache 2.0 es mas permisible que la licencia comunitaria de Llama 3. No hay datos de rendimiento que permitan afirmar superioridad en ninguna tarea.

## Limitaciones y advertencias
- Reduccion deliberada de rechazos: el autor advierte que "Unleashed" significa menos negativas, no veracidad verificada; toda salida destinada a usuarios debe pasar por filtrado.
- Riesgo de alucinacion: sin evaluaciones publicadas no hay evidencia de control de factualidad; debe tratarse como un modelo experimental.
- Limitacion de idioma: solo ingles; no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- Contexto restrictivo: maximo 8192 tokens y 4096 por defecto, por debajo de los modelos Llama de referencia.
- Uso comercial: sujeto a la licencia comunitaria de Meta Llama 3, que impone obligaciones de atribucion, condiciones de uso aceptable y umbrales de usuarios activos mensuales; requiere revisar el texto completo.
- Estado host-only: el autor indica que no cabe en los tiers de dispositivo de THOX; no debe presentarse como modelo para despliegue en dispositivo.
- Cuantizacion Q4_K_M: la cuantizacion sacrifica precision a cambio de tamano; no se cuantifica esa perdida.
- Visibilidad: el repositorio es publico desde el 23 de diciembre de 2026, aunque los textos originales de la model card aludan a caracter privado o interno.
- Sin resultados de evaluacion publicados: no hay base numerica para comparar su calidad con otros modelos.
- Advertencia de despliegue: la propia ficha exige usar THOX guardrails y una capa de seguridad antes de exponerlo a usuarios finales.

## Enlaces
- Repositorio GGUF en Hugging Face: https://huggingface.co/Thox-ai/ThoxWave-8B-Unleashed-GGUF
- Modelo base: https://huggingface.co/Thox-ai/thox-wave-8b-unleashed
- Licencia Llama 3 Community: https://llama.meta.com/llama3/license/
- No se han encontrado en la busqueda otros enlaces (papers, blogs, repositorios o demos) adicionales a los anteriores.
