# Tomoali/h2o-lightning-4b-ryzen-ai-npu

## Resumen

H2O-Lightning-4B para la NPU de AMD Ryzen AI es una conversión del modelo `h2oai/h2o-lightning-4b` de H2O.ai, un modelo de decisión de 4B parámetros diseñado para responder preguntas de sí/no, elección, puntuación y cajas (bounding boxes) sobre texto e imágenes. Esta conversión, publicada por el usuario Tomoali, adapta los pesos a la NPU XDNA 2 de los procesadores AMD Ryzen AI mediante ONNX Runtime GenAI y Ryzen AI Software 1.8.0, con cuantización int4 en bloques de 32. El modelo base está afinado a partir de Qwen/Qwen3.5-4B y combina un modelo de lenguaje con un codificador visual.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de decisión en hardware de consumo con NPU integrada, sin necesidad de GPU dedicada. El repositorio incluye los pesos del modelo de lenguaje para NPU y CPU, así como el codificador visual para NPU, sumando 7,52 GB. La licencia es Apache 2.0, aunque el autor advierte que la conversión es no oficial y requiere Windows 11, un procesador Ryzen AI con NPU XDNA 2 y los scripts de un repositorio de GitHub para descargar los pesos originales y el shim de servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje basado en Qwen3.5-4B con atención lineal y atención completa, más codificador visual) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 4.096 tokens por lectura |
| Tipos de cuantizacion | int4 en bloques de 32 (pesos del modelo de lenguaje) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos derivados); el codificador visual incluye modificaciones bajo MIT |
| Formato de pesos | ONNX (ONNX Runtime GenAI), int4 |

## Arquitectura y entrenamiento

El modelo base `h2oai/h2o-lightning-4b` es un modelo de decisión de 4B parámetros afinado a partir de Qwen/Qwen3.5-4B. La arquitectura del modelo de lenguaje combina capas de atención lineal con ocho capas de atención completa, y el sistema incluye un codificador visual para procesar imágenes. Esta conversión mantiene esa estructura, pero distribuye la ejecución entre la NPU y la CPU: la NPU ejecuta las multiplicaciones de matrices del MLP y de proyección, mientras que la CPU se encarga de la atención lineal, las normalizaciones, la atención completa y las proyecciones con menos de 64 salidas. Una entrada selecciona la atención bidireccional en las ocho capas de atención completa, y las salidas proporcionan el flujo residual que entra en las capas 10, 16, 21 y 26 para la cabeza de calibración oficial.

La conversión se realizó con el model builder de ONNX Runtime GenAI de Ryzen AI Software 1.8.0. El codificador visual se convirtió a partir del export ONNX de `amd/Qwen3.5_4B_rai_1.9.0_npu`, cuyos pesos son idénticos bit a bit a los de h2o-lightning-4b, corrigiendo la interpolación de los embeddings de posición tras la conversión y rellenando las imágenes con copias de sus propios parches. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Respuesta a preguntas de decisión: sí/no, elección entre opciones, puntuación y localización de cajas (bounding boxes) sobre texto e imágenes.
- Procesamiento multimodal: entrada de imagen y texto conjuntamente (pipeline `image-text-to-text`).
- Atención bidireccional seleccionable en las capas de atención completa.
- Generación de cajas tras la lectura del prompt mediante el modelo de lenguaje en CPU.
- Procesamiento de imágenes en tres resoluciones de parches: 1.024, 4.096 y 8.192.
- Lecturas de hasta 4.096 tokens por petición.
- No se ha documentado soporte de tool calling, agentes, modo thinking ni capacidades multilingües específicas en la información disponible.

## Casos de uso

- Automatización de preguntas de decisión sobre capturas de pantalla: el modelo puede responder preguntas de sí/no o de elección sobre interfaces web y de escritorio, como demuestra la evaluación con 100 capturas y 12 preguntas cada una.
- Localización de elementos en pantalla: las preguntas de cajas permiten identificar regiones concretas (por ejemplo, botones o campos) en capturas de 1280×800 y 1920×1080, con IoU de 0,5 o superior en 49 de 54 cajas evaluadas.
- Asistencia en herramientas de oficina e IT: los 78 pantallazos de herramientas internas del conjunto de evaluación sugieren su uso en soporte y automatización de flujos de trabajo sobre aplicaciones corporativas.
- Procesamiento en local sin GPU dedicada: al ejecutarse en la NPU XDNA 2 de un Ryzen AI 7 PRO 350, es adecuado para equipos portátiles o de sobremesa con NPU integrada y 32 GB de RAM.
- Clasificación y puntuación de contenido visual: la capacidad de puntuar y elegir entre opciones permite su uso en moderación, priorización o etiquetado semiautomático de imágenes y documentos.
- Despliegue de bajo consumo en Windows 11: la integración con ONNX Runtime GenAI y el servidor `/v1/systemone` en `127.0.0.1:8741` facilita su uso como servicio local en aplicaciones de escritorio.

