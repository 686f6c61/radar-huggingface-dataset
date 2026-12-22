# ryugyosoft/Nemotron-Labs-Cascade-3-30B-A3B-onw

## Resumen

Nemotron-Labs Cascade-3 30B-A3B-onw es una conversión del modelo Nemotron-Labs Cascade-3 30B-A3B de NVIDIA, adaptada por ryugyosoft para ejecutarse en las NPU de Intel mediante la aplicación onw (a partir de la versión 3.18.0). El modelo original emplea una arquitectura híbrida Nemotron-H que combina capas Mamba-2 (23 capas), capas MoE (23 capas) y capas de atención (6 capas), con un total de 30.000 millones de parámetros y aproximadamente 3.000 millones activos por token.

La conversión está cuantizada a INT4 en los expertos enrutados, expertos compartidos y proyecciones de entrada de las capas Mamba, con corrección de error mediante GPTQ y rotación Hadamard; las proyecciones de salida de Mamba y las proyecciones de atención se mantienen en INT8. El resultado es un paquete de 16,4 GB que puede ejecutarse en cualquier NPU de Intel, desde Meteor Lake y Arrow Lake (NPU 3720) hasta Panther Lake (NPU 5010), con soporte de streaming desde SSD cuando la memoria es insuficiente.

Su relevancia radica en que permite ejecutar un modelo MoE de 30.000 millones de parámetros en portátiles con NPU integrada, con velocidades de generación de entre 8 y 25 tokens por segundo según la plataforma, y con soporte de modo de razonamiento y llamada a herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Nemotron-H híbrida: 23 capas Mamba-2, 23 capas MoE y 6 capas de atención |
| Parámetros totales | 30B |
| Parámetros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 (expertos y proyecciones de entrada de Mamba, con rotación Hadamard y corrección GPTQ), INT8 (proyecciones de salida de Mamba y proyecciones de atención) |
| Idiomas soportados | ja, en |
| Licencia | OpenMDW License Agreement, version 1.1 |
| Formato de pesos | Formato propietario de onw: `experts.bin`, `shared.bin`, grafos OpenVINO `seg*.xml` y `seg*.bin` |

## Arquitectura y entrenamiento

El modelo original de NVIDIA utiliza la arquitectura Nemotron-H, que combina capas de espacio de estados Mamba-2 con capas de mezcla de expertos (MoE) y capas de atención clásica. En concreto, cuenta con 23 capas Mamba-2, 23 capas MoE (con 128 expertos enrutados más un experto compartido, activando 6 expertos por token) y 6 capas de atención. Esta combinación reduce el coste computacional por token frente a un transformer denso equivalente, manteniendo la capacidad de modelado de contexto largo propia de Mamba.

La conversión realizada por ryugyosoft para onw aplica una cuantización específica: los expertos enrutados, los expertos compartidos y las proyecciones de entrada de las capas Mamba se rotan con Hadamard en grupos de 64 canales y se cuantizan a INT4 por canal, con corrección del error de cuantización mediante GPTQ. Sin la rotación, la divergencia KL frente a la referencia en llama.cpp Q8_0 sería de 0,17 a 0,20; con ella se reduce a 0,071 en inglés y 0,074 en japonés. Las proyecciones de salida de Mamba, más sensibles a la cuantización, se mantienen en INT8 con escalas de 128 elementos, al igual que las proyecciones de atención. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Modo de razonamiento (etiquetas think) para tareas que requieren pensamiento intermedio.
- Llamada a herramientas (tool calling / function calling).
- Razonamiento multi-paso y uso en flujos agénticos.
- Ejecución en NPU de Intel mediante OpenVINO, con descarga y ejecución de expertos bajo demanda.
- Streaming de expertos desde SSD cuando la memoria es insuficiente.
- Servidor con API compatible con OpenAI para integración con aplicaciones externas.
- Ejecución paralela de expertos en CPU (AVX-VNNI, 8 bits) y NPU, con reparto automático según la carga.

## Casos de uso

