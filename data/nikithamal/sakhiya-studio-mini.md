# NikitHamal/sakhiya-studio-mini

## Resumen

Sakhiya Studio Mini es un modelo de síntesis de voz (text-to-speech) en nepalí desarrollado por Nikit Hamal, publicado en Hugging Face bajo el identificador `NikitHamal/sakhiya-studio-mini`. Resuelve el problema de generar audio inteligible en nepalí con un presupuesto de recursos muy reducido: 7,9 millones de parámetros y 13,41 MB de pesos totales en formato ONNX, lo que permite inferencia en CPU con un factor de tiempo real de 0,055x.

El modelo combina un backbone de texto y prosodia, un decodificador acústico de Flow Matching condicional en 4 pasos y un vocoder neuronal compacto, y produce audio mono a 24 kHz. Su relevancia actual radica en que demuestra que es viable una pila TTS completa en nepalí con calidad medible (WER 13,78 % / CER 2,88 % en un benchmark de 32 prompts) y despliegue tanto en navegador como en servidor mediante ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de texto-prosodia + decodificador acústico Flow Matching condicional de 4 pasos + vocoder neuronal compacto |
| Parametros totales | 7,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (decodificador y vocoder), INT8 (backbone) |
| Idiomas soportados | Nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License v2.0 (uso no comercial) |
| Formato de pesos | ONNX (FP16 e INT8) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline en tres etapas ejecutadas como tres grafos ONNX independientes: `mini_backbone.int8.onnx` (3,40 MB, cuantizado a INT8) convierte texto y prosodia en representaciones intermedias; `mini_cfm_4step.fp16.onnx` (5,12 MB, FP16) actúa como decodificador acústico mediante Conditional Flow Matching con 4 pasos de muestreo; y `mini_vocos.fp16.onnx` (4,89 MB, FP16) es el vocoder neuronal que transforma espectrogramas mel de 100 bins en audio a 24 kHz mono. El repositorio incluye un `config.json` con el vocabulario de fonemas, estadísticas de normalización mel (`mel_mean`, `mel_std`) y parámetros de inferencia por defecto (`default_steps: 4`, `default_temp: 0.5`, `default_speed: 1.04`, `high_shelf_db: -3.0` a 7500 Hz).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre el uso de RLHF o DPO. La innovación técnica destacable es la combinación de Flow Matching en tan solo 4 pasos con un vocoder y backbone extremadamente compactos, lo que reduce el coste de inferencia hasta permitir ejecución en navegador.

## Capacidades

- Síntesis de voz en nepalí a partir de texto, con salida mono a 24 kHz.
- Generación de prosodia y fonética integrada en el backbone (el frontend G2P se documenta por separado en la guía de integración).
- Control de velocidad de habla (`default_speed: 1.04`) y temperatura de muestreo (`default_temp: 0.5`).
- Filtro de ecualización configurable (`high_shelf_db: -3.0` a 7500 Hz).
- Ejecución multiplataforma vía ONNX Runtime: Python, Node.js, C++ y Web (navegador).
- API de SDK web con carga de modelo y reproducción directa (`Sakhiya.load`, `voice.play`).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al no ser un modelo de lenguaje generativo general.

## Casos de uso

- Lectura de contenido web en nepalí: integración mediante el script `sakhiya.js` para sintetizar artículos o avisos directamente en el navegador, aprovechando el bajo tamaño (13,41 MB) y el RTF de 0,055x en CPU.
- Aplicaciones de accesibilidad para personas con discapacidad visual: conversión de texto a voz en nepalí en dispositivos de gama baja, sin requerir GPU ni conexión a servidores dedicados.
- Asistentes de voz embebidos en dispositivos: despliegue en Python, Node.js o C++ con ONNX Runtime para respuestas habladas en nepalí dentro de aplicaciones de escritorio o IoT.
- Generación de avisos y alertas en servicios públicos: producción de mensajes hablados en nepalí para sistemas de información meteorológica, sanitaria o de transporte, con la ventaja de inferencia rápida en CPU.
- Prototipado de sistemas de diálogo en nepalí: uso como capa TTS en pipelines de investigación en procesamiento de voz de bajo recursos, dado el licenciamiento gratuito para investigación.
- Producción de contenido educativo y material didáctico: síntesis de locuciones en nepalí para cursos y tutoriales, con la restricción de que el uso queda limitado a fines no comerciales según la licencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Closed-Loop WER | 13,78 % (benchmark de 32 prompts en nepalí) |
| Closed-Loop CER | 2,88 % (benchmark de 32 prompts en nepalí) |
| CPU Real-Time Factor (ONNX) | 0,055x |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (13,41 MB de pesos en total; la memoria real depende del framework y del tamaño de los buffers intermedios).
- El modelo está diseñado para ejecutarse en CPU: el RTF de 0,055x indica aproximadamente 18x más rápido que tiempo real en ONNX Runtime sobre CPU.
- GPU recomendadas: no se especifican; cualquier GPU compatible con ONNX Runtime (por ejemplo RTX 4090, A100 o H100) puede acelerar la inferencia, aunque no es necesaria.
- Cabe en cualquier GPU de consumo, y también en dispositivos sin GPU (navegador o CPU embebida).
- Opciones de despliegue: ONNX Runtime en Python, Node.js, C++ o Web; el SDK web `sakhiya.js` permite integración directa en páginas HTML.
- Latencia y throughput: el único dato disponible es el RTF de 0,055x en CPU; no se han publicado cifras de latencia absoluta ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakhiya Studio Mini | 7,9 M | Nepalí (`ne`) | no disponible | Sakhiya Preview Model License v2.0 (no comercial) | Hugging Face + demo web |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han facilitado datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la Sakhiya Preview Model License v2.0 limita el uso a fines no comerciales (personal, educativo e investigación), exige atribución (`Voice by Sakhiya` con enlace al repositorio) y prohíbe la redistribución de pesos modificados, el entrenamiento de otros modelos de voz con las salidas o los pesos, y la suplantación de identidad.
- Idioma único: el modelo solo soporta nepalí; no hay capacidades multilingües documentadas.
- Calidad acotada: el WER del 13,78 % en un benchmark de 32 prompts indica un margen de error no trivial en la síntesis, y no se han publicado evaluaciones con muestras más amplias.
- Sesgos conocidos: no se dispone de información sobre sesgos de género, acento o variantes dialectales del nepalí.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero sí puede haber artefactos acústicos o pronunciaciones incorrectas en entradas fuera de dominio.
- Restricción importante para producción: no es apto para despliegues comerciales sin negociar una licencia adicional; además, la condición de "preview" sugiere que la API y los pesos pueden cambiar.
- No se documentan garantías de estabilidad ni soporte de la versión del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikitHamal/sakhiya-studio-mini
- Repositorio en GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Licencia de los pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
