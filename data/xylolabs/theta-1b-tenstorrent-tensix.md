# Xylolabs/theta-1b-Tenstorrent-Tensix

## Resumen

Xylolabs/theta-1b-Tenstorrent-Tensix es una exportación cuantizada en formatos nativos de Tenstorrent Tensix (`bfloat8_b` y `bfloat4_b`, empaquetados en bloques de tiles) del modelo weightspacelabs/theta-1b, un autoencoder transformer de espacio de pesos de 1.000 millones de parámetros. No es un modelo de lenguaje: codifica los propios pesos de redes neuronales en un espacio latente compacto y diferenciable, y los decodifica de vuelta en redes funcionales. La variante aquí presentada cubre las 128 matrices lineales del transformer (encoder y decoder); AdaLN, proyecciones de E/S, capas del sampler y la tabla LAPE (`preprocessing/lape.safetensors`) permanecen sin cuantizar.

El interés de esta ficha radica en dos ejes. Por un lado, el modelo base theta-1b se entrenó sobre 50.000 modelos de pesos abiertos curados de más de 3,2 millones de modelos de Hugging Face, lo que lo convierte en una herramienta poco común para comparar, reconstruir y optimizar redes neuronales completas en espacio latente. Por otro lado, la exportación de Xylolabs demuestra un flujo de cuantización específico para aceleradores Tensix (Wormhole/Blackhole) con verificación de paridad de pesos medida en CPU: PCC mínimo de 0,999932 en bfp8 y 0,988767 en bfp4.

El modelo se publica bajo licencia MIT, con un repositorio de 3,5 GB que contiene las dos variantes empaquetadas (`bfp8-packed/` de 1,11 GB y `bfp4-packed/` de 0,66 GB), más la tabla LAPE compartida. Es relevante ahora porque permite desplegar un modelo de espacio de pesos en hardware Tenstorrent sin pasar por una conversión manual desde el checkpoint BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoencoder de espacio de pesos (encoder y decoder, 128 matrices lineales) |
| Parametros totales | 1B (modelo base theta-1b) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat8_b` (bfp8, aproximadamente 8 bits en bloque) y `bfloat4_b` (bfp4, aproximadamente 4,5 bits en bloque), empaquetados en tiles Tensix |
| Idiomas soportados | No disponible (el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp8-packed/`, `bfp4-packed/`); el paquete `tensix-bfp-gptq` permite verificar y desempaquetar a BF16 |
| Modelo base | weightspacelabs/theta-1b (revisión `6b6fbed7fe42`) |
| Tamano del repo | 3,5 GB |
| Descargas / likes | 48 descargas, 0 likes (a fecha de actualización 2026-12-24) |
| Pipeline declarado | No disponible |

## Arquitectura y entrenamiento

Theta-1B es un transformer de 1.000 millones de parámetros que funciona como autoencoder sobre pesos de redes neuronales: un encoder mapea las matrices de pesos de una red a un vector latente compacto, y un decoder reconstruye las matrices a partir de ese latente. El entrenamiento del modelo base se realizó sobre 50.000 modelos de pesos abiertos seleccionados de un corpus de más de 3,2 millones de modelos de Hugging Face. No se han publicado en la información disponible detalles sobre el número de tokens (en este caso, de pesos), la composición exacta del dataset, ni si hubo etapas de RLHF o DPO, que en cualquier caso resultarían atípicas para un modelo que no opera sobre texto.

La exportación de Xylolabs no modifica el entrenamiento: cuantiza las 128 matrices lineales del transformer (encoder y decoder) en formats de bloque Tensix mediante la herramienta `tensix-bfp-gptq`, dejando intactos AdaLN, proyecciones de E/S, capas del sampler y la tabla LAPE en `preprocessing/lape.safetensors`. La precisión reportada frente al checkpoint upstream, medida en CPU con PyTorch 2.15.0 sobre las 128 matrices, es de PCC mínimo 0,999932 y PCC medio 0,999972 con error L2 relativo medio de 0,00741 en `bfp8-packed/`, y de PCC mínimo 0,988767 y PCC medio 0,993502 con error L2 relativo medio de 0,11337 en `bfp4-packed/`. No se describe decodificación especulativa ni atención lineal; el flujo de trabajo recomendado es descargar el paquete, verificar y desempaquetar a BF16 con el módulo `tensix_bfp.packed`.

## Capacidades

