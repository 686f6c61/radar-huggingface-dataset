# Yasserpkuyfdxfcghjnklm/DarijaNLI-Checkpoints

## Resumen

DarijaNLI-Checkpoints es un archivo de investigación que reúne 40 checkpoints de ajuste fino de ocho codificadores (encoders) tipo transformer para la tarea de inferencia de lenguaje natural (NLI) en darija, la variante marroquí del árabe. El trabajo, realizado por Yasser Aboussikine bajo la supervisión de la Dra. Asmae Mourhir, compara codificadores de árabe estándar (AraBERT, ArabicBERT), de árabe dialectal (CAMeLBERT-DA, DarijaBERT) y multilingües (mBERT/MARBERT, mDeBERTa-v3, XLM-RoBERTa) sobre pares premisa/hipótesis clasificados en tres etiquetas: implicación, contradicción y neutral.

El repositorio no es un modelo único, sino un conjunto de artefactos de entrenamiento (pesos safetensors, configuraciones y tokenizadores) organizados por codificador y semilla (42 a 46), acompañados de inventarios de checksums y resúmenes de evaluación. Su relevancia radica en que documenta de forma reproducible el rendimiento comparado de codificadores sobre darija, un idioma con recursos escasos, e incluye un caso de estudio sobre pesos corruptos (NaN) en mDeBERTa-v3 que sirve como advertencia metodológica.

El repositorio se describe como archivo privado de investigación y no otorga derechos de redistribución sobre los modelos base ni sobre el benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (varios: AraBERT, ArabicBERT, CAMeLBERT-DA, DarijaBERT, MARBERT, MARBERTv2, mDeBERTa-v3, XLM-RoBERTa base) |
| Parametros totales | No disponible de forma agregada; mDeBERTa-v3: 278.811.651 parametros en coma flotante |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en float32; no se documentan cuantizaciones) |
| Idiomas soportados | ar (árabe, con foco en darija marroquí) |
| Licencia | No disponible (archivo privado de investigación; los términos de los modelos base siguen aplicando) |
| Formato de pesos | safetensors (con config.json, tokenizer.json y tokenizer_config.json por checkpoint) |

## Arquitectura y entrenamiento

Se ajustaron ocho codificadores transformer de clasificación de secuencias para NLI en darija. Cada codificador se entrenó con cinco semillas (42, 43, 44, 45 y 46), lo que da 40 ejecuciones guardadas. El conjunto de datos consta de 954 pares válidos premisa/hipótesis divididos en 512 de entrenamiento, 161 de desarrollo y 281 de test, con etiquetas implicación (0), contradicción (1) y neutral (2).

La configuración de ajuste fino fue: 10 épocas, tamaño de lote 16, longitud máxima de 128 tokens, optimizador AdamW con tasa de aprendizaje 2e-5, decaimiento lineal con 10 % de calentamiento, recorte de norma de gradiente de 1,0 y padding dinámico. La selección de checkpoint se hizo por el primer máximo de macro-F1 en desarrollo y el checkpoint elegido se recargó para evaluar en test. El preprocesamiento de AraBERT se aplicó solo a las ejecuciones de AraBERT. El entorno registrado es Python 3.14.4, PyTorch 2.14.1+cu130, Transformers 5.20.1, NumPy 2.5.4, pandas 3.0.6, scikit-learn 1.9.1, CUDA 13.0 y NVIDIA A10.

Un elemento destacable es la gestión de los cinco checkpoints de mDeBERTa-v3, separados en `invalid/mdeberta_v3/`: los 202 tensores contienen parámetros en coma flotante todos NaN (sin infinitos), con el mismo SHA-256 en las cinco semillas, y las ejecuciones históricas registraron pérdidas no finitas y predicciones constantes. El informe previo de validación de checkpoints solo comprobaba estructura, tamaño, número de tensores y checksum, y su estado `PASSED` no establecía finitud numérica; el inventario nuevo sí lo hace.

## Capacidades

- Clasificación de pares premisa/hipótesis en tres etiquetas: implicación, contradicción y neutral.
- Inferencia de lenguaje natural (NLI) sobre texto en darija marroquí.
- Codificación de texto en árabe y árabe dialectal según el codificador elegido (AraBERT, ArabicBERT, CAMeLBERT-DA, DarijaBERT, MARBERT, MARBERTv2, XLM-RoBERTa base).
- Soporte de `AutoModelForSequenceClassification` y `AutoTokenizer` de Transformers con carga por subcarpeta (`subfolder`).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación comparativa de codificadores sobre darija: usar los checkpoints de `valid/` para reproducir la comparativa entre codificadores árabe, dialectal y multilingües con las cinco semillas documentadas.
- Evaluación de NLI en recursos escasos: aplicar los modelos a pares premisa/hipótesis en darija para medir si una hipótesis se sigue de una premisa, contradice o es neutral, con un conjunto de test de 281 ejemplos.
- Auditoría de integridad de artefactos de entrenamiento: emplear `checkpoint_inventory.json` y `SHA256SUMS.txt` para verificar SHA-256, tamaños y validez numérica de los 160 archivos originales.
- Estudio metodológico de fallos de entrenamiento: usar los checkpoints NaN de mDeBERTa-v3 como caso documentado de detección de pesos no finitos y de por qué un checksum `PASSED` no garantiza validez numérica.
- Línea base (baseline) para nuevos modelos de NLI en darija: los resultados de macro-F1 por semilla (por ejemplo, MARBERT 72,13 ± 2,28) sirven como referencia para comparar arquitecturas posteriores.
- Filtrado de pares textuales en pipelines de datos en árabe marroquí: clasificar pares candidatos como implicación, contradicción o neutral antes de incorporarlos a un corpus anotado.
- Docencia y replicación: el repositorio incluye el código de entrenamiento (`train_nli.py`) y el proyecto `NLI_research_FA26` para reproducir el ajuste fino paso a paso.

