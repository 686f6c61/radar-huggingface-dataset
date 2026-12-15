# Zeg0/owlv2-base-patch16-ensemble-image-onnx-w8

## Resumen

OWLv2 base patch16 ensemble (image part only, ONNX, 8 bits) es una conversión no oficial de `google/owlv2-base-patch16-ensemble` realizada por el usuario Zeg0. Se trata de un modelo de detección de objetos de vocabulario abierto (open-vocabulary) orientado a la parte visual, exportado a ONNX (opset 17) y cuantizado a pesos de 8 bits mediante el operador `MatMulNBits` de ONNX Runtime. El objetivo declarado es la detección y el conteo guiados por imagen en Android.

La diferencia clave respecto al modelo original es que se ha eliminado el codificador de texto: no se pueden usar consultas en lenguaje natural. La detección se realiza comparando las incrustaciones visuales de las consultas (`class_embeds`) con las posiciones de la imagen. Los pesos se han reducido a 8 bits con tamaño de bloque 32, manteniendo entradas y salidas en float32. El modelo no fue reentrenado ni ajustado.

Es relevante para desarrolladores que necesiten ejecutar detección open-vocabulary en dispositivos con recursos limitados usando ONNX Runtime, aceptando la restricción de consultas solo por imagen en lugar de texto. El repositorio ocupa aproximadamente 0,1 GB y el archivo principal `owlv2_960_w8.onnx` pesa 112.826.729 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OWLv2 (Vision Transformer con patch size 16, variante ensemble); solo parte visual |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 960 x 960) |
| Tipos de cuantizacion | pesos de 8 bits (`MatMulNBits`, block size 32); entradas y salidas en float32 |
| Idiomas soportados | no disponible (sin codificador de texto; no procesa lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (opset 17), archivo `owlv2_960_w8.onnx` |

## Arquitectura y entrenamiento

El modelo deriva de OWLv2, un detector de objetos de vocabulario abierto basado en Vision Transformer con patch size 16 en configuración ensemble. En esta conversión se conserva únicamente la parte de imagen: el codificador de texto del modelo original no está incluido, por lo que las consultas textuales no funcionan. La detección se apoya en incrustaciones visuales normalizadas por posición (`class_embeds`) que se comparan con las incrustaciones de la consulta mediante la fórmula `logit = (class_embeds · query + shift) × scale`.

La conversión se realizó de PyTorch a ONNX (opset 17) y los pesos se redujeron a 8 bits con el operador `com.microsoft.MatMulNBits` (tamaño de bloque 32). Las salidas se modificaron respecto al original: se devuelven por separado las incrustaciones de clase normalizadas, el `logit_shift`, el `logit_scale` y el `objectness`, en lugar de los logits texto/imagen finales. El modelo no fue reentrenado ni ajustado; se trata de una cuantización y exportación directa. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Detección de objetos de vocabulario abierto guiada por imagen (comparación mediante incrustaciones visuales).
- Conteo de objetos en imágenes.
- Entrada de imagen de 960 x 960 píxeles en RGB, colocada en la esquina superior izquierda sobre un cuadrado gris (128, 128, 128), redimensionada a 960 y con normalización CLIP.
- Salida de 3600 cajas (`boxes`, formato cx, cy, w, h normalizado 0..1), 3600 incrustaciones de clase de dimensión 512, `logit_shift`, `logit_scale` y `objectness` (3600 valores cada uno).
- Ejecución en ONNX Runtime, orientada a Android.
- No soporta consultas en lenguaje natural (sin codificador de texto).
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de modalidades de audio o texto.

## Casos de uso

- Detección en dispositivos Android: el modelo se ejecuta con ONNX Runtime en móviles gracias a los pesos de 8 bits (112,8 MB), permitiendo detección de objetos sin conexión a servidor.
- Conteo de objetos en imágenes: usando `objectness` y las cajas de salida se pueden contar instancias de una categoría representada por una imagen de referencia.
- Búsqueda visual por similitud: comparar `class_embeds` de la imagen con incrustaciones de consultas visuales para localizar objetos similares en una escena.
- Sistemas de inventario o control de stock en móvil: identificar y contar productos a partir de una imagen de referencia del artículo, sin necesidad de texto.
- Preprocesado en pipelines de visión: generar cajas candidatas y puntuaciones de objectness que alimenten etapas posteriores de clasificación o seguimiento.
- Aplicaciones de accesibilidad en Android: localizar objetos relevantes en la escena a partir de ejemplos visuales proporcionados por el usuario.
- Automatización de inspección visual en campo: detectar elementos concretos en fotografías tomadas con el dispositivo, con inferencia local y sin dependencia de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión (mAP, recall) ni comparativas de latencia o throughput para esta conversión cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo ONNX ocupa 112,8 MB, por lo que el uso de memoria en inferencia será del orden de cientos de MB incluyendo activaciones, aunque no se proporcionan cifras.
- GPU recomendadas: no disponible. El destino declarado es Android con ONNX Runtime, lo que sugiere ejecución en CPU/NPU móvil.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: ONNX Runtime (requiere el operador `com.microsoft.MatMulNBits`, disponible en el runtime de Microsoft). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Codificador de texto | Licencia | Formato |
|---|---|---|---|---|---|
| Zeg0/owlv2-base-patch16-ensemble-image-onnx-w8 | no disponible | imagen 960 x 960 | No incluido | apache-2.0 | ONNX 8 bits |
| google/owlv2-base-patch16-ensemble | no disponible | imagen + texto | Sí | apache-2.0 | PyTorch |
| OWL-ViT (modelo previo de la familia) | no disponible | imagen + texto | Sí | apache-2.0 | PyTorch |

La comparativa se limita a la familia OWL porque no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada. La diferencia principal frente al modelo original de Google es la ausencia del codificador de texto y la cuantización a 8 bits en formato ONNX.

## Limitaciones y advertencias

- Conversión no oficial: no está publicada, revisada ni respaldada por Google.
- Sin codificador de texto: las consultas en lenguaje natural no funcionan; solo se pueden usar consultas por imagen mediante `class_embeds`.
- Salidas modificadas respecto al original: se devuelven incrustaciones, `logit_shift`, `logit_scale` y `objectness` por separado, por lo que el código cliente debe calcular los logits finales.
- El modelo no fue reentrenado ni ajustado tras la cuantización; puede haber pérdida de precisión por la reducción a 8 bits, aunque no se documentan métricas.
- Dependencia del operador `com.microsoft.MatMulNBits`: requiere un runtime de ONNX Runtime que lo soporte; no es portable a runtimes que no implementen operadores de Microsoft.
- Preprocesado estricto: la imagen debe colocarse en la esquina superior izquierda sobre un cuadrado gris (128, 128, 128), redimensionarse a 960 y aplicar normalización CLIP con media `0.48145466, 0.4578275, 0.40821073` y desviación `0.26862954, 0.26130258, 0.27577711`.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un detector open-vocabulary hereda los sesgos del modelo base de Google.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribución del modelo original de Google.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Zeg0/owlv2-base-patch16-ensemble-image-onnx-w8
- Modelo base: https://huggingface.co/google/owlv2-base-patch16-ensemble
- Paper OWLv2: https://arxiv.org/abs/2306.09683
- Código fuente original (Scenic): https://github.com/google-research/scenic
