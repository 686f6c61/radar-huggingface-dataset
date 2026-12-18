# zelusmeetai/LFM3-Audio-2B-Q4_0-GGUF

## Resumen

LFM3-Audio-2B-Q4_0-GGUF es una cuantizacion en formato GGUF puro Q4_0 del modelo LFM3-Audio-2B de LiquidAI, publicada por el usuario zelusmeetai. El modelo original es un modelo multimodal de audio y texto de aproximadamente 1.730 millones de parametros (1.728.801.600 segun los metadatos del Hub), disenado para inferencia en dispositivo (on-device) con llama.cpp. Esta version concreta mantiene todos los pesos cuantizables en bloques Q4_0, a diferencia de los GGUF publicados originalmente por LiquidAI que mezclan tipos de cuantizacion.

La relevancia de esta variante es tecnica: el backend Qualcomm Hexagon (NPU) de llama.cpp y las pruebas automaticas de GPU requieren pesos en bloques Q4_0 puros, por lo que esta publicacion resuelve un requisito de compatibilidad que los GGUF oficiales no cubren. El archivo pesa 982.035.424 bytes (aproximadamente 0,98 GB) y se genero con `llama-quantize` de la release b13368 de llama.cpp a partir del GGUF Q8_0 oficial.

Se distribuye bajo la LFM Open License v1.0, que permite uso comercial por debajo de los 10 millones de dolares de ingresos anuales. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-Audio-2B de LiquidAI; arquitectura concreta no detallada en la informacion disponible) |
| Parametros totales | 1.728.801.600 (aproximadamente 1,73 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (todos los pesos cuantizables en bloques Q4_0) |
| Idiomas soportados | no disponibles |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (archivo `LFM3-Audio-2B-Q4_0.gguf`, 982.035.424 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base LFM3-Audio-2B en la documentacion proporcionada. Por el nombre y la modalidad declarada (conversacional, con capacidad de audio), se trata de un modelo multimodal de audio y texto, pero no se detallan el tipo de transformer, la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion concreta no reside en el entrenamiento, sino en el proceso de cuantizacion: se parte del GGUF Q8_0 oficial de LiquidAI (commit `16545e15b5d3a32fb419bc7a35a5874eff7ff830`, SHA-256 `d4e36902ba8f0ee7b333596030a59d650f88ac76660b4d9ba5ff77c3c2258fc0`) y se re-cuantiza con el comando `llama-quantize --allow-requantize --pure LFM3-Audio-2B-Q8_0.gguf LFM3-Audio-2B-Q4_0.gguf Q4_0`. La bandera `--pure` garantiza que todos los bloques cuantizables queden en Q4_0, lo que permite usar el backend Hexagon NPU de llama.cpp y las pruebas de autodiagnostico de GPU.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (el tag `conversational` figura en los metadatos del Hub).
- Procesamiento de audio: el modelo base es LFM3-Audio-2B, orientado a tareas que combinan audio y texto, aunque la model card no detalla las tareas exactas.
- Inferencia on-device mediante llama.cpp, con soporte de backend Qualcomm Hexagon NPU y GPU.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio adicional: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz en dispositivo: el modelo, al ser un LFM3-Audio de 1,73 B en Q4_0 (menos de 1 GB), puede desplegarse en moviles o dispositivos embebidos para transcripcion y respuesta conversacional sin conexion a la nube, aprovechando el backend Hexagon NPU de llama.cpp.
- Pruebas de compatibilidad de llama.cpp en hardware Qualcomm: esta cuantizacion existe precisamente para validar el backend Hexagon NPU y las pruebas de autodiagnostico de GPU, por lo que es adecuada como artefacto de CI en proyectos que integran llama.cpp.
- Aplicaciones de accesibilidad offline: subtitulado o asistencia auditiva en tiempo real en dispositivos sin conectividad, dado el reducido tamano del archivo y la naturaleza multimodal de audio.
- Prototipado rapido de pipelines de audio-texto: investigadores que necesitan evaluar LFM3-Audio-2B en local con llama.cpp pueden usar esta version Q4_0 para reducir el consumo de memoria frente al Q8_0 oficial.
- Despliegue en entornos con memoria muy limitada: con aproximadamente 1 GB de pesos, el modelo cabe en dispositivos con 2-4 GB de RAM, lo que facilita integraciones en Raspberry Pi o similares (sujeto a soporte del backend).
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion de calidad entre Q8_0 y Q4_0 puro en tareas de audio y texto, ya que ambas versiones derivan del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para los pesos en Q4_0, mas el overhead de contexto y buffers de llama.cpp (estimacion orientativa de 1,5-2 GB en total, no confirmada en la documentacion).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: el tamano del archivo (menos de 1 GB) sugiere que cabe en GPUs de consumo con 4 GB o mas de VRAM, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: llama.cpp (formato GGUF, con soporte de backend Qualcomm Hexagon NPU y GPU), y cualquier runtime compatible con GGUF como Ollama o llama-cpp-python.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Audio-2B-Q4_0-GGUF (esta ficha) | 1,73 B | no disponible | GGUF Q4_0 puro | LFM Open License v1.0 | Hugging Face (0 descargas) |
| LiquidAI/LFM3-Audio-2B-GGUF (Q8_0 oficial) | 1,73 B | no disponible | GGUF Q8_0 (tipos mixtos) | LFM Open License v1.0 | Hugging Face (oficial) |
| LiquidAI/LFM3-Audio-2B (pesos originales) | 1,73 B | no disponible | safetensors (presumible) | LFM Open License v1.0 | Hugging Face (oficial) |

La diferencia principal entre esta cuantizacion y el GGUF oficial es el tipo de bloques: Q4_0 puro frente a tipos mixtos, lo que habilita el backend Hexagon NPU. No se dispone de datos de rendimiento comparativo entre ambas versiones.

## Limitaciones y advertencias

- La cuantizacion Q4_0 introduce perdida de precision frente al Q8_0 o a los pesos originales; no se han publicado evaluaciones de la degradacion resultante.
- El repositorio tiene 0 descargas y 0 likes, y fue creado por un usuario tercero (zelusmeetai), no por LiquidAI; no hay validacion comunitaria del artefacto.
- La licencia LFM Open License v1.0 restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dolares; por encima de ese umbral se requiere licencia adicional de LiquidAI.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto, lo que limita la evaluacion de su idoneidad en produccion.
- El uso del backend Hexagon NPU depende de la version de llama.cpp (se genero con la release b13368) y del hardware Qualcomm concreto; la compatibilidad no esta garantizada en todas las plataformas.
- El modelo base es de audio y texto; no hay informacion sobre capacidades de vision, tool calling o agentes, por lo que no deben asumirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/LFM3-Audio-2B-Q4_0-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- GGUF oficial de LiquidAI: https://huggingface.co/LiquidAI/LFM3-Audio-2B-GGUF
- Licencia LFM Open License v1.0: archivo `LICENSE` en el repositorio del modelo base
