# RuFlect/LIBERO-CF-OpenWAM-LDS

## Resumen

LIBERO-CF-OpenWAM-LDS es una política robótica (policy) publicada por RuFlect, resultado del ajuste fino del modelo base OpenWAM/OpenWAM-Alpha-Sim-LIBERO sobre el conjunto de tareas LIBERO-CF. Se trata de un modelo de acción-mundo (world action model) orientado a la manipulación robótica, entrenado con una técnica denominada Linear Decodability Supervision (LDS), que el autor presenta en el artículo "Beyond Linear Decodability: Understanding and Improving Instruction Following in World Action Models".

El checkpoint liberado corresponde al paso de entrenamiento 1600 y es la política "all-train" empleada en la evaluación principal de benchmarks del artículo, distinta de las políticas para RoboTwin-IF y de generalización a escenas retenidas. El modelo se distribuye como pesos safetensors en BF16 que preservan los 2.089 tensores de la arquitectura original: 1.651 tensores entrenados y 438 tensores sin modificar del VAE y el codificador de texto del modelo base.

La relevancia de esta ficha radica en que documenta un artefacto de investigación especializado en robótica, no un modelo de lenguaje conversacional: requiere el código upstream de OpenWAM, los activos congelados de Wan-AI/Wan2.2-TI2V-5B y archivos auxiliares de configuración y normalización para poder ejecutarse. El repositorio ocupa 24,8 GB y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | World action model derivado de OpenWAM (base Wan2.2-TI2V-5B con VAE y text encoder); no disponible el detalle completo de capas |
| Parámetros totales | no disponible (el repo pesa 24,8 GB en BF16; el modelo base es Wan2.2-TI2V-5B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible; los pesos se publican en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`checkpoint_step_1600.safetensors`), más `config.yaml`, tokenizer y `normalization_stats.npy` |

## Arquitectura y entrenamiento

El modelo parte de OpenWAM/OpenWAM-Alpha-Sim-LIBERO, un world action model construido sobre la arquitectura de Wan2.2-TI2V-5B (modelo de generación vídeo-texto de 5B parámetros) e integrado con un VAE y un codificador de texto congelados. El checkpoint exporta los 2.089 tensores originales de la arquitectura: 1.651 entrenados durante el ajuste fino y 438 heredados sin cambios del modelo base LIBERO. La precisión BF16 y los bytes de los tensores se preservan de forma exacta.

El entrenamiento se realizó sobre LIBERO-CF con Linear Decodability Supervision (LDS), una técnica descrita en el artículo arXiv:2611.27401 orientada a mejorar el seguimiento de instrucciones en world action models. En esta versión "all-train" se utilizan todas las escenas de supervisión de localización disponibles, por lo que no constituye un split de entrenamiento con escenas retenidas. Las cabezas auxiliares de LDS se descartan en inferencia; el release incluye parámetros de inferencia y archivos de soporte, pero no estado del optimizador ni cachés de entrenamiento. No se dispone de datos sobre número de tokens, composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Control robótico de manipulación: genera acciones para políticas de robot a partir de observaciones e instrucciones, en el entorno de simulación LIBERO-CF.
- Modelado de mundo y acción: la arquitectura subyacente combina generación vídeo-texto (Wan2.2) con predicción de acciones.
- Seguimiento de instrucciones: el entrenamiento con LDS está específicamente diseñado para mejorar la adherencia a instrucciones en world action models.
- Ejecución en inferencia con código upstream: requiere el repositorio OpenWAM-Official/OpenWAM y el cargador de directorio de checkpoints.
- Compatibilidad con activos congelados: usa VAE y text encoder de Wan-AI/Wan2.2-TI2V-5B, configurables mediante rutas en `config.yaml`.
- Verificación de integridad: incluye `SHA256SUMS` y `model-release.json` con identidad del checkpoint, paso de entrenamiento y procedencia.
- No disponible: soporte de tool calling, capacidades multilingües, visión general, audio o modo de razonamiento explícito.

## Casos de uso

