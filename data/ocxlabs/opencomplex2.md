# ocxlabs/OpenComplex2

## Resumen

OpenComplex2 es un modelo de difusión en PyTorch desarrollado por ocxlabs para la predicción de estructuras biomoleculares y la generación de ensamblados conformacionales de complejos proteicos. Resuelve el problema de la predicción estructural determinista: en lugar de devolver una única conformación estática, modela la distribución de estados conformacionales que adoptan las biomoléculas en disolución, algo crítico para entender dinámica, reconocimiento molecular y plegamiento.

El modelo se publica bajo licencia Apache 2.0, con pesos en el repositorio de Hugging Face (1,2 GB) y acceso restringido (gated), lo que exige aceptar las condiciones de uso antes de la descarga. Es relevante ahora porque la generación de ensamblados conformacionales mediante modelos generativos de difusión se ha consolidado como alternativa a los métodos de dinámica molecular y a los predictores de estructura única, y porque el modelo procede de un laboratorio pequeño con una licencia permisiva, a diferencia de los modelos propietarios habituales en biología estructural.

La información pública disponible es escasa: no se detallan el número de parámetros, la longitud de contexto ni los idiomas, ya que no es un modelo de lenguaje, sino un modelo generativo de estructura tridimensional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (diffusion model) sobre PyTorch, orientado a estructura biomolecular |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos PyTorch; el repositorio ocupa 1,2 GB (formato exacto del checkpoint no especificado) |

## Arquitectura y entrenamiento

OpenComplex2 emplea un enfoque de difusión generativa: aprende a invertir un proceso de adición de ruido sobre representaciones de estructuras biomoleculares, de modo que al muestrear desde ruido gaussiano se obtienen coordenadas plausibles de complejos proteicos y otras biomoléculas. La librería asociada se denomina `opencomplex2` y el modelo está implementado en PyTorch.

No se ha publicado información sobre el número de tokens o estructuras de entrenamiento, la composición del dataset (por ejemplo, PDB, AlphaFold DB u otros corpus), ni sobre si hubo etapas de ajuste con RLHF o DPO, que en este dominio no serían aplicables en su forma habitual. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o mecanismos de atención lineal. Las etiquetas del repositorio confirman únicamente las áreas de aplicación: biología, predicción de estructura biomolecular, ensamblados conformacionales y difusión.

## Capacidades

- Predicción de estructura biomolecular: genera coordenadas tridimensionales de complejos proteicos y otras biomoléculas.
- Generación de ensamblados conformacionales: muestrea múltiples conformaciones plausibles, no una sola estructura estática.
- Modelado generativo basado en difusión: permite controlar el proceso de muestreo y obtener diversidad estructural.
- Análisis de complejos multiméricos: la etiqueta "biomolecular-structure-prediction" y "conformational-ensembles" sugieren soporte para interacciones entre cadenas, aunque no se detalla el alcance exacto.
- Integración en código: al ser una librería Python/PyTorch, puede incorporarse a pipelines computacionales de biología estructural.
- No disponibles: generación de texto, razonamiento linguístico, código, matemáticas, visión, audio, tool calling, agentes, capacidades multilingües y modos de razonamiento extendido. Este modelo no es un LLM ni un modelo multimodal general.

## Casos de uso

