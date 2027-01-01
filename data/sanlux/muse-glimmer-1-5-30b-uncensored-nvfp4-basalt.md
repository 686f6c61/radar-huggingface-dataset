# sanlux/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-Basalt

## Resumen

Muse Glimmer 1.5 30B Uncensored NVFP4 Basalt es un paquete de pesos en formato `.basalt` que empaqueta en un único fichero la versión "abliterated" (sin mecanismos de rechazo) de Muse Glimmer 1.5 30B, un modelo denso de 30.000 millones de parámetros con capacidades de visión y un borrador de decodificación especulativa DFlash 2. El paquete lo publica el usuario sanlux y está pensado para el runtime Basalt, una herramienta de inferencia que solo funciona en GPUs NVIDIA Blackwell (sm_120).

Se trata de una cuantización NVFP4 (códigos E2M1 con escala E4M3 cada 16 valores y escala de matriz amax/2688) generada directamente desde el checkpoint BF16, no desde la versión QAT de Meta. El modelo base abliterado es obra de OpenUncensored, mientras que la torre de visión y el borrador DFlash 2 proceden de la release NVFP4 oficial de Meta sin modificación alguna. La licencia es Apache 2.0.

Su relevancia es acotada pero clara: permite ejecutar un modelo multimodal de 30B en una GPU de 32 GB o en dos GPUs de 16 GB con decodificación especulativa acelerada, a cambio de depender de un runtime muy específico y de hardware Blackwell. El paquete ocupa 19.307.680.849 bytes (17,98 GiB) y los pesos consumen 14,6 GiB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (sin MoE), multimodal: torre de vision + modelo de texto; decodificacion especulativa DFlash 2 |
| Parametros totales | 30.000 millones (modelo base de 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala E4M3 cada 16 valores, escala de matriz amax/2688); normas, embeddings y cabeza en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero unico, libreria Basalt); contiene pesos NVFP4 de texto, BF16 de normas/embeddings/cabeza, torre de vision NVFP4 y borrador DFlash 2 |
| Id de modelos base | OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored; meta-models/Muse-Glimmer-1.5-30B; meta-models/Muse-Glimmer-1.5-30B-NVFP4; meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant |
| Tamano del fichero | 19.307.680.849 bytes (17,98 GiB) |
| SHA-256 | `8FC0D4E17E154966737D51647BEA0CC99F8053CE4682E1B6DC24F867294DE6BE` |
| Version de Basalt verificada | v0.12.0 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 30B con una torre de visión integrada, lo que lo habilita como modelo image-text-to-text: recibe imágenes y texto y genera texto. Al ser denso, no hay enrutamiento por expertos ni dispersión de parámetros activos; la model card indica explícitamente que Basalt no puede volcar pesos a memoria RAM del sistema como hace con los modelos MoE, por lo que todos los pesos deben caber en VRAM.

Sobre el proceso de entrenamiento del modelo base no hay datos disponibles en la información proporcionada (ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO). Lo que sí está documentado es el pipeline de conversión:

- **Abliteration**: OpenUncensored modificó el checkpoint de Meta para reducir los rechazos del modelo.
- **Cuantización NVFP4**: los pesos de texto se redondearon directamente desde el checkpoint BF16 (no desde la release QAT de Meta), sin estadísticas de calibración, con una matriz de escala amax/2688 y redondeo único por bloque de 16 valores.
- **Conversión**: realizada con `tools/convert/convert.py` de Basalt en el commit `0bd1339`, en CPU, en aproximadamente 58 minutos. Existe una verificación (`convert.py --verify`) que reconstruye cada tensor desde el paquete y lo compara byte a byte con el origen (1673 tensores repetidos, 1939 tensores idénticos a la release).
- **Componentes heredados sin cambios**: la torre de visión y el borrador DFlash 2 de decodificación especulativa se copian byte a byte de las releases NVFP4 y `-assistant` de Meta.

No se documentan innovaciones adicionales como attention lineal, SSM ni técnicas híbridas.

## Capacidades

- Generación de texto en modo chat multimodal (image-text-to-text): el modelo acepta imágenes acompañadas de texto.
- Razonamiento y conversación general, heredados del base Muse Glimmer 1.5 30B.
- Capacidades multimodal de visión (procesamiento de imágenes) mediante la torre de visión incluida.
- Decodificación especulativa mediante el borrador DFlash 2 incluido en el paquete, que acelera la generación reduciendo las pasos de decodificación.
- Edición "abliterated": los mecanismos de rechazo están reducidos intencionalmente, lo que amplía el rango de solicitudes que el modelo atiende.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible la lista de idiomas soportados.
- Capacidades de audio: no disponibles.

## Casos de uso

