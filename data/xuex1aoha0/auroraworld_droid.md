# xuex1aoha0/AuroraWorld_Droid

## Resumen

AuroraWorld Droid es un conjunto de pesos de inferencia publicado por el usuario xuex1aoha0 para el sistema AuroraWorld, orientado a robótica y generación de vídeo. El repositorio no contiene un modelo de lenguaje al uso, sino los componentes necesarios para ejecutar inferencia sobre Droid: un IDM (modelo de dinámica inversa), un checkpoint derivado de LagerNVS y un modelo del mundo condicionado por acciones. El modelo base Wan2.1-Fun-V1.1-1.3B-InP, sobre el que se construye el sistema, no se incluye y debe obtenerse por separado.

La relevancia de esta publicación es limitada y muy específica: se trata de pesos de inferencia (no de entrenamiento) con cero descargas en el momento de la consulta y un único like, lo que sugiere un lanzamiento reciente o de nicho. El repositorio ocupa 10,8 GB en formato safetensors y está etiquetado con el pipeline `robotics`, lo que lo sitúa en el ámbito de los modelos del mundo para planificación y simulación robótica más que en el de los asistentes conversacionales.

No se dispone de información sobre arquitectura detallada, número de parámetros, longitud de contexto ni idiomas soportados más allá de lo que se deduce del modelo base Wan2.1-Fun (1.300 millones de parámetros) y de las etiquetas del repositorio. La licencia es mixta y restrictiva para uso comercial en varios de sus componentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (sistema compuesto: IDM, checkpoint LagerNVS y modelo del mundo condicionado por acciones, sobre base Wan2.1-Fun-V1.1-1.3B-InP) |
| Parámetros totales | No disponible (el modelo base Wan2.1-Fun-V1.1-1.3B-InP tiene 1.300 millones; el total del sistema no se especifica) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Mixta: Apache-2.0 (componentes AuroraWorld), FAIR Noncommercial Research License (componente LagerNVS), términos VGGT para las partes derivadas, más términos del modelo Wan/Fun upstream |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio agrupa tres artefactos de inferencia: un IDM (modelo de dinámica inversa), un checkpoint LagerNVS y un modelo del mundo condicionado por acciones. El modelo del mundo se apoya en Wan2.1-Fun-V1.1-1.3B-InP, un modelo generativo de vídeo de 1.300 millones de parámetros que debe descargarse aparte. La combinación sugiere un pipeline de robótica basado en generación de vídeo condicionada por acciones, donde el IDM infiere acciones a partir de observaciones y el modelo del mundo predice la evolución visual del entorno.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla ninguna innovación técnica concreta (atención lineal, decodificación especulativa, etc.). La información disponible se limita a la naturaleza de los componentes y a su procedencia (LagerNVS, VGGT, Wan2.1-Fun), sin especificaciones de entrenamiento.

## Capacidades

- Generación de vídeo condicionada por acciones en el contexto de robótica.
- Modelado del mundo para predicción de la evolución visual de un entorno.
- Inferencia de acciones mediante el componente IDM.
- Procesamiento de representaciones derivadas de LagerNVS y VGGT (componentes de reconstrucción y novela vista).
- Integración con el modelo base Wan2.1-Fun-V1.1-1.3B-InP para la generación de vídeo.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, razonamiento textual ni multilingüismo.

## Casos de uso

- Simulación de entornos robóticos: el modelo del mundo condicionado por acciones permite predecir la evolución visual de una escena tras aplicar una acción, útil para planificación y evaluación de políticas antes de desplegarlas en un robot real.
- Generación de datos sintéticos para entrenamiento: a partir de trayectorias de acciones, el sistema puede producir secuencias de vídeo que amplíen datasets de robótica sin necesidad de capturas físicas costosas.
- Evaluación de políticas en bucle cerrado: el IDM y el modelo del mundo permiten estimar acciones y sus consecuencias visuales, lo que facilita comparar políticas candidatas en un simulador aprendido.
- Reconstrucción y novela vista: el componente LagerNVS, derivado de técnicas de novel view synthesis, se puede emplear para generar vistas de una escena desde ángulos no observados, útil en percepción robótica.
- Investigación en modelos del mundo: el repositorio sirve como punto de partida para reproducir y extender experimentos de world models condicionados por acciones sobre la base Wan2.1-Fun.
- Prototipado de pipelines de inferencia robótica: el comando `auroraworld inference run --model-dir` permite integrar los pesos en un flujo de inferencia existente para pruebas de concepto en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 10,8 GB en safetensors, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos, más la del modelo base Wan2.1-Fun-V1.1-1.3B-InP obtenido por separado.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (1.300 millones de parámetros) y el volumen de pesos, se necesitan GPU con al menos 16-24 GB de VRAM para inferencia en precisión completa, aunque no se confirma en la documentación.
- ¿Cabe en GPU de consumo? No confirmado. El tamaño del repositorio (10,8 GB) más el modelo base sugiere que podría caber en GPU de consumo de gama alta con cuantización, pero no se documenta.
- Opciones de despliegue: el autor indica el uso del comando `auroraworld inference run --model-dir` del repositorio fuente de AuroraWorld. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AuroraWorld Droid | No disponible (base de 1.300 M) | No disponible | Mixta (Apache-2.0, FAIR no comercial, VGGT) | Hugging Face, 0 descargas |
| Wan2.1-Fun-V1.1-1.3B-InP | 1.300 M | No disponible | Términos upstream Wan/Fun | Disponible por separado |
| Otros modelos del mundo para robótica (p. ej. basados en vídeo) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia restrictiva: el componente LagerNVS está sujeto a la FAIR Noncommercial Research License, lo que impide el uso comercial de esa parte. Las partes derivadas de VGGT mantienen sus términos upstream y los componentes AuroraWorld son Apache-2.0, pero el conjunto global no es libre para uso comercial.
- Dependencia externa: el modelo base Wan2.1-Fun-V1.1-1.3B-InP no se incluye y debe obtenerse por separado, con sus propios términos de licencia.
- Información muy escasa: no se documentan arquitectura, parámetros totales, contexto, idiomas ni benchmarks, lo que dificulta evaluar su idoneidad en producción.
- Riesgo de alucinación visual: al ser un modelo generativo de vídeo, puede producir predicciones plausibles pero incorrectas de la evolución de una escena, con implicaciones de seguridad en robótica.
- Sin validación comunitaria: cero descargas y un único like en el momento de la consulta; no hay evidencia de uso o validación por terceros.
- Sesgos: no documentados, pero al derivar de datasets de vídeo y robótica puede heredar sesgos de dominio y de condiciones de captura.
- Uso previsto limitado a investigación e inferencia; no se indica soporte para entrenamiento ni para despliegue en producción a gran escala.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xuex1aoha0/AuroraWorld_Droid
- Licencia FAIR LagerNVS: https://huggingface.co/xuex1aoha0/AuroraWorld_Droid/blob/main/LICENSES/LicenseRef-FAIR-LagerNVS.txt
- Licencia VGGT: https://huggingface.co/xuex1aoha0/AuroraWorld_Droid/blob/main/LICENSES/LicenseRef-VGGT.txt
- Repositorio fuente de AuroraWorld: no disponible en la información proporcionada
- Modelo base Wan2.1-Fun-V1.1-1.3B-InP: no disponible en la información proporcionada (debe obtenerse por separado)