- Predicción de estructuras de complejos proteicos: dada una secuencia o un conjunto de cadenas, el modelo genera coordenadas 3D plausibles, útil en fases tempranas de diseño experimental para priorizar hipótesis antes de cristalografía o crio-EM.
- Análisis de dinámica conformacional: al muestrear múltiples conformaciones se pueden identificar regiones flexibles, bucles móviles y estados alternativos que una predicción determinista ocultaría; esto es relevante para estudiar cambio conformacional en enzimas o receptores.
- Diseño de fármacos y cribado estructural: la disponibilidad de ensamblados conformacionales permite hacer docking contra distintos estados del receptor, aumentando la cobertura de poses de unión frente a usar una única estructura.
- Estudio de interacciones proteína-proteína: el modelo puede emplearse para proponer interfaces y orientaciones relativas en complejos, apoyando la interpretación de experimentos de mutagénesis o pull-down.
- Validación de modelos experimentales: comparar la distribución de conformaciones generada con estructuras determinadas experimentalmente para evaluar si una región del complejo está bien resuelta o es intrínsecamente flexible.
- Investigación académica en plegamiento y ensamblaje: como modelo de difusión con licencia permisiva y código disponible, sirve de base para experimentos de generación estructural, ablaciones o fine-tuning sobre datasets propios.
- Integración en pipelines de biología computacional: mediante la librería `opencomplex2` en Python, puede llamarse desde notebooks, scripts de HPC o flujos de trabajo con Nextflow/Snakemake, siempre que se cumplan los requisitos de acceso del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas comparativas con métricas como TM-score, RMSD, DockQ ni comparaciones con AlphaFold, Boltz o modelos de ensamblados conformacionales similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,2 GB, pero el consumo real en inferencia depende del tamaño del complejo, la resolución del muestreo y el número de pasos de difusión, datos no documentados.
- GPU recomendadas: no disponible. No se especifican modelos probados (A100, H100, RTX 4090 u otros).
- ¿Cabe en GPU de consumo? No se confirma. El tamaño del repo (1,2 GB) es compatible con tarjetas de 8-24 GB, pero la predicción de complejos grandes y el muestreo de múltiples conformaciones pueden requerir más memoria; sin datos oficiales no puede garantizarse.
- Opciones de despliegue: librería Python `opencomplex2` (PyTorch). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión estructural.
- Latencia y throughput estimados: no disponibles.
- Acceso: el repositorio está en modo gated; es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|---|
| OpenComplex2 (ocxlabs) | Difusion para estructura biomolecular y ensamblados conformacionales | No disponible | No aplica | Apache 2.0 | Gated | 443 descargas, 8 likes; libreria `opencomplex2` en PyTorch |
| AlphaFold2 / AlphaFold3 (DeepMind) | Prediccion determinista de estructura | No disponible en esta ficha | No aplica | Codigo abierto con restricciones en pesos; AlphaFold3 con acceso controlado | Repositorios publicos | Referencia en prediccion estructural; no genera ensamblados conformacionales de forma nativa como tarea principal |
| Boltz (MIT) | Prediccion de estructura y complejos | No disponible en esta ficha | No aplica | MIT | Abierto | Alternativa de codigo abierto para complejos; comparativa detallada no disponible en la informacion proporcionada |
| Modelos de dinamica molecular clásica (AMBER, GROMACS) | Simulacion fisica | No aplica | No aplica | Diversas, generalmente permisivas | Abierto | No son modelos de IA; generan ensamblados por simulacion pero con coste computacional mucho mayor |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. En modelos de estructura entrenados sobre el PDB suele haber sesgo hacia plegamientos bien cristalizados y hacia complejos humanos bien representados, pero el repositorio no lo documenta.
- Riesgo de alucinacion: como modelo generativo de difusion, puede producir conformaciones fisicamente plausibles pero incorrectas; no hay garantia de validez cuantica ni de acuerdo con datos experimentales.
- Limitaciones de contexto o idioma: no aplican en el sentido linguistico; no se documentan limites de tamaño de secuencia o de número de cadenas soportadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia, pero el acceso gated implica condiciones adicionales que deben revisarse al aceptar el uso en Hugging Face.
- Dependencia de la libreria: es necesaria la libreria `opencomplex2` (PyTorch); no se documenta compatibilidad con otros formatos ni con herramientas de despliegue estandar.
- Documentacion insuficiente: no se publican detalles de entrenamiento, sesgos, metricas ni requisitos de hardware, lo que dificulta la reproducibilidad y la evaluacion rigurosa.
- Uso en produccion: al tratarse de un modelo de investigacion con pocas descargas (443) y actualizacion reciente, no hay evidencia de validacion externa extensa.
- Caveat adicional: 1,2 GB de pesos no implican que la inferencia sobre complejos grandes quepa en cualquier GPU; conviene probar en el entorno objetivo antes de comprometer infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/ocxlabs/OpenComplex2
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
