# qualcomm/DexGrasp-Anything

## Resumen

DexGrasp-Anything (repositorio `qualcomm/DexGrasp-Anything`) es una exportación optimizada para dispositivos Qualcomm de un modelo de difusión que genera poses de agarre para manos robóticas diestras condicionadas por la nube de puntos de un objeto. El modelo original fue desarrollado por el laboratorio 4DVLab y Qualcomm lo redistribuye compilado para ejecutarse en NPUs de sus plataformas (Snapdragon, Dragonwing y QCS).

Técnicamente, el pipeline se compone de dos redes diferenciadas: un codificador de escena (`scene_encoder`, 4,90 M de parámetros) que procesa la nube de puntos del objeto, y un denoiser de difusión (`eps_denoiser`, 22,62 M de parámetros) que parte de una pose de agarre aleatoria y la refina a lo largo de 100 pasos de difusión inversa. La salida son parámetros de agarre normalizados en el rango [-1, 1]: 3 valores de traslación y 24 ángulos articulares de una mano ShadowHand, que el código de demostración desnormaliza a metros y radianes.

Su relevancia práctica radica en que permite ejecutar generación de agarres en hardware móvil o embebido Qualcomm con latencias inferiores al milisegundo por paso de denoising, lo que habilita planificación de agarres en tiempo real en robots con recursos de cómputo limitados. El repositorio incluye artefactos preexportados en ONNX, QNN_DLC y TFLITE, tanto en precisión float como en cuantización w8a16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (denoiser) + codificador de escena sobre nube de puntos |
| Parametros totales | 27,52 M (22,62 M en `eps_denoiser` + 4,90 M en `scene_encoder`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de robótica, no de lenguaje) |
| Tipos de cuantizacion | float y w8a16 |
| Idiomas soportados | No disponible (modelo no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (librería `pytorch`), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

El modelo sigue un esquema de difusión condicionada: un codificador de escena extrae una representación de la nube de puntos del objeto y un denoiser (red ε-prediction) elimina ruido iterativamente de una pose de agarre inicial durante 100 pasos de difusión inversa. La pose generada se expresa como 3 componentes de traslación más 24 ángulos articulares de la mano ShadowHand, normalizados a [-1, 1].

El checkpoint de origen es `GaussionZhong/Dexgraspanyting`, correspondiente a la implementación upstream de 4DVLab. La model card no proporciona detalles sobre el número de tokens o muestras de entrenamiento, la composición del dataset ni si se empleó refinamiento guiado por física durante el entrenamiento. Sí se advierte explícitamente de que esta exportación **no incluye** el paso de refinamiento físico del repositorio original, por lo que los agarres generados pueden no ser libres de colisiones. Qualcomm ha compilado y perfilado el modelo mediante Qualcomm AI Hub Workbench, con artefactos exportados para QAIRT 2.51 y ONNX Runtime 1.30.0.

## Capacidades

- Generación de poses de agarre diestras condicionadas por la geometría de un objeto representada como nube de puntos.
- Producción de parámetros de agarre completos: traslación (3 valores) y configuración articular de una mano ShadowHand (24 ángulos).
- Muestreo generativo diverso: al partir de ruido aleatorio, distintas ejecuciones producen agarres diferentes para el mismo objeto.
- Ejecución acelerada en NPU de plataformas Qualcomm (Snapdragon, Dragonwing, QCS) con latencias sub-milisegundo por paso de denoising.
- Exportación configurable a ONNX, QNN_DLC y TFLITE, en float y w8a16.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües: es un modelo especializado de robótica.

## Casos de uso

- **Manipulación robótica en robots móviles con SoC Qualcomm**: el modelo genera agarres para objetos detectados en la escena a partir de su nube de puntos, ejecutándose en la NPU del propio robot con latencias de 0,3-1,7 ms por paso de denoising, lo que permite planificar agarres en el bucle de control sin depender de un servidor externo.
- **Selección de agarre en brazos con mano ShadowHand**: dado que la salida son directamente los 24 ángulos articulares de la ShadowHand, el modelo se integra en el pipeline de control de una mano diestra real o simulada para obtener una configuración articular inicial que después puede validarse con cinemática inversa o simulación física.
- **Generación de datos sintéticos para entrenamiento**: al ser un modelo generativo, puede muestrear múltiples agarres por objeto para aumentar datasets de entrenamiento de políticas de manipulación o para preentrenar modelos de valor de agarre.
- **Prototipado rápido en Android**: los artefactos TFLITE y QNN_DLC permiten desplegar una demo de generación de agarres en un dispositivo Android con Snapdragon, útil para validar conceptos de robótica asistida o interfaces de teleoperación.
- **Planificación de agarres en robótica de almacén**: para picking de objetos conocidos, el modelo proporciona una pose inicial en milisegundos que un planificador de movimiento puede refinar, reduciendo el coste de búsqueda frente a métodos de muestreo clásicos.
- **Evaluación comparativa de generadores de agarre en hardware embebido**: los datos de rendimiento por chipset publicados en la model card permiten usar este repositorio como referencia de despliegue de modelos de difusión en NPUs Qualcomm.

## Benchmarks y rendimiento

La model card no publica métricas de calidad de agarre (tasa de éxito, penetración, etc.). Sí incluye una tabla de rendimiento de inferencia del `eps_denoiser` en distintos chipsets Qualcomm, de la que se extraen los siguientes datos representativos:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon X2 Elite | ONNX | float | 0,427 | 1 |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,607 | 74 |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0,623 | 73 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 0,663 | 69 |
| Snapdragon X Elite | ONNX | float | 0,858 | 45 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 1,142 | 94 |
| Snapdragon X2 Elite | ONNX | w8a16 | 0,258 | 1 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | w8a16 | 0,367 | 74 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 0,372 | 76 |
| Snapdragon X Elite | ONNX | w8a16 | 0,481 | 23 |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 0,637 | 114 |
| Qualcomm Dragonwing QCS6490 | ONNX | w8a16 | 1,708 | no disponible |

La cuantización w8a16 reduce el tiempo de inferencia aproximadamente un 40-45 % respecto a float en los chipsets comparables, con un tamaño de `eps_denoiser` de 23,2 MB frente a 86,5 MB en float, y de `scene_encoder` de 5,80 MB frente a 19,0 MB. No se han publicado resultados de benchmarks de calidad de agarre en la información disponible.

## Requisitos de hardware

- **VRAM/memoria**: el modelo es muy ligero; en float ocupa unos 105,5 MB en total (86,5 MB del denoiser + 19,0 MB del encoder) y en w8a16 unos 29 MB (23,2 MB + 5,80 MB). La memoria pico medida durante la inferencia oscila entre 1 MB y 114 MB según chipset y precisión.
- **GPU recomendadas**: no aplica GPU de escritorio; el modelo está optimizado para NPUs Qualcomm (Snapdragon 8 Gen 1, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS6490, QCS8450, QCS8550).
- **Consumer GPU**: no hay datos de ejecución en GPU de consumo; los artefactos ONNX podrían ejecutarse en CPU/GPU genérica con ONNX Runtime, pero no se publican métricas para ese escenario.
- **Opciones de despliegue**: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC) y TFLITE; exportación personalizada mediante la librería `qualcomm/ai-hub-models` (v0.70.0).
- **Latencia y throughput**: 0,258-1,708 ms por paso de denoising según chipset y precisión; el pipeline completo requiere 100 pasos de difusión inversa más la codificación de escena, por lo que el tiempo total por agarre es del orden de decenas a centenares de milisegundos (estimación a partir de los datos por paso, no publicada explícitamente).

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| DexGrasp-Anything (Qualcomm) | 27,52 M | Difusión condicionada por nube de puntos, mano ShadowHand | MIT | Hugging Face + Qualcomm AI Hub |
| DexGrasp-Anything (upstream 4DVLab) | No disponible | Mismo modelo con refinamiento físico incluido | No disponible | GitHub |
| Otros generadores de agarre diestro (p. ej. DexGraspNet, GraspDiffusion) | No disponible | Generación de agarres diestros | No disponible | No disponible en la información proporcionada |

