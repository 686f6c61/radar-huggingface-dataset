# tomyuanyucheng/attention-residual-ckpts

## Resumen

Este repositorio contiene los checkpoints completos de entrenamiento (modelo más estado del optimizador, reanudables) del estudio controlado sobre *Attention Residuals* (AttnRes), una técnica propuesta en el paper arXiv:2603.15031 que sustituye las conexiones residuales fijas de los transformers por atención softmax aprendida sobre las salidas de capas anteriores. El autor, tomyuanyucheng, reproduce la arquitectura descrita en el paper y publica los pesos para que otros investigadores puedan reanudar el entrenamiento o analizar la estructura interna aprendida.

El problema que resuelve es el crecimiento incontrolado de los estados ocultos con la profundidad en modelos grandes, que diluye la contribución de cada capa. AttnRes permite que cada capa seleccione dinámicamente qué representaciones previas le son útiles, con una variante escalable (Block AttnRes) que reduce el coste de memoria y comunicación de O(Ld) a O(Nd). El repositorio incluye también la variante Sparse+Sink, que recupera la mayor parte de la ganancia con coste O(k).

No se trata de un modelo de lenguaje listo para usar, sino de material de investigación: los checkpoints están diseñados para cargarse con el paquete `attnres` del repositorio GitHub asociado y permitir reanudar el entrenamiento o analizar el cableado aprendido. El tamaño del repositorio es de 38.3 GB, lo que indica que los checkpoints incluyen estado de optimizador completo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Attention Residuals (AttnRes) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch (`.pt`) con diccionario `{model, optimizer, step, world_size, config}` |

## Arquitectura y entrenamiento

El modelo implementa la arquitectura propuesta en el paper *Attention Residuals* (arXiv:2603.15031), que reemplaza la acumulación residual fija con pesos unitarios (estándar en PreNorm) por una atención softmax aprendida sobre las salidas de las capas anteriores. Esto permite que cada capa decida dinámicamente qué representaciones previas le son más relevantes, evitando el crecimiento incontrolado de los estados ocultos con la profundidad.

Se incluye una variante escalable denominada *Block AttnRes* que agrupa las capas en bloques para reducir los requisitos de memoria y comunicación de O(Ld) a O(Nd), siendo L el número de capas y d la dimensión del modelo. Además, el repositorio contiene la variante *Sparse+Sink*, que recupera la mayor parte de la ganancia de AttnRes con un coste computacional de O(k), donde k es un número fijo de capas a las que se atiende.

Los checkpoints están diseñados para reanudar entrenamiento: cada archivo `latest.pt` contiene el estado completo del modelo, el optimizador, el paso de entrenamiento, el tamaño del mundo (`world_size`) y la configuración. Las curvas de entrenamiento están disponibles en el repositorio GitHub bajo el directorio `results/`. No se ha publicado información sobre el tamaño del dataset ni el número total de tokens utilizados.

## Capacidades

- Reproducción del estudio controlado de Attention Residuals descrito en arXiv:2603.15031.
- Reanudación de entrenamiento desde cualquier checkpoint, gracias al estado de optimizador incluido.
- Análisis de la estructura estática aprendida (skeleton) de las conexiones residuales.
- Evaluación de la variante Sparse+Sink, que ofrece un equilibrio entre rendimiento y coste computacional.
- Integración con el paquete `attnres` del repositorio GitHub para carga y manipulación de los checkpoints.
- No es un modelo de generación de texto ni soporta tool calling, agentes, visión ni audio.

## Casos de uso