- Asistente conversacional local en portátiles con NPU Intel: el modelo puede gestionar conversaciones multi-turno en inglés y japonés desde la aplicación onw, sin necesidad de GPU dedicada ni conexión a la nube, con velocidades de 8 a 25 tokens por segundo según la plataforma.
- Agente con llamada a herramientas en entornos de escritorio: gracias al soporte de tool calling y modo de razonamiento, puede integrarse en asistentes que consulten APIs locales o ejecuten acciones sobre el sistema operativo.
- Automatización de tareas en japonés e inglés: la cuantización preserva la calidad en ambos idiomas (KL de 0,071 en inglés y 0,074 en japonés), lo que permite usarlo en aplicaciones de atención al cliente o procesamiento documental bilingüe.
- Servidor local con API compatible con OpenAI: onw expone el modelo como endpoint compatible con OpenAI, lo que facilita conectarlo a frameworks de orquestación de agentes o a aplicaciones existentes que ya consumen esa interfaz.
- Prototipado y evaluación de modelos MoE en hardware de bajo consumo: investigadores pueden probar un MoE de 30.000 millones de parámetros en portátiles con NPU, con streaming desde SSD, para estudiar el comportamiento de arquitecturas híbridas Mamba+MoE en condiciones reales.
- Despliegue en entornos con restricciones de memoria: el mecanismo de streaming de expertos desde SSD permite ejecutar el modelo en equipos con 16 GB de memoria (como Lunar Lake), manteniendo una velocidad de 8 a 9 tokens por segundo.
- Inferencia offline en dispositivos sin GPU: al ejecutarse íntegramente en NPU y CPU, es adecuado para escenarios de privacidad donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son métricas de velocidad y fidelidad de cuantización:

| Métrica | Panther Lake (NPU 5010) | Lunar Lake (16 GB) | Arrow Lake (NPU 3720) |
|---|---|---|---|
| Generación de texto | ~25 tok/s | 8-9 tok/s | ~8,5 tok/s |
| Prompt de 1,2K tokens | ~560 tok/s | ~230 tok/s | ~217 tok/s |
| Prompt de 2K tokens | 730-740 tok/s | ~490 tok/s | no disponible |
| KL frente a llama.cpp Q8_0 (inglés) | 0,071 | no disponible | no disponible |
| KL frente a llama.cpp Q8_0 (japonés) | 0,074 | no disponible | no disponible |

## Requisitos de hardware

- VRAM/memoria estimada: descarga de 16,5 GB y uso de memoria de aproximadamente 18 GB en Panther Lake (con 15,9 GB de memoria NPU). En equipos con menos memoria, los expertos se leen desde SSD.
- GPU recomendadas: no aplica; el modelo está diseñado para NPU de Intel (Meteor Lake, Arrow Lake con NPU 3720, Lunar Lake, Panther Lake con NPU 5010).
- Cabe en hardware de consumo: sí, en portátiles con NPU Intel. Para Lunar Lake y posteriores existe una variante adicional con pesos no-expertos en NF4 (`Nemotron-Labs-Cascade-3-30B-A3B-nf4-onw`).
- Opciones de despliegue: aplicación onw (versión 3.18.0 o superior), que expone el modelo como servidor con API compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: generación de ~25 tok/s en Panther Lake, 8-9 tok/s en Lunar Lake y ~8,5 tok/s en Arrow Lake; procesamiento de prompt de ~560 tok/s (1,2K tokens) en Panther Lake, ~230 tok/s en Lunar Lake y ~217 tok/s en Arrow Lake.
- Nota: la primera carga requiere compilación para NPU y es más lenta que las posteriores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs Cascade-3 30B-A3B-onw | 30B totales, ~3B activos | no disponible | OpenMDW 1.1 | Hugging Face (formato onw para NPU Intel) |
| Nemotron-Labs Cascade-3 30B-A3B (original NVIDIA) | 30B totales, ~3B activos | no disponible | OpenMDW 1.1 | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B-nf4-onw | 30B totales, ~3B activos | no disponible | OpenMDW 1.1 | Hugging Face (variante NF4 para Lunar Lake y posteriores) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés y japonés; no hay información sobre otros idiomas.
- La longitud de contexto no está especificada en la información disponible.
- La cuantización INT4 introduce una divergencia KL de 0,071 (inglés) y 0,074 (japonés) frente a la referencia Q8_0, lo que puede afectar a tareas sensibles a la precisión.
- El formato de pesos es propietario de onw y depende de OpenVINO y de la NPU de Intel; no es portable a GPU NVIDIA, AMD ni a otros runtimes estándar.
- Requiere la aplicación onw 3.18.0 o superior y compilación inicial para NPU, lo que añade latencia en la primera carga.
- En equipos con memoria insuficiente, el streaming de expertos desde SSD puede degradar el rendimiento.
- La licencia OpenMDW 1.1 es una licencia "other" con términos específicos; es necesario revisar el texto completo antes de un uso comercial.
- No se han publicado datos de sesgos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- El repositorio tiene solo 34 descargas y 0 likes, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/Nemotron-Labs-Cascade-3-30B-A3B-onw
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Variante NF4 para Lunar Lake y posteriores: https://huggingface.co/ryugyosoft/Nemotron-Labs-Cascade-3-30B-A3B-nf4-onw
- Aplicación onw: https://huggingface.co/ryugyosoft/onw
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
