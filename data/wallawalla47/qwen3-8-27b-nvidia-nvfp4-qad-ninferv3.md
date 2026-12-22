# wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3

## Resumen

Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3 es un artefacto de inferencia empaquetado en un unico fichero `.ninfer` (20.943.081.216 bytes, unos 19,5 GiB) para el motor NInfer V3, derivado de `nvidia/Qwen3.8-27B-NVFP4-QAD`, la version cuantizada con NVFP4 y destilacion consciente de cuantizacion (QAD) de Qwen3.8-27B publicada por NVIDIA. Lo mantiene el usuario wallawalla47 y esta pensado para ejecutarse en una NVIDIA RTX 5090 (arquitectura Blackwell, sm_120a) sin paso de conversion en tiempo de carga.

El modelo base es un backbone hibrido de la familia Qwen3.5 con 64 capas, atencion lineal Gated Delta-Net (GDN) combinada con atencion completa cada cuarta capa, dimension oculta de 5120, vocabulario de 248.320 tokens y contexto nativo de 262.144 tokens. Incluye torre de vision de 27 capas para entrada de imagen y video, un companero MTP para decodificacion especulativa, un modelo borrador DFlash2 de 5 capas con atencion deslizante (ventana 2048) y una cabeza de propuesta indexada de 131.072 filas.