- Reproducción de resultados de investigación: los checkpoints permiten verificar los resultados del paper arXiv:2603.15031 sin necesidad de reentrenar desde cero, ahorrando semanas de cómputo.
- Estudio de la dinámica de las conexiones residuales: los investigadores pueden analizar cómo cada capa selecciona sus dependencias previas, lo que es útil para entender los mecanismos de composición de representaciones en transformers profundos.
- Desarrollo de arquitecturas más eficientes: la variante Sparse+Sink permite probar el impacto de limitar el número de capas a las que se atiende, reduciendo el coste de inferencia en entornos con restricciones de memoria.
- Investigación en regularización y estabilidad del entrenamiento: al disponer del estado del optimizador, se pueden estudiar los efectos de la inicialización y las tasas de aprendizaje en el comportamiento de AttnRes.
- Comparación de estrategias de agregación residual: se puede comparar AttnRes frente a residuales fijas (PreNorm estándar) y otras variantes como LayerScale o ReZero, utilizando los mismos datos de entrenamiento.
- Validación de implementaciones open source: los checkpoints sirven como referencia para verificar que una implementación de AttnRes (por ejemplo, la de `open-attention-residuals`) reproduce los mismos resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El paper arXiv:2603.15031 presenta resultados, pero no se incluyen en la información proporcionada para este repositorio.

## Requisitos de hardware

- El tamaño del repositorio es de 38,38 GB, lo que incluye el estado del modelo y del optimizador. La VRAM necesaria para cargar solo el modelo no se especifica, pero para reanudar entrenamiento se requiere memoria suficiente para el modelo, el optimizador y los gradientes.
- No se indican GPUs específicas recomendadas en la información disponible.
- Dado que es un checkpoint de entrenamiento, se requiere un entorno con PyTorch y el paquete `attnres` del repositorio GitHub.
- Para inferencia (sin reanudar entrenamiento), se podría cargar solo el estado del modelo, pero no se proporcionan cuantizaciones ni formatos optimizados (GGUF, safetensors, etc.).
- No se dispone de datos de latencia o throughput.

## Comparativa con modelos similares

No se dispone de comparativas directas con otros modelos, ya que este repositorio no es un modelo de lenguaje general sino un conjunto de checkpoints de investigación para una técnica de arquitectura. Como referencia, se puede comparar la arquitectura AttnRes frente a las conexiones residuales estándar (PreNorm) en transformers, que acumulan salidas con pesos fijos unitarios, mientras que AttnRes usa atención softmax aprendida sobre profundidad.

## Limitaciones y advertencias

- No es un modelo listo para uso en producción: se trata de checkpoints de entrenamiento, no de pesos finales optimizados para inferencia.
- No se proporcionan datos sobre sesgos, alucinaciones o rendimiento en tareas específicas.
- El formato es exclusivo de PyTorch (`.pt`) y requiere el paquete `attnres` para cargarlo, no es compatible con formatos estándar como safetensors o GGUF.
- La licencia MIT permite uso comercial, pero el modelo no está pensado para ello.
- No se indica el tamaño del modelo (parámetros), lo que impide estimar requisitos de hardware con precisión.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es un proyecto de investigación reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tomyuanyucheng/attention-residual-ckpts
- Repositorio GitHub del autor: https://github.com/tomtommyyuan/attention_residual
- Paper (arXiv): https://arxiv.org/abs/2603.15031
- PDF del paper: https://arxiv.org/pdf/2603.15031
- Repositorio oficial de MoonshotAI: https://github.com/MoonshotAI/Attention-Residuals
- Implementación open source: https://github.com/wdlctc/open-attention-residuals

</think>## Resumen

Este repositorio contiene los checkpoints completos de entrenamiento (modelo y estado del optimizador, reanudables) para el estudio controlado de *Attention Residuals* (AttnRes), una técnica que sustituye las conexiones residuales fijas de los Transformers por atención softmax aprendida sobre las salidas de capas anteriores. El trabajo, descrito en el paper arXiv:2603.15031, aborda el problema del crecimiento incontrolado de los estados ocultos con la profundidad, que diluye la contribución de cada capa en modelos con arquitecturas estándar.

El repositorio, publicado por tomyuanyucheng, incluye reproducciones de AttnRes, la variante escalable Block AttnRes y la variante Sparse+Sink que recupera la mayor parte de la ganancia con un coste O(k). Cada carpeta contiene un archivo `latest.pt` con el estado del modelo, del optimizador, el paso de entrenamiento, el tamaño del mundo y la configuración, diseñado para cargarse con el paquete `attnres` del repositorio GitHub asociado. No se trata de un modelo de uso directo, sino de material de investigación para reproducir y analizar la arquitectura propuesta.
