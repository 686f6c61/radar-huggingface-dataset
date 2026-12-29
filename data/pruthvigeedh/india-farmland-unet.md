# PruthviGeedh/india-farmland-unet

## Resumen

India farmland U-Net es un pequeño modelo de segmentación semántica de imágenes de teledetección desarrollado por PruthviGeedh. Su propósito es clasificar cada píxel de 23,5 m de una escena multiespectral en cinco clases: terreno agrícola (farmland), árboles, suelo urbanizado, agua y otros. El modelo se publica como un checkpoint U-Net entrenado específicamente para el contexto agrícola indio.

El modelo se ha entrenado sobre imágenes Sentinel-2 de muestra (no sobre ISRO LISS-III, cuya evaluación no se ha realizado) y se distribuye bajo licencia MIT. Es relevante como ejemplo de segmentación ligera y reproducible para teledetección agrícola en entornos de recursos limitados, con una evaluación honesta frente a ESA WorldCover 2021 en distintos conjuntos de bloques y sitios retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen; ventana espacial de 23,5 m por píxel, tamaño de tesela no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplicable (modelo de visión) |
| Licencia | mit |
| Formato de pesos | model.pt (PyTorch) |

## Arquitectura y entrenamiento

U-Net convolucional clásico para segmentación de imágenes con encoder-decoder y conexiones de salto. Recibe cuatro bandas espectrales (verde, rojo, infrarrojo cercano y SWIR), estandarizadas por escena, y produce una etiqueta por píxel a una resolución de 23,5 m.

El entrenamiento se realizó con datos de teledetección tipo Sentinel-2 (dataset `PruthviGeedh/india-farmland-4band`), no con ISRO LISS-III. Se reporta la comparación entre entrenamiento solo con escenas de invierno y entrenamiento con todas las estaciones. Las métricas se calculan como concordancia con ESA WorldCover 2021, no con levantamientos de campo.

## Capacidades

- Segmentación semántica por píxel de imágenes multiespectrales en cinco clases (terreno agrícola, árboles, urbanizado, agua, otros).
- Aplicable a escenas a resolución de 23,5 m.
- Funciona con imágenes estandarizadas por escena de cuatro bandas (verde, rojo, NIR, SWIR).
- No incluye generación de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking ni capacidades de audio o visión generalista fuera de la segmentación.
- Salida de mapas de cobertura del suelo a nivel de píxel.

## Casos de uso

- Inventario aproximado de superficie agrícola en India: generar mapas binarios o multiclase de farmland para estimar superficies a escala regional a partir de mosaicos Sentinel-2.
- Monitorización de cobertura por estación: usando escenas multitemporales, comparar mapas de invierno y de otras estaciones para detectar cambios estacionales en la superficie agrícola.
- Capa auxiliar para pipelines de observación terrestre: integrar las máscaras de segmentación como preprocesado en modelos posteriores de estimación de biomasa, humedad o clasificación.
- Estudio de calidad de imagen y evaluación de metodologías: emplear el modelo como línea base reproducible frente a baselines píxel a píxel en proyectos académicos.
- Prototipado en entornos con recursos limitados: al ser un U-Net de tamaño reducido, puede ejecutarse en CPU o en una GPU consumer para experimentación rápida.
- Priorización de zonas de seguimiento: localizar áreas urbanizadas, agua y árboles para enfocar estudios de campo o validar con fuentes externas.

## Benchmarks y rendimiento

| Test | Modelo | Accuracy | Mean IoU | Farmland IoU |
|---|---|---|---|---|
| held-out blocks | per-pixel baseline | 0,723 | 0,328 | 0,727 |
| held-out blocks | U-Net | 0,869 | 0,638 | 0,867 |
| held-out sites | per-pixel baseline | 0,574 | 0,313 | 0,562 |
| held-out sites | U-Net | 0,736 | 0,554 | 0,668 |
| held-out sites, other seasons | per-pixel baseline | 0,616 | 0,330 | 0,604 |
| held-out sites, other seasons | U-Net | 0,736 | 0,518 | 0,697 |

| Site | Farmland IoU (U-Net) |
|---|---|
| haryana_karnal | 0,901 |
| karnataka_mandya | 0,398 |
| telangana_warangal | 0,506 |

Comparación de entrenamiento estacional (sitios retenidos, escenas de invierno):

| Métrica | Solo invierno | Todas las estaciones |
|---|---|---|
| Mean IoU | 0,397 | 0,554 |
| Farmland IoU haryana_karnal | 0,905 | 0,901 |
| Farmland IoU karnataka_mandya | 0,204 | 0,398 |
| Farmland IoU telangana_warangal | 0,740 | 0,506 |

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un U-Net de tamaño reducido es probable que se ejecute en CPU y en GPUs consumer, aunque no hay mediciones publicadas.
- GPU recomendadas: no disponible. Para inferencia sobre teselas a 23,5 m cualquier GPU con memoria moderada sirve en la práctica, pero no hay datos de referencia.
- Cabe en GPU consumer: no disponible (no se especifica el tamaño del checkpoint).
- Opciones de despliegue: PyTorch vía el repositorio `isro_farmland` (comandos `prepare-demo` y `predict` documentados); no se indica soporte en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| India farmland U-Net | no disponible | 4 bandas a 23,5 m | Mean IoU 0,638 en bloques; 0,554 en sitios | MIT | Hugging Face |
| Baseline píxel a píxel (del propio artículo) | no aplica | 4 bandas a 23,5 m | Mean IoU 0,328 en bloques; 0,313 en sitios | no disponible | Incluido en el estudio |
| U-Net entrenado solo en invierno (del propio artículo) | no disponible | 4 bandas a 23,5 m | Mean IoU 0,397 en sitios de invierno | no disponible | Comparativa interna |

No se dispone de comparación con otros modelos públicos de segmentación agrícola en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con imágenes tipo Sentinel-2; el rendimiento sobre ISRO LISS-III no se ha medido y no debe asumirse.
- Las métricas miden concordancia con ESA WorldCover 2021, no con levantamientos de campo.
- El rendimiento es muy desigual por sitio: Farmland IoU de 0,901 en Haryana frente a 0,398 en Karnataka y 0,506 en Telangana.
- El entrenamiento con todas las estaciones mejora la media, pero reduce el Farmland IoU en Telangana (de 0,740 a 0,506); no conviene usarlo sin validación local.
- No es adecuado para inferir fertilidad del suelo, tipo de cultivo, rendimiento agrícola ni para decisiones legales o aseguradoras sobre tierras.
- No hay garantía de sesgos: no se documentan análisis de sesgo ni de robustez ante cambios de sensor, atmósfera o estación.
- Riesgo de alucinación: en segmentación se traduce en falsos positivos o negativos por píxel; la precisión baja en sitios del sur aconseja revisión humana.
- No se especifican restricciones adicionales de uso comercial más allá de la licencia MIT.
- Repositorio de 0,0 GB y sin descargas ni likes en el momento de la consulta, lo que sugiere un proyecto poco maduro; conviene revisar el código antes de usarlo en producción.

## Enlaces

- [Hugging Face - PruthviGeedh/india-farmland-unet](https://huggingface.co/PruthviGeedh/india-farmland-unet)
- [Repositorio GitHub - pgeedh/Machine-Learning-and-Deep-Learning-for-remote-sensing-Data-Classification-ISRO](https://github.com/pgeedh/Machine-Learning-and-Deep-Learning-for-remote-sensing-Data-Classification-ISRO)
- [Dataset - PruthviGeedh/india-farmland-4band](https://huggingface.co/datasets/PruthviGeedh/india-farmland-4band)
