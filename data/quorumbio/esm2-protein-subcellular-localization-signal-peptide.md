# quorumbio/esm2-protein-subcellular-localization-signal-peptide

## Resumen

El modelo `quorumbio/esm2-protein-subcellular-localization-signal-peptide` es un ajuste fino de ESM-2 (versión de 150M parámetros, `biohub/esm2_t30_150M_UR50D`) desarrollado por quorumbio para dos tareas concretas de bioinformática estructural y funcional: predecir la localización subcelular de una proteína a partir de su secuencia de aminoácidos (clasificación multi-etiqueta sobre 10 compartimentos) y detectar la presencia de un péptido señal en el extremo N-terminal. Resuelve un problema clásico de anotación funcional de proteínas, donde la experimentación húmeda es costosa y los métodos computacionales permiten priorizar candidatos.

El modelo se entrenó sobre UniProtKB/Swiss-Prot con una partición reducida por homología (homology-reduced split), lo que evita la fuga de información entre entrenamiento y test y hace que las métricas reportadas sean más realistas que las de conjuntos de test con proteínas casi idénticas a las de entrenamiento. Con 148.146.548 parámetros y un repositorio de 1,3 GB, es un modelo ligero que cabe en GPU de consumo y se distribuye también en formato ONNX cuantizado en int8 (149,9 MB).