- **Análisis de documentos e imágenes en local**: gracias a la torre de visión, el modelo puede describir o extraer información de imágenes acompañadas de instrucciones en texto. Es apropiado para entornos con privacidad estricta, ya que se ejecuta íntegramente en hardware local sin envío de datos a terceros.
- **Generación de contenido sin restricciones editoriales**: la versión abliterated reduce los rechazos, lo que resulta útil en investigación sobre sesgos y seguridad, análisis de contenido sensible o escritura creativa con temáticas que otros modelos rechazan. Debe usarse con medidas de moderación propias.
- **Prototipado de pipeline multimodal con decodificación especulativa**: el paquete incluye el borrador DFlash 2, de modo que sirve como banco de pruebas para medir el impacto de la decodificación especulativa en un modelo denso de 30B con NVFP4 sobre hardware Blackwell.
- **Evaluación de cuantización NVFP4 sin QAT**: al haber sido redondeado directamente desde BF16 sin calibración ni QAT, el paquete permite estudiar la degradación de precisión respecto a QAT. La model card cita, para la familia, KLD media de 0,0493 y top-1 de 93,09 % frente a BF16 en la release QAT oficial; este paquete no tiene esas mediciones.
- **Servicio de inferencia en estaciones de trabajo con RTX 5090 o RTX PRO 6000**: con 14,6 GiB de pesos, cabe en una GPU de 32 GB y se sirve con `basalt serve`, útil para equipos de investigación que ya posean GPUs NVIDIA Blackwell y quieran un asistente multimodal de 30B sin conexión a la nube.
- **Configuración multi-GPU en dos tarjetas de 16 GB**: con `--gpu 0,1 --gpu-mode split`, el modelo se reparte entre dos tarjetas consumer/workstation, habilitando despliegues en máquinas con dos RTX 4080 o similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato cuantitativo de calidad de la información proporcionada es indirecto y corresponde a la familia, no a este paquete: la documentación de precisión de Basalt informa para el pack QAT NVFP4 oficial de la familia de una KLD media de 0,0493 y un top-1 de 93,09 % frente a BF16. Este paquete sigue la misma regla de cuantización pero sin QAT, por lo que sus cifras reales no están medidas en la información disponible.

## Requisitos de hardware

- **VRAM mínima**: los pesos ocupan 14,6 GiB. Con una sola tarjeta de 16 GB no cabe: la configuración más pequeña medida deja 563 MiB libres tras los pesos y necesita 1207 MiB. Alternativa para 16 GB: el pack STQ de 3,00 bpw de Muse de Basalt, de 13,86 GiB.
- **Configuración recomendada**: GPU de 32 GB (RTX 5090, RTX PRO 6000) o dos GPUs de 16 GB con `--gpu-mode split`.
- **GPU compatibles**: Basalt solo funciona en NVIDIA Blackwell (sm_120). No hay soporte documentado para A100, H100 ni RTX 4090 en este runtime.
- **GPU consumer**: es viable en RTX 5090 (una tarjeta) y, en configuración de dos tarjetas, en cualquier par de GPUs de 16 GB compatibles con Blackwell.
- **Opciones de despliegue**: Basalt (`basalt serve`); la descarga se realiza con `hf download`. No hay constancia de soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el fichero `.basalt` es propietario de Basalt.
- **Latencia y throughput**: no disponible. La model card no aporta medidas de tiempo por token ni tokens por segundo.
- **Espacio en disco**: 17,98 GiB para el fichero `.basalt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanlux/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-Basalt | 30B denso | no disponible | Apache 2.0 | Basalt (Blackwell, sm_120) | NVFP4 sin QAT, torre de vision y DFlash 2 |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B denso | no disponible | Apache 2.0 | checkpoint BF16 base | El abliterated original, sin cuantizar |
| meta-models/Muse-Glimmer-1.5-30B | 30B denso | no disponible | Apache 2.0 | release oficial | Modelo base de Meta sin abliteration |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B denso | no disponible | Apache 2.0 | NVFP4 oficial | Incluye QAT; KLD media 0,0493 y top-1 93,09 % frente a BF16 segun la documentacion de Basalt |
| Pack STQ 3,00 bpw de Muse (Basalt) | 30B denso | no disponible | no disponible aqui | Basalt | 13,86 GiB, pensado para una sola GPU de 16 GB |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento real de este paquete frente a sus alternativas.

## Limitaciones y advertencias

- **Abliteration deliberada**: los rechazos se han reducido a propósito. El modelo puede producir contenido dañino, ofensivo o falso; la responsabilidad del uso recae en quien lo despliega. Se recomienda añadir filtros y moderación propios en producción.
- **Sesgos conocidos**: no se documentan sesgos específicos, pero al derivar de un modelo base no abliterado y de una edición de abliteration, es esperable que el comportamiento cambie en dominios sensibles; no hay mediciones.
- **Riesgo de alucinación**: no disponible; no hay evaluaciones publicadas para este paquete.
- **Cuantización sin QAT**: los pesos de texto se redondean desde BF16 sin entrenamiento de cuantización ni estadísticas de calibración, por lo que la degradación respecto al pack QAT oficial no está medida y podría ser mayor.
- **Dependencia de hardware y runtime**: Basalt solo funciona en NVIDIA Blackwell (sm_120). No es usable en A100, H100 ni RTX 4090. El formato `.basalt` no es estándar (no es safetensors ni GGUF) y no hay soporte de otras herramientas de inferencia.
- **Modelo denso y memoria**: no hay offload a RAM del sistema; los 14,6 GiB de pesos deben caber íntegros en VRAM. En una única GPU de 16 GB no cabe.
- **Licencia**: Apache 2.0, permisiva para uso comercial, heredada del modelo base, del checkpoint abliterado y de las releases de visión y borrador.
- **Idiomas**: no se especifica la cobertura lingüística; la ficha del modelo no lista idiomas.
- **Contexto**: no se documenta la longitud de ventana, lo que impide planificar cargas de contexto largo.
- **Repositorio con 0 descargas y 0 likes** en el momento de la consulta; solo se ha verificado contra Basalt v0.12.0.
- **Uso en producción**: la combinación de abliteration, cuantización sin QAT y runtime propietario exige validación propia antes de desplegar, sin benchmarks públicos de referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sanlux/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-Basalt
- Modelo base abliterado: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release NVFP4 oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Borrador DFlash 2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Runtime Basalt: https://github.com/jesdga95/basalt
