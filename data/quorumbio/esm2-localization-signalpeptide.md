# quorumbio/esm2-localization-signalpeptide

## Resumen

El modelo `quorumbio/esm2-localization-signalpeptide` es un ajuste fino de ESM-2 (versión de 150M de parámetros, `biohub/esm2_t30_150M_UR50D`) desarrollado por quorumbio para dos tareas concretas de anotación proteica: la predicción multi-etiqueta de localización subcelular en 10 compartimentos y la detección de péptido señal en el extremo N-terminal. Toma como entrada una secuencia de aminoácidos y devuelve, por un lado, probabilidades independientes para cada compartimento (una proteína puede residir en más de uno) y, por otro, la probabilidad de que exista péptido señal.

El interés práctico del modelo radica en su especialización: en lugar de un modelo generalista de proteínas, ofrece un clasificador afinado sobre UniProtKB/Swiss-Prot con una partición de homología reducida, lo que evita la fuga de información entre entrenamiento y test y hace que las métricas reportadas sean más representativas de proteínas realmente nuevas. Con 148.146.548 parámetros reales (según safetensors) y un repositorio de 1,3 GB, es lo bastante compacto para desplegarse en CPU o en una GPU de consumo.

La detección de péptido señal es el punto fuerte del modelo (AUROC 0,994, MCC 0,956), mientras que la localización es sólida en compartimentos frecuentes (núcleo, citoplasma, extracelular, plástido) y claramente débil en Golgi, lisosoma/vacuola y peroxisoma. El autor publica además una variante de 650M con el mismo recetario, pero mantiene esta de 150M como opción por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM-2 (encoder de proteínas) con cabezas de clasificación multi-etiqueta y binaria |
| Parametros totales | 148.146.548 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no especificada; el pipeline trunca secuencias de más de 1000 residuos conservando los primeros 600 y los últimos 400 |
| Tipos de cuantizacion | fp32 (ONNX, 591,7 MB) e int8 (ONNX, 149,9 MB); pesos safetensors en precisión original |
| Idiomas soportados | no disponible (modelo sobre secuencias de proteínas, no texto natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

La base es ESM-2 en su variante de 30 capas y 150M de parámetros, un transformer encoder entrenado sobre secuencias de proteínas. Sobre esa representación se añaden dos cabezas: una de 10 salidas con activación sigmoide para localización multi-etiqueta y otra de una salida con sigmoide para presencia de péptido señal. El ajuste fino se realizó sobre UniProtKB/Swiss-Prot con una partición por similitud de secuencia (homology-partitioned split), de modo que el conjunto de test contiene 2336 proteínas y no comparte homología con el entrenamiento.

Los umbrales por clase se seleccionaron exclusivamente sobre el conjunto de validación, y el checkpoint publicado corresponde a la semilla 13. El autor reporta además la variación entre semillas (1, 2 y 13) para dar una idea de la estabilidad de las métricas. El pipeline incluye un script propio (`quorum_loc`) que gestiona la carga, el truncado de secuencias largas y la conversión de logits a probabilidades y decisiones. No se documenta en la información disponible el número exacto de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO, algo esperable en un modelo de clasificación y no generativo.

## Capacidades

- Predicción multi-etiqueta de localización subcelular en 10 clases: núcleo, citoplasma, extracelular, mitocondria, membrana celular, retículo endoplasmático, plástido, Golgi, lisosoma/vacuola y peroxisoma.
- Detección de péptido señal N-terminal con probabilidad calibrada y umbral de decisión (0,9 en la evaluación reportada).
- Salida de probabilidad por clase más decisión binaria con umbrales ajustados en validación.
- Manejo de secuencias largas mediante truncado configurado (primeros 600 y últimos 400 residuos).
- Inferencia en PyTorch y en ONNX (fp32 e int8), con paridad verificada frente a PyTorch en 150 secuencias de hasta 500 residuos.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador, no un modelo generativo.
- Capacidades multilingües no aplicables; el dominio de entrada son secuencias de aminoácidos en formato de una letra.

## Casos de uso

- Anotación funcional a escala de genomas: procesar lotes de proteínas predichas y asignar compartimento probable para priorizar la caracterización experimental, usando la versión ONNX int8 para grandes volúmenes en CPU.
- Filtrado de candidatos en pipelines de biología computacional: descartar proteínas sin péptido señal cuando el estudio se centra en proteínas citosólicas o nucleares, gracias al MCC de 0,956 en esa tarea.
- Priorización de dianas en descubrimiento de fármacos: identificar proteínas de membrana o extracelulares (clases con AUROC 0,924 y 0,977 respectivamente) como candidatas a anticuerpos o fármacos de superficie.
- Enriquecimiento de bases de datos internas: añadir etiquetas de localización y péptido señal a entradas propias no anotadas, con la advertencia de no confiar en Golgi, lisosoma/vacuola ni peroxisoma.
- Control de calidad en expresión recombinante: comprobar si una construcción conserva la señal de secreción esperada antes de lanzar experimentos de laboratorio.
- Investigación en biología vegetal: la clase plástido muestra un F1 de 0,883, útil para cribar proteínas de cloroplasto en estudios de plantas.
- Docencia y prototipado: el script `quorum_loc` y los archivos ONNX permiten montar una demo funcional en minutos sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de 2336 proteínas de Swiss-Prot con partición por homología (semilla 13, umbrales elegidos en validación; métricas no verificadas de forma independiente).

| Tarea | Métrica | Valor |
|---|---|---|
| Localización subcelular (10 clases, multi-etiqueta) | Macro AUROC | 0,926 |
| Localización subcelular | Macro F1 | 0,650 |
| Péptido señal | AUROC | 0,994 |
| Péptido señal | MCC (umbral 0,9) | 0,956 |

Desglose por clase de localización:

| Clase | Positivos en test | AUROC | AP | F1 | F1 (versión 35M) |
|---|---|---|---|---|---|
| Núcleo | 716 | 0,929 | 0,874 | 0,785 | 0,769 |
| Citoplasma | 842 | 0,899 | 0,820 | 0,779 | 0,763 |
| Extracelular | 351 | 0,977 | 0,892 | 0,861 | 0,840 |
| Mitocondria | 221 | 0,931 | 0,773 | 0,737 | 0,701 |
| Membrana celular | 295 | 0,924 | 0,728 | 0,693 | 0,680 |
| Retículo endoplasmático | 192 | 0,932 | 0,619 | 0,630 | 0,521 |
| Plástido | 84 | 0,980 | 0,884 | 0,883 | 0,859 |
| Golgi | 78 | 0,885 | 0,381 | 0,342 | 0,311 |
| Lisosoma/vacuola | 88 | 0,879 | 0,367 | 0,361 | 0,299 |
| Peroxisoma | 35 | 0,922 | 0,405 | 0,432 | 0,296 |

Variación entre semillas (media ± desviación típica sobre 3 semillas):

| Métrica | Media ± SD | Rango |
|---|---|---|
| Macro AUROC localización | 0,927 ± 0,001 | 0,926 a 0,927 |
| Macro F1 localización | 0,645 ± 0,009 | 0,635 a 0,650 |
| AUROC péptido señal | 0,993 ± 0,001 | 0,992 a 0,994 |
| MCC péptido señal | 0,956 ± 0,000 | 0,956 a 0,956 |
| F1 Golgi | 0,376 ± 0,030 | 0,342 a 0,400 |
| F1 Lisosoma/vacuola | 0,354 ± (dato truncado en la información disponible) | no disponible |

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp32 para los pesos del modelo (148M de parámetros), más memoria para activaciones; en la práctica cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes, una RTX 3060, RTX 4090, A100 o H100 aceleran el procesamiento, pero el cuello de botella suele ser el preprocesado de secuencias.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: PyTorch con Transformers, ONNX Runtime (fp32 o int8) y el script propio `quorum_loc`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles de forma numérica; el autor indica que la versión int8 es más pequeña y rápida que la fp32, con una diferencia máxima de probabilidad de 0,100 frente a PyTorch y coincidencia del 99,9 % en las decisiones de clase.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quorumbio/esm2-localization-signalpeptide (este) | 148M | truncado a 1000 residuos | Localización + péptido señal | Apache 2.0 | Hugging Face |
| quorumbio/esm2-650m-protein-subcellular-localization-signal-peptide | ~650M | no disponible | Localización + péptido señal | Apache 2.0 | Hugging Face |
| Versión de 35M del mismo recetario | ~35M | no disponible | Localización + péptido señal | no disponible | referenciada en la model card |
| biohub/esm2_t30_150M_UR50D (base) | 150M | no disponible | Representaciones generales de proteínas | no disponible | Hugging Face |

El modelo de 650M del mismo autor mejora el macro AUROC de localización en +0,010 sobre las mismas proteínas de test, pero no mejora en péptido señal ni en clases raras y es aproximadamente 4 veces más grande. La versión de 35M obtiene F1 inferior en todas las clases reportadas, con diferencias especialmente marcadas en retículo endoplasmático (0,521 frente a 0,630) y peroxisoma (0,296 frente a 0,432).

## Limitaciones y advertencias

- Localización poco fiable en Golgi, lisosoma/vacuola y peroxisoma: AP de 0,381, 0,367 y 0,405 respectivamente; el autor recomienda explícitamente no confiar en esas tres clases.
- El AUROC puede resultar engañoso en clases raras; deben priorizarse AP y F1 al interpretar resultados.
- El modelo int8 no es idéntico al fp32: diferencia máxima de probabilidad de 0,100 y validación solo sobre 150 secuencias, no sobre el conjunto de test completo.
- Truncado de secuencias largas (primeros 600 y últimos 400 residuos), lo que puede perder señales internas en proteínas de más de 1000 aminoácidos.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y negativos en las clases minoritarias.
- Sesgos potenciales derivados de la composición de Swiss-Prot, sobrerrepresentado en organismos modelo y en proteínas bien caracterizadas.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías de rendimiento en dominios alejados de Swiss-Prot (por ejemplo, proteínas virales o de organismos extremófilos).
- No es un modelo generativo: no admite instrucciones en lenguaje natural ni tool calling; la entrada debe ser una secuencia válida de aminoácidos.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quorumbio/esm2-localization-signalpeptide
- Variante de 650M: https://huggingface.co/quorumbio/esm2-650m-protein-subcellular-localization-signal-peptide
- Modelo base: https://huggingface.co/biohub/esm2_t30_150M_UR50D
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/quorumbio/swissprot-subcellular-localization-signal-peptide
- DOI del modelo: 10.57967/hf/12059
