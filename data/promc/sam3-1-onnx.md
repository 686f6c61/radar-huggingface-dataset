# promc/sam3.1-onnx

## Resumen

SAM 3.1 ONNX es una exportación comunitaria a formato ONNX del checkpoint multiplex de SAM 3.1 de Meta, orientada a segmentación interactiva y seguimiento de vídeo en el navegador mediante ONNX Runtime Web y WebGPU. El autor, promc, publica esta conversión como release experimental desarrollada para Blackboard Studio, con el modelo base facebook/sam3.1 sin reentrenamiento. El modelo no genera texto ni responde a prompts textuales: su función es producir máscaras de segmentación a partir de indicaciones visuales (puntos y cajas) sobre imágenes.

La relevancia de esta ficha no está en el modelo base, del que no se aportan especificaciones, sino en el empaquetado ONNX: el autor ofrece dos variantes de precisión, una q4f16 por defecto de 295,38 MB con entrada interactiva de 1008 × 1008 y sin seguimiento temporal, y una fp16 de 1082,28 MB que conserva multirresolución (504 o 1008) y capacidades temporales. La variante q4f16 retiene pesos del encoder en INT4 con bloques secuenciales de 32, elimina la rama de proyección de vídeo no utilizada y almacena las matrices grandes del decoder en FP16, casteadas a FP32 para el cálculo.

El resultado es un artefacto compacto pensado para ejecución en cliente con WebGPU y soporte de `shader-f16`, lo que permite segmentación interactiva en el navegador sin backend dedicado. Se trata, sin embargo, de un paquete experimental con validación limitada y con una deriva de cuantización preexistente documentada por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SAM 3.1 de Meta; exportación ONNX del checkpoint multiplex) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de segmentación, sin contexto textual) |
| Tipos de cuantizacion | q4f16 (INT4 en encoder, FP16 en decoder, FP32 en aritmética), fp16 |
| Idiomas soportados | no disponible (no procesa texto; los prompts textuales no están soportados) |
| Licencia | SAM License (license_name: sam-license, license: other) |
| Formato de pesos | ONNX (`.onnx` más datos externos `.bin` y `manifest.json`) |

## Arquitectura y entrenamiento

El modelo base es SAM 3.1 de Meta, un checkpoint multiplex de segmentación. La exportación no reentrena el modelo: se limita a convertir a ONNX y cuantizar los pesos originales. La arquitectura interna concreta (número de capas, dimensión de embeddings, mecanismo de atención) no se detalla en la información disponible; el autor describe un encoder que produce tres tensores de características interactivas (`interactive_lowres`, `interactive_hires2`, `interactive_hires4`) y un decoder que devuelve cuatro logits de máscara de 288 × 288 junto con puntuaciones de candidatos.

En la variante q4f16, el encoder conserva pesos INT4 con bloques secuenciales de 32, se elimina la rama de proyección de vídeo no utilizada y se compacta el archivo de pesos externo. Las matrices grandes del decoder se guardan en FP16 y se castean a FP32 durante la aritmética. La variante fp16 mantiene la multirresolución original (504 o 1008) y las capacidades de seguimiento temporal. El encoder espera entrada RGB cuadrada con antialiasing en layout CHW float32 con valores en [0, 255]; el decoder recibe coordenadas normalizadas de puntos y cajas, tipos de prompt one-hot y el token de padding not-a-point.

La conversión se apoya en la implementación muggled_sam de heyoeyo, y la integración WebGPU se desarrolló para Blackboard Studio. No se documentan en la información disponible detalles sobre el dataset de entrenamiento del modelo base, el número de tokens ni si hubo RLHF o DPO, lo cual es esperable en un modelo de segmentación.

## Capacidades

- Segmentación interactiva de imágenes a partir de puntos y cajas como indicaciones visuales.
- Generación de máscaras: el decoder devuelve cuatro logits de máscara de 288 × 288 con puntuaciones de candidatos.
- Multirresolución en la variante fp16 (entrada de 504 o 1008 píxeles).
- Seguimiento temporal de vídeo únicamente en la variante fp16; la variante q4f16 por defecto no incluye seguimiento temporal.
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU y `shader-f16`.
- Sin soporte de prompts textuales: el autor indica explícitamente que los prompts de texto no están soportados.
- Sin generación de texto, razonamiento, código ni matemáticas: es un modelo de visión para segmentación.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Segmentación interactiva en herramientas web de edición: el paquete q4f16 de 295,38 MB permite al usuario hacer clic o arrastrar una caja sobre una imagen en el navegador y obtener máscaras al instante, sin enviar la imagen a un servidor.
- Anotación de datasets de visión por computador: el modelo acelera el etiquetado de máscaras binarias a partir de indicaciones mínimas, útil en pipelines de datos para entrenar otros modelos.
- Recorte y eliminación de fondo en aplicaciones de diseño: con entrada de 1008 × 1008 y tres tensores de características, se obtienen máscaras de alta resolución adecuadas para composición gráfica.
- Seguimiento de objetos en vídeo con la variante fp16: al conservar la capacidad temporal, permite mantener la máscara de un objeto a lo largo de fotogramas en flujos de postproducción o análisis de metraje.
- Procesamiento en cliente con privacidad: al ejecutarse íntegramente en WebGPU del navegador, las imágenes no salen del dispositivo, lo que encaja en aplicaciones médicas, legales o de contenido sensible.
- Integración en editores creativos tipo Blackboard Studio: el formato standalone con `manifest.json` y metadatos SHA-256 facilita el despliegue versionado del modelo dentro de una aplicación de escritorio o web.
- Segmentación de imágenes satelitales o de inspección industrial en local: la variante q4f16 reduce el peso a menos de 300 MB, lo que permite distribuirla con la aplicación y ejecutarla en equipos sin GPU dedicada de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo de segmentación y no de lenguaje.