- Codificación de modelos completos: transforma las matrices de pesos de una red neuronal en un latente compacto y diferenciable.
- Decodificación y reconstrucción: regenera redes funcionales a partir de latentes, con precisión de reconstrucción que depende del tamaño del checkpoint de Theta y de la red de origen.
- Optimización en espacio latente: permite refinar latentes durante un número reducido de pasos para mejorar la precisión de la red reconstruida.
- Comparación y agrupamiento de modelos: redes relacionadas aparecen cercanas en el espacio latente, lo que habilita búsqueda y análisis de similitud entre modelos.
- Soporte de cuantización nativa Tensix: pesos empaquetados en `bfloat8_b` y `bfloat4_b` listos para ejecución en aceleradores Tenstorrent.
- No proporciona generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües ni modo de pensamiento: esas etiquetas no aplican a un modelo de espacio de pesos.

## Casos de uso

- Compresión de checkpoints para despliegue en hardware Tenstorrent: codificar los pesos de una red en el latente de Theta-1B, mantener solo el latente y el decoder, y reconstruir la red en formato `bfp8` o `bfp4` para ejecutarla en Wormhole o Blackhole con menor huella de memoria (el repositorio `bfp8-packed/` ocupa 1,11 GB frente a aproximadamente 2 GB de un BF16 de 1B).
- Análisis y agrupamiento de zoos de modelos: almacenar latentes de cientos de redes y calcular distancias entre ellos para detectar modelos duplicados, derivados por fine-tuning o familias relacionadas, lo que es útil en catálogos y plataformas de modelos.
- Inicialización y ajuste fino rápido de redes: usar el latente decodificado como punto de partida y refinar 10 pasos en espacio latente; en los datos publicados, ResNet-50 sobre ImageNet pasa de 35,8% a 52,7% de top-1 con Theta-1B, y de 45,8% a 54,1% en ResNet-18 ImageNet.
- Optimización de hiperparámetros de arquitectura: evaluar variantes de una red en espacio latente sin entrenar cada una desde cero, comparando latentes y reconstruyendo solo las candidatas prometedoras.
- Investigación en meta-aprendizaje y representaciones de redes: estudiar cómo se organiza el espacio de pesos aprendido por un autoencoder entrenado sobre 50.000 modelos, incluyendo análisis de linealidad y disentanglement del latente.
- Desempaquetado y reutilización de pesos cuantizados en pipelines de PyTorch: usar `tensix_bfp.packed unpack` para recuperar BF16 y continuar el desarrollo en GPU o CPU, aprovechando la cuantización como paso intermedio de almacenamiento y transporte.
- Validación de cuantización de hardware: servir como referencia reproducible para comparar `bfp8` frente a `bfp4` en aceleradores Tensix midiendo el impacto del PCC y del error L2 en la precisión final de la red reconstruida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para la variante cuantizada. La model card sí reporta métricas de paridad de pesos frente al checkpoint upstream, que se reproducen a continuación por ser los únicos datos numéricos disponibles.

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo de pesos | PCC medio de pesos | Error L2 relativo medio |
|---|---:|---:|---:|---:|---:|
| Xylolabs `bfp8-packed/` | 1,11 GB | 128 | 0,999932 | 0,999972 | 0,00741 |
| Xylolabs `bfp4-packed/` | 0,66 GB | 128 | 0,988767 | 0,993502 | 0,11337 |

Para contexto del modelo base theta-1b (no de esta exportación), la model card upstream reporta precisión top-1 media de 6 redes decodificadas antes y después de 10 pasos de refinamiento latente: 47,7% y 55,1% con Theta-1B, frente a 37,9% y 44,6% con Theta-200M y 55,0% y 65,3% con Theta-3B (originales: 77,7%). En un caso concreto, ResNet-18 sobre CIFAR-10 no visto pasa de 82,0% a 82,7% con Theta-1B, y ResNet-50 sobre ImageNet de 35,8% a 52,7%.

## Requisitos de hardware

