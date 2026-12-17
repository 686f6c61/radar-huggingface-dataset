# reaperdoesntknow/Discovered

## Resumen

`reaperdoesntknow/Discovered` es un checkpoint de la librería `transformers` publicado por el usuario `reaperdoesntknow` (Convergent Intelligence LLC: Research Division) el 9 de marzo de 2026 y actualizado el 16 de diciembre de 2026. Los metadatos del Hub indican 54.657.008 parámetros totales y un tamaño de repositorio de 0,7 GB, lo que sitúa al modelo en la franja de los 50-60 millones de parámetros, típica de modelos pequeños ajustados para tareas concretas o de investigación.

La model card es la plantilla automática de Hugging Face sin rellenar: la práctica totalidad de los campos (desarrollador, tipo de modelo, idiomas, licencia, datos de entrenamiento, evaluación) figuran como "[More Information Needed]". Los únicos indicios técnicos son las etiquetas del repositorio: `trl`, `sft` y `convergentintel`, que apuntan a un ajuste supervisado (SFT) realizado con la librería TRL sobre un modelo base no identificado.

El interés del checkpoint es, por tanto, limitado y fundamentalmente documental: forma parte de una colección de modelos asociados a un marco teórico propio denominado "Discrepancy Calculus (DISC)", descrito en la propia model card, más que a un modelo con prestaciones verificadas. No hay información pública sobre su arquitectura interna, su ventana de contexto ni sus capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `transformers`; arquitectura concreta no declarada) |
| Parametros totales | 54.657.008 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. Las etiquetas del repositorio (`transformers`, `safetensors`) confirman únicamente que se distribuye en formato compatible con la librería de Hugging Face y con pesos en safetensors. El tamaño de 54,7 millones de parámetros es coherente con un transformer pequeño, pero no hay confirmación explícita de que se trate de un transformer denso ni de su configuración de capas, dimensiones o cabezas de atención.

Respecto al entrenamiento, las etiquetas `trl` y `sft` indican que el checkpoint se ha obtenido mediante ajuste supervisado (supervised fine-tuning) con la librería TRL. No se especifica el modelo base del que parte, el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases adicionales de RLHF, DPO u optimización por preferencias. La model card menciona el marco "Discrepancy Calculus (DISC)" de Convergent Intelligence LLC, que describe conceptos como operador de discrepancia, conjuntos de salto y "ghost imprinting", pero no aporta detalles verificables sobre el procedimiento de entrenamiento aplicado a este checkpoint concreto.

## Capacidades

- No hay información publicada sobre las capacidades del modelo.
- No se documenta soporte de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni idiomas concretos.
- No se documenta ningún modo especial (modo de pensamiento, etiquetas think, audio, etc.).

## Casos de uso

Dado que no hay documentación sobre capacidades, contexto ni calidad de salida, no es posible recomendar casos de uso concretos con base técnica. A continuación se enumeran escenarios que un modelo de ~55 millones de parámetros ajustado por SFT podría cubrir en principio, siempre que se validase empíricamente su comportamiento, algo que no consta en la información disponible:

- Clasificación o etiquetado de texto en dominios acotados: un modelo de este tamaño puede ajustarse para tareas de clasificación con vocabulario cerrado, pero se requeriría evaluar el checkpoint antes de usarlo en producción.
- Extracción de entidades o campos estructurados: sería plausible para esquemas simples, sin garantía de precisión al no existir benchmarks publicados.
- Prototipado de investigación sobre el marco DISC: el checkpoint puede servir para reproducir o inspeccionar los experimentos descritos en la colección de Convergent Intelligence LLC.
- Experimentos de ajuste adicional (fine-tuning): su tamaño reducido permite iterar en GPU de consumo, aunque se desconoce el modelo base y, por tanto, el punto de partida real.
- Evaluación comparativa de metodologías SFT con TRL: útil como caso de estudio de pipelines de ajuste supervisado.
- Docencia y formación: puede emplearse como ejemplo de checkpoint publicado con model card incompleta para ilustrar buenas y malas prácticas de documentación.

En ningún caso estos escenarios deben interpretarse como usos validados: la ausencia de licencia, de idiomas declarados y de evaluación impide recomendar su despliegue en entornos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada únicamente en el número de parámetros (54,7 M), en FP16 los pesos ocuparían aproximadamente 110 MB, y en cuantización de 8 bits unos 55 MB; a ello habría que sumar el coste de activaciones y caché KV, que depende de una longitud de contexto desconocida.
- GPU recomendadas: no disponible. Por tamaño, el modelo cabría con holgura en cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4060 o RTX 4090), pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de pesos, aunque no está verificado.
- Opciones de despliegue: al distribuirse en `safetensors` y etiquetarse con `transformers`, el despliegue estándar sería mediante la librería `transformers`. No consta soporte verificado de vLLM, llama.cpp, Ollama ni TGI, ni la existencia de pesos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No hay información suficiente para establecer una comparativa rigurosa: se desconoce la arquitectura, el modelo base, el contexto y el rendimiento. A modo de referencia estructural, se comparan modelos de tamaño comparable en la franja de 50-70 millones de parámetros, aunque la comparación no implica equivalencia funcional:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| reaperdoesntknow/Discovered | 54,7 M | no disponible | no disponible | Hugging Face (306 descargas) |
| GPT-2 (small) | 124 M | 1024 tokens | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 tokens | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135 M | 2048 tokens | Apache 2.0 | Hugging Face |

La comparación pone de manifiesto la falta de datos clave del checkpoint analizado: frente a alternativas con licencia explícita, contexto declarado y documentación de entrenamiento, `Discovered` no ofrece ninguno de esos elementos.

## Limitaciones y advertencias

- Model card sin completar: todos los campos relevantes (desarrollador, tipo de modelo, idiomas, licencia, datos de entrenamiento, evaluación) figuran como "[More Information Needed]".
- Licencia no disponible: la ausencia de licencia explícita impide determinar si se permite uso comercial, modificación o redistribución. En la práctica, debe tratarse como no apto para producción hasta que el autor la declare.
- Idiomas no declarados: no es posible saber qué lenguas cubre el modelo ni su calidad en castellano.
- Sesgos desconocidos: sin información sobre el dataset de entrenamiento no se pueden evaluar sesgos.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni pruebas publicadas.
- Contexto desconocido: se desconoce la longitud máxima de secuencia soportada.
- Modelo base no identificado: las etiquetas `trl` y `sft` sugieren ajuste supervisado, pero no se indica sobre qué modelo, lo que dificulta evaluar su linaje y sus restricciones heredadas.
- Marco teórico propietario: la model card remite al marco "Discrepancy Calculus" y a una cadena de citas internas del autor; estos materiales no han sido validados de forma independiente en la información disponible.
- Uso en producción desaconsejado: sin licencia, sin evaluación y sin documentación técnica, el checkpoint no debería desplegarse en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Discovered
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documento del marco DISC citado en la model card: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Documento "Structure Over Scale" citado en la model card: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Documento "Three Teachers to Dual Cognition" citado en la model card: https://huggingface.co/reaperdoesntknow/DualMind_Me (URL truncada en la información disponible)
- Referencia metodológica citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental citada: https://mlco2.github.io/impact#compute
