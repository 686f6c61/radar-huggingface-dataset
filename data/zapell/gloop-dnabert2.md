# zapell/gloop-dnabert2

## Resumen

gloop-dnabert2 es un clasificador de secuencias de ADN derivado de DNABERT-2-117M, afinado por Zach Apell, Tony Bowei Wang y Oscar Reyes Parker en el marco de un proyecto de la asignatura BIOINF 535 de la Universidad de Michigan. El modelo puntúa fragmentos de 500 pb de ADN humano (hg38, línea celular K562) según la probabilidad de que constituyan un candidato a G-loop, es decir, una región donde se detectan simultáneamente una G-quadruplex (G4) y un R-loop. No confirma la formación de la estructura: una puntuación alta solo indica que la ventana merece estudio experimental.

La relevancia es acotada y muy específica: se trata de una herramienta de bioinformática para priorizar regiones genómicas, no un modelo de propósito general. Su valor radica en que combina dos señales estructurales (G4 y R-loop) en un único clasificador con contexto de 500 pb, algo que los enfoques basados en k-mers y composición de GC no capturan con la misma precisión (AUROC 0,865 frente a 0,814 en el conjunto de test).

El modelo tiene 117 millones de parámetros, arquitectura transformer tipo BERT adaptada a secuencias de ADN, y se distribuye con código personalizado (`trust_remote_code=True`) que incluye el código original de DNABERT-2. El repositorio ocupa 0,5 GB y acumula 87 descargas en Hugging Face. La licencia no está declarada en la información disponible, lo que supone un caveat importante para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (DNABERT-2), clasificación de secuencias |
| Parámetros totales | 117 M (heredados de DNABERT-2-117M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 500 pb de entrada; tokenización truncada a 128 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (secuencias de ADN, alfabeto A/C/G/T) |
| Licencia | no disponible |
| Formato de pesos | safetensors y binarios PyTorch (repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de DNABERT-2-117M, un transformer tipo BERT con tokenización por k-mers (tokenizador BPE sobre secuencias de ADN) y 117 millones de parámetros, y se afina completamente para clasificación binaria de secuencias. La cabeza de clasificación produce dos logits; la probabilidad de G-loop se obtiene con softmax sobre la clase positiva. El repositorio incluye el código de DNABERT-2 (`bert_layers.py` y otros, commit upstream `7bce263b`), por lo que requiere `trust_remote_code=True`.

El ajuste fino se realizó con el script `finetune/train.py` de DNABERT-2: learning rate 3e-5, batch de 32, 5 épocas, fp16 y longitud máxima de 128 tokens. Los pesos guardados corresponden al checkpoint con menor pérdida de validación (paso 400 de 840). Los datos de entrenamiento son ventanas de 500 pb de hg38 en K562 (chr1–22, lista negra de ENCODE eliminada): 2.300 ventanas positivas (G4 + R-loop), 2.300 negativas con solo G4 emparejadas por contenido GC, 271 negativas con solo R-loop y 2.300 negativas sin ninguna de las dos estructuras. Las G4 provienen de picos de ChIP con BG4 (GEO GSE181373) y los R-loops de picos de R-ChIP (D210N) de R-loopBase, usando solo núcleos compartidos por ambas réplicas. La partición es por cromosoma: test en chr1 y chr8, validación en chr2 y chr9, entrenamiento en el resto.

## Capacidades

- Clasificación binaria de ventanas de ADN de 500 pb como candidatas o no candidatas a G-loop.
- Puntuación de probabilidad por ventana, útil para priorizar regiones en un escaneo genómico.
- Detección implícita de señales de G-quadruplex y de R-loop combinadas, con AUROC desglosado por clase negativa (0,789 frente a solo G4, 0,772 frente a solo R-loop, 0,950 frente a ninguna).
- Procesamiento por lotes de múltiples secuencias mediante el tokenizador estándar de Hugging Face.
- Integración en pipelines de bioinformática con PyTorch y Transformers.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Priorización de regiones candidatas en estudios de estructura del genoma: dado un conjunto de ventanas de 500 pb, el modelo ordena por probabilidad y permite seleccionar las mejores candidatas para validación experimental con técnicas como DRIP-seq o BG4 ChIP.
- Escaneo de promotores: dado que el 89% de las ventanas G-loop del conjunto de datos están a menos de 1 kb de un TSS, el modelo es adecuado para cribar regiones promotoras en busca de posibles G-loops, con la cautela de que el AUROC baja a 0,781 dentro de promotores.
- Filtrado previo en análisis de R-loops: combina señales de G4 y R-loop en una sola puntuación, lo que permite descartar ventanas con solo una de las dos estructuras antes de un análisis más costoso.
- Análisis exploratorio en líneas celulares derivadas de K562: como el modelo se entrenó solo en K562, sirve como punto de partida para comparar patrones en líneas relacionadas, siempre con validación cruzada.
- Docencia y prototipado en bioinformática: el repositorio incluye el código de DNABERT-2 y un ejemplo de uso mínimo, lo que facilita reproducir el flujo completo en un curso o proyecto de investigación.
- Integración en una aplicación web de predicción: el autor publica una demo en Hugging Face Spaces (`zapell/gloop-predictor`) que pega ADN y devuelve una puntuación por ventana de 500 pb, lo que demuestra el despliegue en producción a pequeña escala.
- Generación de conjuntos de datos etiquetados de forma débil: las puntuaciones del modelo pueden usarse para preetiquetar ventanas genómicas y acelerar la anotación manual antes de experimentos confirmatorios.

## Benchmarks y rendimiento

Conjunto de test: chr1 y chr8, 1.079 ventanas, 40% positivas.

| Modelo | AUROC | AUPRC | MCC |
|---|---|---|---|
| gloop-dnabert2 | 0,865 | 0,782 | 0,494 |
| Regresión logística con k-mers (k ≤ 4) + GC | 0,814 | 0,701 | 0,375 |

AUROC del modelo frente a cada clase negativa: solo G4 0,789; solo R-loop 0,772; ninguna 0,950. AUROC restringido a promotores: 0,781.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp16 (117 M de parámetros); en fp32, aproximadamente 0,5 GB de pesos más activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobradas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch + Transformers con `trust_remote_code=True`; requiere `torch==1.13.1` y `transformers==4.29.2` sin Triton instalado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gloop-dnabert2 | 117 M | 500 pb (128 tokens) | Clasificación G-loop (G4 + R-loop) | no disponible | Hugging Face |
| DNABERT-2-117M | 117 M | 512 tokens (k-mers) | Modelo base genómico | no disponible en la información | Hugging Face |
| Regresión logística k-mer + GC | no aplica | ventana de 500 pb | Clasificación G-loop | no aplica | Baseline del propio proyecto |

No se dispone de datos de otros clasificadores específicos de G-loop en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Las etiquetas son solapamientos de picos: una ventana positiva tiene picos de G4 y de R-loop de experimentos separados, lo que no prueba que ambas estructuras se formen en la misma molécula al mismo tiempo.
- Entrenado solo en la línea celular K562; otros tipos celulares no han sido probados.
- El conjunto de test está balanceado y emparejado por contenido GC; los G-loops reales son raros en el genoma, por lo que un escaneo a escala genómica tendrá una precisión mucho menor que las cifras reportadas.
- La mayoría de las ventanas G-loop están en promotores (89% a menos de 1 kb de un TSS); dentro de promotores el AUROC cae a 0,781.
- La entrada debe ser de 500 pb; longitudes distintas quedan fuera de lo entrenado.
- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos en regiones con composición de GC favorable.
- Requiere versiones concretas de PyTorch y Transformers y `trust_remote_code=True`, lo que implica ejecutar código del autor y complica la integración en entornos con dependencias fijas.
- No hay información sobre sesgos más allá de la limitación a una única línea celular y a la especie humana (hg38).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zapell/gloop-dnabert2
- Demo web (Hugging Face Spaces): https://huggingface.co/spaces/zapell/gloop-predictor
- Modelo base DNABERT-2: https://huggingface.co/zhihan1996/DNABERT-2-117M
- Datos de G4 (BG4 ChIP, GEO): https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE181373
- R-loopBase (fuente de picos R-ChIP): no disponible como enlace en la información proporcionada
- Repositorio de DNABERT-2 (código incluido, commit `7bce263b`): no disponible como enlace en la información proporcionada
