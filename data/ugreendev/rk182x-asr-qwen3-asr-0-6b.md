# UGREENDEV/RK182X-ASR-Qwen3-ASR-0.6B

## Resumen

RK182X-ASR-Qwen3-ASR-0.6B es una conversión a formato RKNN del modelo de reconocimiento automático de voz Qwen3-ASR-0.6B (0,6 mil millones de parámetros) de Qwen, publicada por el usuario UGREENDEV. El objetivo es ejecutar ASR sobre los aceleradores NPU Rockchip RK1820 y RK1828, chips orientados a dispositivos de borde (edge), mediante el runtime RKNN v1.1.0.

La conversión cuantiza tanto el codificador como el decodificador tipo LLM a w4a16 (pesos de 4 bits, activaciones de 16 bits) y ofrece dos configuraciones: offline y online, ambas con 8 núcleos NPU asignados al encoder y 8 al LLM. El repositorio ocupa 1,5 GB e incluye checksums SHA-256 para verificar la integridad de los ficheros antes del despliegue.

Su relevancia radica en que permite desplegar un modelo ASR basado en arquitectura transformer-LLM en hardware Rockchip de bajo consumo, algo poco habitual, ya que la mayoría de conversiones de este tipo se limitan a GGUF para CPU/GPU o a formatos propietarios de otros fabricantes de NPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con decodificador tipo LLM (modelo base Qwen3-ASR-0.6B) |
| Parámetros totales | 0,6 mil millones (según el nombre del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | w4a16 (encoder y LLM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0); configuraciones offline y online |

## Arquitectura y entrenamiento

El modelo es una conversión del Qwen3-ASR-0.6B, un sistema de reconocimiento automático de voz que combina un encoder de audio con un decodificador de lenguaje de 0,6B parámetros. La conversión a RKNN mantiene esa estructura en dos componentes separados (encoder y LLM), cada uno cuantizado a w4a16 y mapeado a 8 núcleos NPU en los chips RK1820 y RK1828.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco se detallan innovaciones técnicas específicas de la conversión más allá de la cuantización w4a16 y la separación encoder/LLM para el reparto de núcleos NPU. La model card indica que existen dos configuraciones (offline y online) con runtime RKNN v1.1.0, pero no describe sus diferencias funcionales.

## Capacidades

- Reconocimiento automático de voz (ASR): transcripción de audio a texto, tarea principal del modelo.
- Procesamiento conversacional: la etiqueta `conversational` sugiere soporte de interacción por turnos, aunque no se detalla.
- Ejecución en NPU Rockchip RK1820 y RK1828 mediante RKNN Runtime v1.1.0.
- Dos modos de despliegue: configuración offline y configuración online.
- Verificación de integridad mediante SHA-256.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción en dispositivos de borde: el modelo se ejecuta sobre NPU RK1820/RK1828, lo que permite integrar ASR en hardware embebido con bajo consumo, adecuado para dispositivos IoT, altavoces inteligentes o terminales industriales sin conexión a la nube.
- Subtitulado local de vídeo o audio: al ser un modelo de 0,6B cuantizado a w4a16, puede procesar flujos de audio en tiempo real o casi real en equipos con NPU Rockchip, generando subtítulos sin enviar datos a servidores externos.
- Asistentes de voz embebidos: la etiqueta conversacional y el tamaño reducido permiten construir asistentes por voz en dispositivos con RK1820/RK1828, gestionando la transcripción de las intervenciones del usuario.
- Cumplimiento normativo y privacidad: al ejecutarse íntegramente en local sobre NPU, el audio no sale del dispositivo, lo que facilita el cumplimiento de normativas de protección de datos en entornos sanitarios, jurídicos o corporativos.
- Automatización de actas y notas de reuniones: en un dispositivo con RK1828 se puede transcribir audio grabado en local y posteriormente procesar el texto con otro modelo, evitando el envío de conversaciones confidenciales a servicios externos.
- Sistemas de dictado en aplicaciones de campo: técnicos o inspectores que trabajan sin conectividad pueden dictar informes que se transcriben en el propio dispositivo con el modelo RKNN, reduciendo la dependencia de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: NPU Rockchip RK1820 o RK1828; el modelo no está pensado para ejecutarse en CPU ni GPU convencionales en formato RKNN.
- Runtime: RKNN Runtime v1.1.0 y driver compatible; verificar la versión del dispositivo con `rknn-smi -v`.
- Núcleos NPU: 8 para el encoder y 8 para el LLM en ambas configuraciones (offline y online).
- VRAM/RAM estimada: no disponible; el repositorio completo ocupa 1,5 GB, pero el consumo en ejecución no se detalla.
- Opciones de despliegue: exclusivamente mediante RKNN Runtime sobre los chips soportados; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| RK182X-ASR-Qwen3-ASR-0.6B | 0,6B | No disponible | RKNN | Apache 2.0 | NPU RK1820/RK1828 |
| Qwen3-ASR-0.6B (base) | 0,6B | No disponible | Safetensors (original) | Apache 2.0 | GPU/CPU genéricos |
| Whisper small | 244M | 30 s de audio por ventana | Safetensors/GGUF | MIT | GPU/CPU genéricos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del hardware Rockchip RK1820/RK1828 y del RKNN Runtime v1.1.0; no es portable a otras plataformas sin reconversión.
- La cuantización w4a16 puede degradar la precisión de transcripción respecto al modelo base en fp16/bf16; no se publican métricas de la pérdida de calidad.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe sin verificar el modelo base.
- Longitud de contexto no disponible, lo que dificulta planificar audio de larga duración.
- Riesgo de alucinación inherente a los modelos de lenguaje que componen el decodificador, especialmente en audio con ruido o habla solapada.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el RKNN Toolkit y RKNN Runtime tienen sus propios términos de licencia que también aplican.
- Es necesario verificar los checksums SHA-256 antes del despliegue; usar ficheros de configuraciones distintas mezclados puede provocar fallos.
- El repositorio tiene pocas descargas (328) y ningún like, lo que indica una validación comunitaria limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-ASR-Qwen3-ASR-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
