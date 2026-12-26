# nitishbheema/vit-indian-food-46

## Resumen

ViT Indian Food 46 es un clasificador de imágenes de comida india con 46 clases, desarrollado por el usuario de Hugging Face nitishbheema. Se trata de un fine-tuning de `google/vit-base-patch16-224-in21k`, un Vision Transformer base preentrenado en ImageNet-21k, exportado a ONNX con cuantización INT8 (QUInt8) para inferencia ligera en CPU o en el navegador mediante Transformers.js con WASM.

El modelo resuelve la tarea de clasificar una fotografía en una de 46 categorías canónicas de platos indios, con una precisión top-1 reportada del 93,37% y top-3 del 97,79% sobre un conjunto de test retenido de 2.442 imágenes. Es relevante ahora como pieza de despliegue en entornos con recursos limitados, ya que combina un checkpoint de ViT ampliamente conocido con un export ONNX cuantizado de 82,92 MB y una latencia de 154,27 ms en CPU.

El repositorio se encontraba en preparación en el momento de la consulta: la model card está publicada, pero los pesos ONNX y los archivos de configuración del procesador debían subirse todavía antes de que el modelo pudiera usarse. El modelo no estima porciones, calorías ni valores nutricionales; es exclusivamente un clasificador de categoría de plato.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), basado en `google/vit-base-patch16-224-in21k`, patch 16x16, resolución de entrada 224x224 |
| Parametros totales | no disponible (no se indica el recuento exacto; el backbone ViT-base tiene del orden de 86 M, pero no está confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada de imagen 224x224) |
| Tipos de cuantizacion | INT8 QUInt8 (export ONNX) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | CC BY 4.0 (metadatos y distribución del modelo); los datasets de entrenamiento tienen sus propias licencias |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`); también config.json y preprocessor_config.json previstos |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer base con patch de 16x16 y entrada de 224x224 píxeles, inicializado desde `google/vit-base-patch16-224-in21k`. Sobre ese backbone se realizó un fine-tuning para clasificación en 46 clases de comida india, y después se exportó a ONNX con cuantización INT8 QUInt8, pensado para ejecutarse en ONNX Runtime o en Transformers.js con WASM. La salida es un ranking de puntuaciones por clase.

Los datos de entrenamiento combinan dos fuentes: el dataset Enhanced Indian Food Classification (SohlHealth, CC BY 4.0, con atribución obligatoria) y el Indian Foods Dataset (bharat-raghunathan, identificado como CC0 1.0, aunque la procedencia de las imágenes y los derechos del sitio de origen pueden requerir revisión aparte). Ambos datasets se deduplicaron y se mapearon a 46 clases canónicas; el conjunto limpio reportado contiene 18.967 imágenes, y el split de test retenido (2.442 imágenes) no se usó ni para entrenamiento ni para selección de checkpoint. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de aumento adicionales.

## Capacidades

- Clasificación de imágenes de comida india en 46 clases canónicas, con salida de puntuaciones ordenadas.
- Inferencia ligera en CPU mediante ONNX Runtime, con latencia reportada de 154,27 ms.
- Ejecución en navegador o entornos JavaScript a través de Transformers.js con WASM.
- Modelo de tamaño reducido (82,92 MB en ONNX INT8), adecuado para dispositivos con poca memoria.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de imagen puro.
- No tiene capacidades multilingües de texto ni modo de razonamiento.
- No realiza visión generativa, detección, segmentación ni descripción de imagen: solo clasificación de clase única.

## Casos de uso

- Clasificación de platos en aplicaciones móviles de registro de comidas: el usuario fotografía un plato y el modelo devuelve la categoría principal; después una base de datos nutricional verificada y la confirmación del usuario aportan las porciones y los valores, tal como exige la model card.
- Etiquetado automático de catálogos de restaurantes: procesar lotes de fotos de menú para asignar categorías de plato y facilitar la organización del catálogo o la búsqueda por tipo de comida.
- Moderación y ordenación de contenido en plataformas de recetas: clasificar imágenes subidas por usuarios para enrutarlas a la sección correspondiente o detectar envíos fuera de categoría.
- Inferencia en el navegador con Transformers.js: demos o herramientas web que clasifican una foto localmente sin enviar la imagen a un servidor, aprovechando el export ONNX cuantizado y WASM.
- Procesamiento en dispositivos con recursos limitados: integración en Raspberry Pi, portátiles sin GPU o entornos de borde usando ONNX Runtime en CPU, con un modelo de 82,92 MB.
- Filtrado previo en pipelines de análisis dietético: usar la categoría predicha como primer paso para seleccionar una tabla nutricional candidata, siempre con revisión humana antes de registrar la comida.
- Investigación sobre clasificación fine-grained de cocina: servir como línea base reproducible para comparar arquitecturas o técnicas de cuantización en un problema de 46 clases con dataset público.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split de test retenido del proyecto (2.442 imágenes, 46 clases):

| Metrica | Resultado |
|---|---:|
| Top-1 accuracy | 93,37% |
| Top-3 accuracy | 97,79% |
| Macro F1 | 0,9215 |
| Tamano del modelo ONNX | 82,92 MB |
| Latencia de inferencia en CPU | 154,27 ms |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros benchmarks estándar no aplican a este tipo de modelo, y no se aportan comparaciones con clasificadores alternativos). Los resultados son específicos del dataset y no garantizan el rendimiento en fotografías arbitrarias, platos mixtos, comidas de restaurante o comida real de hostelería; las clases subrepresentadas tienen estimaciones menos fiables.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo ONNX INT8 de 82,92 MB requiere del orden de unos pocos cientos de MB de memoria, aunque no se publica una cifra oficial.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU mediante ONNX Runtime. Cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) puede ejecutarlo con margen amplio, pero no hay datos de rendimiento en GPU.
- Cabe en GPU consumer: sí, por tamaño (82,92 MB en INT8), aunque el caso de uso declarado es CPU.
- Opciones de despliegue: ONNX Runtime (CPU o WASM) y Transformers.js con WASM. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un clasificador de imagen ViT.
- Latencia y throughput estimados: 154,27 ms por inferencia en CPU según el autor; no se publica throughput en lote ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Contexto/entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ViT Indian Food 46 (este modelo) | ViT-base patch16, ONNX INT8 | 46 clases de comida india | Imagen 224x224 | Top-1 93,37%; top-3 97,79%; macro F1 0,9215 | CC BY 4.0 | Repositorio en preparación; pesos ONNX pendientes de subida |
| `google/vit-base-patch16-224-in21k` | ViT-base patch16 | 21k clases de ImageNet-21k | Imagen 224x224 | No disponible en esta ficha | No disponible en la información proporcionada | Público en Hugging Face |
| Clasificadores de comida basados en CNN (por ejemplo, ResNet o EfficientNet fine-tuned) | CNN | Variable según dataset | Imagen variable | No disponible en la información proporcionada | Variable | No disponible en la información proporcionada |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Una sola imagen puede contener varios alimentos; el modelo predice una única clase principal y puede omitir ingredientes o acompañamientos.
- Platos visualmente parecidos pueden confundirse entre sí.
- Alimentos no soportados e imágenes que no son comida pueden recibir igualmente una puntuación de clase; la confianza softmax no es un detector fiable de fuera de distribución.
- El modelo no estima gramos, tamaño de ración, calorías, macronutrientes, alérgenos ni seguridad alimentaria; se requiere confirmación del usuario y una base de datos nutricional de confianza antes de registrar una comida.
- Los resultados de evaluación son específicos del dataset y no garantizan el rendimiento en fotografías arbitrarias, platos mixtos, comidas de restaurante o comida real de hostelería.
- Las clases subrepresentadas tienen estimaciones de rendimiento menos fiables.
- En el momento de la consulta, el repositorio está en preparación: faltan los pesos ONNX y los archivos de configuración y procesador, por lo que el modelo no puede usarse todavía.
- La licencia CC BY 4.0 exige atribución a SohlHealth por el dataset Enhanced Indian Food Classification; antes de redistribuir comercialmente conviene revisar la procedencia de las imágenes y los términos de los datasets de origen.
- El dataset Indian Foods Dataset se identifica como CC0 1.0, pero la procedencia de las imágenes y los derechos del sitio de origen pueden requerir revisión separada.
- No hay información sobre sesgos demográficos o geográficos del dataset más allá de la advertencia sobre clases subrepresentadas.

## Enlaces

- Hugging Face: https://huggingface.co/nitishbheema/vit-indian-food-46
- Dataset Enhanced Indian Food Classification: https://huggingface.co/datasets/SohlHealth/enhanced-indian-food-classification
- Dataset Indian Foods Dataset: https://huggingface.co/datasets/bharat-raghunathan/indian-foods-dataset
- Modelo base: `google/vit-base-patch16-224-in21k` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos adicionales.
