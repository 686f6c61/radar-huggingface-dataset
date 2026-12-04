# VectorPrivacy/Hy-MT3-1.8B-GGUF

## Resumen

Hy-MT3-1.8B-GGUF es una recuantización a Q4_0 del modelo de traducción Hy-MT3 1.8B de Tencent Hunyuan, publicada por VectorPrivacy para su uso en Vector, una aplicación de mensajería privada. El modelo original es un transformer denso de 1.791.080.448 parámetros (aproximadamente 1,8 mil millones) especializado en traducción automática, y esta versión GGUF está pensada para inferencia en el propio dispositivo del usuario, de modo que los mensajes nunca abandonan el terminal.

La relevancia de esta ficha radica en que ilustra el patrón de despliegue de traducción privada en el borde: un modelo de traducción compacto, cuantizado a 4 bits, que cabe en 1,08 GB y se ejecuta tanto en móviles Android (con los kernels KleidiAI de Arm en ggml) como en CPU x86 y Apple Silicon. Frente a la cuantización Q4_K_M de Tencent (1,35 GB), esta Q4_0 ocupa menos espacio y, según el autor, mantiene una calidad equivalente dentro del ruido de medida en WMT24++ (COMET-22).

El modelo base pertenece a la familia Hy-MT3 de Tencent Hunyuan y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial. Esta recuantización no modifica pesos, tokenizador ni formato de prompt: solo cambia la cuantización, y todos los méritos del modelo corresponden a Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura GGUF `hunyuan-dense`) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (esta publicacion); el modelo base ofrece Q8_0 y Q4_K_M |
| Idiomas soportados | No disponible (el autor cita 34 direcciones de traducción evaluadas en WMT24++) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `Hy-MT3-1.8B-Q4_0.gguf`, 1.076.850.784 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 1,8 mil millones de parámetros, identificado en el ecosistema GGUF con la arquitectura `hunyuan-dense`. Esta publicación concreta no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden a la model card original de Tencent, que no forma parte de la información disponible en esta ficha.

La innovación técnica de esta publicación no está en el entrenamiento, sino en el proceso de cuantización. Se generó a partir del fichero `Hy-MT3-1.8B-Q8_0.gguf` de Tencent (commit `02969629feae5b30a9c084179517a5de188f8862`) usando `llama-quantize --allow-requantize` con la revisión `59b7165` de llama.cpp. La elección de Q4_0 responde a criterios de rendimiento en el borde: los kernels KleidiAI de Arm en ggml aceleran Q4_0 en Android, y Q4_0 se reempaqueta en layouts de CPU rápidos en x86 y Apple Silicon. El autor reporta que la calidad en WMT24++ (COMET-22) queda dentro del ruido de medida respecto a Q4_K_M.

## Capacidades