Su relevancia actual radica en que combina un backbone de lenguaje proteico ampliamente validado (ESM-2) con un ajuste fino específico y bien documentado, incluyendo análisis de variación entre semillas y comparación con la versión de 650M. La licencia Apache 2.0 facilita su uso comercial, y la disponibilidad de pesos en safetensors y ONNX simplifica el despliegue en pipelines de anotación a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ESM-2, `esm2_t30_150M_UR50D`), ajustado como clasificador multi-cabeza |
| Parametros totales | 148.146.548 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens de entrada; el pipeline trunca secuencias de más de 1000 residuos conservando los primeros 600 y los últimos 400 |
| Tipos de cuantizacion | fp32 (ONNX, 591,7 MB) e int8 (ONNX cuantizado, 149,9 MB); pesos PyTorch en safetensors |
| Idiomas soportados | no disponible (modelo de secuencias proteicas, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo parte del backbone ESM-2 de 150M parámetros (30 capas, dimensión de embedding 640), un transformer encoder preentrenado con enmascaramiento de aminoácidos sobre grandes bases de datos de secuencias proteicas. Sobre esa representación se añaden dos cabezas de clasificación: una para las 10 clases de localización subcelular (activación sigmoide independiente por clase, lo que permite multi-etiqueta) y otra para la presencia de péptido señal N-terminal (sigmoide binaria).

El ajuste fino se realizó sobre UniProtKB/Swiss-Prot con una partición por similitud de secuencia, generando un conjunto de test de 2336 proteínas con 450 positivos de péptido señal. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset más allá de su origen en Swiss-Prot. Los umbrales de decisión por clase se eligieron únicamente sobre el conjunto de validación, y el checkpoint publicado corresponde a la semilla 13; se reportan además dos semillas adicionales (1 y 2) para medir la variación. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo de clasificación y no de generación.

## Capacidades

- Predicción multi-etiqueta de localización subcelular sobre 10 compartimentos: núcleo, citoplasma, extracelular, mitocondria, membrana celular, retículo endoplasmático, plastidio, aparato de Golgi, lisosoma/vacuola y peroxisoma.
- Detección binaria de péptido señal N-terminal con umbral recomendado de 0,9 (MCC 0,956 en test).
- Salida de probabilidad calibrada por clase, con umbrales específicos elegidos en validación para cada compartimento.
- Procesamiento de secuencias largas mediante truncamiento controlado (primeros 600 + últimos 400 residuos) para entradas de más de 1000 aminoácidos.
- Inferencia en PyTorch y en ONNX Runtime (fp32 e int8), con diferencias máximas de probabilidad de 9,2e-06 (fp32) y 0,100 (int8) frente a PyTorch en 150 secuencias de test.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador, no un modelo generativo.
- No tiene capacidades multilingües en el sentido de lenguaje natural; opera sobre el alfabeto de aminoácidos (20 residuos canónicos más ambigüedades).

## Casos de uso

- Anotación funcional a gran escala de proteomas: dado un conjunto de secuencias sin anotar (por ejemplo, de un genoma recién secuenciado), el modelo asigna probabilidades de localización y péptido señal a cada proteína, permitiendo priorizar experimentalmente solo las predicciones de alta confianza en compartimentos bien soportados (núcleo, citoplasma, extracelular, plastidio).
- Filtrado de candidatos en pipelines de biología sintética: al diseñar proteínas recombinantes, la predicción de péptido señal (AUROC 0,994) permite descartar construcciones que probablemente se secreten o se dirijan a la vía secretora cuando no es deseado.
- Enriquecimiento de bases de datos internas: integración del modelo en un pipeline ETL que procese entradas de Swiss-Prot o UniProt y añada campos de localización predicha con su probabilidad, usando el formato ONNX int8 para reducir coste computacional en CPU.
- Priorización en estudios de proteómica subcelular: tras un experimento de fraccionamiento, el modelo ayuda a validar si las proteínas detectadas en una fracción son coherentes con su localización esperada, señalando posibles contaminaciones o translocaciones.
- Docencia y formación en bioinformática: el modelo sirve como ejemplo práctico de ajuste fino de un protein language model con partición por homología y evaluación honesta, gracias a su tamaño reducido y a la documentación de semillas y umbrales.
- Detección de señales de secreción en bacterias y eucariotas unicelulares: aunque el modelo se entrenó sobre Swiss-Prot (predominantemente eucariota), la cabeza de péptido señal puede aplicarse como primer filtro en genomas microbianos para identificar proteínas exportadas, con la cautela de validar en el organismo concreto.
- Integración en herramientas de escritorio o servidores sin GPU: la versión ONNX int8 (149,9 MB) permite ejecutar inferencia en CPU con latencias compatibles con procesamiento por lotes de miles de secuencias.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de Swiss-Prot con partición por homología (2336 proteínas, 450 positivos de péptido señal). Las métricas no están verificadas de forma independiente (`verified: false`).

| Tarea / metrica | Valor |
|---|---|
| Localizacion subcelular, macro AUROC | 0,926 |
| Localizacion subcelular, macro F1 (umbrales de validacion) | 0,650 |
| Peptido senal, AUROC | 0,994 |
| Peptido senal, MCC (umbral 0,9) | 0,956 |

Desglose por clase de localización (test):

| Clase | Positivos en test | AUROC | AP | F1 | F1 (version 35M) |
|---|---|---|---|---|---|
| Nucleo | 716 | 0,929 | 0,874 | 0,785 | 0,769 |
| Citoplasma | 842 | 0,899 | 0,820 | 0,779 | 0,763 |
| Extracelular | 351 | 0,977 | 0,892 | 0,861 | 0,840 |
| Mitocondria | 221 | 0,931 | 0,773 | 0,737 | 0,701 |
| Membrana celular | 295 | 0,924 | 0,728 | 0,693 | 0,680 |
| Retículo endoplasmático | 192 | 0,932 | 0,619 | 0,630 | 0,521 |
| Plastidio | 84 | 0,980 | 0,884 | 0,883 | 0,859 |
| Aparato de Golgi | 78 | 0,885 | 0,381 | 0,342 | 0,311 |
| Lisosoma/vacuola | 88 | 0,879 | 0,367 | 0,361 | 0,299 |
| Peroxisoma | 35 | 0,922 | 0,405 | 0,432 | 0,296 |

Variación entre semillas (media ± desviación estándar sobre 3 semillas: 13, 1 y 2):

| Metrica | Media ± SD | Rango |
|---|---|---|
| Macro AUROC localizacion | 0,927 ± 0,001 | 0,926 a 0,927 |
| Macro F1 localizacion | 0,645 ± 0,009 | 0,635 a 0,650 |
| AUROC peptido senal | 0,993 ± 0,001 | 0,992 a 0,994 |
| MCC peptido senal | 0,956 ± 0,000 | 0,956 a 0,956 |
| F1 aparato de Golgi | 0,376 ± 0,030 | 0,342 a 0,400 |
| F1 lisosoma/vacuola | 0,354 ± (dato truncado en la informacion disponible) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB solo para pesos, más activaciones; en la práctica cabe en cualquier GPU con 2 GB o más.
- VRAM estimada en int8 ONNX: alrededor de 0,15 GB de pesos, ejecutable en CPU sin GPU dedicada.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB (RTX 3060, RTX 4060, RTX 4090, A100, H100); el modelo no requiere GPU de datacenter y se beneficia más del procesamiento por lotes que de la potencia bruta.
- Cabe holgadamente en GPU de consumo: RTX 3050, RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida para la versión int8.
- Opciones de despliegue: PyTorch con Transformers, ONNX Runtime (recomendado para CPU y lotes grandes), y el paquete `quorum_loc` incluido en el repositorio (`load`, `predict`). No se documenta soporte específico para vLLM, TGI o llama.cpp, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que la versión int8 es "más pequeña y rápida" que la fp32, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Macro AUROC localizacion | MCC peptido senal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| quorumbio/esm2-protein-subcellular-localization-signal-peptide (este) | 148M | 1024 | Localizacion + peptido senal | 0,926 | 0,956 | Apache 2.0 | Hugging Face, ONNX |
| quorumbio/esm2-650m-protein-subcellular-localization-signal-peptide | ~650M | 1024 | Localizacion + peptido senal | 0,936 (macro AUROC +0,010) | no mejor | Apache 2.0 | Hugging Face |
| Version 35M de la misma receta (referencia interna del autor) | ~35M | 1024 | Localizacion + peptido senal | no reportado globalmente; F1 por clase inferior | no disponible | Apache 2.0 | Referencia en la model card |
| ESM-2 base (`biohub/esm2_t30_150M_UR50D`) | 150M | 1024 | Embeddings proteicos, sin cabeza de clasificacion | no aplica | no aplica | MIT (segun el modelo base) | Hugging Face |

La comparación con la versión de 650M muestra que el aumento de tamaño aporta solo +0,010 de macro AUROC en localización y no mejora la detección de péptido señal ni las clases raras, por lo que el modelo de 150M se posiciona como la opción por defecto. No se dispone de comparación con otros clasificadores de localización subcelular (por ejemplo, DeepLoc) en la información proporcionada.

## Limitaciones y advertencias

- Las predicciones para aparato de Golgi, lisosoma/vacuola y peroxisoma son débiles (F1 entre 0,34 y 0,43; AP entre 0,37 y 0,41). El propio autor recomienda no confiar en esas tres clases.
- El AUROC puede resultar engañoso en clases raras; deben usarse AP y F1 como métricas principales, tal como advierte la model card.
- El modelo se entrenó sobre Swiss-Prot, con sesgo hacia proteínas eucariotas bien anotadas; su rendimiento en organismos poco representados (procariotas, arqueas, virus) no está documentado.
- Riesgo de alucinación en el sentido de asignar localizaciones plausibles pero incorrectas con alta probabilidad; no debe sustituir la validación experimental en decisiones críticas.
- La versión int8 presenta una diferencia máxima de probabilidad de 0,100 frente a PyTorch y solo se validó en 150 secuencias de hasta 500 residuos, no en el conjunto de test completo; para decisiones sensibles se recomienda fp32.
- El truncamiento de secuencias largas (primeros 600 + últimos 400 residuos) puede perder información de dominios internos relevantes para la localización.
- Los umbrales por clase se eligieron en validación y están incorporados en el pipeline; usarlos fuera de la distribución de Swiss-Prot puede degradar la calibración.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base ESM-2 tiene su propia licencia que conviene verificar; la información disponible no detalla la licencia exacta de `biohub/esm2_t30_150M_UR50D`.
- No es un modelo generativo: no puede explicar sus predicciones en lenguaje natural ni razonar sobre la secuencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quorumbio/esm2-protein-subcellular-localization-signal-peptide
- Versión de 650M: https://huggingface.co/quorumbio/esm2-650m-protein-subcellular-localization-signal-peptide
- Modelo base ESM-2 150M: https://huggingface.co/biohub/esm2_t30_150M_UR50D
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/quorumbio/swissprot-subcellular-localization-signal-peptide
- DOI del modelo: https://doi.org/10.57967/hf/12059
- Repositorio de ESM (Meta): https://github.com/facebookresearch/esm
- UniProtKB/Swiss-Prot: https://www.uniprot.org/