- VRAM aproximada para inferencia: el paquete `bfp8-packed/` ocupa 1,11 GB y `bfp4-packed/` 0,66 GB en disco; al desempaquetar a BF16 el modelo de 1B requiere alrededor de 2 GB de pesos más activaciones y capas no cuantizadas (AdaLN, proyecciones, sampler, tabla LAPE).
- GPU recomendadas: no hay requisitos específicos publicados; para la ejecución en Tensix se orienta a aceleradores Tenstorrent Wormhole y Blackhole. Para el flujo de desempaquetado en CPU se ha verificado con PyTorch 2.15.0.
- Cabe en GPU de consumo: sí, un modelo de 1B en BF16 cabe en tarjetas con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 3090, RTX 4090), y la variante `bfp4` reduciría aún más la huella si el runtime lo soporta.
- Opciones de despliegue: `tensix-bfp-gptq` (comandos `verify` y `unpack`) para inspeccionar y desempaquetar los paquetes Tensix; PyTorch 2.15.0 o superior para ejecutar el modelo base tras el desempaquetado. No se ha documentado soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

El único punto de comparación publicado en la información disponible es el propio modelo base y sus hermanos de familia.

| Modelo | Parametros | Reconstruccion top-1 media | Tras 10 pasos de refinamiento | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| theta-1b-Tenstorrent-Tensix (bfp8) | 1B | No se reporta precisión de tarea; PCC de 0,999932 frente al base | No disponible | MIT | Hugging Face |
| theta-1b-Tenstorrent-Tensix (bfp4) | 1B | No se reporta precisión de tarea; PCC de 0,988767 frente al base | No disponible | MIT | Hugging Face |
| weightspacelabs/theta-1b (base, BF16) | 1B | 47,7% | 55,1% | MIT | Hugging Face |
| weightspacelabs/theta-200M | 200M | 37,9% | 44,6% | No disponible | Hugging Face |
| weightspacelabs/theta-3B | 3B | 55,0% | 65,3% | No disponible | Hugging Face |

No se identifican otros autoencoders de espacio de pesos de referencia con los que compararlo en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no procesa prompts y no debe evaluarse con benchmarks estándar de LMs como MMLU o HumanEval.
- Precisión de reconstrucción limitada: en los datos del modelo base, la media de precisión top-1 tras reconstrucción con Theta-1B es del 47,7% frente al 77,7% de las redes originales; para redes grandes como ViT-S sobre ImageNet, la reconstrucción es prácticamente nula (0,3%), lo que señala un sesgo hacia arquitecturas mejor representadas en el corpus de entrenamiento.
- La cuantización `bfp4` degrada significativamente la paridad de pesos (PCC mínimo 0,988767 y error L2 relativo medio de 0,11337 frente a 0,00741 de `bfp8`); conviene validar el impacto en la precisión de la red reconstruida antes de usar `bfp4` en producción.
- Las 128 matrices cuantizadas son un subconjunto del modelo: AdaLN, proyecciones de E/S, capas del sampler y la tabla LAPE permanecen en BF16, por lo que el paquete completo necesita el directorio `preprocessing/` además de las carpetas `bfp*-packed/`.
- La licencia MIT iguala la del modelo base y no impone restricciones adicionales, pero el uso comercial o de investigación debe seguir verificar las licencias de los modelos cuyos pesos se codifiquen o reconstruyan, ajenas a esta ficha.
- El proyecto es una iniciativa comunitaria independiente y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Wormhole y Blackhole pertenecen a dicha compañía.
- No se han publicado benchmarks de rendimiento ni precisión end-to-end sobre la versión cuantizada ejecutándose en silicio Tensix; las métricas disponibles son de paridad de pesos en CPU.
- Riesgo de alucinación: no aplica en el sentido convencional al no ser un modelo generativo de texto, pero la reconstrucción puede producir redes cuya funcionalidad difiere notablemente de la original.

## Enlaces

- [Hugging Face: Xylolabs/theta-1b-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/theta-1b-Tenstorrent-Tensix)
- [Hugging Face: weightspacelabs/theta-1b (modelo base)](https://huggingface.co/weightspacelabs/theta-1b/tree/6b6fbed7fe42b1e3a42753a626fa50c0ac743543)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Blog de Theta de WeightSpace Labs](https://weightspacelabs.ai/theta/?utm_source=huggingface&utm_medium=readme&utm_campaign=theta-release)
- [Paper de Theta (arXiv:2612.25075)](https://arxiv.org/abs/2612.25075)
- [Repositorio de código de Theta](https://github.com/weightspacelabs/theta)
- [Notebook quickstart de Theta](https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb)
- [Referencias adicionales citadas en el repo: arXiv:2406.09997, arXiv:2603.23408, arXiv:2510.02096, arXiv:2607.03551, arXiv:2409.04434, arXiv:2303.04143, arXiv:2603.10090](https://arxiv.org/)
