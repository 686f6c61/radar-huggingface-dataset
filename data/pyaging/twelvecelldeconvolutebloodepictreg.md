# pyaging/twelvecelldeconvolutebloodepictreg

## Resumen

`twelvecelldeconvolutebloodepictreg` es un artefacto de referencia publicado en Hugging Face bajo el espacio de nombres `pyaging`. No es un modelo de lenguaje ni una red neuronal entrenada de forma convencional: implementa una deconvolución celular restringida basada en referencias, cuyo objetivo es estimar la proporción de células T reguladoras (Treg) en muestras de sangre periférica medidas con arrays de metilación EPIC. Se apoya en el trabajo de Salas et al. (2022), publicado en *Nature Communications*, sobre deconvolución de alta resolución del perfil inmunitario mediante metilación de ADN.

El modelo pertenece a la categoría de relojes epigenéticos y herramientas de biología computacional integradas en `pyaging`, una librería de Python para calcular relojes de envejecimiento a partir de datos de metilación. Su relevancia es acotada pero específica: permite obtener una estimación de la proporción de Treg sin necesidad de citometría de flujo, a partir de datos de metilación ya disponibles en cohortes existentes.

Conviene subrayar una advertencia importante que el propio autor incluye en la model card: la implementación de `pyaging` no usa la librería publicada de 1.200 CpGs del EPIC IDOL-Ext, sino una sustitución de 240 CpGs heredada de Biolearn, no documentada y que no es un subconjunto de la publicada. Esto condiciona la comparabilidad de sus resultados con los del artículo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Deconvolución restringida basada en referencias (no es una red neuronal; es un estimador lineal restringido sobre firmas de metilación) |
| Parámetros totales | no disponible (el artefacto son coeficientes y una matriz de referencia de CpGs, no pesos de red) |
| Parámetros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantización | no aplica |
| Idiomas soportados | no aplica (entrada numérica: matrices de metilación) |
| Licencia | MIT para el software; los pesos del modelo conservan los términos de los autores originales |
| Formato de pesos | no disponible (repo de 0,0 GB; artefacto consumible vía `pyaging`) |

## Arquitectura y entrenamiento

El método subyacente es una deconvolución celular con restricciones, un enfoque clásico en epigenómica computacional: se parte de una matriz de referencia con firmas de metilación específicas de cada subtipo leucocitario y se resuelve, para cada muestra, un problema de mezcla con la restricción de que las proporciones sean no negativas y sumen uno. La salida de interés aquí es una única componente: la proporción de células T reguladoras.

El punto técnico crítico es la selección de CpGs. La librería EPIC IDOL-Ext publicada emplea 1.200 CpGs optimizados para recuperar proporciones conocidas en mezclas artificiales. La implementación de `pyaging` hereda de Biolearn una sustitución de 240 CpGs sin documentación pública; según la model card, sus filas comprenden de forma reproducible 10 contrastes positivos y 10 negativos de máxima diferencia de metilación célula-frente-al-resto por subtipo, y no constituyen un subconjunto de los 1.200 probes publicados. No se dispone de información sobre el proceso de ajuste, validación ni datos de entrenamiento adicionales en la documentación proporcionada.

## Capacidades

