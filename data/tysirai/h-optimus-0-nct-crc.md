# tysirai/H-optimus-0-NCT-CRC

## Resumen

H-optimus-0-NCT-CRC es un modelo de clasificación multiclase de imágenes histopatológicas publicado por TysirAI. No es un modelo fundacional nuevo, sino un clasificador de cabecera lineal (regresión logística) montado sobre el encoder congelado bioptimus/H-optimus-0, un transformer de visión preentrenado por Bioptimus en 2024 con diapositivas histológicas no divulgadas. El modelo se distribuye como un grafo "hosted" de la librería `tysirai` que carga los pesos del encoder desde el repositorio original de Bioptimus en el commit `c0891d98` y solo aloja localmente la cabecera de clasificación.

La tarea concreta es clasificar parches de tejido de cáncer colorrectal en las nueve clases del conjunto NCT-CRC-HE. La cabecera se entrenó con 100.000 parches de NCT-CRC-HE-100K usando regresión logística con estandarización de características (C = 0,1, seleccionado por balanced accuracy sobre un 10 % de holdout) y se evaluó en CRC-VAL-HE-7K con balanced accuracy 0,950, accuracy 0,961 y macro F1 0,948. Es relevante como ejemplo de reutilización de encoders histológicos congelados para tareas de clasificación tisular con muy poco coste de entrenamiento, aunque su uso está restringido a investigación y no a diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de visión transformer (bioptimus/H-optimus-0) congelado + cabecera de regresión logística multiclase |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y el tamaño del repo es 0.0 GB porque los pesos del encoder no se alojan aquí) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de clasificación de imágenes, sin entrada de texto) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors para la cabecera; el encoder se carga como `pytorch_model.bin` desde bioptimus/H-optimus-0 en el commit `c0891d98f28e4c6554bae192a6ddd71751e0c03b` con verificación SHA-256 |

## Arquitectura y entrenamiento

El modelo es un pipeline de dos etapas. La primera es el encoder `bioptimus/H-optimus-0` (ViT preentrenado por Bioptimus en 2024 sobre diapositivas histológicas cuyo dataset no se ha divulgado), que se mantiene congelado y se carga dinámicamente desde su repositorio original en Hugging Face, que está restringido (gated). La segunda etapa es una cabecera lineal de regresión logística de scikit-learn sobre características estandarizadas, con la estandarización plegada dentro de la cabecera, regularización C = 0,1 y entrenamiento sobre los 100.000 parches de NCT-CRC-HE-100K. El valor de C se eligió maximizando balanced accuracy en un 10 % de holdout del conjunto de entrenamiento. No hay fine-tuning del encoder ni datos de RLHF/DPO, al tratarse de una tarea supervisada de clasificación.

La innovación técnica es de ingeniería de reutilización más que de arquitectura: el grafo de TysirAI referencia los pesos externos por commit y verifica su SHA-256, de modo que el repositorio solo contiene la cabecera (de ahí el tamaño de 0.0 GB) y la reproducibilidad depende del commit fijado del encoder. La receta de entrenamiento está documentada como `probe/1` en `src/tysirai/packs/histo/recipes/hoptimus0-crc-v1.yaml`.

## Capacidades

- Clasificación multiclase de parches histológicos en las nueve clases de tejido de NCT-CRC-HE.
- Entrada de tipo imagen (`images`) y salidas `cls:logits` (Tensor B×C), `cls:probs` (opcional) y `cls:label` (opcional, int64).
- Inferencia por lotes (dimensión B en las salidas).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión generalista, audio ni otras modalidades fuera de la clasificación de imagen histológica.
- Tolerancias de fidelidad declaradas: atol 0,05 en `cls:logits` y atol 0,01 en `cls:probs`.

## Casos de uso

