# qualcomm/Qwen3-ASR-0.6B

## Resumen

Qwen3-ASR-0.6B es un modelo de reconocimiento automático del habla (ASR) de la familia Qwen, desarrollado por el equipo Qwen y redistribuido por Qualcomm en una versión optimizada para dispositivos con chips Qualcomm. Está construido sobre la capacidad de comprensión de audio de Qwen3-Omni y ofrece identificación de idioma y transcripción para 30 idiomas y 22 dialectos chinos, manteniéndose robusto en audio con ruido, voz cantada y canciones con música de fondo. La variante de 0,6B sacrifica una pequeña cantidad de precisión a cambio de un rendimiento mucho mayor.

Este repositorio concreto (qualcomm/Qwen3-ASR-0.6B) no contiene los pesos originales, sino artefactos preexportados y compilados para su despliegue en dispositivos Qualcomm mediante GenieX y Qualcomm AI Hub Models. La relevancia actual radica en que permite ejecutar ASR de calidad en el propio dispositivo (móviles, PC y plataformas IoT con Snapdragon), sin depender de la nube, con tasas de respuesta medidas de entre 2,5 y 108 tokens por segundo según el chipset y la longitud de contexto.

La licencia es Apache 2.0 y el pipeline declarado es automatic-speech-recognition. El modelo base procede de Qwen/Qwen3-ASR-0.6B, y esta versión añade cuantización q8_0 y runtimes optimizados para hardware Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de la familia Qwen3-ASR, construido sobre la comprensión de audio de Qwen3-Omni) |
| Parametros totales | 0,6B (según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 y 4096 tokens (configuraciones evaluadas en la tabla de rendimiento) |
| Tipos de cuantizacion | q8_0 (formato GGUF) |
| Idiomas soportados | 30 idiomas y 22 dialectos chinos (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (q8_0) para runtime GENIEX_LLAMACPP; artefactos preexportados para Qualcomm AI Hub |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Se indica que Qwen3-ASR está construido sobre la capacidad de comprensión de audio de Qwen3-Omni y que la versión de 0,6B prioriza el rendimiento (throughput) frente a la precisión de versiones mayores. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable de este repositorio es la optimización para despliegue en dispositivo: los pesos se exportan y compilan con Qualcomm AI Hub Workbench para ejecutarse mediante GenieX sobre chips Snapdragon (8 Elite Gen 5, 8 Elite, X2 Elite, X Elite) y plataformas Dragonwing (IQ-8275, IQ-9075). La model card menciona también la posibilidad de exportar con configuraciones personalizadas (pesos ajustados, formas de entrada, dispositivo y runtime) usando la librería Qualcomm AI Hub Models.

## Capacidades

- Reconocimiento automático del habla con identificación de idioma y transcripción.
- Cobertura de 30 idiomas y 22 dialectos chinos.
- Robustez en audio con ruido, voz cantada y canciones con música de fondo.
- Ejecución en dispositivo (on-device) en hardware Qualcomm, sin necesidad de conexión a la nube.
- Soporte de longitudes de contexto de 512 y 4096 tokens en las configuraciones evaluadas.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento en la información disponible.

## Casos de uso

- Transcripción en tiempo real en móviles: el modelo puede ejecutarse en chips Snapdragon 8 Elite Gen 5 con tasas de hasta 85 tokens por segundo a contexto 512, lo que permite subtitulado o dictado en directo sin salir del dispositivo.
- Asistentes de voz offline: al no requerir conexión a la nube, es adecuado para aplicaciones de accesibilidad o conducción donde la privacidad y la latencia importan.
- Transcripción de reuniones y notas de voz en PC con Snapdragon X Elite/X2 Elite: con contexto de 4096 tokens y tasas de 13 a 50 tokens por segundo, permite procesar grabaciones largas localmente.
- Identificación de idioma en centros de atención telefónica: el modelo detecta el idioma y transcribe, útil para enrutar llamadas multilingües.
- Procesamiento de audio musical y podcasts: la robustez ante música de fondo y voz cantada lo hace apto para indexar contenido de audio con ruido.
- Aplicaciones industriales o IoT con Dragonwing: en plataformas como IQ-8275 o IQ-9075 se pueden desplegar tareas de transcripción en entornos con recursos limitados (tasas de 2,5 a 56 tokens por segundo según configuración).
- Integración en pipelines de exportación personalizada: mediante Qualcomm AI Hub Models se pueden compilar checkpoints ajustados para un dispositivo concreto y runtime específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (WER, MMLU, etc.) en la información disponible. La model card incluye una tabla de rendimiento de throughput (tokens por segundo) medida con runtime GENIEX_LLAMACPP y cuantización q8_0. Resumen de los rangos observados:

| Chipset | Contexto 512 (tokens/s) | Contexto 4096 (tokens/s) |
|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 51,5 - 85,8 | 15,0 - 36,7 |
| Snapdragon 8 Elite For Galaxy Mobile | 55,0 - 68,3 | 12,6 - 37,3 |
| Snapdragon X2 Elite | 77,5 - 108,6 | 35,7 - 50,0 |
| Snapdragon X Elite | 22,6 - 38,0 | 13,3 - 21,6 |
| Qualcomm Dragonwing IQ-8275 | 6,6 - 33,4 | 2,6 - 15,3 |
| Qualcomm Dragonwing IQ-9075 | 26,8 - 56,1 | no disponible en el extracto |

Los rangos reflejan las distintas mediciones publicadas por la model card para cada chipset y longitud de contexto.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; con 0,6B parámetros en q8_0 el peso ronda los 0,6-0,7 GB, aunque la model card no lo indica.
- GPU/dispositivos recomendados: chips Qualcomm Snapdragon 8 Elite Gen 5, 8 Elite, X2 Elite, X Elite y plataformas Dragonwing IQ-8275 e IQ-9075, según la tabla de rendimiento.
- Cabe en hardware de consumo: sí, está diseñado específicamente para dispositivos móviles y PC con Snapdragon; no se documentan requisitos para GPU NVIDIA/AMD.
- Opciones de despliegue: GenieX (quickstart oficial de Qualcomm AI Hub) con runtime GENIEX_LLAMACPP; exportación personalizada mediante la librería Qualcomm AI Hub Models; pesos GGUF q8_0 disponibles para descarga.
- Latencia y throughput: medidos entre 2,5 y 108 tokens por segundo según chipset y contexto (ver tabla de benchmarks).

## Comparativa con modelos similares

No se dispone de datos comparativos de precisión (WER) ni de especificaciones de modelos alternativos en la información proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-ASR-0.6B (Qualcomm) | 0,6B | 512 / 4096 | Apache 2.0 | GGUF q8_0 y artefactos Qualcomm AI Hub |
| Qwen/Qwen3-ASR-0.6B (original) | 0,6B | no disponible | no disponible | Hugging Face (Qwen) |
| Alternativas ASR de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de alucinación; en ASR, la alucinación se manifiesta como transcripciones inventadas en audio silencioso o muy ruidoso, riesgo no cuantificado aquí.
- La versión de 0,6B "sacrifica una pequeña cantidad de precisión" frente a versiones mayores, según la propia model card; no se especifica cuánta.
- El repositorio contiene artefactos optimizados para hardware Qualcomm; su uso fuera de esos chipsets no está documentado.
- La lista de idiomas no está detallada en la información disponible (solo se indica el número: 30 idiomas y 22 dialectos chinos).
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar las condiciones de los runtimes y SDK de Qualcomm (GenieX, AI Hub) que se usan para el despliegue.
- No hay datos de benchmarks de precisión publicados en la información disponible, por lo que la calidad de transcripción no puede evaluarse con cifras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/Qwen3-ASR-0.6B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Pesos GGUF q8_0: https://huggingface.co/unslothai/Qwen3-ASR-0.6B-GGUF/resolve/main/Qwen3-ASR-0.6B-Q8_0.gguf
- Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/qwen3_asr_0_6b
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/qwen3_asr_0_6b
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Paper referenciado (arXiv:2601.21337): https://arxiv.org/abs/2601.21337
