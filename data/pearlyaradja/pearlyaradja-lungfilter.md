# Pearlyaradja/Pearlyaradja-LungFilter

## Resumen

HistoPearl-Filter (publicado originalmente como Pearlyaradja-LungFilter) es un conjunto de clasificadores EfficientNet-B0 pensados para filtrar automaticamente parches sinteticos de histopatologia pulmonar generados por difusion. Lo desarrolla Muhammad Hanif Pearlyaradja junto a Rifki Wijaya y forma parte del estudio sobre filtrado de imagenes sinteticas de cancer de pulmon presentado en ICICyTA 2026, donde obtuvo el premio al mejor articulo.

Resuelve un problema concreto de los pipelines de datos sinteticos en imagen medica: decidir si una imagen generada es coherente con la clase solicitada, si parece tejido real y si no es una copia casi exacta de una imagen de entrenamiento. Para ello, cada uno de los cinco folds incluye un ensamble de tres EfficientNet-B0 (semillas distintas), un banco de caracteristicas de los parches reales de entrenamiento y umbrales calibrados sobre validacion real.

Es relevante porque el modelo no solo actua como clasificador binario (ADC frente a SCC) sobre parches de 512x512, sino como pieza de control de calidad para datasets sinteticos, una practica cada vez mas habitual en imagen medica. Su tamano reducido (repositorio de 0,3 GB) lo hace desplegable en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (timm), clasificacion binaria |
| Parametros totales | No disponible de forma explicita; EfficientNet-B0 tiene alrededor de 5,3 millones de parametros por instancia, y el repo almacena 3 instancias por fold (15 en total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de 512x512 RGB) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (clasificadores y banco de referencia), JSON (umbrales), TXT (nombres de parches) |

## Arquitectura y entrenamiento

Cada fold contiene un ensamble de tres modelos EfficientNet-B0 inicializados con pesos de ImageNet y ajustados completamente en las particiones de entrenamiento reales de LungHist700 para distinguir ADC de SCC. El entrenamiento aplica aumentacion fuerte, incluido ruido de tincion H&E, para que el clasificador aprenda estructura tisular en lugar de color. Las tres semillas se promedian en inferencia y se aplica test-time augmentation con 8 transformaciones de volteo y rotacion.

El particionado es a nivel de paciente: ningun paciente aparece simultaneamente en entrenamiento, validacion y test dentro de un fold. Ademas de los clasificadores, cada fold almacena un banco de caracteristicas de los parches reales de entrenamiento y umbrales calibrados exclusivamente sobre validacion real. Sobre validacion real, el promedio en los cinco folds es Macro-F1 0,834 y AUC 0,930.

## Capacidades

- Clasificacion binaria de parches de histopatologia pulmonar en ADC (clase 0) y SCC (clase 1).
- Comprobacion de consistencia de clase en imagenes sinteticas mediante la probabilidad del ensamble para la clase solicitada.
- Comprobacion de realismo basada en distancia coseno media a los 5 parches reales de entrenamiento mas cercanos de la misma clase.
- Comprobacion de memorizacion basada en la similitud coseno maxima frente a cualquier parche real de entrenamiento.
- Umbrales por fold calibrados sobre validacion real, almacenados en `thresholds.json`.
- Inferencia con timm, torch y safetensors; codigo completo de puntuacion en `core.py`.
- No dispone de capacidades de texto, tool calling, agentes, vision general, audio ni razonamiento multi-paso.

## Casos de uso

- Control de calidad en pipelines de datos sinteticos: integrar las tres comprobaciones como etapa de preprocesado para descartar imagenes generadas que no coinciden con la clase, que no son realistas o que duplican parches de entrenamiento.
- Filtrado previo a entrenamiento de clasificadores: aplicar los umbrales antes de incorporar imagenes sinteticas al conjunto de entrenamiento para reducir ruido de etiquetas.
- Analisis de memorizacion en modelos de difusion: usar la tercera comprobacion para detectar si una LoRA o modelo generativo reproduce de forma casi exacta parches del conjunto de entrenamiento.
- Estudio comparativo de estrategias de filtrado: emplear el ensamble y su banco de referencia para reproducir el experimento del articulo, comparando seleccion filtrada frente a seleccion aleatoria.
- Docencia e investigacion en imagen medica: usar el clasificador y los umbrales calibrados como ejemplo reproducible de validacion a nivel de paciente y calibracion de umbrales.
- Investigacion en histopatologia pulmonar con datos publicos: servir como linea base binaria ADC frente a SCC sobre LungHist700 con particiones a nivel de paciente.
- Despliegue ligero en entornos sin GPU: dado el tamano reducido de EfficientNet-B0 y el repo de 0,3 GB, la inferencia puede ejecutarse en CPU para lotes moderados, si bien no hay cifras de latencia publicadas.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Macro-F1 | 0,834 | Media de los 5 folds en validacion real |
| AUC | 0,930 | Media de los 5 folds en validacion real |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de clasificacion en la misma tarea.

## Requisitos de hardware

- VRAM estimada: no disponible explicitamente; con alrededor de 5,3 millones de parametros por EfficientNet-B0 en precisiones habituales y una entrada de 512x512, el ensamble de tres modelos cabe previsiblemente en tarjetas de consumo con pocos GB, aunque el autor no publica medidas.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU con capacidades basicas de inferencia (por ejemplo, RTX 3060 o superiores) deberia ser suficiente.
- Cabe en GPU de consumo: si, dado el tamano del modelo, pero sin datos verificados de memoria.
- Opciones de despliegue: timm, torch y safetensors; el repositorio incluye `core.py` para el calculo de puntuaciones y una API de `huggingface_hub` en la model card para descargar un fold concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. El caso mas cercano seria un clasificador EfficientNet-B0 generico de timm, pero no hay datos publicados para una comparativa fiable.

| Modelo | Arquitectura | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| HistoPearl-Filter | EfficientNet-B0 (ensamble de 3 por fold) | 512x512 RGB | CC BY 4.0 | Hugging Face |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso restringido a investigacion y docencia segun el autor: es un filtro de imagenes sinteticas, no una herramienta de diagnostico, y no debe usarse con pacientes.
- El cohorte del estudio es pequeno (45 pacientes); los resultados deben considerarse preliminares.
- El estudio encontro que la comprobacion de realismo daba el mejor resultado inicial, pero su ventaja desaparecia al normalizar los colores sinteticos, lo que sugiere un sesgo parcial hacia el color.
- Combinar las tres comprobaciones no supero a la seleccion aleatoria en el experimento del articulo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si el clasificador se usa fuera del dominio LungHist700 su fiabilidad es desconocida.
- La licencia CC BY 4.0 permite uso comercial, pero choca con la advertencia de uso exclusivamente investigador del autor; conviene aclararlo con el autor antes de cualquier aplicacion productiva.
- No hay datos de cuantizacion ni de aceleracion de inferencia; el numero de instancias por repositorio (15 modelos) aumenta el coste de memoria respecto a un clasificador unico.

## Enlaces

- Hugging Face: https://huggingface.co/Pearlyaradja/Pearlyaradja-LungFilter
- Modelo de difusion asociado: https://huggingface.co/Pearlyaradja/HistoPearl-Diffusion
- Demo y laboratorio: https://pearlyaradja-lung-lab.pages.dev
- LinkedIn del autor: https://www.linkedin.com/in/hanif-pearlyaradja/
- Cita del articulo: *Comparing Filters for Synthetic Images from LoRA-Tuned Stable Diffusion in Lung Cancer Histopathology Classification*, ICICyTA 2026 (Best Paper Award)
- Dataset de entrenamiento: LungHist700
