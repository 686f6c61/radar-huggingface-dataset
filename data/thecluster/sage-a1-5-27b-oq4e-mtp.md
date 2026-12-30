# TheCluster/Sage-A1.5-27B-oQ4e-mtp

## Resumen

Sage-A1.5-27B-oQ4e-mtp es una cuantización en precisión mixta del modelo denso Sage-A1.5-27B, desarrollado por Shanghai AI Laboratory (InternScience) para tareas científicas que requieren investigación, análisis y verificación en varios pasos. El modelo original tiene 27.781B parámetros lógicos y se distribuye en formato MLX con cuantización afinada por grupos (group size 64) en bloques de 4, 5, 6 y 8 bits, con un promedio efectivo de 5.044 bits por peso.

La cuantización oQe se ha realizado con oQ (oMLX v0.8.9) y está orientada al ecosistema Apple Silicon, ya que la librería declarada es MLX. El checkpoin corpora 17.517 GB (16.314 GiB) incluyendo lenguaje (26.896B pesos lógicos), visión (0.461B) y una cabeza MTP (0.425B) para decoding multi-token prediction. El pipeline declarado es image-text-to-text, por lo que el modelo original combina capacidades de lenguaje y visión.

Su relevancia actual reside en que permite ejecutar un modelo de 27B con contexto agéntico (orquestación de subagentes, verificación y tool use) en hardware de consumo Apple con un tamaño en disco de 17.5 GB, manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (base Qwen3.8-27B + Sage-A1.5), con cabeza MTP y torre de visión |
| Parametros totales | 27.781B (lógicos; 26.896B lenguaje, 0.461B visión, 0.425B cabeza MTP) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | oQe mixta: 4-bit (70.078%), 5-bit (23.130%), 6-bit (4.897%), 8-bit (0.038%) y BF16 (1.857%), todos con group size 64; promedio 5.044 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors para MLX (libreria mlx); 16.314 GiB / 17.517 GB en disco |

## Arquitectura y entrenamiento

El modelo base Sage-A1.5-27B es un transformer denso de 27B parámetros construido sobre Qwen3.8-27B y Sage-A1.5, ambos de Shanghai AI Laboratory e InternScience. Incorpora tres componentes: el modelo de lenguaje (26.896B), una torre de visión (0.461B) que habilita el pipeline image-text-to-text y una cabeza MTP (0.425B) para decoding multi-token prediction, técnica de decodificación predictiva que permite proponer varios tokens por paso.

La versión publicada por TheCluster aplica cuantización mixta oQ (oMLX v0.8.9) con asignación de bits por capa: el 70% de los pesos quedan en 4 bits (group size 64), un 23% en 5 bits, casi un 5% en 6 bits y un 1.857% permanece en BF16. El promedio efectivo de 5.044 bits por peso reduce el almacenamiento a 16.314 GiB frente a lo que ocuparía una versión BF16 completa. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas científicas: el modelo descompone una pregunta de investigación en subtareas independientes, las delega y contrasta los hallazgos con la evidencia disponible.
- Orquestación agéntica: permite a subagentes investigar cuestiones independientes en paralelo, cada uno con su propia ventana de contexto.
- Modo de verificación ("Verification Mode"): revisa su progreso, comprueba la evidencia y revisa el plan dentro del mismo turno.
- Uso de herramientas (tool use / function calling): conexión con motores de búsqueda, intérpretes de código y APIs mediante funciones definidas por el usuario.
- Capacidades multimodales image-text-to-text: la torre de visión permite procesar imágenes junto a prompts de texto.
- Seguimiento de instrucciones con múltiples restricciones simultáneas de alcance y formato.
- Decodificación acelerada mediante la cabeza MTP integrada.

## Casos de uso

