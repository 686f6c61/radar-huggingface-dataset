# nxp/fast-srgan-imx

## Resumen

Fast-SRGAN es una red generativa adversarial (GAN) ligera especializada en superresolución de imágenes. Desarrollada originalmente por Hasnain Raz, esta variante ha sido cuantizada a int8 y compilada por NXP para su ejecución acelerada en las NPU de los procesadores i.MX 8M Plus, i.MX 93, i.MX 95 e i.MX 952. El modelo toma una imagen RGB de 128x128 píxeles y genera una salida de 512x512, es decir, un factor de escalado x4, manteniendo un coste computacional muy bajo.

La relevancia de esta ficha radica en su orientación a despliegue en el borde: con solo 168.000 parámetros y 460 millones de FLOPS, el modelo ocupa 240 KB en formato int8, lo que lo hace apto para sistemas embebidos con recursos muy limitados. No es un modelo de lenguaje ni un transformer: es una CNN generativa con bloques residuales invertidos, pensada exclusivamente para la tarea de image-to-image de superresolución.

La variante publicada corresponde a Fast-SRGAN x4 Bicubic, por lo que ofrece sus mejores resultados con imágenes que han sido previamente reducidas mediante interpolación bicúbica. El repositorio incluye tanto el modelo TFLite cuantizado de referencia (ejecutable en host x86) como los artefactos precompilados para cada plataforma NXP, junto con los scripts de conversión y compilación empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN con generador basado en bloques residuales invertidos (6 bloques, 32 filtros por capa) |
| Parametros totales | ~168K |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada fija de 128x128x3) |
| Tipos de cuantizacion | int8 (pesos y activaciones); tensores de entrada y salida en float32 |
| Idiomas soportados | No disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | TFLite (LiteRT), con variantes precompiladas para NPU (Vela para Ethos-U65, eIQ Neutron SDK) |

## Arquitectura y entrenamiento

El generador de Fast-SRGAN emplea una arquitectura convolucional con seis bloques residuales invertidos y 32 filtros por capa, diseñada para minimizar el coste computacional manteniendo la calidad perceptual. El modelo original fue entrenado como una GAN para superresolución x4, y esta variante concreta corresponde a la versión x4 Bicubic, optimizada para imágenes degradadas mediante submuestreo bicúbico. El resultado es un modelo de ~168K parámetros y ~460M FLOPS, con un tamaño de archivo int8 de 240 KB.

El proceso de adaptación realizado por NXP no incluye reentrenamiento ni recuantización local: el modelo int8 TFLite proviene directamente del zoo de modelos de PINTO. Las modificaciones consisten en la compilación para i.MX 93 (NPU Arm Ethos-U65) mediante Vela, con etiquetas `lf-6.18.20_2.0.0` y `lf-6.18.37_2.1.0`, y la conversión para i.MX 95 e i.MX 952 (NPU eIQ Neutron) usando las versiones 3.1.3, 3.2.1 y 3.2.3 del SDK. El preprocesado (normalización a `[0, 1]`) y el postprocesado (mapeo de `[-1, 1]` a `[0, 255]`) se realizan fuera del grafo, en el script `example.py`.

## Capacidades

- Superresolución de imágenes con factor de escalado x4: entrada RGB de 128x128 y salida RGB de 512x512.
- Generación de detalle perceptual mediante entrenamiento adversarial, orientada a resultados visualmente plausibles más que a métricas de fidelidad píxel a píxel.
- Ejecución acelerada en NPU: variantes compiladas para Ethos-U65 (i.MX 93) y eIQ Neutron (i.MX 95, i.MX 952).
- Inferencia en CPU/host mediante el modelo TFLite de referencia, útil para validación en x86.
- Entrada redimensionable: aunque el modelo fue entrenado con 128x128, es posible usar otras resoluciones mediante `interpreter.resize_tensor_input()`, con mejor rendimiento en el tamaño nativo.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni capacidades multilingües.

## Casos de uso

