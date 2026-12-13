# Topurrra/Qwen3.5-4B-VKLM

## Resumen

Qwen3.5-4B-VKLM es una conversión a formato `.vklm` de Qwen3.5-4B-Heretic, una variante abliterada (sin capas de rechazo) del modelo base Qwen/Qwen3.5-4B de Alibaba. La publica el usuario Topurrra con el objetivo de ofrecer una build de 4 bits lista para ejecutarse en el motor de inferencia vkllm, un runtime minimalista de aproximadamente 1 MB escrito en C11 sobre Vulkan, sin dependencias externas, que funciona en GPU de NVIDIA, AMD, Intel y también en CPU.

El modelo mantiene la arquitectura del Qwen3.5-4B original (transformer denso de 4.000 millones de parámetros), pero se distribuye ya cuantizado en Q4 con predicción multi-token (MTP) incorporada y un modelo borrador DFlash opcional para decodificación especulativa. El paquete completo ocupa unos 3,8 GB en el repositorio, con el archivo principal de pesos en torno a 3,1 GB y el borrador DFlash de unos 674 MB.

Su relevancia es fundamentalmente práctica: demuestra que un modelo de 4B puede ejecutarse íntegramente en una GPU de consumo con 4 GB o más de VRAM (por ejemplo, una RTX 4060 de 8 GB) a velocidades de decodificación de 60-67 tok/s en modo greedy, sin necesidad de CUDA, PyTorch ni toolchains de Python. Es una opción interesante para despliegues locales en Windows o Linux con hardware heterogéneo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), con MTP incorporado en la build vklm |
| Parámetros totales | 4 000 millones (aproximado, según el nombre del modelo base) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4 (mlp q4, dense q4) en formato `.vklm` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.vklm` (formato propio de vkllm); borrador DFlash en `.dflash` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer denso de la familia Qwen3.5. Sobre él se aplicó una abliteración mediante `heretic-llm`, una técnica que elimina o atenúa la dirección de rechazo en el espacio de activaciones para reducir las negativas del modelo ante ciertas peticiones. Posteriormente se convirtió a formato `.vklm` en cuantización Q4, con las capas MLP y densas cuantizadas a 4 bits, y se le incorporó predicción multi-token (MTP) integrada.

El paquete incluye además un modelo borrador DFlash (convertido desde `z-lab/Qwen3.5-4B-DFlash`) que actúa como draft model para decodificación especulativa, lo que permite acelerar la generación a costa de un pequeño consumo adicional de VRAM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento general, heredadas del Qwen3.5-4B base.
- Ejecución local en GPU de consumo y CPU mediante el motor vkllm (Vulkan, C11, sin dependencias).
- Predicción multi-token (MTP) integrada para acelerar la decodificación.
- Decodificación especulativa opcional mediante el modelo borrador DFlash.
- Soporte de cuantización Q4 con todas las capas en GPU (32/32 capas en el ejemplo de la model card).
- Comportamiento abliterado: menor tendencia a rechazar peticiones, lo que puede ser útil en entornos de investigación y creativos.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo específicas en la información disponible.

## Casos de uso

- Inferencia local en GPU de consumo: con unos 3,5 GB de VRAM ocupados, el modelo cabe en tarjetas de 4 GB o más (RTX 4060, RTX 3050, etc.) y permite ejecutar un LLM de 4B sin CUDA ni PyTorch, usando solo Vulkan.
- Despliegue en hardware heterogéneo: al funcionar sobre Vulkan, se puede ejecutar en GPU de NVIDIA, AMD e Intel, así como en CPU, lo que facilita entornos con hardware mixto o equipos sin GPU dedicada.
- Prototipado rápido en Windows: el binario `vkllm.exe` y la descarga vía `hf download` permiten tener un modelo operativo en minutos, útil para demos y pruebas de concepto.
- Investigación sobre abliteración: permite estudiar el comportamiento de un modelo sin capas de rechazo en tareas de generación libre, análisis de sesgos y evaluación de seguridad.
- Generación de texto asistida en local con baja latencia: los 60-67 tok/s en greedy sobre una RTX 4060 son suficientes para asistentes de escritura, resumen o chat en tiempo real.
- Aceleración mediante decodificación especulativa: el borrador DFlash permite experimentar con MTP y decodificación especulativa en un runtime ligero, útil para benchmarking de técnicas de aceleración.
- Educación y experimentación con motores de inferencia: vkllm es un motor pequeño y legible, y este modelo sirve como caso práctico para entender cuantización Q4 y ejecución en Vulkan.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4060 de 8 GB con Vulkan puro y Tensor Cores:

| Métrica | Valor |
|---|---|
| Prefill (260 tokens) | 505–526 tok/s |
| Prefill (31 tokens) | 398 tok/s |
| Decode (400 tokens, greedy) | 60–67 tok/s |
| Decode (400 tokens, temp 1.0) | ~40–45 tok/s |
| VRAM utilizada | ~3,5 GB (32/32 capas en GPU) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~3,5 GB para el modelo principal en Q4 con todas las capas en GPU; el borrador DFlash añade ~674 MB adicionales si se usa decodificación especulativa.
- GPU recomendadas: RTX 4060 8 GB (medida de referencia), cualquier GPU con 4 GB o más de VRAM y soporte Vulkan (NVIDIA, AMD, Intel).
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB o más; con 8 GB hay margen para el borrador DFlash y contexto adicional.
- Opciones de despliegue: exclusivamente el motor vkllm (binario `vkllm.exe` en Windows o compilación con `make` en Linux). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 505-526 tok/s y decode de 60-67 tok/s en RTX 4060; en GPU de gama inferior o CPU el rendimiento será considerablemente menor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-VKLM (este) | ~4B | No disponible | `.vklm` Q4 | Apache-2.0 | Abliterado, motor vkllm, Vulkan |
| Qwen/Qwen3.5-4B | ~4B | No disponible | safetensors | Apache-2.0 | Modelo base original, sin abliterar |
| Qwen3.5-4B-Heretic | ~4B | No disponible | safetensors | Apache-2.0 | Variante abliterada del base |
| z-lab/Qwen3.5-4B-DFlash | ~4B | No disponible | `.dflash` | No disponible | Modelo borrador para decodificación especulativa |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina o atenúa las capas de rechazo, lo que puede aumentar la probabilidad de generar contenido inapropiado, sesgado o dañino; no es recomendable para aplicaciones de producción orientadas al público sin filtros adicionales.
- Riesgo de alucinación inherente a un modelo de 4B; la cuantización Q4 puede degradar ligeramente la calidad respecto al modelo en precisión completa.
- No se dispone de información sobre la longitud de contexto soportada ni sobre los idiomas cubiertos; el soporte multilingüe no está garantizado más allá de lo que ofrezca el modelo base.
- El formato `.vklm` es propietario de vkllm y no es compatible con los runtimes habituales (llama.cpp, vLLM, Ollama, TGI); migrar a otro motor requiere reconvertir desde el modelo base.
- El proyecto vkllm es de un único autor y muy reciente (0 descargas, 0 likes en el momento de la ficha); la madurez y el soporte a largo plazo son limitados.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen3.5-4B y del proceso de abliteración para uso comercial.
- El rendimiento medido corresponde a una RTX 4060; en GPU de gama baja o CPU la latencia puede ser mucho mayor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Topurrra/Qwen3.5-4B-VKLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Motor vkllm: https://github.com/topurrra/vkllm
- Modelo borrador DFlash: https://huggingface.co/z-lab/Qwen3.5-4B-DFlash
