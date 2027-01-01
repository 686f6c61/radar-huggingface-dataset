# rcagueros/vc-jepa

## Resumen

VC-JEPA es un conjunto de modelos predictivos desarrollados por rcagueros que relacionan estímulos visuales con respuestas neuronales medidas mediante registro de actividad multiunitaria (TVSD) y electroencefalografía (THINGS-EEG2). El modelo toma como entrada características congeladas de DINOv3 ViT-B/16 extraídas de imágenes RGB y predice un embedding de respuesta neuronal de 128 dimensiones que permite dos tareas principales: identificación de imágenes vistas mediante similitud coseno y predicción de actividad neuronal mediante cabezales de lectura ajustados.

El repositorio contiene checkpoints específicos para dos macacos (identificados como N y F) y para diez participantes de EEG, con variantes que cubren diferentes bloques del backbone DINOv3 y distintas regiones corticales (V1, V4 e IT en el caso jerárquico). La propuesta se enmarca en el aprendizaje autosupervisado con arquitecturas JEPA aplicadas a neurociencia, un área emergente que busca alinear representaciones visuales artificiales con representaciones cerebrales.

Su relevancia radica en que ofrece un pipeline reproducible (licencia MIT) para estudiar la correspondencia entre modelos de visión por computador y actividad neural, aunque el alcance está limitado a las poblaciones de registro utilizadas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor ViT (ViTPredictor) sobre características congeladas de DINOv3 ViT-B/16, con NeuralEncoder y DecoderHead |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de 257 tokens: 1 CLS + 256 parches) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en punto flotante) |
| Idiomas soportados | no aplica (modelo de visión y neurociencia) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, bundles de inferencia sin estado del optimizador) |

## Arquitectura y entrenamiento

VC-JEPA emplea un predictor tipo ViT (`ViTPredictor`) que recibe la concatenación del token CLS normalizado y los 256 tokens de parches del bloque indicado de DINOv3 ViT-B/16 (excluyendo tokens de registro), y produce un embedding de respuesta neuronal de 128 dimensiones. Para la predicción de actividad se usa un `DecoderHead` ajustado por población, y para la recuperación de imágenes un `NeuralEncoder` que codifica el registro neural estandarizado. Los checkpoints incluyen configuración (`config`), pesos del predictor, del encoder neural y de los cabezales de lectura.

Los datos de entrenamiento provienen de dos conjuntos: TVSD (actividad multiunitaria normalizada de dos macacos, con sitios de registro listados en `cfg["channels"]`) y THINGS-EEG2 (registros preprocesados de 63 canales de diez participantes, excluyendo el canal de eventos). Las variantes jerárquicas de TVSD emplean techos de ruido de repeticiones de test para ponderar correlaciones de validación durante la selección de bloque. TVSD usa semilla 60 y THINGS-EEG2 semilla 48; se trata de ejecuciones individuales, por lo que los resultados promediados entre semillas pueden diferir. No se especifica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Predicción de un embedding de respuesta neuronal de 128 dimensiones a partir de características visuales de DINOv3.
- Identificación de imágenes vistas mediante comparación por similitud coseno entre el embedding predicho y el registro neural codificado.
- Predicción de actividad neuronal mediante cabezales de lectura ajustados por población.
- Soporte para dos poblaciones de macacos (N y F) con variantes de recuperación y jerárquicas por región (V1, V4, IT).
- Soporte para diez participantes de EEG con dos variantes de cabezal (MLP y CNN).
- Evaluación de codificación posterior sobre 17 electrodos durante los primeros 500 ms (los modelos predicen el registro completo).
- No se documentan capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Estudio de correspondencia entre representaciones visuales artificiales y neurales: usar el predictor para comparar embeddings predichos con registros reales y evaluar qué bloques de DINOv3 se alinean mejor con regiones corticales concretas (V1, V4, IT).
- Decodificación de imágenes percibidas: dado un registro neural, codificarlo con `NeuralEncoder` y recuperar la imagen candidata más probable ordenando embeddings por similitud coseno.
- Evaluación de modelos de visión: emplear los modelos como sonda para medir hasta qué punto las características de DINOv3 capturan información relevante para la actividad cerebral en tareas de percepción visual.
- Investigación en interfaces cerebro-computador: prototipar pipelines de identificación de estímulos visuales a partir de EEG en los diez participantes de THINGS-EEG2.
- Reproducción de experimentos de neurociencia computacional: los checkpoints y el código de carga permiten reproducir evaluaciones de codificación y recuperación con semillas documentadas.
- Análisis comparativo de regiones corticales: las variantes jerárquicas de TVSD permiten estudiar diferencias de predicción entre V1, V4 e IT en los dos macacos.
- Docencia y formación: ejemplo reproducible de integración de modelos de visión congelados con cabezales de decodificación neural en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB, pero no incluye el backbone DINOv3 ViT-B/16, que debe cargarse aparte.
- GPU recomendadas: no disponibles; el ejemplo de carga se ejecuta en CPU (`map_location="cpu"`).
- Cabe en GPU de consumo: no disponible; el tamaño reducido de los bundles sugiere que sí, pero no se confirma.
- Opciones de despliegue: inferencia directa con PyTorch y `huggingface_hub`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VC-JEPA | no disponible | no aplica (257 tokens de entrada) | no disponible | MIT | Hugging Face (`rcagueros/vc-jepa`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Los modelos fueron entrenados para las poblaciones de registro listadas; el rendimiento en sujetos no vistos o protocolos de adquisición distintos no está establecido.
- Los checkpoints son bundles de inferencia que omiten el estado del optimizador, los registros y el backbone DINOv3, que debe obtenerse por separado.
- Los resultados corresponden a ejecuciones individuales (semilla 60 para TVSD, semilla 48 para THINGS-EEG2) y pueden diferir de medias entre semillas.
- La evaluación de codificación posterior en THINGS-EEG2 se limita a 17 electrodos durante los primeros 500 ms, mientras que los modelos predicen el registro completo.
- No se documentan sesgos conocidos ni riesgos de alucinación, aunque el uso en decodificación neural conlleva incertidumbre inherente a la señal.
- La licencia MIT permite uso comercial, pero no se documentan garantías de rendimiento en producción.
- No hay información sobre idiomas ni capacidades de texto; el modelo es exclusivamente visual-neural.

## Enlaces

- Hugging Face: https://huggingface.co/rcagueros/vc-jepa
- Blog post (próximamente): https://www.rcaguero.com/blogs/vc-jepa/
