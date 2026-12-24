# zlxFTH/evolution-infer

## Resumen

`evolution-infer` es un repositorio de investigación publicado por el usuario zlxFTH en Hugging Face (licencia MIT) que agrupa un conjunto de checkpoints orientados a la aceleración de inferencia mediante decodificación especulativa y localizadores de copia. No se trata de un modelo generativo completo, sino de un toolkit de componentes auxiliares: localizadores de posición (`CopyLocator`), un borrador no autorregresivo (`DSpark`) y un enrutador dinámico (`Mix`).

El componente principal es `dspark_chat_ft.pt`, un drafter no autorregresivo de aproximadamente 560,1 millones de parámetros (2,14 GB) afinado para chat, acompañado de dos localizadores de unos 25-27 millones de parámetros cada uno que identifican posiciones de inicio y fin en el proceso de verificación y copia. El repositorio ocupa 5,4 GB en total e incluye checkpoints base, variantes con RL y alternativas.

Su relevancia radica en que propone un esquema híbrido de inferencia (combinando localizadores, drafter no autorregresivo y enrutado dinámico) para reducir el coste de verificación y evitar paradas tempranas o desbordamientos en la generación. La información pública disponible es escasa: no hay pipeline declarado, no se especifican idiomas ni se han publicado benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (componentes: `CopyLocator` supervisado/RL, `DSpark` drafter no autorregresivo, enrutador `JointSurvSetTF`) |
| Parametros totales | No disponible como modelo único; por componente: ~560,1 M (`dspark_chat_ft`), ~26,8 M (`l_locator_rl`), ~25,0 M (`r_locator_ft_v2`), ~69 k (`mix_router_joint5_mix_12d`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch) |

## Arquitectura y entrenamiento

El repositorio se organiza en cinco checkpoints recomendados y seis checkpoints base o alternativos. Los localizadores `CopyLocator` de inicio (`l_locator_rl.pt`, ~26,8 M) y de fin (`r_locator_ft_v2.pt`, ~25,0 M) se especializan en detectar posiciones de copia y riesgos de parada; el de fin incorpora en la versión v2 mecanismos anti-parada-temprana y freno de desbordamiento (*overrun brake*). El localizador de inicio fue afinado con RL consciente del hardware, optimizando el coste de verificación y deshacer (*undo*).

`DSpark` es un borrador no autorregresivo de ~560,1 M afinado para chat (`chat_extra`). El enrutador `Mix` (`JointSurvSetTF`, ~69 k parámetros) selecciona dinámicamente entre modos de ejecución. También se incluye `copygen.pt` (~200 MB) como reproducción de la línea base `CopyGen` sin cabeza de calibración. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO, más allá de las menciones a RL en algunos checkpoints.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa con drafter no autorregresivo (`DSpark`).
- Localización de posiciones de inicio y fin para verificación y copia (`CopyLocator`).
- Enrutado dinámico entre modos de ejecución (`mix`, `copy_locator`, `dspark`, `copy_locator+dspark`, `copygen`).
- Mecanismos anti-parada-temprana y freno de desbordamiento en el localizador de fin.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni multilingüismo del propio repositorio.

## Casos de uso

- Investigación en decodificación especulativa: usar `dspark_chat_ft.pt` junto con los localizadores para evaluar ganancias de velocidad frente a decodificación autorregresiva clásica en modelos de chat.
- Optimización de pipelines de verificación: integrar `l_locator_rl.pt` y `r_locator_ft_v2.pt` para reducir el coste de verificación de tokens candidatos en entornos con hardware limitado.
- Experimentación con enrutado dinámico: emplear `mix_router_joint5_mix_12d.pt` para seleccionar automáticamente el modo de inferencia según la carga o el tipo de petición.
- Reproducción de líneas base: utilizar `copygen.pt` como referencia sin cabeza de calibración en estudios comparativos de métodos de copia.
- Ablación de políticas de RL: comparar `l_locator.pt`, `l_locator_rl_u016_ep1.pt` y `l_locator_rl.pt` para medir el efecto del coste de deshacer en la calidad de la localización.
- Desarrollo de frenos de generación: aprovechar las variantes v1 y v2 de `r_locator_ft` para estudiar estrategias anti-parada-temprana en tareas de generación larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint mayor (`dspark_chat_ft.pt`) ocupa 2,14 GB en disco en precisión original, por lo que la inferencia requerirá al menos esa huella más overhead.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por tamaño, el drafter de ~560 M podría caber en GPUs de consumo, pero no se confirma.
- Opciones de despliegue: no disponible (solo se indica la colocación de ficheros `.pt` en `checkpoints/`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no declara categoría de modelo generativo ni alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- La información pública es muy escasa: no se especifican idiomas, contexto, cuantizaciones ni benchmarks.
- No es un modelo de propósito general; es un conjunto de componentes de investigación para aceleración de inferencia.
- El repositorio tiene 0 descargas y 3 likes, lo que sugiere un proyecto incipiente sin validación externa.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible.
- La licencia MIT permite uso comercial, pero la ausencia de documentación técnica limita su uso en producción sin validación propia.
- Los checkpoints están en formato `.pt`, lo que exige cargarlos con PyTorch y no son directamente compatibles con GGUF, vLLM o llama.cpp sin conversión.

## Enlaces

- Hugging Face: https://huggingface.co/zlxFTH/evolution-infer
- Repositorio GitHub: https://github.com/zlxFTH/evolution-infer/
- Dataset: https://huggingface.co/datasets/zlxFTH/evolution-infer