Su relevancia practica es que concentra en un solo fichero los pesos NVFP4/FP8 originales de NVIDIA importados bit a bit, junto con los componentes auxiliares que habilitan las rutas de decodificacion mas rapidas de NInfer (`--spec dflash2`, `--lm-head-draft`), de modo que un desarrollador con una GPU consumer de gama alta puede servir un modelo multimodal de 27B en 4 bits con contexto largo sin recompilar ni reconvertir el checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 64 capas con Gated Delta-Net (atencion lineal) y atencion completa cada 4 capas; torre de vision qwen3_5_vision de profundidad 27 |
| Parametros totales | 27B (segun denominacion del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 (w4a4) en 204 tensores, FP8 e4m3fn con escala por fila en 53 tensores, BF16 en 579, FP32 en 478, Q4/Q5/Q6/Q8 en el resto (cabeza de salida en Q8 agrupado) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | nvidia-open-model-license (etiqueta `license: other`) |
| Formato de pesos | `.ninfer` (fichero unico propietario del motor NInfer V3) |

Datos adicionales del censo de tensores: 1.454 objetos tensor en total; 382 divisores de activacion NVFP4 almacenados en FP32; cabeza de propuesta con tabla de indices INT32; dimension oculta 5120; vocabulario 248.320.

## Arquitectura y entrenamiento

El backbone es de tipo hibrido: 64 capas en las que la atencion lineal Gated Delta-Net se alterna con atencion completa cada cuarta capa, lo que reduce el coste de atencion en contextos largos manteniendo capacidad de recuperacion exacta. La torre de vision es un `qwen3_5_vision` de 27 capas para entrada de imagen y video. Sobre el backbone se anaden tres componentes de aceleracion: un companero MTP (multi-token prediction) para decodificacion especulativa, un borrador DFlash2 de 5 capas con atencion deslizante de ventana 2048 y selector de rango 256 con top-16, y una cabeza de propuesta indexada de 131.072 filas extraida de la cabeza de salida QAD para el modo `--lm-head-draft`.

El origen de los pesos es `nvidia/Qwen3.8-27B-NVFP4-QAD` (revision `8158ac56`, generado con Model Optimizer 0.46 en mezcla NVFP4/FP8). La conversion a NInfer V3 se hizo en CPU con la receta `qwen3_8_27b_nvfp4_nvidia` del conversor v3, que elige la forma de cada matriz segun su codificacion almacenada: las proyecciones NVFP4 (MLP gate/up/down en todas las capas y proyecciones GDN query/key/value/z/output en 38 capas) se importan bit a bit con sus escalas de bloque E4M3; las proyecciones FP8 (q/k/v/o de las 16 capas de atencion completa y GDN en las capas 0, 1, 2, 4, 5, 57, 58, 60, 61 y 62) se importan en su forma FP8 por fila; la cabeza de salida se desquantiza desde NVFP4 y se recuantiza a Q8 agrupado (`grouped_absmax`, una escala FP16 por cada 32 valores), lo que segun el autor baja la perplejidad de 4,3537 a 4,3423 (-0,0026 nats por token, intervalo del 95 % de -0,0033 a -0,0019) a cambio de un 0,5-0,7 % de velocidad en decodificacion simple. El embedding se cuantiza de BF16 a FP8 con escala por fila. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (etiquetas think) segun las etiquetas de la model card.
- Procesamiento multimodal de imagen y texto (`pipeline_tag: image-text-to-text`) y entrada de video a traves de la torre de vision de 27 capas.
- Razonamiento agentico y de multiples pasos, con soporte de tool calling (el autor menciona correcciones de tool calling en su fork de NInfer).
- Contexto largo nativo de 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa mediante MTP y mediante el borrador DFlash2 (`--spec dflash2`), y borrador barato con la cabeza de propuesta indexada (`--lm-head-draft`).
- Capacidades multilingues: no disponible en detalle; la model card no enumera idiomas.
- Generacion de codigo y matematicas: no documentado explicitamente en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto nativo, el modelo puede mantener hilos multi-turno con historial extenso y adjuntar capturas o imagenes del usuario gracias a la torre de vision, sin truncar conversaciones largas.
- Analisis de documentos con imagenes: extraccion y razonamiento sobre PDF escaneados, facturas o informes con graficos, combinando entrada image-text-to-text con contexto largo para procesar el documento completo en una sola pasada.
- Asistentes de codigo en produccion: integracion en pipelines de CI/CD mediante tool calling para leer repositorios, ejecutar comandos y proponer parches, con el modo de pensamiento activado en tareas de depuracion compleja.
- Agentes autonomos de multiples pasos: el soporte de razonamiento agentico y tool calling permite orquestar tareas que requieren planificacion, llamadas a APIs y verificacion intermedia, con la decodificacion especulativa MTP/DFlash2 reduciendo la latencia por paso.
- Servicio de inferencia en una sola GPU consumer: al caber en una RTX 5090 en formato NVFP4 w4a4, es adecuado para prototipado y despliegue local de un modelo de 27B multimodal sin infraestructura de centro de datos.
- Generacion aumentada por recuperacion (RAG) sobre corpus extensos: el contexto de 262.144 tokens permite inyectar muchos fragmentos recuperados y razonar sobre ellos, con el modo `--lm-head-draft` para acelerar la generacion de respuestas largas.
- Evaluacion comparativa de cuantizacion: el fichero incluye el informe de conversion por tensor (`qwen3_8_27b_nvfp4-nvidia-qad.ninfer.conversion.json`), util para investigar el impacto de NVFP4 frente a FP8 en perplejidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de calidad es la perplejidad de la cabeza de salida: Q8 agrupado da 4,3423 frente a 4,3537 de la variante FP8 con escala por fila, con un intervalo del 95 % de -0,0033 a -0,0019 nats por token. En velocidad, el autor indica que la cabeza Q8 cuesta un 0,5-0,7 % de velocidad en decodificacion simple y que DFlash2 es un 0,3 % mas lento en el mismo texto.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ocupa 20.943.081.216 bytes (unos 19,5 GiB), por lo que se necesita al menos esa cantidad de memoria de GPU mas el espacio de trabajo de KV cache y activaciones; con contexto de 262.144 tokens la KV cache anadira una cantidad significativa adicional no cuantificada en la informacion disponible.
- GPU recomendadas: NVIDIA RTX 5090 (sm_120a) es el objetivo declarado por el autor; el uso de kernels NVFP4 exige arquitectura Blackwell. No se documenta compatibilidad con A100, H100 u otras GPU en la informacion disponible.
- Cabe en GPU consumer: si, en RTX 5090 segun el autor; no se confirma para otras consumer.
- Opciones de despliegue: motor NInfer V3 (`ninfer-serve` apuntando al fichero `.ninfer`), con el fork recomendado `Wallawalla47/ninfer-custom` que anade prefix caching, correcciones de tool calling y mejoras de velocidad. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible; solo se reportan diferencias relativas de velocidad entre variantes (0,5-0,7 % y 0,3 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3 (este) | 27B | 262.144 | NVFP4/FP8 mixto, fichero `.ninfer` | nvidia-open-model-license | Hugging Face, 920 descargas, 2 likes |
| nvidia/Qwen3.8-27B-NVFP4-QAD | 27B | 262.144 | NVFP4/FP8 (Model Optimizer 0.46) | nvidia-open-model-license | Hugging Face (modelo base) |
| wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-NInferV3 | 27B | 262.144 | NVFP4/FP8, GDN en FP8 en todas las capas | nvidia-open-model-license | Hugging Face (artefacto hermano) |
| wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact | 27B | 262.144 | NVFP4/FP8, formato Infernix | nvidia-open-model-license | Hugging Face (artefacto hermano) |

La diferencia frente al artefacto hermano NVFP4-NInferV3 es que este ultimo procede de una revision anterior del checkpoint de NVIDIA y almacena todas las proyecciones GDN en FP8, mientras que el presente artefacto conserva en NVFP4 las proyecciones GDN de 38 de las 48 capas GDN, que se ejecutan en los kernels NVFP4 de NInfer.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de razonamiento con modo de pensamiento, conviene validar salidas en dominios sensibles.
- Limitaciones de contexto o idioma: el contexto nativo es de 262.144 tokens, pero el coste de KV cache a esa longitud no esta cuantificado; no se declara lista de idiomas soportados.
- Restricciones de licencia: `nvidia-open-model-license` (etiqueta `license: other`), con enlace al acuerdo de software empresarial de NVIDIA; es necesario revisar los terminos antes de uso comercial.
- Dependencia de hardware: el artefacto usa kernels NVFP4 y esta construido para sm_120a (RTX 5090); no se garantiza su funcionamiento en GPU no Blackwell.
- Dependencia de software: el formato `.ninfer` solo lo carga el motor NInfer V3, y el autor recomienda su fork `ninfer-custom` en lugar de la version upstream; no hay soporte documentado en ecosistemas estandar como vLLM o llama.cpp.
- Precisión de escalas: en la conversion, la escala FP32 por tensor se almacena como escala de fila BF16, con una desviacion de hasta el 0,33 % en 89 de los 94 casos; los divisores NVFP4 reproducen la escala de NVIDIA exactamente en 271 de 307 casos y con un ulp de diferencia en el resto.
- Componentes MTP incompletos en el origen: el checkpoint QAD no incluye `mtp.fc` ni tres normas del companero MTP, que se tomaron de `nvidia/Qwen3.8-27B-NVFP4` por ser byte a byte identicos.
- Adopcion limitada: 920 descargas y 2 likes en el momento de la consulta, lo que sugiere una comunidad pequena y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD
- Motor NInfer (fork recomendado): https://github.com/Wallawalla47/ninfer-custom
- Artefacto hermano NVFP4-NInferV3: https://huggingface.co/wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-NInferV3
- Artefacto hermano Infernix-Exact: https://huggingface.co/wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
