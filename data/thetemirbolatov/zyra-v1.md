# thetemirbolatov/zyra-v1

## Resumen

Zyra v1 es un modelo de visión-lenguaje (VLM) multimodal afinado específicamente para reconocimiento de texto manuscrito (HWR) en ruso e inglés. Lo desarrolla Muhammad Temirbolatov (@thetemirbolatov) partiendo del modelo base Qwen2.5-VL-7B-Instruct, sobre el que se ha realizado un ajuste fino orientado a OCR de escritura cursiva y manuscrita, y posteriormente se ha convertido a formato nativo Apple MLX cuantizado a 4 bits para inferencia en dispositivo con Apple Silicon.

El modelo aborda un problema concreto: el OCR convencional rinde mal con escritura manuscrita y cursiva, especialmente en ruso, donde la cursiva encadenada y las variantes caligráficas complican la segmentación y el reconocimiento. Zyra v1 reutiliza las capacidades visuales y de razonamiento del backbone Qwen2.5-VL-7B y las especializa mediante fine-tuning en la transcripción fiel de texto manuscrito, preservando puntuación y ortografía.

Su relevancia práctica radica en el despliegue local: al distribuirse en formato MLX 4-bit (unos 5,1 GB de pesos), puede ejecutarse en portátiles Mac con chip M1/M2/M3/M4 sin depender de servicios en la nube, lo que resulta útil para digitalización de cuadernos, archivos y documentos personales con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language Model basado en transformer (Qwen2.5-VL), con codificador visual y decoder de lenguaje |
| Parametros totales | 5.131.965.248 (pesos en safetensors); la model card cita 8,29B para el backbone Qwen2.5-VL-7B-Instruct |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX); el repo incluye safetensors |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (4-bit), compatible con `mlx-vlm` |

## Arquitectura y entrenamiento

Zyra v1 hereda la arquitectura de Qwen2.5-VL-7B-Instruct, un modelo multimodal que combina un codificador visual con un decoder de lenguaje tipo transformer y que procesa imágenes junto con instrucciones de texto para generar respuestas. Sobre esta base se ha aplicado un ajuste fino supervisado orientado a la tarea de reconocimiento de texto manuscrito bilingüe (ruso e inglés), con el objetivo de mejorar la transcripción literal de escritura cursiva y preservar puntuación y ortografía.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO adicionales; esa información figura como no disponible. La innovación destacable del proyecto es la conversión a formato nativo Apple MLX con cuantización 4-bit, que reduce el modelo a aproximadamente 5,1 GB y permite inferencia local en Apple Silicon mediante la librería `mlx-vlm`. El ejemplo de uso recomienda redimensionar la imagen de entrada a un máximo de 1024x1024 píxeles y emplear temperatura 0.0 para transcripción determinista.

## Capacidades

- Reconocimiento de texto manuscrito (HWR) en ruso e inglés, incluyendo escritura cursiva.
- OCR de imágenes de documentos, páginas de cuaderno y capturas, con transcripción que preserva puntuación y ortografía.
- Generación de texto conversacional a partir de imagen y prompt (pipeline image-text-to-text).
- Comprensión visual general heredada del backbone Qwen2.5-VL-7B-Instruct.
- Instrucciones en ruso e inglés (prompting bilingüe).
- Inferencia local en dispositivo sobre Apple Silicon mediante MLX.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión adicional o audio: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de cuadernos manuscritos: el modelo transcribe páginas de escritura cursiva rusa o inglesa a texto editable, útil para estudiantes e investigadores que quieren convertir apuntes en formato digital.
- Archivística y patrimonio documental: procesamiento local de documentos manuscritos escaneados sin enviar imágenes sensibles a servicios en la nube, gracias al despliegue MLX en Mac.
- Extracción de texto de formularios y notas médicas manuscritas: transcripción de campos rellenados a mano para su posterior volcado a bases de datos, con la ventaja de que el procesamiento ocurre en dispositivo.
- Herramientas de accesibilidad: conversión de notas manuscritas en texto legible o en voz mediante un pipeline posterior, aprovechando la preservación de puntuación del modelo.
- Automatización de flujos personales en macOS: integración en scripts o apps nativas que llamen a `mlx-vlm` para transcribir imágenes capturadas con la cámara o el escáner del Mac.
- Prototipado e investigación en HWR: base afinada y ligera para experimentar con reconocimiento de cursiva rusa sin necesidad de GPU dedicada, al ejecutarse en Apple Silicon.
- Preprocesado de datasets: transcripción masiva de imágenes manuscritas en local para construir corpus etiquetados antes de entrenar otros modelos.

## Benchmarks y rendimiento

La model card incluye referencias a gráficos de dinámica de entrenamiento (`assets/v1_training_dynamics.png`) y de comparación de benchmarks (`assets/v1_benchmark_comparison.png`), pero no se proporcionan los valores numéricos de dichos benchmarks en la información disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/peso en memoria: aproximadamente 5,1 GB para los pesos en formato MLX 4-bit, según la model card.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4) con memoria unificada; se recomienda disponer de al menos 8 GB de RAM unificada, aunque este dato no se especifica en la model card.
- GPU NVIDIA (A100, H100, RTX 4090): no es el formato distribuido; el repo está en MLX, por lo que no se ofrece una ruta de despliegue CUDA en la información disponible.
- Cabe en equipos de consumo Apple: sí, en portátiles y equipos de sobremesa con chip M1 o superior.
- Opciones de despliegue: `mlx-vlm` (librería oficial del formato); vLLM, llama.cpp, Ollama o TGI no están indicados para este formato en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Zyra v1 | 5,13B (safetensors); backbone 8,29B | no disponible | MLX 4-bit, safetensors | Apache 2.0 | HWR ruso/inglés sobre Qwen2.5-VL-7B |
| Qwen2.5-VL-7B-Instruct (base) | 8,29B | no disponible en esta ficha | safetensors (original) | Apache 2.0 | VLM generalista |
| Otros modelos HWR especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con alternativas de OCR manuscrito no está disponible en la información proporcionada; el modelo base Qwen2.5-VL-7B-Instruct es la referencia directa más próxima.

## Limitaciones y advertencias

- El ajuste fino está orientado a ruso e inglés; el rendimiento en otros idiomas no está documentado.
- Al ser un modelo especializado en HWR, puede degradarse en tareas visuales generales respecto al backbone original.
- Riesgo de alucinación en la transcripción: al ser un modelo generativo, puede inventar o corregir texto que no aparece en la imagen, especialmente con imágenes de baja calidad o resoluciones reducidas.
- El ejemplo de uso recomienda limitar la imagen a 1024x1024 píxeles; imágenes de mayor resolución pueden requerir redimensionado y perder detalle.
- La longitud de contexto no está documentada, lo que dificulta planificar entradas con muchas imágenes o prompts largos.
- El formato distribuido es exclusivamente MLX 4-bit; no se ofrece una versión GGUF o compatible con CUDA en la información disponible, lo que restringe el despliegue a Apple Silicon.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen2.5-VL-7B-Instruct para usos comerciales.
- El modelo tiene un volumen de descargas bajo (48) y una sola valoración positiva, por lo que su validación en producción es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thetemirbolatov/zyra-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Librería de inferencia MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Repositorio MLX de Apple: https://github.com/ml-explore/mlx