## Benchmarks y rendimiento

Resultados de test existentes, en porcentaje; macro-F1 es media ± desviación estándar muestral entre cinco semillas:

| Codificador | Accuracy | Macro-F1 ± SD | Estado del checkpoint |
|---|---:|---:|---|
| arabert | 55,80 | 56,63 ± 1,79 | Pesos finitos |
| arabicbert | 57,37 | 57,71 ± 2,59 | Pesos finitos |
| camelbert_da | 63,77 | 63,42 ± 3,36 | Pesos finitos |
| darijabert | 64,98 | 65,08 ± 1,32 | Pesos finitos |
| marbert | 72,10 | 72,13 ± 2,28 | Pesos finitos |
| marbertv2 | 67,97 | 67,73 ± 2,70 | Pesos finitos |
| mdeberta_v3 | 34,52 | 17,11 ± 0,00 | Inválido: pesos NaN |
| xlm_roberta_base | 56,58 | 56,25 ± 6,85 | Pesos finitos |

Los resultados de mDeBERTa-v3 son diagnósticos de ejecuciones fallidas, no rendimiento utilizable de un clasificador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los checkpoints se cargan en `float32`, y mDeBERTa-v3 declara 278.811.651 parámetros en coma flotante, lo que implica del orden de 1,1 GB solo en pesos para ese codificador; el resto de codificadores no declara recuento de parámetros.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA A10; para inferencia de codificadores base de este tamaño, una GPU con al menos 4-8 GB de VRAM es suficiente en float32, aunque no se documentan requisitos oficiales.
- Cabe en GPU de consumo: previsiblemente sí para los codificadores base en float32 (no confirmado en la documentación).
- Opciones de despliegue: Transformers (`AutoTokenizer`, `AutoModelForSequenceClassification`), carga por subcarpeta con `hf download`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño total del repositorio: 22,7 GB, correspondiente a 40 checkpoints (35 válidos y 5 inválidos) con cuatro archivos cada uno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MARBERT (mejor variante del estudio) | No disponible | 128 tokens (entrenamiento) | 72,13 ± 2,28 | No disponible | Checkpoints en este repositorio |
| MARBERTv2 | No disponible | 128 tokens (entrenamiento) | 67,73 ± 2,70 | No disponible | Checkpoints en este repositorio |
| DarijaBERT | No disponible | 128 tokens (entrenamiento) | 65,08 ± 1,32 | No disponible | Checkpoints en este repositorio |
| CAMeLBERT-DA | No disponible | 128 tokens (entrenamiento) | 63,42 ± 3,36 | No disponible | Checkpoints en este repositorio |
| XLM-RoBERTa base | No disponible | 128 tokens (entrenamiento) | 56,25 ± 6,85 | No disponible | Checkpoints en este repositorio |
| mDeBERTa-v3 | 278.811.651 | 128 tokens (entrenamiento) | 17,11 ± 0,00 (inválido) | No disponible | Checkpoints inválidos en este repositorio |

La comparativa se limita a los ocho codificadores del propio estudio; no se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los cinco checkpoints de `invalid/mdeberta_v3/` contienen pesos NaN y no deben usarse para inferencia ni para entrenamiento adicional; su causa no está establecida.
- El repositorio es un archivo privado de investigación: el acceso requiere autenticación con una cuenta autorizada y la carga no otorga derechos de redistribución sobre los modelos base ni sobre el benchmark.
- La licencia no está disponible; los términos de los modelos base siguen aplicando y deben verificarse antes de cualquier uso.
- El conjunto de datos es pequeño (954 pares; 281 de test), por lo que las métricas tienen alta varianza entre semillas (por ejemplo, XLM-RoBERTa con SD de 6,85 en macro-F1).
- La longitud máxima de entrenamiento es de 128 tokens, lo que limita el tratamiento de premisas o hipótesis largas.
- El modelo está orientado a darija marroquí y árabe; no se documenta cobertura de otros idiomas.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un clasificador, el riesgo principal es de clasificación errónea en dominios no representados en el corpus.
- El informe previo de validación de checkpoints marcaba `PASSED` sin comprobar finitud numérica; conviene usar el inventario nuevo (`checkpoint_inventory.json`) para verificar validez numérica.
- No se documentan cuantizaciones ni formatos GGUF, por lo que el despliegue en entornos sin PyTorch/Transformers no está soportado de forma oficial.

## Enlaces

- Hugging Face: https://huggingface.co/Yasserpkuyfdxfcghjnklm/DarijaNLI-Checkpoints
- Repositorio de investigación (código de entrenamiento y resultados): https://github.com/Yasser1Aboussikine/NLI_research_FA26
