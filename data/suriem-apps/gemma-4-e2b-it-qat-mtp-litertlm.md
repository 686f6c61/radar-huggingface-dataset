# suriem-apps/gemma-4-E2B-it-qat-mtp-litertlm

## Resumen

Gemma 4 E2B QAT (int4) + MTP en formato LiteRT-LM es una conversión no oficial del modelo Gemma 4 E2B de Google DeepMind, realizada por Suriem Apps, empaquetada como archivo `.litertlm` de aproximadamente 3,1 GB. Está pensada para ejecución en dispositivo (on-device), principalmente en Android, mediante la librería LiteRT-LM.

La conversión parte de los pesos con entrenamiento consciente de cuantización (QAT) de Google (`google/gemma-4-E2B-it-qat-q4_0-unquantized`) y añade el rascunhador MTP del modelo asistente para habilitar decodificación especulativa. El modelo de texto se comprime a int4 en bloques de 32 (`dynamic_wi4b32_afp32`), mientras que los módulos de visión y audio se incluyen en int8 y solo se cargan cuando se usan.

Su relevancia radica en que permite desplegar un modelo multimodal de la familia Gemma 4 en GPUs y CPUs de dispositivos móviles con aceleración opcional mediante MTP, bajo licencia Apache 2.0 y con soporte declarado de portugués e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B; detalles de arquitectura interna no especificados en la información proporcionada) |
| Parametros totales | no disponible (la denominación "E2B" sugiere del orden de 2B, pero no se confirma en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 en bloques de 32 (`dynamic_wi4b32_afp32`) para el modelo de texto; int8 para visión y audio |
| Idiomas soportados | portugués (pt), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), archivo `gemma-4-E2B-it-qat-int4-mtp.litertlm` (~3,1 GB) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la información proporcionada. Se sabe que deriva de Gemma 4 E2B de Google DeepMind, que los pesos de partida fueron entrenados con conciencia de cuantización (QAT) por Google, y que la conversión a LiteRT-LM se realizó con la opción `--use_sdpa_composite=False`, porque el conversor actual falla en la etapa del MTP con el compuesto de atención para GPU.

La innovación técnica destacable de esta conversión es la inclusión del rascunhador MTP (multi-token prediction) del modelo asistente, que habilita decodificación especulativa para acelerar la inferencia. El MTP es opcional: si se desactiva en la aplicación, el rascunhador no se carga. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto en portugués e inglés.
- Capacidades multimodales: visión y audio incluidos en el paquete (cuantizados a int8) y cargados únicamente cuando se utilizan.
- Decodificación especulativa mediante MTP, activable o desactivable en la aplicación.
- Ejecución en GPU o CPU a través de aplicaciones compatibles con LiteRT-LM (por ejemplo, Suriem AI).
- Orientado a despliegue on-device, con énfasis en Android.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en Android: el modelo se integra en aplicaciones LiteRT-LM y puede ejecutarse en GPU o CPU del dispositivo, lo que permite conversaciones en local sin depender de la nube.
- Aplicaciones de accesibilidad con entrada de voz: los módulos de audio en int8 permiten transcribir o comprender audio solo cuando se necesita, reduciendo el consumo de memoria en el resto del tiempo.
- Análisis de imágenes en el dispositivo: la inclusión de visión permite describir o clasificar imágenes capturadas por la cámara del teléfono sin enviar datos a servidores externos.
- Traducción y generación de texto portugués-inglés: el soporte declarado de ambos idiomas lo hace adecuado para aplicaciones de productividad bilingües en dispositivos móviles.
- Aceleración de la generación en tiempo real: activando el MTP se puede reducir la latencia percibida en aplicaciones de chat o autocompletado, a costa de cargar el rascunhador adicional.
- Prototipado e investigación en inferencia on-device: el formato `.litertlm` y la cuantización int4 en bloques de 32 facilitan experimentar con modelos Gemma 4 en hardware móvil y comparar el rendimiento con y sin MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo completo ocupa ~3,1 GB, por lo que se requiere al menos esa cantidad de memoria (RAM o VRAM) para cargar el paquete; los módulos de visión y audio (int8) solo se cargan al usarse.
- GPU recomendadas: no disponible; el modelo está orientado a GPU o CPU de dispositivos móviles mediante LiteRT-LM.
- Cabe en GPU de consumo: no disponible; el enfoque es on-device (Android), no se especifican requisitos para GPUs de escritorio.
- Opciones de despliegue: LiteRT-LM en aplicaciones compatibles (por ejemplo, Suriem AI), con ejecución en GPU o CPU.
- Latencia y throughput estimados: no disponible. La model card advierte de que, al haberse convertido con `--use_sdpa_composite=False`, el rendimiento en GPU puede ser algo más lento que en un archivo oficial, y recomienda comparar con y sin MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| suriem-apps/gemma-4-E2B-it-qat-mtp-litertlm | no disponible | no disponible | LiteRT-LM | Apache 2.0 | Conversión no oficial con MTP; pt/en; visión y audio int8 |
| google/gemma-4-E2B-it-qat-q4_0-unquantized | no disponible | no disponible | no disponible | no disponible en la información proporcionada | Modelo base oficial de Google del que deriva esta conversión |
| google/gemma-4-E2B-it-qat-q4_0-unquantized-assistant | no disponible | no disponible | no disponible | no disponible en la información proporcionada | Rascunhador MTP oficial usado para la decodificación especulativa |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos base en la información proporcionada, por lo que la comparativa se limita a formato, licencia y relación de derivación.

## Limitaciones y advertencias

- Conversión no oficial: no es un producto de Google; fue realizada de forma independiente por Suriem Apps.
- Rendimiento en GPU potencialmente inferior al de un archivo oficial, debido a la conversión con `--use_sdpa_composite=False`; se recomienda comparar con y sin MTP.
- Idiomas limitados a portugués e inglés según la información disponible; el rendimiento en otros idiomas no está garantizado.
- La cuantización int4 puede degradar la precisión frente a los pesos sin cuantizar, aunque el modelo base fue entrenado con QAT para mitigarlo.
- El MTP añade memoria y complejidad; si se desactiva, no se carga el rascunhador.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de Gemma 4 de Google DeepMind conviene verificar las condiciones del modelo base.
- Longitud de contexto no especificada, lo que impide valorar su idoneidad para tareas de contexto largo.

## Enlaces

- [Hugging Face: suriem-apps/gemma-4-E2B-it-qat-mtp-litertlm](https://huggingface.co/suriem-apps/gemma-4-E2B-it-qat-mtp-litertlm)
- [Modelo base: google/gemma-4-E2B-it-qat-q4_0-unquantized](https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized)
- [Rascunhador MTP: google/gemma-4-E2B-it-qat-q4_0-unquantized-assistant](https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized-assistant)
