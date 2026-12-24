# qualcomm/Qwen3-ASR-0.6B

## Resumen

Qwen3-ASR-0.6B es un modelo de reconocimiento automático del habla (ASR) desarrollado por el equipo Qwen, construido sobre la capacidad de comprensión de audio de Qwen3-Omni. Esta ficha corresponde a la versión publicada por Qualcomm como parte de Qualcomm AI Hub Models, con pesos preexportados y optimizados para su despliegue en dispositivos con chipsets Snapdragon y Dragonwing.

El modelo realiza identificación de idioma y transcripción en 30 idiomas y 22 dialectos chinos, y mantiene la robustez en audio con ruido, voz cantada y canciones con música de fondo. La variante de 0,6B sacrifica una pequeña cantidad de precisión a cambio de un rendimiento significativamente mayor, lo que la orienta a inferencia en el borde (on-device) con ventanas de contexto de 512 a 4096 tokens y tasas de respuesta reportadas de entre 2,5 y 112 tokens por segundo según el chipset.

Su relevancia actual reside en la combinación de tamaño reducido, licencia Apache 2.0 y disponibilidad de artefactos listos para ejecutar mediante el runtime GenieX con formato GGUF cuantizado en q8_0, lo que facilita la integración en aplicaciones Android y en plataformas embebidas de Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3-Omni (no se detalla la topologia interna del decodificador) |
| Parametros totales | 0.6B (0,6 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 y 4096 tokens (configuraciones evaluadas) |
| Tipos de cuantizacion | q8_0 (GGUF) |
| Idiomas soportados | 30 idiomas y 22 dialectos chinos (segun la model card); el campo de idiomas del repositorio figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch en el repositorio; GGUF q8_0 preexportado para GenieX |

## Arquitectura y entrenamiento

El modelo se presenta como un sistema de reconocimiento de voz apoyado en la comprensión de audio de Qwen3-Omni, del que hereda la representación multimodal audio-texto. La model card no detalla el tipo exacto de transformer, el numero de capas, el esquema de atención ni si se emplean mecanismos híbridos; tan solo se indica que la variante de 0,6B reduce ligeramente la precisión frente a la versión mayor a cambio de un throughput mucho mayor, lo que sugiere un decodificador de menor profundidad y anchura.

No se dispone de información sobre el volumen de tokens de audio empleados en el entrenamiento, la composición del dataset, ni sobre fases de ajuste con RLHF o DPO. Tampoco se documentan innovaciones concretas como decodificación especulativa o atención lineal. La contribución de este repositorio, mas que la del modelo base, es el flujo de exportación y compilación a través de Qualcomm AI Hub Workbench y el runtime GenieX, que permite perfilar y evaluar el modelo en dispositivos Qualcomm reales.

## Capacidades

- Reconocimiento automático del habla con transcripción de audio a texto.
- Identificación automática del idioma de la locución (language identification).
- Cobertura de 30 idiomas y 22 dialectos chinos, segun la model card.
- Robustez declarada en audio con ruido, voz cantada y canciones con música de fondo.
- Ventanas de contexto configurables de 512 y 4096 tokens.
- Procesamiento de audio mediante el runtime GenieX con llama.cpp y cuantización q8_0.
- Exportación personalizada con pesos afinados, formas de entrada propias y configuraciones de dispositivo y runtime mediante la librería Qualcomm AI Hub Models.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión ni modo de pensamiento.

## Casos de uso

- Transcripcion en dispositivos moviles sin conexion: el modelo de 0,6B en GGUF q8_0 se ejecuta con GenieX sobre Snapdragon 8 Elite y 8 Elite Gen 5, permitiendo dictado y notas de voz en Android con latencias de decenas de tokens por segundo (50-83 tok/s con contexto 512 en 8 Elite Gen 5).
- Subtitulado y transcripcion de reuniones en portatiles Snapdragon X Elite/X2 Elite: con ventana de 4096 tokens se pueden procesar fragmentos largos de audio; en X2 Elite se reportan 40-52 tok/s con contexto 4096.
- Atencion al cliente en kioscos o terminales de punto de venta: la identificación de idioma permite enrutar llamadas de soporte al operador o al flujo adecuado sin configuracion manual.
- Procesado de contenido musical y podcasts: la robustez declarada ante voz cantada y música de fondo lo hace adecuado para indexar letras y transcripciones en catalogo editorial.
- Aplicaciones de accesibilidad: transcripcion en tiempo real de conversaciones presenciales en dispositivos de gama media con Qualcomm Dragonwing IQ-9075, donde se miden entre 26 y 55 tok/s con contexto 512.
- Edge AI industrial y automocion: inferencia sobre Dragonwing IQ-8275 en entornos con restricciones de conectividad y consumo, con tasas de 2,5 a 42 tok/s segun longitud de contexto.
- Integracion en pipelines de analisis de llamadas: transcripcion por lotes en servidores con Snapdragon Compute, usando la versión PyTorch exportable para personalizar tamaño de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (ni WER, ni MMLU, ni comparativas con otros modelos ASR). Los únicos datos de rendimiento son las tasas de respuesta medidas por Qualcomm AI Hub con runtime GENIEX_LLAMACPP, precisión q8_0:

| Chipset | Contexto | Respuesta (tokens/s) |
|---|---|---|
| Snapdragon 8 Elite Gen 5 | 512 | 50.25 – 83.40 |
| Snapdragon 8 Elite Gen 5 | 4096 | 14.44 – 36.10 |
| Snapdragon 8 Elite | 512 | 55.38 – 69.14 |
| Snapdragon 8 Elite | 4096 | 12.82 – 37.70 |
| Snapdragon X2 Elite | 512 | 88.52 – 112.11 |
| Snapdragon X2 Elite | 4096 | 40.21 – 52.55 |
| Snapdragon X Elite | 512 | 16.82 – 62.09 |
| Snapdragon X Elite | 4096 | 19.30 – 25.20 |
| Dragonwing IQ-8275 | 512 | 6.57 – 42.32 |
| Dragonwing IQ-8275 | 4096 | 2.56 – 17.47 |
| Dragonwing IQ-9075 | 512 | 26.32 – 55.36 |
| Dragonwing IQ-9075 | 4096 | no disponible (datos truncados) |

Cada fila corresponde a una medición distinta del informe original; la variación se debe probablemente a diferentes condiciones de entrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por el tamaño (0,6B) y la cuantización q8_0, el artefacto GGUF ocupa aproximadamente 0,65 GB, por lo que cabe con holgura en memoria de dispositivos móviles o GPUs domésticas menores.
- Chipsets validados por Qualcomm: Snapdragon 8 Elite Gen 5, Snapdragon 8 Elite, Snapdragon X Elite, Snapdragon X2 Elite, Dragonwing IQ-8275 y Dragonwing IQ-9075.
- GPUs de escritorio (A100, H100, RTX 4090): no se reportan pruebas oficiales en la información disponible.
- GPU de consumo: no se detalla compatibilidad con GPUs consumer; el despliegue oficial se realiza mediante GenieX sobre plataformas Qualcomm. No obstante, el GGUF Q8_0 disponible en Hugging Face es compatible en principio con runtimes llama.cpp, aunque el autor no lo documenta fuera de GenieX.
- Opciones de despliegue: GenieX (runtime oficial), llama.cpp a través del formato GGUF, y exportación personalizada con la librería Qualcomm AI Hub Models. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: entre 2,5 y 112 tokens por segundo segun el chipset y la longitud de contexto (ver tabla de rendimiento). Las configuraciones con contexto 4096 reducen el throughput entre 2 y 10 veces respecto a 512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-ASR-0.6B (Qualcomm) | 0.6B | 512/4096 tokens | Apache 2.0 | Pesos PyTorch + GGUF q8_0 preexportado |
| Qwen3-ASR-0.6B (Qwen original) | 0.6B | no disponible | no disponible en esta ficha | Hugging Face (`Qwen/Qwen3-ASR-0.6B`) |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye otras alternativas de la misma categoría (Whisper, Parakeet, Vosk, etc.) con datos verificables en el repositorio; por tanto, la comparativa se limita a la versión de Qualcomm frente al checkpoint original de Qwen. No se han encontrado cifras de WER para realizar una comparación objetiva.

## Limitaciones y advertencias

- El campo de idiomas del repositorio figura como "no disponible"; la lista concreta de los 30 idiomas y los 22 dialectos chinos no se detalla en la model card.
- Se declara una pérdida de precisión frente a la versión mayor de Qwen3-ASR, sin cuantificarla en WER.
- Los benchmarks de exactitud (WER) no están publicados en la información disponible; no es posible garantizar el rendimiento en un dominio concreto sin evaluación propia.
- Riesgo de alucinación y errores de transcripción inherente a cualquier ASR, especialmente en audio con ruido, acentos no cubiertos o terminología técnica; la model card no documenta tasas.
- Sesgos: no se documentan análisis de sesgo por idioma, dialecto, género o acento.
- La cuantización q8_0 es la única validada por Qualcomm; no hay datos disponibles para otras precisiones (int8, int4, fp16).
- Las tasas de respuesta medidas corresponden a mediciones puntuales en chipsets concretos; no se garantizan en condiciones de carga real con audio de duración arbitraria.
- Uso comercial permitido bajo licencia Apache 2.0 del modelo, pero el uso de runtimes (GenieX, Qualcomm AI Hub Workbench) se rige por las condiciones de Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha; el soporte de la comunidad es limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/Qwen3-ASR-0.6B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- GGUF q8_0 preexportado: https://huggingface.co/unslothai/Qwen3-ASR-0.6B-GGUF/resolve/main/Qwen3-ASR-0.6B-Q8_0.gguf
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/qwen3_asr_0_6b
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- GenieX quickstart: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Repositorio ai-hub-models (v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/qwen3_asr_0_6b
- Paper referenciado en tags: arXiv 2601.21337 (https://arxiv.org/abs/2601.21337)
