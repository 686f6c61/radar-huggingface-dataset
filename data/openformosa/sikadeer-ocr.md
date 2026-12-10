# OpenFormosa/sikadeer-ocr

## Resumen

Sikadeer-OCR es un modelo de reconocimiento óptico de caracteres (OCR) y comprensión de documentos desarrollado por OpenFormosa, un proyecto centrado en herramientas de código abierto para el procesamiento de chino tradicional. El modelo se distribuye como un pipeline image-to-text con pesos en formato safetensors y está etiquetado específicamente para reconocimiento de escritura manuscrita, comprensión de documentos y form understanding, con un foco declarado en caracteres chinos tradicionales.

Con aproximadamente 1.220 millones de parámetros, se sitúa en la gama media de modelos de visión-lenguaje orientados a OCR, lo que lo hace potencialmente desplegable en hardware de consumo con cuantización adecuada. El modelo soporta los idiomas chino e inglés según sus metadatos y se publica bajo licencia Apache 2.0, aunque el acceso al repositorio está restringido y requiere aceptar las condiciones en Hugging Face.

Su relevancia actual radica en la escasez relativa de modelos OCR especializados en chino tradicional (frente a la abundancia de soluciones centradas en chino simplificado) y en la inclusión de capacidades de comprensión de formularios y escritura manuscrita, tareas donde los OCR genéricos suelen degradarse notablemente. No obstante, el modelo es muy reciente y cuenta con un volumen de descargas reducido, por lo que su validación comunitaria es todavía incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión-lenguaje para image-to-text; detalles no publicados en la información disponible) |
| Parametros totales | 1.220.889.781 (~1,22 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF u otras) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Por sus etiquetas (image-to-text, pytorch, safetensors) y su tarea, se trata de un modelo de visión-lenguaje que recibe una imagen de documento o texto manuscrito y genera una secuencia de texto, presumiblemente combinando un codificador visual con un decodificador de lenguaje. El recuento de parámetros (1,22 mil millones) es coherente con arquitecturas compactas de este tipo, pensadas para inferencia eficiente.

No se han publicado en la información disponible datos sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). Las etiquetas del repositorio indican un enfoque en form understanding y reconocimiento de escritura manuscrita en chino tradicional, lo que sugiere un corpus de entrenamiento orientado a documentos administrativos y manuscritos, pero no se aportan cifras.

## Capacidades

- Reconocimiento óptico de caracteres sobre imágenes de documentos (image-to-text).
- Reconocimiento de escritura manuscrita, según la etiqueta handwriting-recognition.
- Comprensión de documentos y form understanding (extracción estructurada de campos en formularios).
- Soporte de chino tradicional, un caso poco cubierto por la mayoría de OCR disponibles.
- Soporte de inglés junto al chino.
- Generación de texto a partir de imagen como tarea principal del pipeline.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades especiales (modo thinking, visión, audio): visión sí (entrada de imagen); el resto no disponible.

## Casos de uso

- Digitalización de archivos administrativos en chino tradicional: el modelo puede transcribir documentos escaneados (actas, certificados, expedientes) preservando los caracteres tradicionales, algo que los OCR entrenados en simplificado suelen confundir o normalizar incorrectamente.
- Extracción de campos en formularios: gracias a su etiqueta form-understanding, puede emplearse para leer formularios rellenados a mano y devolver los valores de cada campo, útil en procesos de back-office bancario o seguros.
- Procesamiento de manuscritos históricos o personales: la capacidad de handwriting-recognition permite transcribir notas y cartas manuscritas en chino tradicional para su indexación o archivo digital.
- Automatización de entrada de datos en entornos bilingües zh/en: documentos con mezcla de chino tradicional e inglés (facturas, contratos comerciales) pueden procesarse en una sola pasada sin segmentar por idioma.
- Integración en pipelines de gestión documental: al ser un modelo compacto (~1,22 B parámetros) con pesos safetensors y licencia Apache 2.0, puede desplegarse en servidores propios y encadenarse con etapas posteriores de extracción de entidades o validación.
- Preservación y catalogación de patrimonio documental: digitalización de fondos con caracteres tradicionales donde la fidelidad tipográfica es crítica, con revisión humana posterior dado el riesgo de error del modelo.
- Preprocesado para RAG sobre documentos escaneados: convertir PDFs e imágenes en texto limpio en chino tradicional antes de indexarlos en un sistema de recuperación aumentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~1,22 B parámetros en precisión completa (fp32) se requieren aproximadamente 5 GB solo para pesos; en fp16/bf16 unos 2,5 GB; en cuantización de 8 bits unos 1,3 GB y en 4 bits en torno a 0,7 GB, más el coste del codificador visual y de las activaciones (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: para fp16, una GPU con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070) es suficiente; para lotes grandes o fp32, se recomienda RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más usando fp16, y en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: al ser un modelo pytorch con safetensors, puede servirse con Transformers, TGI o vLLM si la arquitectura es compatible; no se confirma soporte de llama.cpp u Ollama al no haber variantes GGUF publicadas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Sikadeer-OCR | ~1,22 B | no disponible | zh, en | Apache 2.0 | Acceso restringido (gated); foco en chino tradicional y manuscritos |
| Alternativas OCR de visión-lenguaje | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada para establecer una comparación cuantitativa |

No se dispone de información suficiente para comparar con alternativas concretas (PaddleOCR, TrOCR, Donut u otros) sin inventar datos; se indica "no disponible".

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatización de despliegues.
- Idiomas limitados: solo chino e inglés; no hay soporte declarado para castellano ni otras lenguas.
- Sin benchmarks publicados: no es posible verificar su precisión frente a alternativas establecidas; conviene evaluarlo con un conjunto propio antes de usarlo en producción.
- Riesgo de alucinación: como modelo generativo image-to-text, puede inventar texto ausente en la imagen o normalizar caracteres; se recomienda revisión humana en documentos críticos.
- Madurez incipiente: 34 descargas y 2 likes en el momento de la consulta; validación comunitaria muy limitada.
- Licencia Apache 2.0: permite uso comercial, pero al estar el acceso condicionado conviene revisar los términos adicionales que el autor imponga en la puerta de acceso.
- Sesgos: no documentados en la información disponible; al entrenarse presumiblemente con documentos de una región concreta, puede degradarse con otras tipografías o caligrafías.
- Sin datos sobre contexto máximo: no se puede garantizar el procesamiento de documentos de varias páginas en una sola pasada.

## Enlaces

- Hugging Face: https://huggingface.co/OpenFormosa/sikadeer-ocr
