# proxyman13/spotter-food-itemizer

## Resumen

Spotter food itemizer es un ajuste fino del modelo vision-lenguaje Qwen3-VL-2B-Instruct, desarrollado por el usuario proxyman13 para la aplicación iOS Spotter. Su función es convertir una fotografía de una comida en una lista estructurada en JSON de cada alimento o bebida visible, asignando a cada uno un identificador canónico de un vocabulario cerrado de 264 alimentos turcos, junto con el método de cocción, la grasa visible, la presencia de salsa y la proporción del área ocupada. El modelo no estima calorías, gramos ni nutrientes: esa parte la resuelve la aplicación con su propia tabla nutricional.

El modelo parte de la arquitectura Qwen3-VL (transformer multimodal con torre de visión) de 2.127.532.032 parámetros y se distribuye en formato MLX con el modelo de lenguaje cuantizado a 6 bits y la torre de visión a 8 bits, ocupando 1,85 GB. Está pensado para inferencia en dispositivo (on-device) en hardware Apple Silicon, y carga tanto con mlx-vlm en Python como con mlx-swift-lm en Swift.

Su relevancia radica en el enfoque: en lugar de pedir al modelo que estime valores nutricionales (propenso a alucinaciones), lo restringe a una tarea de clasificación e itemización con esquema fijo y vocabulario cerrado, delegando el cálculo nutricional a una tabla externa. El ajuste se realizó con QLoRA sobre 3.000 pasos y logra un 100 % de JSON válido en el conjunto de test frente al 87,5 % del modelo base zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-lenguaje) |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX: modelo de lenguaje 6 bits, torre de vision 8 bits (group size 64) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 1,85 GB; repo de 1,8 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-VL-2B-Instruct, un transformer multimodal que combina una torre de visión con un modelo de lenguaje. El ajuste se realizó mediante QLoRA con mlx-vlm 0.8.2: 3.000 pasos, batch de 1 con 4 acumulaciones, learning rate 2e-4 con scheduler coseno, y el adaptador se fusionó en los pesos finales. Los pesos resultantes se cuantizaron a 6 bits para el modelo de lenguaje y 8 bits para la torre de visión.

Los datos de entrenamiento provienen de cinco fuentes: Nutrition5k (1.500 filas, licencia CC BY 4.0), FoodSeg103 (1.800 filas, Apache-2.0), TurkishFoods-25 (1.750 filas, Apache-2.0), alpsahin/Turkish-Food-Dataset-v3 (3.000 filas, sin licencia declarada) y Open Food Facts (855 filas), más 244 archivos de Wikimedia Commons. Las etiquetas de proporción, cocción, grasa y salsa se aprendieron de etiquetas débiles (área de máscaras de segmentación, ratios de peso de ingredientes, valores por defecto de categoría), por lo que son aproximadas. El prompt de inferencia es fijo (`food_prompt.json`, versión 1), con la imagen antes del texto en el turno de usuario, decodificación greedy (temperatura 0) y un máximo de 320 tokens nuevos. Las imágenes de entrenamiento tenían un lado largo máximo de 448 px.

## Capacidades

- Itemización de alimentos en fotografías: identifica cada alimento o bebida visible y lo mapea a uno de los 264 identificadores del vocabulario cerrado (`food_vocab.tsv`), con `unknown_food` cuando nada encaja.
- Salida JSON estructurada y validada: campos `id`, `name_tr`, `cooking`, `visible_fat`, `sauce` y `share`, con un máximo de 8 ítems por imagen.
- Clasificación de método de cocción: `raw`, `boiled`, `grilled`, `fried`, `baked`, `sauteed`, `stewed`, `packaged`, `unknown`.
- Detección de grasa visible (`none`, `low`, `high`) y presencia de salsa (booleano).
- Estimación de proporción del área visible de cada ítem (0–1, suma aproximada de 1, ordenados de mayor a menor).
- Capacidad multilingüe limitada a turco e inglés, con nombres de visualización en turco.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo de tarea única.
- No estima calorías, gramos ni nutrientes por diseño explícito.

