# oteam/protenix-constraint

## Resumen

Protenix-constraint es un modelo de predicción de estructura biomolecular de todos los átomos (proteínas, ácidos nucleicos, moléculas pequeñas y sus complejos) desarrollado originalmente por el equipo ByteDance AML AI4Science, y empaquetado en este repositorio por el equipo OFoldX. Se trata de una implementación no oficial de Protenix, la reproducción open source de AlphaFold3, en su variante v0.5 con acondicionamiento por restricciones (constraint conditioning), que permite incorporar contactos atómicos conocidos como evidencia estructural adicional durante el plegado.

El modelo sigue una arquitectura Pairformer con tronco MSA-condicionado, difusión de coordenadas EDM y cabezas de distograma y confianza. Con 368,4 millones de parámetros, 48 bloques Pairformer, 4 etapas MSA y 10 pasadas de tronco, se posiciona como una alternativa de tamaño medio para plegado de precisión. La variante con restricciones añade la capacidad de guiar la predicción con contactos atómicos especificados por el usuario.

Es relevante ahora porque Protenix se ha consolidado como una de las reproducciones open source más completas de AlphaFold3, y esta variante con constraints permite integrar información experimental parcial (por ejemplo, contactos de reticulación o restricciones de mutagénesis) en el proceso de predicción, algo que los modelos base no ofrecen directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con tronco MSA-condicionado, difusión de coordenadas EDM, cabezas de distograma y confianza |
| Parametros totales | 368.390.195 (368,4 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Protenix-constraint es una variante del modelo base v0.5 de Protenix. Combina embeddings de átomos y tokens con un tronco Pairformer de 48 bloques que procesa información de MSA en 4 etapas, con un tamaño de representación single de 384 y pair de 128, y 10 pasadas de tronco. La generación de coordenadas se realiza mediante difusión EDM, y el modelo incorpora cabezas de distograma y de confianza para evaluar la calidad de la predicción.

La variante constraint añade acondicionamiento por restricciones: acepta registros `ProtenixAtomContact` que especifican contactos atómicos conocidos, los cuales se incorporan como evidencia estructural durante el muestreo. El modelo base v0.5 del que deriva se entrenó sobre datos biomoleculares; los detalles concretos sobre número de tokens, composición del dataset y si hubo RLHF/DPO no están disponibles en la información proporcionada. La model card menciona que los checkpoints v1.0 y v2 aceptan templates alineados, pero esta variante concreta corresponde a v0.5.

## Capacidades

- Predicción de estructura de todos los átomos para proteínas, ARN, ADN, moléculas pequeñas y sus complejos.
- Acondicionamiento por restricciones de contacto atómico (`ProtenixAtomContact`) para guiar el plegado con evidencia estructural externa.
- Generación de múltiples muestras de estructura con valores de confianza asociados.
- Guiado químico sin entrenamiento adicional mediante `ProtenixTfgGuidance` (desactivado por defecto).
- Requiere que los átomos de entrada tengan elementos conocidos y cargas formales definidas.
- No soporta tool calling ni agentes (es un modelo biológico, no un LLM).
- Capacidades multilingües: no aplica.

## Casos de uso

- Predicción de estructuras proteicas con restricciones experimentales: se pueden introducir contactos atómicos derivados de reticulación, mutagénesis o microscopía para guiar el plegado hacia conformaciones compatibles con los datos de laboratorio.
- Modelado de complejos proteína-ligando: el modelo predice la estructura de todos los átomos, incluyendo moléculas pequeñas, útil en descubrimiento de fármacos temprano.
- Predicción de estructuras de ácidos nucleicos y complejos proteína-ADN/ARN: adecuado para estudiar interacciones nucleares y ribonucleoproteicas.
- Refinamiento de modelos con evidencia parcial: cuando se dispone de contactos conocidos pero no de una estructura completa, la variante constraint permite integrar esa información en la predicción.
- Validación de hipótesis estructurales: generar múltiples muestras con confianza asociada para evaluar la plausibilidad de distintas conformaciones.
- Guiado químico en pipelines de diseño: usar `ProtenixTfgGuidance` para sesgar el muestreo hacia propiedades químicas deseadas sin reentrenar.
- Integración en flujos bioinformáticos mediante la librería `ofoldx` para automatizar plegado a escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 368 M de parámetros en safetensors (repo de 1,5 GB), el peso del modelo es moderado, pero el coste de inferencia depende del tamaño del complejo y del número de muestras de difusión.
- GPU recomendadas: no disponibles de forma explícita; por tamaño del modelo, una GPU consumer de gama alta podría ser suficiente para complejos pequeños, pero no hay datos confirmados.
- ¿Cabe en GPU consumer? Probablemente para entradas pequeñas, pero no confirmado en la información disponible.
- Opciones de despliegue: librería `ofoldx` (pip install ofoldx); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Protenix-constraint (este) | 368,4 M | no disponible | AGPL-3.0 | Hugging Face (oteam) | Variante v0.5 con constraints |
| Protenix base v0.5 | 368,2 M | no disponible | AGPL-3.0 | Hugging Face (oteam) | Sin acondicionamiento por restricciones |
| Protenix-v2 | 464,6 M | no disponible | AGPL-3.0 | Requiere repo local OFoldX | Pair size 256, templates |
| AlphaFold3 | no disponible | no disponible | no comercial | no open source | Referencia original; Protenix es su reproducción open source |

## Limitaciones y advertencias

- Implementación no oficial: el equipo de ByteDance no escribió esta model card ni validó necesariamente esta variante; la responsabilidad del empaquetado recae en OFoldX.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red requiere liberar el código fuente, lo que puede ser restrictivo para producción.
- Requiere la librería `ofoldx` y que los átomos de entrada tengan elementos y cargas formales definidos; entradas mal formateadas fallarán.
- Es un modelo biológico, no un LLM: no genera texto, no soporta tool calling ni agentes.
- Riesgo de alucinación estructural: como todo predictor, puede generar conformaciones plausibles pero incorrectas; los valores de confianza deben interpretarse con cautela.
- Los benchmarks de precisión para esta variante concreta no están publicados en la información disponible.
- El acondicionamiento por constraints depende de la calidad y corrección de los contactos atómicos introducidos; contactos erróneos pueden sesgar la predicción.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre límites de tamaño de complejo.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/protenix-constraint
- Repositorio de código OFoldX (Protenix): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/protenix
- Repositorio oficial Protenix: https://github.com/bytedance/Protenix
- Paper Protenix (AlphaFold3 reproduction): https://doi.org/10.1101/2025.01.08.631967
- Paper Protenix-Mini: https://arxiv.org/abs/2507.11839
- Paper Protenix-v1: https://doi.org/10.64898/2026.02.05.703733
- Paper Protenix-v2: https://doi.org/10.64898/2026.04.10.717613
- Librería OFoldX: https://ofoldx.valtech.ai/
- Variantes relacionadas: https://huggingface.co/oteam/protenix, https://huggingface.co/oteam/protenix-20250630, https://huggingface.co/oteam/protenix-v0.5, https://huggingface.co/oteam/protenix-base, https://huggingface.co/oteam/protenix-mini-tmpl