- Evaluación de investigación en robótica: reproducir los resultados del benchmark principal del artículo cargando el checkpoint paso 1600 con el código upstream, útil para comparar variantes de supervisión LDS frente a políticas sin LDS.
- Manipulación en simulación LIBERO-CF: desplegar la política en tareas de manipulación del conjunto LIBERO-CF para medir tasas de éxito en entornos simulados con instrucciones en lenguaje natural.
- Estudio de seguimiento de instrucciones: analizar cómo la supervisión de decodificabilidad lineal afecta a la fidelidad de las acciones respecto a la instrucción, usando este checkpoint como referencia "all-train".
- Base para ajuste fino posterior: al conservar los 2.089 tensores originales y la precisión BF16, sirve como punto de partida para nuevos entrenamientos sobre otros conjuntos de tareas robóticas.
- Reproducibilidad de experimentos: los archivos `SHA256SUMS` y `model-release.json` permiten verificar la identidad exacta del checkpoint evaluado en publicaciones.
- Integración en pipelines de simulación a gran escala: al requerir activos congelados de Wan2.2 y el cargador de directorio, puede incorporarse en infraestructura de evaluación automatizada de políticas robóticas.
- Comparación con políticas de generalización: contrastar esta política all-train con las variantes RoboTwin-IF y de escenas retenidas del mismo autor para estudiar el efecto de la cobertura de escenas en el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que este checkpoint es la política all-train usada en la evaluación principal del artículo arXiv:2611.27401, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 24,8 GB en BF16 y el modelo base es Wan2.2-TI2V-5B, por lo que se requiere al menos una GPU con memoria suficiente para cargar los pesos completos más el VAE y el text encoder congelados.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base (5B) y los 24,8 GB de pesos, se necesitan GPUs de datacenter tipo A100 o H100 para carga completa en BF16.
- ¿Cabe en GPU de consumo? No disponible; el tamaño de 24,8 GB en BF16 supera la VRAM de la mayoría de GPUs de consumo actuales, aunque no se confirma en la información.
- Opciones de despliegue: cargador de directorio de checkpoints de OpenWAM (repositorio OpenWAM-Official/OpenWAM), con `config.yaml`, tokenizer y `normalization_stats.npy`; requiere descargar los activos de Wan-AI/Wan2.2-TI2V-5B y configurar ambas rutas Wan en `config.yaml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LIBERO-CF-OpenWAM-LDS (este) | no disponible (base 5B) | no disponible | no disponible | Apache 2.0 | Hugging Face, 29 descargas |
| OpenWAM/OpenWAM-Alpha-Sim-LIBERO | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Wan-AI/Wan2.2-TI2V-5B | 5B | no disponible | no disponible | no disponible | Hugging Face (activos congelados) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Es un artefacto de investigación especializado en robótica; no es un modelo de lenguaje general y no debe evaluarse con benchmarks de NLP estándar.
- El checkpoint corresponde a un único paso de entrenamiento (1600) y a una política all-train; no representa un split de escenas retenidas, por lo que su generalización a escenas no vistas no está garantizada por este release.
- Requiere dependencias externas obligatorias: código upstream de OpenWAM y activos congelados de Wan-AI/Wan2.2-TI2V-5B; sin ellos no es ejecutable.
- Las cabezas auxiliares de LDS se descartan en inferencia; cualquier reproducción del entrenamiento requiere el código LDS del repositorio RuFlect-Intelligence/Linear-Decodability-Supervision.
- No se incluye estado del optimizador ni cachés de entrenamiento, lo que limita la reanudación exacta del entrenamiento.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas; al ser un modelo de acciones, el riesgo principal es la ejecución de acciones incorrectas en entornos reales.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las licencias de los activos de Wan2.2 y del modelo base, no detalladas aquí.
- El modelo está entrenado en simulación (LIBERO-CF); su transferencia a robots físicos no está validada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RuFlect/LIBERO-CF-OpenWAM-LDS
- Modelo base: https://huggingface.co/OpenWAM/OpenWAM-Alpha-Sim-LIBERO
- Activos congelados Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Implementación upstream OpenWAM: https://github.com/OpenWAM-Official/OpenWAM
- Código LDS: https://github.com/RuFlect-Intelligence/Linear-Decodability-Supervision
- Artículo: https://arxiv.org/abs/2611.27401