## Casos de uso

- Itemización de comidas en la app Spotter: el modelo recibe la foto de un plato y devuelve la lista de alimentos con sus identificadores, que la app cruza con su tabla nutricional (basada en USDA FoodData Central) para calcular calorías y macros. Es el caso de uso previsto y el único documentado por el autor.
- Registro dietético asistido: el usuario fotografía su comida, el modelo propone los ítems y el usuario confirma o corrige cada uno antes de guardar el registro; la proporción estimada sirve como punto de partida editable para el tamaño de ración.
- Clasificación de platos de cocina turca: el modelo distingue entre alimentos visualmente parecidos (pirinç patlağı frente a arroz, simit frente a poğaça, bulgur frente a arroz pilaf, ayran frente a yogur), con una precisión del 74,2 % en el conjunto de confusión de 240 fotos.
- Detección de alimentos envasados: gracias al entrenamiento con imágenes de Open Food Facts, puede identificar productos envasados y marcarlos con `cooking: packaged`, útil para apps de seguimiento de compra o inventario de despensa.
- Etiquetado previo en pipelines de anotación: el JSON estructurado puede servir como primera pasada automática en la anotación de datasets de imágenes de comida, que luego revisa un humano.
- Filtrado de imágenes por contenido alimentario: la lista de ítems devuelta permite clasificar y organizar galerías de fotos de comidas por tipo de alimento o método de cocción.
- Inferencia local en dispositivo: al ocupar 1,85 GB en formato MLX, puede ejecutarse en un Mac con Apple Silicon o en un iPhone compatible con mlx-swift-lm, sin enviar fotos a un servidor, lo que resulta adecuado para aplicaciones con requisitos de privacidad.

## Benchmarks y rendimiento

Evaluación con subconjuntos de semilla fija estratificados por fuente: conjunto de confusión de 240 fotos, test de 200 fotos y `trmulti` de 27 platos turcos multi-ítem anotados a mano. Latencia medida en un Mac M4 con mlx-vlm 0.8.2, temperatura 0 y ≤ 320 tokens.

| Metrica | Qwen3.5-2B-4bit zero-shot | Qwen3-VL-2B-4bit zero-shot | Qwen3-VL-2B + LoRA (adapter) | Este modelo (fused q6/v8) |
|---|---:|---:|---:|---:|
| JSON valido (test) | 81,0 % | 87,5 % | 100 % | 100 % |
| Escribe kcal/gramos (test) | — | 0,5 % | 0 % | 0 % |
| Item F1 (test) | 0,303 | 0,291 | 0,687 (P 0,73 / R 0,65) | 0,689 |
| Top-1 plato unico (test, 122 fotos) | 18,9 % | 19,7 % | 82,0 % | 81,1 % |
| Precision pares de confusion (240) | 7,9 % | 12,5 % | 75,0 % | 74,2 % |
| — pirinç patlağı (23) | 0 % | 0 % | 78,3 % | 87,0 % |
| Item F1, `trmulti` (27 platos turcos) | — | 0,070 | 0,221 | 0,181 |
| Latencia media por foto | 7,7 s | 5,5 s | 1,4 s | 1,5 s (mediana 1,1) |

Item F1 por fuente (adaptador, test): FoodSeg103 0,67 · Nutrition5k 0,58 · TurkishFoods-25 0,88 · Turkish-Food-Dataset-v3 0,65 · Open Food Facts 0,90.

## Requisitos de hardware

