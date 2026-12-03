# Zenbu/embeddinggemma-2-text-lid-probe

## Resumen

EmbeddingGemma 2 Text-LID Probe es una sonda lineal de clasificación de idioma escrito construida sobre la segunda capa del modelo de embeddings `google/embeddinggemma-2`. La desarrolla el usuario Zenbu y resuelve un problema concreto: los modelos de embeddings multilingües proyectan textos de distintos idiomas en un mismo espacio semántico compartido, de modo que el vector final no conserva información sobre el idioma de origen. Esta sonda recupera esa señal a partir de las activaciones tempranas del transformer.

Técnicamente no es un modelo generativo ni un transformer completo, sino un clasificador lineal de 10.260 parámetros float32 (unos 41 KB) que se aplica sobre las representaciones de 512 dimensiones de la capa 2 del modelo base congelado. Clasifica el texto en 20 clases: 17 idiomas escritos (`en`, `pt`, `es`, `fr`, `de`, `it`, `nl`, `pl`, `ru`, `uk`, `tr`, `ar`, `hi`, `zh`, `ja`, `ko`, `vi`), más `other_lang`, `code` y `noise` como clases de reserva.

Su relevancia práctica está en el coste casi nulo: puede ejecutarse durante una pasada de embedding normal sin cargar un modelo de detección de idioma independiente, o bien detenerse tras la capa 2 (unos 158 MB de RAM en MLX de 8 bits) para clasificar idioma sin completar las 24 capas. Está pensado para filtrar fragmentos no ingleses, descartar código y logs, o enrutar documentos antes de indexar y rerankear.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal (regresion logistica multiclase) sobre la capa 2 de `google/embeddinggemma-2`; el modelo base es un transformer de embeddings |
| Parametros totales | 10.260 parametros float32 en `W_eff` y `b_eff` (sonda); repo de 0.0 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 80 tokens de cuerpo; textos largos con ventanas solapadas de 64 tokens y salto de 32 |
| Tipos de cuantizacion | MLX 8-bit (ruta de inferencia documentada); pesos de la sonda en float32 |
| Idiomas soportados | 17 idiomas escritos mas `other_lang` (entrenado con 33 idiomas de sib200 y 34 de FLEURS), `code` y `noise` |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors; libreria MLX (con soporte PyTorch) |

## Arquitectura y entrenamiento

La sonda es una capa lineal que toma las activaciones de `language_model.layers[2]` del modelo base congelado `google/embeddinggemma-2`, con vectores de 512 dimensiones normalizados L2 antes de la proyeccion lineal. Produce 20 logits en orden fijo correspondientes a las clases de idioma, `other_lang`, `code` y `noise`. Se entrenó sobre un conjunto heterogeneo de datasets: `Davlan/sib200` y `google/fleurs` para cobertura multilingüe, `papluca/language-identification` para identificación de idioma, `commul/universal_dependencies` y `bigcode/commitpackft` para código y texto técnico. La clase `code` cubre 16 formatos permisivos más fragmentos cortos sin comentarios; `noise` cubre logs, trazas, tablas CSV/TSV, base64, JWT, hashes SHA-256, UUIDs y URLs.

La innovación clave es empírica: un barrido de 24 capas sobre 1.573 textos de test mostró que la capa 2 (512 dimensiones) alcanza un 98,09% de precisión de idioma y un 100,0% en traducciones paralelas, mientras que en la capa 8 la precisión en traducciones paralelas cae al 77,45% y en los `text_embeds` finales al 86,27% (66,4% en idiomas no vistos), a medida que el matching cross-lingual de temas sube de 0,457 a 0,608. Es decir, la señal de idioma existe en capas tempranas y se diluye al profundizar. La sonda incorpora además un umbral de confianza `language_confident` que exige al menos 5 tokens de cuerpo y una puntuación ajustada por longitud `>= 0,65`, con escalado de logits por `sqrt(1 + 6.0 / max(n, 1.0))` para penalizar textos cortos.

## Capacidades

- Clasificación de idioma escrito en 17 idiomas concretos con etiqueta de confianza.
- Detección de código fuente, ficheros de configuración y marcado como clase `code`.
- Detección de ruido no lingüístico (logs, trazas, tablas, base64, JWT, hashes, UUIDs, URLs) como clase `noise`.
- Agrupación de idiomas fuera de la lista en `other_lang`, con capacidad de generalización a idiomas no vistos.
- Capacidad de abstención mediante `language_confident` cuando la confianza es baja o el texto es demasiado corto.
- Ejecución concurrente con la generación de embeddings, sin coste adicional apreciable.
- Modo de parada temprana tras la capa 2 para clasificar idioma sin completar el transformer.
- Clasificador opcional experimental de rol de contenido (14 KB) incluido en el bundle.

## Casos de uso

