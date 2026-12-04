# unclehachik/polytsia-emotion-uk

## Resumen

Polytsia emotion-uk (UA-LitEmo v2) es un modelo de clasificación de texto multietiqueta especializado en la detección de 11 emociones en prosa literaria en ucraniano: ira, desprecio, asco, miedo, decepción, gratitud, alegría, amor, neutralidad, tristeza y sorpresa. Lo desarrolla unclehachik en el marco de un trabajo de fin de máster de la Universidad Nacional de Chernivtsi (Yuri Fedkovych, 2026) para el sistema de lectura terapéutica personalizada "Read to Heal Ukraine" ("Politsia"), que recomienda textos literarios según el perfil emocional del lector.

Técnicamente es un fine-tuning del modelo `tabularisai/multilingual-emotion-classification`, basado en XLM-R base con 278.052.107 parámetros totales. Se trata, por tanto, de un encoder transformer de tipo RoBERTa multilingüe adaptado a una tarea concreta de clasificación multietiqueta, no de un modelo generativo. La salida es un vector de probabilidades (una por emoción, con sigmoid independiente) más un fichero `calibration.json` con umbrales y escalas para convertir esas probabilidades en decisiones binarias.

Su relevancia es acotada pero específica: cubre un nicho poco atendido como es el análisis emocional de literatura ucraniana con un modelo ligero, desplegable en CPU y con una metodología reproducible (partición por obras, validación separada, calibración post-hoc y métricas reportadas con intervalos de confianza). No es un modelo de propósito general ni compite con los grandes LLM; compite con clasificadores de emoción multilingües en una tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R base, familia RoBERTa multilingüe) |
| Parametros totales | 278.052.107 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens (truncación en el preprocesado del autor) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización a int8/fp16 posible vía transformers/PyTorch, no documentada por el autor) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | other, "same-as-base-model" (heredada de tabularisai/multilingual-emotion-classification) |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `tabularisai/multilingual-emotion-classification`, un XLM-R base de 278 M de parámetros con cabeza de clasificación multietiqueta. El fine-tuning se realizó sobre la parte de entrenamiento de UA-LitEmo v2 (439 fragmentos, de los cuales 149 provienen de BRUK y el conjunto completo incluye 500 de ELTeC-ukr), con una partición de validación de 70 fragmentos y una partición de test de 140 fragmentos, divididas por obras para evitar fuga de información entre train y test. Se entrenaron 6 épocas con learning rate 3e-5, batch 16, seed 42 y los 6 niveles inferiores del encoder congelados, en Google Colab sobre una NVIDIA T4. Los textos se trocearon en fragmentos de hasta 200 palabras (máximo 384 tokens).

La innovación metodológica no está en la arquitectura, sino en el pipeline de inferencia: el texto se divide en trozos de hasta 200 palabras, se obtienen probabilidades sigmoid por trozo, se promedian y finalmente se recalibran mediante una transformación p' = σ((p − t)/s) con parámetros por emoción almacenados en `calibration.json`. Una emoción se considera presente si p' ≥ 0,5. No se reporta uso de RLHF, DPO ni datos sintéticos; el ajuste es supervisado estándar con pérdida de entropía cruzada binaria por etiqueta.

## Capacidades

- Clasificación multietiqueta de 11 emociones en texto ucraniano: ira, desprecio, asco, miedo, decepción, gratitud, alegría, amor, neutralidad, tristeza y sorpresa.
- Manejo de documentos largos mediante troceado en ventanas de hasta 200 palabras y agregación por media de probabilidades.
- Calibración post-hoc por emoción para ajustar el punto de decisión a 0,5.
- Especialización en prosa literaria ucraniana (registro narrativo, no conversacional ni técnico).
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto: es exclusivamente un clasificador.
- Capacidad multilingüe heredada del backbone XLM-R, pero solo validada y declarada para ucraniano.

## Casos de uso

