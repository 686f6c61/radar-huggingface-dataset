# prototypeguru/math-solution-models

## Resumen

`prototypeguru/math-solution-models` es un repositorio agregador que empaqueta los tres modelos que consume una aplicación Android de resolución de problemas matemáticos (Math Solution App), con inferencia totalmente offline en el dispositivo. No se trata de un modelo entrenado por el autor, sino de una recopilación de pesos convertidos y cuantizados de terceros: un detector de fórmulas (Pix2Text MFD 1.5), un lector de expresiones manuscritas/impresas (UniMERNet-small en ONNX INT8) y un generador de soluciones basado en DeepSeek-R1-Distill-Qwen-1.5B en GGUF Q4_K_M.

El dato de parámetros totales del repo (1.777 millones) corresponde en la práctica al componente lingüístico, un transformer decoder-only de la familia Qwen2.5 con 1.500 millones de parámetros, más los componentes de visión de los dos modelos OCR. El contexto del modelo generador es de 32.768 tokens según la arquitectura Qwen2.5 subyacente, aunque la model card no lo declara explícitamente.

El interés del repositorio es práctico: muestra un pipeline completo de reconocimiento de fórmulas más razonamiento matemático que cabe en un teléfono Android moderno, con formatos ONNX Runtime y llama.cpp, checksums SHA-256 verificados y licencias permisivas (MIT y Apache-2.0) compatibles con uso comercial. Es relevante para desarrolladores que quieran replicar una app de tutoría matemática sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres componentes: detector de fórmulas (Pix2Text MFD 1.5, basado en detección de objetos), reconocedor de expresiones (UniMERNet-small, encoder ViT + decoder transformer con KV cache) y generador de texto (DeepSeek-R1-Distill-Qwen-1.5B, transformer decoder-only) |
| Parametros totales | 1.777.088.000 (según safetensors del repo; incluye los tres componentes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens para el modelo generador (arquitectura Qwen2.5 subyacente; no declarado en la model card) |
| Tipos de cuantizacion | INT8 (UniMERNet-small ONNX), Q4_K_M (DeepSeek-R1-Distill-Qwen-1.5B GGUF), FP32/FP16 para Pix2Text MFD según el repo original |
| Idiomas soportados | no disponible (el modelo generador Qwen2.5 es multilingüe, pero la model card no lo especifica) |
| Licencia | Mixta MIT + Apache-2.0 (`mixed-mit-apache-2.0`); textos completos en `licenses/` |
| Formato de pesos | ONNX (INT8) para los componentes OCR, GGUF (Q4_K_M) para el generador |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: agrega artefactos de terceros. Pix2Text MFD 1.5 (breezedeus, MIT) es un detector de fórmulas matemáticas basado en detección de objetos que localiza regiones con expresiones en una imagen de página. UniMERNet-small (OpenDataLab, Apache-2.0) es un reconocedor de expresiones matemáticas con encoder visual y decoder transformer con caché KV, convertido de PyTorch a ONNX e cuantizado a INT8 verificando que la salida coincide con el original. DeepSeek-R1-Distill-Qwen-1.5B (DeepSeek, MIT) es un distillado de DeepSeek-R1 sobre Qwen2.5-1.5B, entrenado con datos de razonamiento de R1 y capaz de generar cadenas de pensamiento con etiquetas think antes de la respuesta final.

La innovación del paquete es de ingeniería de despliegue: pipeline OCR a texto LaTeX más generación de solución, todo en el dispositivo, con `models.json` que lista cada pack, fichero, tamaño y checksum SHA-256 para verificar integridad. Los tamaños son 80 MB (detector), 209 MB (lector INT8) y 1117 MB (generador GGUF), totalizando unos 1,4 GB, coherentes con el tamaño del repo (1,3 GB).

## Capacidades

- Reconocimiento de fórmulas matemáticas en imágenes (detección de regiones y transcripción a LaTeX).
- Lectura de expresiones impresas y manuscritas mediante UniMERNet-small.
- Generación de soluciones paso a paso con razonamiento explícito (etiquetas think) gracias al distillado de R1.
- Razonamiento matemático de nivel escolar y preuniversitario, aritmética, álgebra y problemas verbales.
- Generación de texto conversacional (el repo está etiquetado como `conversational`).
- Inferencia 100 % offline en Android mediante ONNX Runtime y llama.cpp.
- Verificación de integridad de los pesos mediante SHA-256.
- Tool calling / function calling: no disponible.
- Capacidades de agente multi-paso: no disponible.
- Soporte multilingüe explícito: no disponible en la model card.
- Visión de propósito general: no; solo OCR de fórmulas.

## Casos de uso

- Tutor matemático offline en Android: la app detecta la fórmula en una foto, la transcribe con UniMERNet y genera la solución con el modelo GGUF, sin conexión ni coste de API.
- Digitalización de apuntes y cuadernos: el detector Pix2Text localiza cada fórmula de una página y el lector la convierte a LaTeX para exportar a Markdown o LaTeX.
- Corrección automática de ejercicios: el pipeline transcribe el enunciado y la respuesta del alumno y el generador compara y explica el error paso a paso.
- Asistencia en entornos con conectividad limitada o requisitos de privacidad: al ejecutarse en el dispositivo, las imágenes no salen del teléfono, lo que encaja en aulas, examen o contextos regulados.
- Prototipado de apps educativas: sirve como referencia de pipeline OCR + LLM pequeño con formatos ONNX y GGUF y checksums, reutilizable en otras verticales (física, química).
- Investigación sobre modelos pequeños de razonamiento: permite estudiar el comportamiento de un distillado de R1 de 1.5B en tareas matemáticas con recursos muy limitados.
- Generación de datasets de fórmulas: el pipeline puede procesar lotes de imágenes para producir pares imagen-LaTeX a escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión del OCR ni de exactitud matemática del generador; solo indica que la salida de UniMERNet-small convertido a ONNX se verificó contra el modelo original.

## Requisitos de hardware

- VRAM/RAM estimada: unos 1,4 GB de almacenamiento para los tres packs; en ejecución, el generador Q4_K_M ocupa aproximadamente 1,1 GB de RAM y los componentes ONNX INT8 suman unos 300 MB adicionales.
- Cabe en smartphones Android de gama media-alta con 4 GB o más de RAM; es el destino principal del repo.
- En escritorio cabe en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) con amplio margen; incluso en CPU con llama.cpp.
- Despliegue: ONNX Runtime para los componentes OCR y llama.cpp para el GGUF. vLLM y TGI no aplican al GGUF; para el modelo base se podría usar vLLM con los pesos originales de DeepSeek-R1-Distill-Qwen-1.5B.
- Latencia y throughput: no disponible; no se publican mediciones en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| prototypeguru/math-solution-models | 1.777 M (pipeline) | 32.768 (generador) | ONNX + GGUF | MIT + Apache-2.0 | OCR de fórmulas + solución matemática on-device |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | 32.768 | safetensors, GGUF | MIT | Razonamiento matemático general |
| Qwen2.5-Math-1.5B | 1.500 M | 4.096 (típico) | safetensors | Apache-2.0 | Matemáticas especializado |
| UniMERNet (base) | no disponible | no disponible | PyTorch | Apache-2.0 | Reconocimiento de expresiones matemáticas |

