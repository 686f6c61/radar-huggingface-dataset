# nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit

## Resumen

Qwen4-35B-A3B-Unbound v2.0 (MLX-8bit) es una conversión cuantizada a 8 bits en formato MLX del modelo Qwen4-35B-A3B-Unbound v2.0, publicada por nokeep labs bajo el identificador `nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit`. Se trata de una variante del modelo base Qwen4-35B-A3B de Alibaba (familia Qwen4) sometida a un pipeline propietario de edición de pesos y alineación post-entrenamiento orientado a reducir los rechazos ante instrucciones sensibles, manteniendo las capacidades originales de código, herramientas, visión y decodificación especulativa.

La arquitectura es un transformer con mezcla de expertos (MoE) de 35 000 millones de parámetros totales y 3000 millones activos por token, con soporte multimodal de entrada imagen-texto y un módulo MTP (multi-token prediction) incluido en el repositorio (`model-mtp.safetensors`). El pipeline declarado es `image-text-to-text`, y la conversión MLX-8bit ocupa 56,67 GiB en 12 shards de safetensors, pensada para equipos Apple Silicon con 96 GB o más de memoria unificada.

Es relevante porque permite ejecutar localmente en Mac un modelo MoE multimodal de gran tamaño en 8 bits con `mlx-vlm`, y porque se publica con licencia Apache 2.0 más fichero NOTICE, lo que habilita uso comercial, redistribución y despliegue en API propia. El autor advierte explícitamente de que el modelo sigue instrucciones dañinas y no aplica rechazos de seguridad por capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal imagen-texto, con módulo MTP |
| Parametros totales | 35B (según el identificador; el recuento no está verificado) |
| Parametros activos | 3B (según el identificador; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit (único formato publicado en este repositorio) |
| Idiomas soportados | Inglés y chino según etiquetas; la model card menciona verificación en inglés, alemán y ruso; el resto no disponible |
| Licencia | Apache 2.0 (con fichero NOTICE) |
| Formato de pesos | safetensors (MLX), 12 shards, más `model-mtp.safetensors` |

Otros datos del repositorio: 29 ficheros verificados con SHA-256, 56,67 GiB de pesos, tamaño total del repositorio 281,2 GB, creado el 2026-12-07 y actualizado el 2026-12-22, con 3956 descargas y 6 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base es `nokeepai/Qwen4-35B-A3B-Unbound` (v2.0), una reconstrucción independiente a partir de los pesos oficiales BF16 de `Qwen/Qwen4-35B-A3B`. La arquitectura es de mezcla de expertos con 35B parámetros totales y 3B activos, e incluye un procesador multimodal (`Qwen4Processor`) y un módulo de predicción multi-token (`model-mtp.safetensors`, 870,4 MiB) que sugiere soporte de decodificación especulativa. Las etiquetas del repositorio incluyen `qwen4_moe`, `moe`, `unbound` y `uncensored`.

Según la model card, nokeep labs aplicó un pipeline propietario de edición de pesos y alineación post-entrenamiento para reducir los rechazos ante solicitudes sensibles manteniendo intactas las capacidades de código, uso de herramientas, visión y MTP, sin sobrecoste en tiempo de ejecución. Los algoritmos de edición de pesos, las recetas de entrenamiento, el código y los conjuntos de datos propietarios no se han publicado; solo se liberan los pesos completos. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. La cuantización a 8 bits se realizó directamente desde los pesos BF16 verificados de la versión 2.0, con verificación en vivo mediante `mlx-vlm` en tres pruebas (inglés, alemán y ruso).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia (`chat_template.jinja`).
- Capacidad multimodal de entrada imagen-texto (pipeline `image-text-to-text`, con `preprocessor_config.json` y `video_preprocessor_config.json`, lo que indica también soporte de vídeo en el preprocesado).
- Razonamiento y generación de código según las capacidades heredadas del modelo base; el autor declara que el rendimiento en código y herramientas permanece intacto.
- Soporte de tool calling y function calling (declarado como intacto tras la edición de pesos).
- Decodificación especulativa mediante el módulo MTP incluido en el repositorio.
- Capacidades multilingües: inglés, chino, alemán y ruso verificados en pruebas; el conjunto completo de idiomas no está disponible.
- Modo de bajo rechazo ("uncensored"): responde a instrucciones sensibles o dañinas sin negativas por capas.
- Formato alternativo de tokenizador en `tokenizer-compat/` para compatibilidad con distintas herramientas.

## Casos de uso

- **Investigación sobre alineación y seguridad en IA:** el modelo permite estudiar el efecto de la edición de pesos sobre la tasa de rechazo, comparando directamente con el base BF16 sin editar y midiendo el compromiso entre utilidad y comportamiento dañino.
- **Generación de código en local sobre Apple Silicon:** con 3B parámetros activos y cuantización 8-bit en MLX, un Mac de 96 GB puede ejecutar el modelo para asistencia de programación en un entorno completamente offline, útil en entornos con requisitos de confidencialidad.
- **Procesamiento de documentos con imagen:** el pipeline imagen-texto permite extraer texto y estructura de capturas, formularios o figuras, integrándolo en un flujo de digitalización de archivo sin depender de API externas.
- **Análisis de vídeo o fotogramas:** la presencia de `video_preprocessor_config.json` y del procesador multimodal permite clasificar o describir secuencias de fotogramas en tareas de inspección visual o etiquetado de conjuntos de datos.
- **Agentes con uso de herramientas:** el soporte de function calling y decodificación especulativa reduce latencia en bucles agénticos multi-paso ejecutados en local, por ejemplo para automatizar consultas a APIs internas.
- **Evaluación de modelos MoE cuantizados:** este repositorio sirve como referencia para medir la degradación de un MoE multimodal al pasar a 8 bits, con sumas SHA-256 publicadas y tres pruebas de verificación en vivo.
- **Atención al cliente o generación de contenido sin filtros por defecto:** en entornos controlados con moderación propia añadida por la aplicación, el modelo responde sin rechazos por capas, lo que puede interesar a quien gestiona un sistema con política de contenido centralizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible de este repositorio. La model card indica que las 16 pruebas comparativas en BF16, las tablas de chat en 10 idiomas y el desglose de `unboundBench v3` se encuentran en la model card del modelo BF16 (`nokeepai/Qwen4-35B-A3B-Unbound`), no en esta ficha. La única verificación de rendimiento registrada en este repositorio es la prueba en vivo con `mlx-vlm` superada en 3 de 3 casos (inglés, alemán, ruso).

## Requisitos de hardware

- **Memoria:** 56,67 GiB de pesos en 8 bits; la model card especifica Macs con 96 GB o más de memoria unificada. Para el contexto y el estado de inferencia hace falta margen adicional, por lo que 96 GB es el requisito realista mínimo.
- **GPU recomendadas:** Apple Silicon de gama alta, M3/M4 Ultra y configuraciones de 96 GB o más. No es ejecutable en GPUs NVIDIA con MLX; para ello sería necesario un formato GGUF o safetensors estándar.
- **¿Cabe en GPU de consumo?** No en GPUs de consumo con 8-24 GB de VRAM: 56,67 GiB excede la capacidad de RTX 4090 (24 GB), RTX 5090 y similares. Solo es viable en placas de memoria unificada grande o en GPUs de centro de datos con 80 GB si se convirtiera a otro runtime.
- **Opciones de despliegue:** `mlx-vlm` es el runtime verificado (versión recomendada: `pip install -U mlx-vlm`), con descarga mediante `hf download nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit --revision v2.0`. No se han publicado configuraciones para vLLM, llama.cpp, Ollama o TGI en este repositorio.
- **Latencia y throughput:** no disponibles. El autor menciona "zero runtime overhead" respecto al modelo sin editar, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v2.0 (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 + NOTICE | HF (mismo autor) |
| Qwen4-35B-A3B (oficial) | 35B totales / 3B activos | no disponible | no disponible | no disponible | HF (`Qwen/Qwen4-35B-A3B`) |
| Qwen4-35B-A3B-Unbound-MLX-8bit | 35B totales / 3B activos | no disponible | MLX 8-bit | Apache 2.0 + NOTICE | HF (este repositorio) |

Los dos modelos comparables directos son la versión BF16 del mismo autor y el modelo oficial de Alibaba. Las tres comparten arquitectura MoE multimodal; las diferencias principales son el formato de pesos y el pipeline de edición de pesos, que solo aplican las variantes "Unbound". No hay modelos alternativos de otros autores con los que comparar parámetros, contexto y rendimiento en la información disponible.

## Limitaciones y advertencias

- **Ausencia de rechazos de seguridad:** el propio autor advierte de que el modelo sigue instrucciones dañinas y responde a solicitudes sensibles sin negativas por capas. Es imprescindible añadir moderación y controles de aprobación independientes antes de exponerlo a usuarios finales o de conectarlo a herramientas.
- **Riesgo de alucinación:** no se publican tasas de fidelidad ni evaluaciones de veracidad; como el resto de la familia, es un generador de texto probabilístico y requiere verificación en usos críticos.
- **Datos de entrenamiento no transparentes:** la receta de edición de pesos, los datos y el código son propietarios, por lo que no se puede auditar qué sesgos o comportamientos se introdujeron.
- **Contexto y rendimiento no documentados:** no hay longitud de contexto publicada ni cifras de latencia o throughput en este repositorio.
- **Idiomas:** la verificación en vivo solo cubre inglés, alemán y ruso, y las etiquetas declaran inglés y chino; el comportamiento en español no está verificado.
- **Ecosistema restringido:** el formato MLX 8-bit solo funciona en Apple Silicon con `mlx-vlm`; no es portable a vLLM, llama.cpp ni Ollama sin reconversión.
- **Licencia y atribución:** Apache 2.0 permite uso comercial y redistribución, pero obliga a conservar el fichero NOTICE según la sección 4(d); el autor pide además, como cortesía, atribución a "Qwen4-35B-A3B-Unbound v2.0 by nokeep (https://nokeep.ai)" en APIs alojadas.
- **Tamaño del repositorio:** 281,2 GB totales, con 56,67 GiB de pesos efectivos; la descarga y el almacenamiento requieren planificación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Modelo base BF16 (con benchmarks completos): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio del autor (nokeep labs): https://nokeep.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=q4_unbound_v2
- API del autor: https://nokeep.ai/qwen4-35b-private-uncensored-api?ref=hf-qwen4
- Sumas de verificación: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit/blob/main/SHA256SUMS.txt