- Clasificación de parches tisulares en pipelines de investigación oncológica: el modelo recibe parches de imagen y devuelve logits, probabilidades y etiqueta para las nueve clases de NCT-CRC-HE, lo que permite etiquetar automáticamente miles de parches en estudios de patología computacional.
- Análisis de diapositivas completas por mosaico: al procesar una WSI dividida en parches, las salidas `cls:probs` por parche permiten construir mapas de tejido y cuantificar la proporción de cada clase en la muestra.
- Control de calidad de datasets histológicos: usar `cls:label` para detectar parches mal etiquetados o fuera de distribución antes de entrenar otros modelos.
- Evaluación comparativa de encoders: al ser una sonda lineal estándar sobre H-optimus-0 con métricas publicadas en CRC-VAL-HE-7K (balanced accuracy 0,950), sirve como línea base reproducible frente a otros encoders histológicos.
- Prototipado de modelos de clasificación tisular: la cabecera logística congelada ofrece un punto de partida barato (sin reentrenar el encoder) para validar hipótesis antes de invertir en fine-tuning.
- Extracción de características para tareas derivadas: las características del encoder congelado pueden reutilizarse en clasificadores posteriores, y esta sonda sirve para verificar que la carga de pesos y el preprocesado son correctos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Balanced accuracy | 0,950 (IC 95 %: 0,944 a 0,956) | CRC-VAL-HE-7K |
| Accuracy | 0,961 | CRC-VAL-HE-7K |
| Macro F1 | 0,948 | CRC-VAL-HE-7K |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del encoder no se especifica en la información proporcionada y el recuento de parámetros del repo no está verificado; no debe inferirse a partir del tamaño del repositorio (0.0 GB), que solo contiene la cabecera.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la única vía documentada es la librería `tysirai` (`tysirai.load("hf://tysirai/H-optimus-0-NCT-CRC@v1")`), que descarga el encoder desde bioptimus/H-optimus-0. No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito operativo: es necesario aceptar los términos del repositorio gated bioptimus/H-optimus-0 en Hugging Face y configurar un token de Hugging Face para que el grafo pueda cargar `pytorch_model.bin` en el commit `c0891d98`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, la alternativa natural es usar directamente el encoder bioptimus/H-optimus-0 con una cabecera propia, o el propio encoder sin cabecera para extracción de características; sin embargo, no hay cifras publicadas de esos enfoques en la información disponible para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Uso exclusivo en investigación: la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse en diagnóstico clínico ni en decisiones médicas.
- Sesgos conocidos: no disponibles; el dataset de preentrenamiento del encoder no se ha divulgado y NCT-CRC-HE-100K es un conjunto concreto de parches, por lo que la generalización a otras fuentes, tinciones o escáneres no está caracterizada.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en parches fuera de distribución; las métricas reportadas (balanced accuracy 0,950) implican aproximadamente un 5 % de error balanceado en CRC-VAL-HE-7K.
- Limitaciones de contexto e idioma: el modelo solo acepta imágenes; no procesa texto ni tiene soporte multilingüe.
- Restricciones de licencia: código y pesos Apache-2.0 y datos de entrenamiento CC-BY-4.0, pero el encoder externo bioptimus/H-optimus-0 está en un repositorio gated cuyos términos deben aceptarse; el uso comercial del encoder queda sujeto a esos términos.
- Caveat de producción: el repositorio no contiene los pesos del encoder (tamaño 0.0 GB) y depende de la disponibilidad del commit `c0891d98` en bioptimus/H-optimus-0 y de la verificación SHA-256; cualquier cambio en ese repositorio o en el acceso gated rompe la carga.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin pipeline declarado, lo que indica que no hay validación comunitaria ni soporte documentado fuera de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/H-optimus-0-NCT-CRC
- Encoder base (gated): https://huggingface.co/bioptimus/H-optimus-0
- Pesos del encoder (commit fijado): https://huggingface.co/bioptimus/H-optimus-0/resolve/c0891d98f28e4c6554bae192a6ddd71751e0c03b/pytorch_model.bin
- Código original de H-optimus-0: https://github.com/bioptimus/releases/tree/main/models/h-optimus/v0
- Referencia citada: Saillard et al., H-optimus-0, Bioptimus, 2024 (software; sin paper)