- Filtrado previo a indexación: descartar fragmentos no ingleses, código o logs antes de enviarlos a un pipeline RAG, usando la etiqueta de idioma y las clases `code`/`noise` sin cargar un detector independiente.
- Enrutamiento multilingüe en buscadores: dirigir cada chunk al índice o al reranker del idioma correspondiente durante la misma pasada de embedding, aprovechando que la sonda lee la capa 2 a coste casi nulo.
- Limpieza de corpus de entrenamiento: eliminar tablas, trazas de error y URLs de datasets de texto antes del preprocesado, con la clase `noise` como filtro automático.
- Detección de código en repositorios: escanear un repositorio local y separar ficheros de código y configuración del texto en prosa, con un 48/48 en el escaneo de repo reportado por el autor.
- Procesamiento de documentos bilingües: identificar los conjuntos exactos de idiomas presentes en documentos con mezcla 50/50 y 80/20 (12/12 en las pruebas del autor).
- Moderación y análisis de redes sociales: clasificar comandos cortos y tuits (97,11% de precisión en `mteb/massive_scenario`) para segmentar por idioma antes de análisis posteriores.
- Reducción de latencia en clasificación de idioma: usar el modo de parada temprana tras la capa 2 (10,17 ms/texto frente a 109,27 ms/texto en las 24 capas sobre un Mac con M1) en lugar de un modelo de language-ID completo.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Precisión de idioma, capa 2 (1.573 textos) | 98,09% |
| Precisión en traducciones paralelas, capa 2 | 100,0% |
| Precisión en traducciones paralelas, capa 8 | 77,45% |
| Precisión en `text_embeds` finales | 86,27% (66,4% en idiomas no vistos) |
| Precisión held-out global (artículos, markdown, código, configs, logs, tablas) | 99,73% |
| Macro-F1 held-out | 0,9978 |
| Escaneo de repo local | 48/48 |
| Documentos bilingües (50/50 y 80/20) | 12/12 conjuntos exactos |
| Comandos y tuits cortos (`mteb/massive_scenario`, 17 splits) | 97,11% (99,66% de precisión con `language_confident`) |
| Tuits no romanizados (`cardiffnlp`, 7 idiomas) | 96,67% (99,01% de precisión con confianza) |
| Idiomas no vistos `sib200` (14 idiomas) | 419/420, 0 falsos positivos con confianza |
| Idiomas no vistos `massive_scenario` (11 idiomas) | 423/440 |
| Latencia capa 2 (M1 Mac) | 10,17 ms/texto |
| Latencia 24 capas (M1 Mac) | 109,27 ms/texto |

## Requisitos de hardware

- Sonda: 41 KB en float32; requiere cargar el modelo base `google/embeddinggemma-2` para acceder a las activaciones de la capa 2.
- Modo de parada temprana tras la capa 2: unos 158 MB de RAM en MLX de 8 bits, saltando las capas 3 a 23.
- Pasada completa de embedding: requiere el modelo base completo; la sonda añade coste prácticamente nulo.
- Cabe en cualquier GPU de consumo y en Apple Silicon; el autor reporta tiempos sobre un Mac con M1.
- Despliegue: MLX (ruta principal, con `probe_inference.py` y `egemma2-engine`), con soporte PyTorch en los tags.
- Compatibilidad verificada: `probe_inference.py` en MLX 8-bit y `egemma2-engine` coinciden 6/6 con `max_prob_delta = 0.000000`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Zenbu/embeddinggemma-2-text-lid-probe | Sonda lineal sobre capa 2 | 10.260 | 17 + other_lang | CC-BY-SA-4.0 | Clasificación durante embedding, coste casi nulo |
| Detector de idioma dedicado (p. ej. fastText / CLD3) | Clasificador independiente | No disponible | Amplio | No disponible | Requiere modelo separado |
| `google/embeddinggemma-2` (base) | Modelo de embeddings | No disponible | Multilingüe | No disponible | No expone idioma en el vector final |

No se dispone de datos de benchmarks comparativos directos con detectores de idioma dedicados en la información proporcionada.

## Limitaciones y advertencias

- Cadenas de menos de 5 tokens de cuerpo: `language_confident` siempre devuelve falso por debajo de `MIN_PROSE_TOKENS = 5`.
- Texto romanizado y scripts mixtos: hindi romanizado (Hinglish) y tuits árabes escritos con letras persas (`گ`, `ی`) se confunden a menudo con `en` u `other_lang`.
- Comandos cortos formados por nombres ingleses (p. ej. `'olly death metal agora'`, 4 tokens) pueden predecir `en`, aunque `language_confident` suele mantenerse en falso.
- Idiomas cercanos en cadenas cortas: el afrikáans comparte vocabulario con el neerlandés y 6 de 40 comandos cortos se predijeron como `nl`.
- Respuestas enterradas en `@mentions` y enlaces: con la configuración por defecto, las rachas de handles `RT @user:` y URLs superan a una respuesta de 4-5 palabras (28,25% de precisión en ese test de estrés, frente a 97,25% con `--mask-social`).
- Entradas solo de imagen o solo de audio: no hay tokens de texto que leer; es necesario aplicar OCR primero.
- La normalización Unicode `NFC` es obligatoria; acentos en NFD (común en vietnamita y rutas de macOS) fragmentan tokens y degradan la precisión.
- Licencia CC-BY-SA-4.0: impone compartir-al-igual las obras derivadas, lo que puede condicionar el uso comercial.
- La clase `other_lang` es un cajón de sastre y no identifica el idioma concreto fuera de la lista de 17.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zenbu/embeddinggemma-2-text-lid-probe
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Dataset `Davlan/sib200`: https://huggingface.co/datasets/Davlan/sib200
- Dataset `google/fleurs`: https://huggingface.co/datasets/google/fleurs
- Dataset `papluca/language-identification`: https://huggingface.co/datasets/papluca/language-identification
- Dataset `commul/universal_dependencies`: https://huggingface.co/datasets/commul/universal_dependencies
- Dataset `bigcode/commitpackft`: https://huggingface.co/datasets/bigcode/commitpackft