- Restauración de imágenes en cámaras embebidas: el modelo puede integrarse en el pipeline de captura de dispositivos con i.MX 8M Plus o i.MX 93 para aumentar la resolución de capturas de baja calidad antes de enviarlas a un servidor o mostrarlas en pantalla, gracias a su reducido consumo de NPU.
- Previsualización de imágenes en paneles de visualización industrial: en sistemas con pantallas de mayor resolución que el sensor disponible, el modelo permite generar una imagen ampliada x4 en tiempo real sin necesidad de hardware gráfico dedicado.
- Procesamiento de miniaturas en dispositivos de vigilancia: las imágenes de baja resolución procedentes de cámaras de bajo coste pueden ampliarse localmente antes de su almacenamiento o transmisión, reduciendo el ancho de banda necesario.
- Mejora de imágenes en aplicaciones de documentoscopia o inspección visual: para capturas de 128x128 de etiquetas, códigos o texturas, el modelo proporciona una versión ampliada que facilita la inspección humana o el preprocesado posterior.
- Prototipado y validación en host: el archivo TFLite de referencia permite ejecutar el modelo en un PC x86 con `example.py` para evaluar la calidad de salida antes de desplegarlo en el hardware NXP objetivo.
- Integración en flujos de conversión de modelos: los scripts incluidos sirven como referencia para compilar y convertir otros modelos LiteRT para las NPU de NXP, facilitando la portabilidad de pipelines de visión.
- Aplicaciones de realidad aumentada o visualización en dispositivos de bajo consumo: la ampliación x4 de texturas o marcadores de 128x128 puede alimentar overlays gráficos en tiempo real en plataformas embebidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo ocupa 240 KB en int8 y los tensores de entrada/salida son de 128x128x3 y 512x512x3 en float32, con un footprint de memoria muy reducido (del orden de unos pocos MB incluyendo buffers intermedios).
- GPU recomendadas: no requiere GPU; está diseñado para NPU integradas en los SoC NXP i.MX 8M Plus (NPU integrada), i.MX 93 (Ethos-U65), i.MX 95 e i.MX 952 (eIQ Neutron).
- Compatibilidad con GPU de consumo: irrelevante para el caso de uso; el modelo puede ejecutarse en CPU x86 mediante el intérprete TFLite de referencia.
- Opciones de despliegue: LiteRT/TFLite con delegados específicos de NXP; Vela para Ethos-U65; eIQ Neutron SDK para i.MX 95/952; el script `example.py` como referencia de integración.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen de la NPU concreta y de la versión de BSP/SDK.

## Comparativa con modelos similares

| Modelo | Parametros | Escalado | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fast-SRGAN x4 (este) | ~168K | x4 | 128x128 RGB | MIT | Hugging Face, TFLite int8, variantes NXP |
| SRGAN original (Ledig et al.) | No disponible | x4 | No disponible | No disponible | Paper y repositorios académicos |
| ESRGAN | No disponible | x4 | No disponible | No disponible | Repositorios académicos |
| Real-ESRGAN | No disponible | x4 | No disponible | No disponible | Repositorios académicos |

La comparativa se limita a indicar la categoría; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Alcance de tarea restringido: el modelo solo realiza superresolución x4; no es un modelo de propósito general ni admite otras tareas de visión.
- Especialización en degradación bicúbica: ofrece mejores resultados con imágenes reducidas mediante interpolación bicúbica; con otros tipos de degradación (ruido, compresión JPEG, desenfoque) la calidad puede degradarse.
- Tamaño de entrada nativo de 128x128: aunque se puede redimensionar la entrada, el rendimiento óptimo se obtiene en ese tamaño; resoluciones muy distintas pueden producir artefactos.
- Riesgo de alucinación visual: al ser una GAN, puede generar detalles plausibles pero inexistentes, lo que es problemático en aplicaciones forenses, médicas o de inspección donde la fidelidad es crítica.
- Sesgos: no se documentan sesgos específicos, pero al estar entrenado con un dataset no especificado en la información disponible, puede presentar sesgos hacia ciertos tipos de contenido visual.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar el aviso de copyright original y verificar la licencia del modelo base Fast-SRGAN.
- Dependencia de versiones de BSP y SDK: los artefactos precompilados están ligados a versiones concretas de BSP y SDK; usar una versión distinta puede requerir recompilación.
- Preprocesado y postprocesado fuera del grafo: es necesario implementar la normalización y el mapeo de salida en la aplicación, lo que añade complejidad de integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxp/fast-srgan-imx
- Repositorio original Fast-SRGAN: https://github.com/HasnainRaz/Fast-SRGAN
- Licencia del modelo original: https://github.com/HasnainRaz/Fast-SRGAN/blob/master/LICENSE
- PINTO model zoo (modelo int8 TFLite): https://github.com/PINTO0309/PINTO_model_zoo/tree/main/171_Fast-SRGAN
- Manifiesto de release: https://huggingface.co/nxp/fast-srgan-imx/blob/main/release_manifest.json
- Script de ejemplo: https://huggingface.co/nxp/fast-srgan-imx/blob/main/example.py
