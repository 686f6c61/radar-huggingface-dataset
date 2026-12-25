# qzzhang/PlantGeneAnn-v2-Chlorophyta

## Resumen

PlantGeneAnn-v2-Chlorophyta es un modelo de anotación génica ab initio para genomas de algas verdes (Chlorophyta), desarrollado por el grupo hu-lab y publicado por el usuario qzzhang en Hugging Face. Forma parte de la familia PlantGeneAnn (Plant Gene Annotator), una herramienta que predice estructuras de genes codificantes de proteínas a nivel de nucleótido en ambas hebras del genoma y las convierte en modelos génicos biológicamente válidos mediante decodificación con modelos semi-Markov (SMM).

El modelo se construye sobre un genome foundation model (GFM) con arquitectura `caduceus_ph` (variante de Caduceus adaptada, con código personalizado), orientada a secuencias genómicas de longitud larga. El repositorio ocupa 0,8 GB y se distribuye bajo licencia MIT con pesos en PyTorch. La versión v2-Chlorophyta está declarada como "en desarrollo" por el autor, lo que implica que sus resultados deben tratarse como preliminares.

Su relevancia radica en que la anotación génica ab initio en algas verdes está menos cubierta que en angiospermas, y este modelo ofrece un checkpoint específico para ese clado dentro de un pipeline reproducible (código disponible en GitHub), con pesos abiertos y licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | caduceus_ph (genome foundation model basado en Caduceus, con decodificación semi-Markov en el pipeline) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de genómica; idiomas no disponibles) |
| Licencia | MIT |
| Formato de pesos | PyTorch (custom_code; safetensors no confirmado) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `caduceus_ph`, una variante de Caduceus, familia de modelos de lenguaje genómico basados en atención bidireccional con sesgo posicional adaptado a ADN de doble hebra. La predicción se realiza a nivel de nucleótido sobre ambas hebras del genoma y se traduce a estructuras génicas válidas mediante decodificación con modelos semi-Markov (SMM), que imponen restricciones biológicas (fases de lectura, longitudes de exones e intrones, orientación).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá de la combinación GFM + SMM descrita en la model card. El modelo está especializado en Chlorophyta (algas verdes) y el autor lo marca explícitamente como "under development".

## Capacidades

- Anotación génica ab initio de genes codificantes de proteínas en genomas de algas verdes (Chlorophyta).
- Predicción de estados génicos a nivel de nucleótido en ambas hebras del genoma.
- Conversión de predicciones en modelos génicos biológicamente válidos mediante decodificación semi-Markov.
- Integración en un pipeline completo de anotación disponible en GitHub.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo; el modelo es específico de genómica.

## Casos de uso

- Anotación de genomas de algas verdes recién ensamblados: el modelo predice estructuras génicas sobre el ensamblado y el pipeline SMM las convierte en modelos válidos, útil para genomas Chlorophyta sin anotación previa.
- Anotación comparativa entre clados: aplicar el checkpoint Chlorophyta junto a los checkpoints de angiospermas de la familia PlantGeneAnn para contrastar estructuras génicas entre linajes.
- Priorización de genes candidatos en estudios de biología vegetal: generar catálogos de genes codificantes como punto de partida para análisis funcionales posteriores.
- Integración en pipelines bioinformáticos reproducibles: el código está en GitHub, lo que permite incorporar la anotación como paso automatizado en flujos de ensamblado y análisis de genomas.
- Investigación en evolución genómica: obtener anotaciones homogéneas para múltiples genomas de algas y analizar conservación de estructura exón-intrón.
- Evaluación metodológica de GFMs en genómica: usar el checkpoint como referencia para comparar enfoques de anotación ab initio basados en modelos fundacionales frente a métodos clásicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,8 GB, lo que sugiere que el checkpoint cabe en GPU de consumo, pero no se especifican requisitos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño del repositorio es plausible, pero no hay datos oficiales.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama ni TGI); el uso previsto es mediante el pipeline de GitHub con PyTorch.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Especialización | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PlantGeneAnn-v2-Chlorophyta | GFM + SMM | Algas verdes (Chlorophyta) | MIT | Hugging Face + GitHub | En desarrollo |
| PlantGeneAnn (angiospermas) | GFM + SMM | Angiospermas | MIT | GitHub del proyecto | Misma familia; referencia del preprint bioRxiv 2026 |
| Herramientas clásicas de anotación ab initio | HMM / modelos estadísticos | Generalista | Variables | Amplia | No disponibles en la información proporcionada |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información disponible.

## Limitaciones y advertencias

- El autor indica que el modelo está "under development"; no debe usarse en producción sin validación propia.
- Especialización restringida a Chlorophyta: no se garantiza su comportamiento en angiospermas, animales u otros clados.
- No hay benchmarks publicados, por lo que no se puede verificar la precisión de la anotación.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto; en el contexto genómico, la precisión depende de la calidad del ensamblado y de la decodificación SMM.
- Licencia MIT: permite uso comercial, pero debe verificarse la licencia del código del pipeline en GitHub y de las dependencias de la arquitectura `caduceus_ph` con código personalizado.
- No se especifican requisitos de hardware, formatos de cuantización ni opciones de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/qzzhang/PlantGeneAnn-v2-Chlorophyta
- GitHub del pipeline: https://github.com/qzzhang0131/PlantGeneAnn
- Preprint (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.06.25.733695v2
- Contacto: qzzhang@webmail.hzau.edu.cn