El autor sí documenta una validación experimental interna del paquete q4f16:

| Metrica | Resultado |
|---|---|
| Coincidencia de tensores de características del encoder con la referencia Q4F16 1008 previa | Exacta |
| Máscaras binarias seleccionadas coincidentes | 6 de 6 |
| Ranking de candidatos coincidente | 6 de 6 |
| Deriva máxima de puntuación | 8,8e-7 |
| IoU medio de máscara frente a FP32 (pruebas previas del encoder 1008) | 0,8395 |
| IoU mínimo de máscara frente a FP32 (pruebas previas del encoder 1008) | 0,3091 |

El autor advierte que esta validación mide acuerdo con una referencia, no precisión frente a ground truth ni cualificación independiente sobre metraje real. La poda no corrige la deriva de cuantización preexistente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el payload q4f16 ocupa 295,38 MB y el fp16 1082,28 MB en disco, por lo que la huella en memoria es del orden de cientos de MB a algo más de 1 GB según variante.
- GPU recomendadas: no se especifican modelos concretos; el requisito es un navegador con WebGPU y soporte de `shader-f16`.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo reciente con WebGPU y soporte de FP16, dado el reducido tamaño del payload; no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime Web con WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles. El autor solo indica que el encoder se ejecutó con WebGPU estricto sin fallback a CPU en las pruebas de validación, y que las pruebas del decoder permitieron fallback.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| promc/sam3.1-onnx (q4f16) | no disponible | no aplica | ONNX | SAM License | Hugging Face, 0 descargas |
| promc/sam3.1-onnx (fp16) | no disponible | no aplica | ONNX | SAM License | Hugging Face |
| facebook/sam3.1 | no disponible | no aplica | no disponible | SAM License | Hugging Face (modelo base) |
| muggled_sam (heyoeyo) | no disponible | no aplica | implementación de referencia | licencia de software incluida en `licenses/muggled_sam.txt` | GitHub |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Release experimental: el propio autor lo califica como experimental y desarrollado para Blackboard Studio.
- Sin prompts textuales: el decoder no acepta texto, solo puntos y cajas.
- La variante q4f16 no soporta seguimiento temporal de vídeo; solo la fp16 lo conserva.
- Deriva de cuantización documentada: el IoU medio frente a FP32 es de 0,8395 y el mínimo de 0,3091, con casos de máscara claramente degradados.
- Validación limitada: la comprobación se hizo sobre un único fotograma real con seis prompts y mide acuerdo con una referencia, no precisión real.
- Calidad entre dispositivos no verificada: el autor indica que la calidad cross-device, la colocación estricta del decoder y la instalación standalone en Studio siguen sin verificarse.
- Incompatibilidad: el nuevo formato standalone no es compatible con el instalador de bundles temporales existente de Blackboard Studio; los clientes fijados deben usar la revisión multirresolución anterior.
- Licencia SAM License: es una licencia "other" con términos específicos; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- Sin datos de sesgos ni de alucinación: al no ser un modelo generativo de texto, estos riesgos no aplican del mismo modo, pero no se documenta un análisis de sesgo en segmentación.
- Idiomas no disponibles: el modelo no procesa lenguaje, por lo que la ausencia de soporte multilingüe es intrínseca.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/promc/sam3.1-onnx
- Modelo base: https://huggingface.co/facebook/sam3.1
- Revisión multirresolución anterior: https://huggingface.co/promc/sam3.1-onnx/tree/ca3a8b838638dd1f766a4fda9f71ba38fc06c7eb
- Implementación muggled_sam: https://github.com/heyoeyo/muggled_sam
- Validación del paquete q4f16: https://huggingface.co/promc/sam3.1-onnx/blob/main/q4f16/validation.json
