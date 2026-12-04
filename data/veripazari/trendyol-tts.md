# veripazari/Trendyol-TTS

## Resumen

Trendyol-TTS es un modelo de síntesis de voz (text-to-speech) especializado en turco, desarrollado originalmente por Trendyol y derivado del modelo base openbmb/VoxCPM2 mediante un ajuste fino con LoRA. El repositorio analizado, publicado por veripazari, contiene los pesos ya fusionados (merged LoRA) junto con el adaptador original conservado por trazabilidad, usando el checkpoint `step_0002000` seleccionado manualmente tras comparativas de escucha a ciegas.

El modelo resuelve la generación de habla en turco a partir de texto y está pensado como artefacto de investigación y prototipado controlado, no como un endpoint de producción gestionado. Cuenta con aproximadamente 2.290 millones de parámetros (2,29 B) en formato safetensors, un repositorio de 5,1 GB y licencia MIT.

Su relevancia radica en ser una contribución abierta al ecosistema TTS en turco, un idioma con menos recursos que el inglés en síntesis neuronal, construida sobre una arquitectura VoxCPM2 y entrenada con un conjunto de más de 20 horas de habla turca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM2 (modelo base openbmb/VoxCPM2); detalles internos no disponibles |
| Parametros totales | 2.290.004.544 (2,29 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (parámetro de generación `max_len=4096`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors (incluye `lora_adapter/` y `merge_manifest.json`) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/VoxCPM2, un sistema de síntesis de voz neuronal, sobre el que se aplicó un ajuste fino mediante LoRA. Los pesos del adaptador se fusionaron con los pesos base para producir un modelo independiente listo para cargar con el runtime de VoxCPM2. El checkpoint publicado es `step_0002000`, elegido por preferencia de escucha manual, calidad de respuesta y controles de calidad de audio; checkpoints posteriores como `step_0002250` y `step_0002500` correspondieron a entrenamientos sanos pero no sustituyeron al predeterminado.

El entrenamiento se realizó sobre un conjunto denominado "+20 Hours Turkish Speak", es decir, más de 20 horas de habla en turco. No se documenta en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones arquitectónicas específicas del modelo base más allá de su naturaleza VoxCPM2.

## Capacidades

- Síntesis de voz (text-to-speech) en turco a partir de texto escrito.
- Generación de audio con control de parámetros de inferencia: `cfg_value`, `inference_timesteps`, `max_len`, `normalize` y `denoise`.
- Ajuste del equilibrio entre inteligibilidad y expresividad mediante `cfg_value` (por ejemplo, 2.0 para un resultado limpio y 1.5 para uno más expresivo).
- Carga directa desde el Hub con el runtime de VoxCPM2 y escritura del audio resultante en formato WAV mediante soundfile.
- Soporte de normalización de texto y desactivación opcional del denoiser.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es un modelo exclusivamente de síntesis de voz.

## Casos de uso

- Prototipado de asistentes de voz en turco: el modelo permite generar respuestas habladas en turco para validar flujos conversacionales antes de invertir en un sistema de producción, usando `cfg_value=2.0` e `inference_timesteps=16` como ajustes limpios por defecto.
- Generación de audiolibros y contenido narrado en turco: al aceptar textos largos mediante `max_len=4096`, puede sintetizar párrafos completos para maquetas de audiolibros o pódcast, con revisión humana posterior por la variabilidad de prosodia.
- Accesibilidad y lectura de pantalla: integración en aplicaciones que conviertan texto turco en voz para usuarios con discapacidad visual, con moderación de contenido a nivel de aplicación.
- Doctrina y evaluación de TTS: uso como referencia para comparar checkpoints, barridos de parámetros de inferencia y pruebas de escucha a ciegas en investigación de síntesis de voz en turco.
- Demos y pruebas de concepto de marca: generación de muestras de voz para presentaciones internas o vídeos explicativos, dado que el modelo está orientado a demos y experimentación controlada.
- Localización de contenidos: conversión de guiones turcos en audio para vídeos, tutoriales o material formativo, siempre con revisión de pronunciación de nombres propios, números y abreviaturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no incluye estudios formales de MOS, controles amplios de ASR/CER, pruebas de carga a gran escala ni validación de monitorización en producción, por lo que no deben atribuirse métricas objetivas de calidad al modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2,29 B de parámetros en safetensors y un repositorio de 5,1 GB, se requiere una GPU con memoria suficiente para cargar los pesos completos, aunque el dato exacto no está documentado.
- GPU recomendadas: no disponible; el modelo se ejecuta con el runtime de VoxCPM2 en un entorno con soporte de GPU, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: runtime de VoxCPM2 (`voxcpm.core.VoxCPM`) cargando el modelo desde el Hub con `load_denoiser=False` y `optimize=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trendyol-TTS | 2,29 B | no disponible | turco | MIT | Hugging Face |
| openbmb/VoxCPM2 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas TTS en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos TTS en turco comparables en la documentación proporcionada; la única referencia directa es el modelo base openbmb/VoxCPM2, del que este deriva.

## Limitaciones y advertencias

- Es un artefacto de investigación y prototipado, no un endpoint de producción gestionado; no debe desplegarse en producción sin evaluación previa.
- El modelo está diseñado para turco; su rendimiento puede degradarse en otros idiomas, en textos con mezcla de idiomas, argot, abreviaturas, nombres poco habituales, números o textos largos.
- La calidad del audio es variable: pueden aparecer errores de pronunciación, problemas de prosodia, fallos de normalización, pausas o artefactos de síntesis.
- No se incluyen estudios formales de MOS, controles amplios de ASR/CER, pruebas de carga a gran escala ni validación de monitorización en producción.
- El dataset de entrenamiento es un conjunto privado de habla turca; los usuarios deben respetar las políticas del propietario del dataset y las restricciones de uso aplicables.
- Riesgo de uso indebido de la voz: no debe emplearse para suplantación, engaño, clonación de voz no autorizada, fraude, acoso o cualquier fin que infrinja la ley o las políticas de plataforma.
- Los sistemas TTS pueden amplificar textos dañinos, engañosos o abusivos proporcionados por el usuario; puede ser necesaria moderación de contenido a nivel de aplicación.
- La responsabilidad de despliegue recae en los desarrolladores: deben validar calidad, consentimiento, seguridad y prevención de abusos antes de cualquier distribución orientada al cliente.
- Aunque la licencia es MIT, el uso comercial debe considerar las restricciones del dataset de entrenamiento y las obligaciones de atribución correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/Trendyol-TTS
- Fuente original citada en la model card: https://huggingface.co/Trendyol/Trendyol-TTS
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Plataforma del compilador: https://veripazari.com.tr