- Estimación de la proporción de células T reguladoras en sangre periférica a partir de datos de metilación de arrays EPIC.
- Específico de *Homo sapiens* y de tejido de leucocitos de sangre purificados.
- Entrada: matriz de metilación (valores beta) alineada con los CpGs de referencia del artefacto.
- Integración con el ecosistema `pyaging` mediante `pya.pred.predict_age(adata, ["twelvecelldeconvolutebloodepictreg"])`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de visión, audio ni generación de texto.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Inmunofenotipado en cohortes epigenéticas existentes: aplicar el estimador sobre matrices de metilación EPIC ya recogidas para obtener una proxy de la proporción de Treg sin coste adicional de citometría.
- Estudios de inmunosenescencia: cuantificar cómo varía la proporción de Treg con la edad en biobancos con datos de metilación, usando el reloj como covariable biológica.
- Investigación en autoinmunidad: comparar la proporción estimada de Treg entre casos y controles en enfermedades con desregulación de la tolerancia inmunitaria, siempre con validación ortogonal.
- Análisis de respuesta a inmunoterapia oncológica: explorar asociaciones entre Treg estimadas en sangre periférica y desenlaces clínicos en cohortes retrospectivas.
- Control de calidad y ajuste de confusión en estudios de relojes epigenéticos: incluir la proporción de subtipos leucocitarios como término de corrección en modelos de envejecimiento.
- Docencia y reproducibilidad metodológica: ilustrar una deconvolución restringida completa dentro de un pipeline de `pyaging`, comparando la variante de 240 CpGs con la librería publicada de 1.200 CpGs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es una resolución de sistemas lineales restringidos sobre matrices de tamaño moderado (muestras × CpGs), ejecutable en CPU.
- GPU recomendadas: no aplica; no se requiere aceleración por hardware.
- GPU de consumo: irrelevante para este artefacto.
- Despliegue: mediante la librería `pyaging` en Python; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que son servidores de modelos generativos.
- Latencia y throughput: no disponibles; dependen del número de muestras y del solver empleado, no del artefacto en sí.

## Comparativa con modelos similares

| Modelo | Tipo | CpGs de referencia | Especie / tejido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `twelvecelldeconvolutebloodepictreg` (esta ficha) | Deconvolución restringida, Treg | 240 (sustitución Biolearn, no documentada) | *Homo sapiens* / leucocitos de sangre | MIT (software); pesos con términos de los autores | Hugging Face, vía `pyaging` |
| EPIC IDOL-Ext (Salas et al., 2022) | Deconvolución restringida, 12 subtipos | 1.200 (publicados y validados en mezclas artificiales) | *Homo sapiens* / sangre periférica | Términos de los autores originales | Publicación y recursos asociados al artículo |
| Biolearn (implementación heredada) | Deconvolución restringida | 240 (sin documentar) | *Homo sapiens* / sangre | Según el proyecto Biolearn | Repositorio de Biolearn |

La comparación relevante no es frente a modelos de lenguaje, sino frente a la implementación canónica del método. La diferencia de 1.200 frente a 240 CpGs y la ausencia de validación documentada de la variante reducida son el eje de la comparativa.

## Limitaciones y advertencias

- La sustitución de 240 CpGs no está documentada y no es un subconjunto de la librería publicada de 1.200 CpGs; los resultados no son directamente comparables con los del artículo de Salas et al. (2022).
- No se han publicado métricas de validación para esta variante concreta en la información disponible; se desconoce su error absoluto medio frente a citometría.
- La estimación es una proxy computacional, no una medición directa; no debe usarse con fines diagnósticos ni clínicos.
- Aplicable únicamente a *Homo sapiens* y a leucocitos de sangre purificados con arrays EPIC; el uso fuera de ese dominio (otros tejidos, otras plataformas de metilación) no está validado.
- Sensible a la normalización y al preprocesado de la matriz de metilación; discrepancias en la alineación de CpGs pueden degradar la estimación.
- La licencia MIT cubre el software de `pyaging`, pero no relicencia los pesos del modelo, que mantienen los términos de los autores originales; verificar antes de uso comercial.
- El repositorio tiene 0,0 GB y 59 descargas, con nula adopción comunitaria; no hay issues ni validación independiente conocida.
- Riesgo de interpretación errónea: una proporción estimada de Treg no equivale a recuento absoluto ni a estado funcional de las células.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/twelvecelldeconvolutebloodepictreg
- Catálogo de relojes de pyaging: https://pyaging.readthedocs.io
- Artículo de referencia: Salas, L.A., Zhang, Z., Koestler, D.C. et al. *Enhanced cell deconvolution of peripheral blood using DNA methylation for high-resolution immune profiling*. Nature Communications 13, 761 (2022). https://doi.org/10.1038/s41467-021-27864-7