- VRAM/memoria estimada: 1,85 GB de pesos en formato MLX (6 bits lenguaje, 8 bits visión); el consumo total de memoria durante la inferencia no está documentado.
- Hardware objetivo: Apple Silicon. La latencia de referencia (1,5 s de media, 1,1 s de mediana) se midió en un Mac M4.
- GPU dedicadas (NVIDIA A100, H100, RTX 4090): no aplica directamente, ya que los pesos están en formato MLX, no en safetensors estándar ni GGUF.
- Cabe en hardware de consumo Apple: sí, en cualquier Mac con Apple Silicon y presumiblemente en iPhone compatible mediante mlx-swift-lm 3.33 (`MLXVLM`, tipo `qwen3_vl`).
- Opciones de despliegue: mlx-vlm 0.8.2 en Python y mlx-swift-lm 3.33 en Swift. No hay pesos GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Throughput: no disponible; solo se publica latencia por foto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Item F1 (test) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Spotter food itemizer (este modelo) | 2,13 B | no disponible | 0,689 | Apache-2.0 | MLX 6/8 bits |
| Qwen3-VL-2B-Instruct (base, zero-shot) | 2,13 B | no disponible | 0,291 | Apache-2.0 | safetensors, MLX, GGUF |
| Qwen3-VL-2B-Instruct + LoRA (adaptador sin fusionar) | 2,13 B | no disponible | 0,687 | Apache-2.0 | adaptador LoRA |
| Qwen3.5-2B-4bit (zero-shot, referencia del autor) | ~2 B | no disponible | 0,303 | no disponible | MLX 4 bits |

La comparación se limita a las variantes evaluadas por el propio autor en la model card; no se dispone de datos de otros modelos de itemización de alimentos para comparar.

## Limitaciones y advertencias

- Platos turcos multi-ítem: rendimiento débil (Item F1 de 0,181 en `trmulti`); el modelo suele listar solo el plato principal (por ejemplo, şiş + bulgur + tomate + pimiento se reduce a "kebap").
- Confusión entre subtipos de kebab y köfte (adana kebap se clasifica como kebap; İzmir köfte se confunde con köfte).
- Clases con muy pocas fotos de evaluación (poğaça, açma, lor, yufka, şiş kebap: 1–5 fotos), por lo que sus métricas no son fiables.
- Alimentos sin envasar como pirinç patlağı, mısır patlağı, lavaş y yufka tienen muy pocas fotos reales (mayoritariamente fotos de envase).
- Las etiquetas de `share`, `cooking`, `visible_fat` y `sauce` se aprendieron de etiquetas débiles y son aproximadas.
- El modelo nunca debe usarse como valor calórico: no estima calorías, gramos ni nutrientes, y su salida no es un dato nutricional.
- No es un dispositivo médico; no debe usarse para decisiones de alergias o restricciones dietéticas.
- La licencia Apache-2.0 cubre el modelo base y este ajuste, pero el dataset alpsahin/Turkish-Food-Dataset-v3 no declara licencia y se usó en el entrenamiento; el autor indica que el pipeline permite reentrenar sin él (`build_sft.py --drop tfd3`).
- Idioma limitado a turco e inglés, con nombres de visualización únicamente en turco.
- Formato MLX exclusivamente: no hay pesos GGUF ni safetensors estándar para despliegue en GPUs NVIDIA.
- Riesgo de alucinación mitigado parcialmente por el vocabulario cerrado y el esquema JSON fijo, pero persiste en la selección de identificadores y en la estimación de proporciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proxyman13/spotter-food-itemizer
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Base cuantizada usada para el ajuste: https://huggingface.co/mlx-community/Qwen3-VL-2B-Instruct-4bit
- Dataset Nutrition5k: https://github.com/google-research-datasets/Nutrition5k
- Dataset FoodSeg103: https://huggingface.co/datasets/EduardoPacheco/FoodSeg103
- Dataset TurkishFoods-25: https://huggingface.co/datasets/yunusserhat/TurkishFoods-25
- Dataset Turkish-Food-Dataset-v3: https://huggingface.co/datasets/alpsahin/Turkish-Food-Dataset-v3
- Open Food Facts: https://world.openfoodfacts.org
