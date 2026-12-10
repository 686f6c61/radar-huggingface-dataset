# OpenFormosa/sikadeer-flash-ocr

## Resumen

Sikadeer-flash-ocr es un modelo de reconocimiento óptico de caracteres (OCR) desarrollado por OpenFormosa, una organización centrada en herramientas para el procesamiento de chino tradicional. Se trata de una variante optimizada del modelo base OpenFormosa/sikadeer-ocr, cuantizada y preparada para ejecución en dispositivo (on-device) y en navegador, con exportación a ONNX además de los pesos en safetensors. El modelo resuelve la transcripción imagen-a-texto mediante una arquitectura con cabecera CTC, lo que permite decodificación no autorregresiva y baja latencia.

Con aproximadamente 95 millones de parámetros y un tamaño de repositorio de 0,7 GB, el modelo está pensado para entornos donde no es viable desplegar un OCR basado en servidor: aplicaciones web, extensiones de navegador, dispositivos móviles o sistemas embebidos. Su enfoque en chino tradicional e inglés cubre un nicho poco atendido por los OCR multilingües genéricos, que suelen priorizar chino simplificado.

La relevancia actual del modelo radica en la combinación de licencia Apache 2.0, formato ONNX para inferencia en navegador y un tamaño que cabe holgadamente en memoria de dispositivos de gama baja. No obstante, el acceso está restringido en Hugging Face y requiere aceptar condiciones, y no se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base sikadeer-ocr con cabecera CTC; tags indican pytorch y onnx) |
| Parametros totales | 95.008.189 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el tag `base_model:quantized` sugiere una variante cuantizada del modelo base, sin detallar el esquema) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Los tags indican que se trata de un modelo de imagen-a-texto con decodificación CTC (Connectionist Temporal Classification), lo que implica una salida alineada por frames sin generación autorregresiva. El modelo deriva de OpenFormosa/sikadeer-ocr mediante un proceso de cuantización, orientado a reducir el coste computacional para inferencia en dispositivo y navegador.

No se han publicado en la información disponible datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá de la exportación a ONNX y la optimización para ejecución local.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes, con salida de texto plano.
- Soporte específico de chino tradicional, un caso poco cubierto por modelos OCR genéricos.
- Reconocimiento de texto en inglés.
- Decodificación CTC, que permite inferencia rápida y paralelizable sin bucle autorregresivo.
- Ejecución on-device y en navegador gracias a la exportación ONNX.
- No se documenta soporte de tool calling, function calling, agentes, visión general (más allá de OCR), audio ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de documentos en chino tradicional: el modelo transcribe imágenes de páginas escaneadas o fotografías, adecuado para archivos históricos, contratos o publicaciones de Taiwán y Hong Kong donde el OCR convencional falla por el uso de caracteres tradicionales.
- Extensiones de navegador para extraer texto de imágenes: al ejecutarse vía ONNX en el navegador, permite seleccionar una imagen en una web y obtener su texto sin enviar datos a un servidor, lo que preserva la privacidad.
- Aplicaciones móviles de escaneo: con 95 millones de parámetros y un repositorio de 0,7 GB, el modelo cabe en dispositivos de gama media y puede integrarse en apps de digitalización de recibos, tarjetas o notas manuscritas impresas.
- Procesamiento por lotes en el borde (edge computing): en entornos con conectividad limitada o requisitos de soberanía de datos, el modelo puede desplegarse localmente para digitalizar formularios o inventarios.
- Accesibilidad: conversión de texto contenido en imágenes a voz o a texto legible para lectores de pantalla, con especial utilidad en contenido web en chino tradicional.
- Preprocesamiento en pipelines de datos: extracción de texto de capturas o PDFs escaneados antes de alimentar un sistema de búsqueda o un modelo de lenguaje, aprovechando la baja latencia de la decodificación CTC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 95 millones de parámetros, los pesos en precisión completa ocupan aproximadamente 0,38 GB; en cuantización de 8 bits, alrededor de 0,1 GB, y en 4 bits, unos 0,05 GB. La memoria adicional para activaciones depende de la resolución de imagen de entrada, no especificada.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 o superior ofrece margen amplio. Para servidor, una T4 o A10 bastan; A100 y H100 no aportan ventaja significativa por el reducido tamaño del modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: ONNX Runtime (incluido el runtime web para navegador), PyTorch nativo, y potencialmente llama.cpp u Ollama si existe una conversión GGUF, aunque no se documenta en la información disponible. vLLM y TGI no son adecuados para una arquitectura CTC de OCR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Sikadeer-flash-ocr | 95 M | No disponible | zh, en | Apache 2.0 | OCR con CTC, ONNX, on-device |
| Tesseract | No disponible | No aplica | Multilingüe | Apache 2.0 | OCR clásico, sin redes neuronales profundas |
| PaddleOCR | Variable segun variante | No aplica | Multilingüe (incluye chino) | Apache 2.0 | Pipeline OCR completo, requiere framework Paddle |
| TrOCR | 334 M (base) | No aplica | Principalmente inglés | MIT | Transformer encoder-decoder, no optimizado para navegador |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, licencia e idiomas.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated en Hugging Face y requiere aceptar condiciones antes de la descarga, lo que puede complicar la automatización de despliegues.
- Idiomas limitados: solo se declaran chino e inglés; no hay soporte documentado para otras lenguas, incluido el español.
- Sin benchmarks publicados: no es posible evaluar su precisión frente a alternativas sin pruebas propias.
- Riesgo de error en documentos degradados: como todo OCR, la precisión cae con imágenes borrosas, baja resolución, rotaciones o tipografías no estándar; no se documentan métricas de robustez.
- Cuantización sin especificar: el tag de modelo cuantizado no detalla el esquema, por lo que se desconoce la pérdida de precisión asociada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones adicionales del acceso gated y los términos del modelo base.
- Sin soporte de tool calling ni agentes: no es un modelo de propósito general, sino un OCR especializado; no debe emplearse para tareas de razonamiento o generación libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenFormosa/sikadeer-flash-ocr
- Modelo base: https://huggingface.co/OpenFormosa/sikadeer-ocr
