# Robbyant-Research/Ego2Dex-Articulation-VAE

## Resumen

Ego2Dex-Articulation-VAE es un codificador-decodificador variacional (VAE) para robótica que proyecta una pose de mano humana o robótica en un espacio latente compartido de articulación de 32 dimensiones, utilizado por la política Ego2Dex. Lo desarrolla Robbyant-Research y se publica en Hugging Face con licencia Apache 2.0. El checkpoint incluye cinco pares codificador-decodificador específicos de mano implementados como encoders y decoders Transformer que comparten dicho espacio latente.

El modelo resuelve el problema de la retargeting y la representación unificada de articulaciones de mano: permite codificar poses de mano humana (en orden de keypoints MANO) y poses articulares de robots como Allegro, Shadow, Wuji, Sharpa y DexJoCo en el mismo espacio latente, y decodificar de vuelta a los ángulos articulares en radianes de cualquier robot. Esto lo hace relevante para pipelines de learning from human video o teleoperación, donde la política necesita trabajar con un latente común independiente de la morfología de la mano.

El checkpoint es muy pequeño: los metadatos del Hub indican 898,895 parámetros en el conjunto de pesos, con formato safetensors y librería PyTorch. No se dispone de longitud de contexto ni de idiomas soportados en la información disponible, ya que no es un modelo de lenguaje sino un códec de poses.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE con encoders y decoders Transformer específicos por mano (5 pares) sobre espacio latente compartido |
| Parametros totales | 898.895 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es modelo de lenguaje; entrada de poses con dimensiones iniciales arbitrarias) |
| Tipos de cuantizacion | No disponible (la model card recomienda cargar en FP32 y mantener FP32 si la política corre en precisión reducida) |
| Idiomas soportados | No disponible (no es modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo es un VAE que mapea una pose de mano (humana o robótica) a un espacio latente de 32 dimensiones compartido por cinco encoders y decoders Transformer específicos de mano. Cada mano tiene su propio par codificador-decodificador, pero todos comparten el mismo espacio de 32 dimensiones. La política Ego2Dex utiliza la media a posteriori del encoder congelado. Cada llamada admite una sola pose o un lote de poses con dimensiones iniciales arbitrarias.

Los datos de entrenamiento de pose humana incluyen EgoDex (repositorio de Apple AIML Research) y un corpus adicional no público descrito en el artículo de Ego2Dex. No se dispone del número de tokens, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO, ya que no es una pieza frene a un modelo generativo de texto. No se han documentado innovaciones técnicas destacables adicionales más allá del espacio latente compartido, la normalización interna de ángulos (escala a intervalo de entrenamiento) y la aplicación interna de escala de 0,1 m para codificar poses humanas.

## Capacidades

- Codificación de poses de mano humana en formato de keypoints MANO `(..., 21, 3)` en metros, con origen en la muñeca y marco local de la muñeca.
- Codificación de ángulos articulares de robots: Allegro (16 articulaciones), Shadow (22 articulaciones de dedos, sin muñeca), Wuji (20 articulaciones) y Sharpa (22 articulaciones).
- Decodificación de un latente de 32 dimensiones a ángulos articulares en radianes de cualquiera de las cinco manos.
- Soporte de entrada por lotes con dimensiones iniciales arbitrarias.
- Adaptadores de convención de entrada (`input_adapters`) para Bench2Dex, DexJoCo y BiDex-100, que aplican reordenación de articulaciones, cambios de signo y desplazamientos en radianes.
- Calibración de retargeting offline (`retarget_calibration`) para alinear puntos humanos en coordenadas locales de muñeca con el marco de cada robot mediante `point @ rotation.T + translation_m`.
- Salida de un vector latente de 32 dimensiones sin estandarizar por mano y paso temporal, quedando la aplicación de estadísticas del dominio a cargo de la política.
- No dispone de tool calling, agentes, capacidades multilingües ni visión, al no ser un modelo de lenguaje.

## Casos de uso

- Retargeting de vídeo humano a robot: a partir de keypoints MANO de una mano humana detectados en vídeo, se codifican en el latente de 32 dimensiones y se decodifican a ángulos articulares de Allegro, Shadow, Wuji o Sharpa para ejecutar la misma pose en un robot. Es adecuado porque la codificación aplica internamente la escala de 0,1 m y el marco local de muñeca.
- Teleoperación entre morfologías: un operador con guante o seguimiento de mano humana genera poses codificadas en el espacio latente común y se decodifican a la morfología específica de la mano del robot, sin tener que rediseñar la política para cada robot.
- Integración en la política Ego2Dex: la política usa la media a posteriori del encoder congelado como representación de la pose de mano, con 32 dimensiones, y decodifica el latente a comandos articulares para el robot objetivo. Es adecuado porque el latente es común a todas las manos.
- Conversión entre convenciones de benchmarks: al reutilizar los `input_adapters` de Bench2Dex, DexJoCo o BiDex-100 se transforman poses nativas a la pose canónica antes de codificar, y se aplica la transformación inversa para decodificar a comandos nativos, facilitando la evaluación consistente entre benchmarks.
- Evaluación offline de políticas: el VAE permite decodificar latentes producidos por una política a poses articulares en radianes (por ejemplo, 16 para Allegro, 20 para Wuji) para comparar directamente con los comandos reales del robot.
- Alineación de puntos humanos con robots: mediante `retarget_calibration`, se aplica una rotación y traslación fijas por robot para alinear puntos en coordenadas locales de muñeca antes de codificar, útil en pipelines de aprendizaje a partir de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, por debajo de 1 GB en FP32 (898.895 parámetros, aproximadamente 3,6 MB solo en pesos FP32; el resto es overhead de activaciones por lotes pequeños).
- GPU recomendadas: no disponible. Dado el tamaño, cualquier GPU con soporte PyTorch es suficiente; no se especifican modelos concretos.
- Cabe en cualquier GPU de consumo (y en CPU), aunque la model card recomienda mantener FP32 para el códec aunque la política corra en precisión reducida.
- Opciones de despliegue: biblioteca PyTorch y safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El tamaño del checkpoint sugiere latencias muy bajas por lote, pero no se han publicado cifras.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se incluyen modelos comparables de la misma categoría (VAEs de articulación de mano para robótica).

## Limitaciones y advertencias

- El modelo no es un modelo de lenguaje: no debe evaluarse en benchmarks de texto, razonamiento, código o multilingüismo, ya que no dispone de esas capacidades.
- Los datos de entrenamiento de pose humana incluyen un corpus no público descrito en el artículo de Ego2Dex, lo que limita la reproducibilidad completa del entrenamiento.
- La codificación de pose humana exige preparar la entrada con precisión: restar la posición de la muñeca, expresar los puntos en el marco de la muñeca, mantener el orden de keypoints MANO de `config.json`, preservar la forma y escala de la mano original, reflejar la coordenada x una vez para manos izquierdas nativas y proporcionar la entrada en metros (la escala de 0,1 m se aplica internamente).
- La entrada y salida de robot son ángulos articulares canónicos de mano derecha en radianes según `config.json`; hay que suministrar objetivos dentro de los límites listados y aplicar los adaptadores de benchmark correspondientes (reordenación y cambios de signo) para DexJoCo y BiDex-100.
- El códec emite un vector latente de 32 dimensiones sin estandarizar por mano y paso temporal: la política debe aplicar las estadísticas del dominio y revertirlas antes de decodificar; omitir este paso produce comandos incorrectos.
- Debe cargarse en FP32 y mantenerse en FP32 aunque la política opere en precisión reducida.
- El perfil de Shadow excluye las articulaciones de la muñeca, lo que hay que tener en cuenta al interpolar o comparar con robots que sí las incluyen.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales documentadas, pero el corpus no público de Ego2Dex y el repositorio ml-egodex tienen sus propias condiciones de licencia que deben revisarse por separado.
- El repositorio tiene 2 descargas y 0 likes en el momento de la consulta y fue creado el 25 de diciembre de 2026, por lo que la validación externa de la comunidad es todavía inexistente.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo relevante es de poses fuera de los límites articulares si no se aplican las reglas de saturación y validez del adaptador de cada benchmark.

## Enlaces

- Hugging Face: https://huggingface.co/Robbyant-Research/Ego2Dex-Articulation-VAE
- Repositorio EgoDex (Apple AIML Research): https://github.com/apple-aiml-research/ml-egodex#license
- Artículo de Ego2Dex: no disponible (referenciado en la model card sin enlace)
- Repositorios de código de la política Ego2Dex: no disponibles en la información proporcionada