- Traducción automática entre idiomas: es la tarea principal del modelo (pipeline `translation`), con 34 direcciones evaluadas según el autor.
- Traducción en el dispositivo: diseñado para ejecutarse localmente sin enviar texto a servidores externos.
- Conversación: la etiqueta `conversational` indica que admite formato de diálogo además de traducción directa.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con APIs de inferencia estándar.
- Ejecución en múltiples runtimes: al ser GGUF estándar, funciona en llama.cpp y otros motores compatibles con GGUF.
- Formato de prompt: se debe usar el descrito en la model card de Tencent, no en esta recuantización.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Mensajería privada con traducción local: integrar el modelo en una aplicación de chat para traducir mensajes en el propio dispositivo del lector, de modo que el contenido no salga del terminal; es el caso de uso para el que se creó esta cuantización (Vector).
- Traducción en moviles Android de gama media: gracias a los kernels KleidiAI de Arm, Q4_0 se acelera en CPU y el fichero de 1,08 GB cabe en el almacenamiento de un teléfono moderno.
- Traducción de documentos ofimáticos sin conexión: procesar ficheros de texto en un portátil con CPU x86 usando llama.cpp, a unos 15 tokens/s en 4 núcleos según el autor, suficiente para traducción por lotes de párrafos.
- Atención al cliente multilingüe con requisitos de privacidad: desplegar el modelo en el puesto del agente para traducir conversaciones entrantes sin enviar datos a terceros.
- Traducción de subtítulos y transcripciones en tiempo casi real: con 183 tokens/s en Metal sobre un M4 Max (unos 150 ms por mensaje de chat), encaja en flujos de subtitulado por segmentos.
- Aplicaciones de escritorio con Apple Silicon: aprovechar el reempaquetado de Q4_0 en layouts rápidos para ofrecer traducción integrada en apps de macOS sin dependencia de la nube.
- Evaluación comparativa de traductores neuronales: usar el modelo como referencia local frente a soluciones como Firefox Translations (Bergamot) en pruebas de calidad por dirección de traducción.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| WMT24++ (COMET-22), media en texto tipo chat | 82,6 | Hy-MT3 1.8B Q4_0 |
| WMT24++ (COMET-22), media en texto tipo chat | 78,2 | Firefox Translations (Bergamot) |
| Direcciones ganadas | 32 de 34 | Hy-MT3 1.8B frente a Bergamot |
| Velocidad en Metal (M4 Max) | 183 tokens/s (~150 ms por mensaje) | Inferencia local |
| Velocidad en CPU x86 (4 nucleos) | ~15 tokens/s | Inferencia local |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un modelo de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_0 ocupa 1,08 GB; con overhead de contexto y runtime, el consumo de memoria ronda los 1,5-2 GB.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM, incluidas GTX 1650, RTX 3050 y superiores; también en iGPU y en CPU.
- GPU recomendadas para mayor throughput: Apple Silicon (M-series con Metal), GPUs NVIDIA modernas; no se requieren A100 ni H100 para este tamaño.
- Despliegue: llama.cpp y otros runtimes compatibles con GGUF; el autor cita explícitamente llama.cpp y la app Vector. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput medidos: 183 tokens/s con Metal en M4 Max (unos 150 ms por mensaje de chat) y aproximadamente 15 tokens/s en 4 núcleos x86.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (WMT24++ COMET-22) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3 1.8B Q4_0 (esta publicacion) | 1,79 B | No disponible | 82,6 (media chat) | Apache-2.0 | GGUF, 1,08 GB |
| Hy-MT3 1.8B Q4_K_M (Tencent) | 1,79 B | No disponible | Equivalente dentro del ruido | Apache-2.0 | GGUF, 1,35 GB |
| Firefox Translations (Bergamot) | No disponible | No disponible | 78,2 (media chat) | No disponible | Integrado en Firefox |

No se dispone de datos sobre otros traductores neuronales comparables (por ejemplo, NLLB o M2M-100) en la información proporcionada.

## Limitaciones y advertencias

- La información sobre idiomas soportados no está disponible en esta ficha; el autor solo cita 34 direcciones evaluadas, no el conjunto completo de pares.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación inherente a los modelos neuronales de traducción: pueden omitir, añadir o alterar contenido, especialmente en textos ambiguos o dominios especializados.
- La cuantización a 4 bits puede degradar ligeramente la calidad en casos límite; el autor afirma que la diferencia con Q4_K_M está dentro del ruido de medida, pero no aporta cifras por dirección.
- La longitud de contexto no está disponible, lo que limita la planificación de despliegues con documentos largos.
- El formato de prompt debe tomarse de la model card de Tencent; usar otro formato puede degradar la calidad.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base original de Tencent por si hubiera términos adicionales no reflejados aquí.
- La fecha de creación del repositorio (2026-12-04) y el hecho de que no tenga descargas ni likes indican que es una publicación muy reciente y sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/VectorPrivacy/Hy-MT3-1.8B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/tencent/Hy-MT3-1.8B
- GGUF original de Tencent: https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF
- Aplicación Vector: https://vectorapp.io
- llama.cpp (runtime y herramienta de cuantización): no disponible enlace directo en la información proporcionada