- Lectura terapéutica personalizada: el sistema "Read to Heal Ukraine" usa las probabilidades por emoción para recomendar fragmentos literarios que encajen con el estado emocional o el objetivo terapéutico del lector, aprovechando la especialización del modelo en prosa ucraniana.
- Etiquetado emocional de corpus literarios: permite anotar automáticamente colecciones de ELTeC-ukr o BRUK con un vector de 11 emociones por fragmento, como paso previo a estudios computacionales de historia de las emociones.
- Análisis de arcos emocionales en obras: al trocear por ventanas de 200 palabras y agregar, se pueden trazar curvas de emoción a lo largo de un relato para estudiar su estructura narrativa.
- Filtrado y curación editorial: editoriales o bibliotecas digitales pueden clasificar catálogos por tono emocional para generar recomendaciones o advertencias de contenido.
- Investigación en PLN ucraniano: sirve como baseline reproducible (partición por obras, seeds múltiples, calibración documentada) para comparar futuros modelos de emoción en ucraniano.
- Sistemas de bienestar y salud mental de bajo coste: al ser un encoder de 278 M de parámetros, puede ejecutarse en CPU o en una GPU consumer pequeña dentro de aplicaciones de acompañamiento lector sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre la partición de test (140 fragmentos):

| Metrica | Valor |
|---|---|
| macro-F1 (seed 42, modelo publicado) | 0,498 |
| macro-F1 (media de 3 seeds 42, 7, 2026) | 0,514 [0,46; 0,57] |
| ROC-AUC (media de 3 seeds) | 0,831 |
| Media por seed | 0,496 ± 0,003 |

No se han publicado resultados comparativos con otros modelos de emoción en ucraniano en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,1-1,5 GB (278 M de parámetros más activaciones con batches pequeños); en fp16 aproximadamente 0,6-0,8 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para volúmenes moderados.
- Entrenamiento de referencia: NVIDIA T4 en Google Colab, 6 épocas con 6 capas congeladas.
- Despliegue: transformers con PyTorch (ruta documentada por el autor), exportación a ONNX u otras runtimes de inferencia para clasificadores; no aplica llama.cpp/Ollama/vLLM en su configuración estándar de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| polytsia-emotion-uk | 278 M | 384 tokens | Emoción multietiqueta (11 clases), ucraniano literario | other (same-as-base-model) | Hugging Face |
| tabularisai/multilingual-emotion-classification | ~278 M (XLM-R base) | 512 tokens típicos en XLM-R | Emoción multilingüe (modelo base) | no disponible en esta ficha | Hugging Face |
| XLM-R base (FacebookAI) | 278 M | 512 tokens | Encoder multilingüe de propósito general | MIT | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Rendimiento modesto: macro-F1 de 0,498 en el modelo publicado y 0,514 de media en tres seeds, con un intervalo amplio [0,46; 0,57]; no es adecuado para decisiones críticas sin supervisión humana.
- Entrenado con solo 439 fragmentos de entrenamiento, lo que limita la generalización fuera del dominio literario ucraniano.
- Especializado en prosa literaria: su comportamiento en texto conversacional, redes sociales, prensa o texto técnico no está validado.
- Solo declarado para ucraniano; el backbone es multilingüe, pero no hay evaluación en otras lenguas.
- La licencia "same-as-base-model" remite a la del modelo base; conviene revisar los términos de `tabularisai/multilingual-emotion-classification` antes de un uso comercial, ya que la ficha no los detalla.
- Riesgo de sesgo derivado del corpus (ELTeC-ukr y BRUK): la distribución de emociones y registros refleja esas fuentes y puede no representar el ucraniano contemporáneo general.
- El pipeline de inferencia requiere el fichero `calibration.json`; usarlo sin calibrar altera el punto de decisión y, por tanto, las métricas reportadas.
- Modelo de muy baja adopción (0 descargas, 0 likes en el momento de la consulta): sin validación independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unclehachik/polytsia-emotion-uk
- Modelo base: https://huggingface.co/tabularisai/multilingual-emotion-classification
- Repositorio de código y datos: https://github.com/SteveKSV/polytsia
- Licencia del modelo base: https://huggingface.co/tabularisai/multilingual-emotion-classification
