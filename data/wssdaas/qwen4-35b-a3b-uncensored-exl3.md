# wssdaas/Qwen4-35B-A3B-Uncensored-EXL3

## Resumen

`wssdaas/Qwen4-35B-A3B-Uncensored-EXL3` es una ficha de modelo publicada en Hugging Face por el usuario `wssdaas`. Por el identificador se deduce que se trata de una variante afinada o modificada de la familia Qwen, con una arquitectura de mezcla de expertos (MoE) de aproximadamente 35 000 millones de parametros totales y unos 3000 millones de parametros activos por token, y con pesos cuantizados en formato EXL3 (ExLlamaV3). El sufijo "Uncensored" indica que el autor ha eliminado o reducido los filtros de rechazo del modelo base.

La model card disponible es practicamente vacia: solo contiene la declaracion de licencia `apache-2.0`, sin descripcion tecnica, sin datos de entrenamiento, sin benchmarks y sin instrucciones de uso. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y las fechas de creacion y actualizacion son identicas (20 de diciembre de 2026), lo que sugiere una publicacion reciente y sin validacion por parte de la comunidad.

Su relevancia es limitada y debe evaluarse con cautela: el interes reside en que propone una version sin censura de un modelo MoE de tamano medio optimizada para inferencia en GPU con EXL3, pero la ausencia total de documentacion impide verificar calidad, seguridad ni procedencia de los datos de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, inferida del identificador "A3B" |
| Parametros totales | ~35 000 millones (inferido del identificador "35B") |
| Parametros activos | ~3000 millones (inferido del identificador "A3B") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), segun el identificador del repositorio |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (formato de cuantizacion de ExLlamaV3); no se confirma la presencia de safetensors sin cuantizar |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna. Por la nomenclatura del repositorio se infiere una arquitectura de mezcla de expertos con decodificacion dispersa: de los aproximadamente 35 000 millones de parametros totales, solo unos 3000 millones se activarian por token, lo que reduce el coste computacional por paso respecto a un modelo denso del mismo tamano. Esta estructura es caracteristica de las familias Qwen MoE, aunque no hay confirmacion en la model card.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de ajuste supervisado, RLHF o DPO, ni sobre el procedimiento concreto de "uncensoring" aplicado. El sufijo EXL3 indica que los pesos se han convertido al formato de cuantizacion de ExLlamaV3, que emplea cuantizacion de precision mixta (habitualmente 3-4 bits por peso con escalas por grupo) para reducir la huella de memoria en GPU. No se documenta el nivel de bits exacto ni el metodo de calibracion utilizado.

## Capacidades

- Generacion de texto autoregresiva, inferida de la naturaleza del modelo base; no documentada en la model card.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponible.
- Comportamiento sin filtros de rechazo: inferido del sufijo "Uncensored", sin especificacion del alcance ni del metodo de ajuste.

## Casos de uso

- Evaluacion de inferencia cuantizada en GPU: el formato EXL3 permite cargar un modelo MoE de ~35B en GPU con menos VRAM que en precision completa, por lo que es util para medir throughput y latencia con ExLlamaV3 en tarjetas de 24-48 GB.
- Experimentacion en investigacion sobre alineacion y seguridad: una variante sin censura sirve para estudiar como se comporta un modelo cuando se retiran los filtros de rechazo, comparando tasas de respuesta y sesgos frente al modelo base.
- Generacion de texto creativo sin restricciones tematicas: el modelo puede emplearse en entornos controlados de escritura de ficcion o guiones donde se quiere evitar rechazos por contenido sensible.
- Pruebas de robustez y red teaming: permite construir conjuntos de prompts adversarios para evaluar filtros de seguridad de otros sistemas.
- Prototipado de asistentes locales con requisitos de privacidad: al ser un modelo MoE con pocos parametros activos y cuantizado, puede ejecutarse en estaciones de trabajo locales sin enviar datos a la nube.
- Benchmark de cuantizacion: comparar la degradacion de calidad de EXL3 frente a pesos en BF16 o GGUF en tareas de generacion y razonamiento (requiere disponer del modelo base no cuantizado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de ~35B cuantizado a 3-4 bits por peso ocupa aproximadamente 15-20 GB de pesos, mas la cache KV y el overhead del runtime; la cifra exacta depende del nivel de bits EXL3 y del contexto.
- GPU recomendadas: no disponibles en la documentacion. Para el formato EXL3, ExLlamaV3 requiere GPU NVIDIA con soporte de CUDA; tarjetas de 24 GB (RTX 4090, RTX 3090) podrian alojar el modelo con contexto moderado, y tarjetas de 48-80 GB (A6000, A100, H100) permitirian contextos mas largos.
- Compatibilidad con GPU de consumo: probable en RTX 3090/4090 si el nivel de cuantizacion es de 3-4 bits, pero no confirmada.
- Opciones de despliegue: ExLlamaV3 (formato nativo EXL3); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wssdaas/Qwen4-35B-A3B-Uncensored-EXL3 | ~35B totales / ~3B activos (inferido) | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Model card vacia, sin benchmarks |
| Modelo base Qwen de la familia MoE (referencia) | ~35B totales / ~3B activos (inferido) | No disponible | Apache 2.0 | Hugging Face | No se ha identificado el modelo base exacto en la informacion disponible |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados para comparar |

La comparativa cuantitativa no es posible con la informacion proporcionada: no se identifica de forma explicita el modelo base, no hay benchmarks ni especificaciones de contexto.

## Limitaciones y advertencias

- Documentacion inexistente: la model card no describe arquitectura, datos de entrenamiento, contexto ni uso previsto, lo que impide evaluar su idoneidad para produccion.
- Riesgo de alucinacion: desconocido; no hay evaluaciones publicadas.
- Sesgos conocidos: desconocidos; el proceso de "uncensoring" puede aumentar la probabilidad de generar contenido danino, sesgado o ilegal, y no se documenta ninguna salvaguarda.
- Restricciones de licencia: la licencia declarada es Apache 2.0, que permite uso comercial, pero el autor no detalla si el modelo base o los datos de ajuste imponen condiciones adicionales.
- Procedencia no verificada: 0 descargas y 0 likes, fechas de creacion y actualizacion identicas; no hay evidencia de revision por la comunidad ni de que los pesos correspondan realmente a un modelo Qwen4.
- Compatibilidad limitada: el formato EXL3 restringe el despliegue a ExLlamaV3; no se documenta soporte en otros runtimes.
- Uso responsable: una variante sin filtros de rechazo no deberia desplegarse en aplicaciones orientadas al publico sin capas adicionales de moderacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wssdaas/Qwen4-35B-A3B-Uncensored-EXL3
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