La ventaja del paquete es la integración de OCR y generación en un solo despliegue offline; sus alternativas cubren solo una de las dos mitades del problema.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: la calidad depende íntegramente de los modelos de terceros y de sus versiones fijadas.
- El generador de 1.5B tiene capacidad limitada para matemáticas avanzadas (cálculo, demostraciones); es adecuado para nivel escolar, no universitario.
- Riesgo de alucinación en pasos intermedios y en la transcripción LaTeX cuando la imagen es de baja calidad.
- El OCR puede fallar con manuscritos muy irregulares, notación no estándar o tablas y matrices complejas.
- La model card no declara idiomas soportados; el uso en castellano no está verificado.
- Licencia mixta: conviene revisar `licenses/` antes de uso comercial; los tres componentes son MIT o Apache-2.0, pero el empaquetado se declara como `other`.
- Sin soporte declarado de tool calling ni de agentes; no apto para pipelines que requieran function calling.
- El repo tiene muy poca tracción (95 descargas, 0 likes) y fue creado en noviembre de 2026; no hay garantía de mantenimiento.
- El rendimiento en dispositivos concretos no está documentado; la latencia real dependerá del SoC y de la RAM disponible.

## Enlaces

- Hugging Face: https://huggingface.co/prototypeguru/math-solution-models
- Licencias del paquete: https://huggingface.co/prototypeguru/math-solution-models/tree/main/licenses
- UniMERNet (OpenDataLab): https://github.com/opendatalab/unimernet
- Pix2Text MFD 1.5: https://huggingface.co/breezedeus/pix2text-mfd-1.5
- DeepSeek-R1-Distill-Qwen-1.5B: no disponible en la información proporcionada (referenciado en la model card como modelo de DeepSeek, MIT)