- Investigación científica asistida: el modelo descompone una pregunta abierta en subtareas paralelas mediante subagentes y verifica cada hallazgo con búsqueda web, produciendo análisis revisables por investigadores.
- Revisión de literatura con evidencia: combinando tool use con buscadores y el modo de verificación, el modelo puede contrastar fuentes y, cuando los resultados entran en conflicto, replantear el plan y explorar explicaciones alternativas.
- Pipelines de análisis de datos con código: el modelo invoca intérpretes de código para ejecutar pruebas y cálculos reproducibles, lo que resulta adecuado en entornos donde la salida debe ser verificable.
- Agentes de automatización en Apple Silicon: al ser un checkpoint MLX con MTP, puede integrarse en aplicaciones locales con Apple silicon que requieran capacidades agénticas sin depender de proveedores en la nube.
- Aplicaciones de atención al cliente técnicas con imágenes: el pipeline image-text-to-text permite que el agente interprete capturas, diagramas o capturas de error junto con el texto de la conversación.
- Generación de código con herramientas: la etiqueta `code` y `tool-use` en el modelo base indican soporte para tareas de programación asistida por ejecución de código y APIs.
- Análisis multimodal de documentos científicos: extracción de datos de figuras o gráficos y su combinación con la consulta textual en un mismo turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación del modelo base ni de la versión cuantizada.

## Requisitos de hardware

- Tamaño del checkpoint en disco: 17.517 GB (16.314 GiB), según el desglose de almacenamiento de la model card.
- Formato MLX con cuantización a 5.044 bpw efectivos: orientado a inferencia en Apple Silicon (procesadores serie M). La VRAM unificada de un chip Apple con 32 GB o más es el escenario natural; con 24 GB de memoria unificada el checkpoint también entra, aunque no se especifica margen para KV cache.
- No está pensado para GPUs NVIDIA con este formato: los pesos safetensors en MLX no son directamente cargables en vLLM o llama.cpp. Para GPUs NVIDIA se recomienda usar el modelo base de InternScience o una cuantización GGUF/AWQ independiente.
- GPU recomendadas: no disponibles para este checkpoint; en el caso del base de 27B en BF16 se requieren aproximadamente 54 GB solo para pesos, lo que exige A100 80GB o H100. La versión de 4-5 bits puede caber en una RTX 4090 (24 GB) solo mediante conversión a otro formato.
- Opciones de despliegue: MLX (Apple Silicon) para esta versión; el modelo base admite otros runtimes según el formato que se reproduzca. No se especifican opciones de vLLM, TGI o Ollama para este checkpoint.
- Latencia y throughput: no disponibles. La cabeza MTP puede reducir la latencia de decodificación, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sage-A1.5-27B-oQ4e-mtp (este) | 27.781B lógicos | no disponible | apache-2.0 | MLX safetensors, 5.044 bpw | Cuantización mixta solo para Apple Silicon |
| InternScience/Sage-A1.5-27B | 27.781B lógicos | no disponible | apache-2.0 | safetensors (BF16) | Modelo base sin cuantizar |
| Qwen/Qwen3.8-27B | 27B (según el heredado) | no disponible | no disponible | safetensors | Base del que deriva Sage-A1.5 |
| Sage-A1.5 | no disponible | no disponible | no disponible | no disponible | Predecesor del modelo |

Los datos de contexto y rendimiento de los comparables no se han podido obtener de la información proporcionada.

## Limitaciones y advertencias

- El checkpoint solo funciona en frameworks compatibles con MLX; no es directamente utilizable en vLLM, TGI o llama.cpp sin conversión previa.
- La cuantización a 4-5 bits puede degradar la precisión en tareas de razonamiento científico de varios pasos; la model card no publica evaluaciones que cuantifiquen esta pérdida.
- No se especifica la longitud de contexto soportada en la información disponible; a efectos de diseño de agentes paralelos no debe asumirse un margen concreto.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento en alucinaciones.
- El número de descargas y likes es cero en la fecha de publicación (30/12/2026), por lo que no existe validación comunitaria del checkpoint publicado.
- Aunque la licencia es Apache 2.0, la model card remite al modelo base para condiciones adicionales que no se incluyen en la información disponible.
- El modelo está pensado para investigación científica asistida; en producción requiere verificación humana de los hallazgos, especialmente si se encadenan subagentes.

## Enlaces

- Hugging Face: https://huggingface.co/TheCluster/Sage-A1.5-27B-oQ4e-mtp
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Sage-A1.5: https://huggingface.co/InternScience/Sage-A1.5
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