## Benchmarks y rendimiento

| Metrica | Resultado (Ryzen AI 7 PRO 350, 32 GB) |
|---|---|
| Precisión en 1.105 preguntas (100 capturas, modo `aa`) | 1.080 correctas (referencia BF16 en PyTorch CPU: 1.081) |
| Tiempo mediano por petición de 12 preguntas, 1280×800 | 60,8 s (referencia PyTorch: 201,6 s) |
| Tiempo mediano por petición de 12 preguntas, 1920×1080 | 100,7 s (referencia PyTorch: 327,8 s) |
| Peticiones de texto | 13,0 s |
| Cajas con IoU ≥ 0,5 en 22 capturas públicas | 49 de 54 (referencia: 50) |
| Lectura bidireccional de 4.055 tokens | 26,8 s |
| Memoria privada del worker NPU | 8,3 GB |
| Memoria del motor tras la carga | 3,1 GB |
| Memoria total de todos los procesos durante la lectura de 4.055 tokens | 15,8 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU XDNA 2 integrada en un procesador AMD Ryzen AI con Windows 11 y el driver correspondiente (probado con driver 32.0.20102.3930).
- Ryzen AI Software 1.8.0 instalado.
- Memoria: 8,3 GB de memoria privada para el worker NPU y 3,1 GB para el motor tras la carga; 15,8 GB en total durante una lectura de 4.055 tokens. Se recomienda un equipo con 32 GB de RAM, como el Ryzen AI 7 PRO 350 usado en las mediciones.
- No requiere GPU dedicada; la inferencia se reparte entre NPU y CPU.
- Despliegue mediante los scripts `setup.ps1` y `serve.ps1` del repositorio de GitHub, que descargan los pesos originales, el tokenizer y el shim desde `h2oai/h2o-lightning-4b` en una revisión fijada.
- Servidor compatible con la API oficial `/v1/systemone` en `http://127.0.0.1:8741`.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el autor indica que el shim ocupa el lugar de vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tomoali/h2o-lightning-4b-ryzen-ai-npu | 4B | 4.096 tokens | Apache 2.0 | ONNX para NPU Ryzen AI; requiere Windows 11 y Ryzen AI Software 1.8.0 |
| h2oai/h2o-lightning-4b (base) | 4B | no disponible | Apache 2.0 | Pesos originales en Hugging Face; referencia BF16 en PyTorch CPU |
| amd/Qwen3.5_4B_rai_1.9.0_npu | 4B | no disponible | MIT (modificaciones) | Export ONNX para NPU Ryzen AI; pesos idénticos al base |

No se dispone de datos de benchmarks estándar para comparar el rendimiento entre estos modelos más allá de las mediciones de precisión y latencia recogidas en la sección anterior.

## Limitaciones y advertencias

- Conversión no oficial: el autor advierte explícitamente que los archivos son no oficiales y remite a `NOTICE` para más detalles.
- Dependencia de plataforma: requiere Windows 11, un procesador AMD Ryzen AI con NPU XDNA 2, su driver y Ryzen AI Software 1.8.0; no es portable a otros entornos sin reconversión.
- Los pesos originales, el tokenizer y el shim no están en el repositorio; deben descargarse desde `h2oai/h2o-lightning-4b` mediante los scripts de GitHub.
- Contexto limitado a 4.096 tokens por lectura, lo que restringe documentos o conversaciones largas.
- No se documentan idiomas soportados; la información multilingüe no está disponible.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible; al ser un modelo de decisión, los errores se manifiestan como respuestas incorrectas o cajas mal localizadas.
- Rendimiento dependiente del hardware: las latencias medidas (60,8 s y 100,7 s por petición de 12 preguntas) son elevadas para uso interactivo en tiempo real.
- La licencia Apache 2.0 permite uso comercial de los pesos derivados, pero el codificador visual incorpora modificaciones bajo MIT de AMD y Ryzen AI Software se instala bajo su propia licencia de AMD.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tomoali/h2o-lightning-4b-ryzen-ai-npu
- Modelo base: https://huggingface.co/h2oai/h2o-lightning-4b
- Export ONNX del codificador visual: https://huggingface.co/amd/Qwen3.5_4B_rai_1.9.0_npu
- Código, instalación y uso: https://github.com/tomhda/h2o-lightning-4b-ryzen-ai-npu
- Documentación de Ryzen AI Software 1.8.0: https://ryzenai.docs.amd.com/en/1.8/inst.html