La información disponible no permite construir una comparativa cuantitativa con alternativas concretas; los modelos citados se mencionan solo como categoría y sus datos no están confirmados en las fuentes proporcionadas.

## Limitaciones y advertencias

- **Sin refinamiento físico**: esta exportación no incluye el paso de refinamiento guiado por física del repositorio original, por lo que los agarres generados pueden no ser libres de colisiones ni físicamente válidos; es imprescindible validarlos en simulación o con cinemática antes de ejecutarlos en un robot real.
- **Especialización estrecha**: el modelo solo genera poses de agarre para una mano ShadowHand a partir de nubes de puntos; no es un modelo de propósito general ni de lenguaje.
- **Diversidad no garantizada**: al ser un modelo de difusión, la calidad y diversidad de los agarres depende del muestreo; no se publican métricas de éxito ni de cobertura.
- **Licencia MIT**: permite uso comercial y modificación, pero conviene revisar las condiciones del modelo upstream de 4DVLab, cuya licencia no se detalla en la información disponible.
- **Dependencia de hardware**: los artefactos preexportados están optimizados para NPUs Qualcomm; en otros hardware el rendimiento no está caracterizado.
- **Riesgo de alucinación**: no aplica en el sentido lingüístico, pero sí existe riesgo de generar agarres inválidos o inestables para geometrías fuera de la distribución de entrenamiento.
- **Datos de entrenamiento no documentados**: no se especifica el dataset, el número de muestras ni el proceso de entrenamiento, lo que dificulta evaluar sesgos o cobertura.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/DexGrasp-Anything
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/dexgrasp_anything
- Librería Qualcomm AI Hub Models (v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/dexgrasp_anything
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación upstream DexGrasp-Anything (4DVLab): https://github.com/4DVLab/DexGrasp-Anything
- Checkpoint de origen: `GaussionZhong/Dexgraspanyting` (referenciado en la model card)
- Paper asociado (arXiv): https://arxiv.org/abs/2503.08257
