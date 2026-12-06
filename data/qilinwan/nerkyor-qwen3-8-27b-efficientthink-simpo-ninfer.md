# QilinWan/nerkyor-Qwen3.8-27B-EfficientThink-SimPO-Ninfer

## Resumen

NInfer v3 es un formato de contenedor de un solo archivo empleado por el motor de inferencia NInfer, y este repositorio distribuye tres variantes empaquetadas del modelo EfficientThink de 27B parámetros desarrollado por Lynn (nerkyor), un fine-tuning de Qwen3.8-27B con contexto nativo de 262.144 tokens. El autor original publicó la serie de post-entrenamiento (SFT seguido de SimPO) junto con los componentes BF16, W4A4-NVFP4, DFlash2 y MTP; este repositorio se limita a convertir esos pesos al formato propietario del motor NInfer.

La relevancia de esta ficha es doble: por un lado documenta un modelo de 27B con ventana de contexto de 262K, torre de visión de 27 capas y decodificación especulativa mediante dos mecanismos distintos (DFlash2 y MTP); por otro, ilustra un caso de empaquetado alternativo que rompe la compatibilidad con el ecosistema estándar (llama.cpp, vLLM, SGLang), lo que condiciona por completo su despliegue.

Los tres artefactos ocupan entre 16,96 y 18,61 GiB gracias a la cuantización groupwise Q4/Q5 o NVFP4 W4A4, y están orientados a GPUs de consumo de las familias Ada (RTX 40) y Blackwell (RTX 50). La licencia declarada es Apache-2.0, heredada del modelo base Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-27B) con torre de vision de 27 capas y cabezas de decodificacion especulativa MTP y DFlash2 |
| Parametros totales | 27B (segun denominacion del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | groupwise Q4/Q5 (artefactos df2 y mtp); NVFP4 W4A4 (artefacto nf4) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .ninfer v3 (contenedor propio del motor NInfer; no compatible con GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer Qwen3.8-27B sometido a un pipeline de post-entrenamiento en dos fases: un SFT inicial sobre el que se aplica después SimPO como método de optimización de preferencias. El autor original (nerkyor) publicó además los componentes BF16, la codificación NVFP4 W4A4 y las cabezas de decodificación especulativa DFlash2 y MTP, lo que permite al empaquetador importar la codificación NVFP4 de forma sin pérdida (bit a bit) en el artefacto nf4.

La innovación técnica más destacable no está en el entrenamiento sino en el runtime: el modelo incorpora dos mecanismos de decodificación especulativa. DFlash2 utiliza una cabeza borrador independiente más un selector, con una tasa de aceptación reportada del 66-67 % en GPUs Ada. MTP es la cabeza nativa del propio modelo, con menor sobrecarga en el lado del borrador y, según las mediciones del autor del empaquetado, mayor tasa de aceptación y más estable en GPUs con muchos SM como la RTX 5090. No se dispone de datos sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Generación de texto y razonamiento en modo "thinking", según la denominación EfficientThink del modelo base.
- Procesamiento de imagen mediante torre de visión de 27 capas, activada con el flag `--vision`.
- Conversaciones multi-turno con ventanas de hasta 262.144 tokens.
- Decodificación especulativa con dos cabezas alternativas (DFlash2 y MTP), seleccionables en tiempo de arranque.
- Ejecución cuantizada en NVFP4 W4A4 sobre hardware Blackwell, con aceleración por tensor cores FP4.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el modelo base Qwen3.8 es multilingüe por familia, pero no se documenta aquí).
- Capacidades de audio: no disponible.

## Casos de uso

- Procesamiento de documentos largos con imagen: el contexto de 262.144 tokens permite ingerir contratos, informes o expedientes completos junto con sus escaneos, usando la torre de visión para extraer texto de páginas y razonar sobre el conjunto sin fragmentación.
- Asistentes de análisis de repositorios: la ventana de 262K admite volcar varios ficheros de código y mantener el hilo de razonamiento; encaja en un flujo local sobre RTX 4090 o 5090 sin depender de APIs externas.
- Despliegue en estación de trabajo con una sola GPU de consumo: los 16,96-18,61 GiB de los contenedores caben en GPUs de 24 GB, lo que permite ejecutar un modelo de 27B con visión en local para prototipado e investigación.
- Evaluación de decodificación especulativa: los tres artefactos sirven como banco de pruebas para comparar DFlash2 frente a MTP en cuanto a tasa de aceptación y throughput sobre Ada y Blackwell.
- Generación aumentada por recuperación sobre corpus extensos: la combinación de contexto largo y visión permite construir pipelines RAG que adjunten tanto pasajes textuales como figuras o tablas renderizadas.
- Investigación sobre alineación con SimPO: al estar disponible la traza SFT → SimPO, el modelo resulta útil para estudiar el efecto de la optimización de preferencias en un modelo de 27B con contexto largo.
- Procesamiento por lotes en local con cuantización NVFP4: en RTX 50 la ruta FP4 reduce el coste por token, lo que hace viable clasificación o resumen de grandes volúmenes de documentos en una única máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la tasa de aceptación de DFlash2, de aproximadamente 66-67 % en GPUs Ada, y la observación cualitativa de que MTP supera a DFlash2 en GPUs con muchos SM como la RTX 5090.

## Requisitos de hardware

- VRAM estimada: 16,96 GiB (artefacto mtp), 18,02 GiB (artefacto nf4) y 18,61 GiB (artefacto df2), según los tamaños de fichero publicados; el consumo real en ejecución será superior por el estado del motor, el caché KV para 262K tokens y la torre de visión.
- GPUs recomendadas: RTX 40 (Ada, sm_89) y RTX 50 (Blackwell, sm_120a). El artefacto nf4 requiere exclusivamente RTX 50 por el uso de tensor cores FP4.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más; los tres contenedores se sitúan por debajo de ese umbral en pesos.
- Opciones de despliegue: únicamente el motor NInfer (build upstream sm_120a o la build comunitaria QilinWan/Ninfer-Blackwell-Ada, que añade sm_89). No es compatible con llama.cpp, vLLM, SGLang ni Ollama.
- Latencia y throughput: no disponible; solo se indica que MTP es más rápido que DFlash2 en GPUs de gama alta Blackwell.
- Nota operativa: en el artefacto nf4, `--spec dflash2` se rechaza en el arranque sobre Blackwell, por lo que debe usarse `--spec mtp`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formatos de despliegue |
|---|---|---|---|---|---|
| EfficientThink 27B (este empaquetado) | 27B | 262.144 | Si (27 capas) | Apache-2.0 | Solo .ninfer (NInfer) |
| Qwen3.8-27B (base) | 27B | no disponible | no disponible | Apache-2.0 | safetensors, GGUF y ecosistema estandar |
| Alternativas de ~27B en formato GGUF | ~27B | variable | variable | variable | llama.cpp, Ollama, vLLM |

La comparación con alternativas concretas de la misma categoría no está disponible en la información proporcionada: no se documentan resultados de benchmarks que permitan situar este modelo frente a otros de tamaño similar.

## Limitaciones y advertencias

- Formato propietario: los ficheros .ninfer v3 no funcionan con llama.cpp, vLLM ni SGLang; el modelo queda atado al motor NInfer y a sus builds.
- Defecto conocido en el artefacto nf4: la cabeza selectora de DFlash2 se cuantizó por error a NVFP4, de modo que la aceleración DFlash2 queda deshabilitada en Blackwell. El motor rechaza el flag en el arranque en lugar de calcular de forma incorrecta, pero el autor del empaquetado no planea reemitir el artefacto.
- Restricción de hardware del artefacto nf4: requiere RTX 50 (Blackwell) por las instrucciones FP4; no arranca en Ada.
- El modelo base se denomina "Uncensored" en el nombre del checkpoint de origen, lo que sugiere un filtrado de seguridad reducido; no se documenta el alcance de esa modificación ni sus implicaciones para producción.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos de 27B sin datos de evaluación publicados.
- Idiomas soportados no documentados: no puede garantizarse un rendimiento adecuado fuera de los idiomas cubiertos por el modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni tareas de visión, lo que impide una evaluación comparativa rigurosa.
- Trazabilidad: el repositorio es una conversión de terceros; la responsabilidad sobre los pesos y sus capacidades recae en el autor original (nerkyor), y la verificación se limita a los checksums SHA256 publicados.
- Uso comercial: la licencia Apache-2.0 lo permite en principio, pero conviene revisar la licencia del checkpoint base de origen antes de un despliegue en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/QilinWan/nerkyor-Qwen3.8-27B-EfficientThink-SimPO-Ninfer
- Modelo base en Hugging Face: https://huggingface.co/nerkyor/Qwen3.8-27B-EfficientThink-Uncensored-K3-Opus5-Grok4.6-GPT5.6Sol-SFT-SimPO-DFlash2
- Autor original (Lynn / nerkyor): https://huggingface.co/nerkyor
- Motor NInfer: https://github.com/Neroued/ninfer
- Build comunitaria con soporte sm_89: https://github.com/QilinWan/Ninfer-Blackwell-Ada
- Espejo ModelScope DF2: https://www.modelscope.cn/models/mrwan0410/Qwen3.8-27B-lynn-DF2-ninfer
- Espejo ModelScope MTP: https://www.modelscope.cn/models/mrwan0410/Qwen3.8-27B-lynn-MTP-ninfer
- Espejo ModelScope NF4: https://www.modelscope.cn/models/mrwan0410/Qwen3.8-27B-lynn-NF4-ninfer
