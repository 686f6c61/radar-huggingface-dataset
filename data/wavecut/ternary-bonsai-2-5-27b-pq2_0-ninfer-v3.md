# WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-v3

## Resumen

Ternary Bonsai 2.5 27B PQ2_0 NInfer v3 es un artefacto cuantizado en formato propietario `.ninfer` (version 3) del modelo multimodal Ternary Bonsai 2.5 27B de PrismML, preparado por el usuario WaveCut para su fork NInfer-all del motor de inferencia NInfer. El modelo base es un transformer ternario de 27.000 millones de parametros con torre de vision (hereda la de Qwen3.8-27B) y una ventana de contexto de 262.144 tokens, empaquetado en una representacion PQ2_0 de 2,125 bits por peso con rotaciones Hadamard y escalas binary16 cada 128 elementos.

El artefacto ocupa un unico fichero de 7.916.473.344 bytes (7,37 GiB), lo que permite ejecutar un modelo de 27B con vision y contexto de 256K en GPUs de consumo como la RTX 3090, RTX 4090, RTX 5090 o la RTX Pro 6000. Incluye cabecera MTP (multi-token prediction) con bloques Q4_0 para decodificacion especulativa y una cabecera de propuesta derivada de las 131.072 filas mas frecuentes del vocabulario.

Su relevancia radica en que demuestra que la cuantizacion ternaria extrema combinada con rotaciones Hadamard y decodificacion especulativa permite servir modelos de 27B multimodales en hardware de consumo sin salir del ecosistema local, aunque a costa de depender de un motor y un fork concretos (NInfer-all) y de un formato de pesos no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas GDN (gated delta net) y atencion, 64 capas, con torre de vision y cabecera MTP |
| Parametros totales | 27.000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | PQ2_0 ternario (2,125 bits por peso, codigos ternarios con escalas binary16 cada 128 elementos), MTP en bloques Q4_0, torre de vision en Q4/Q5/Q6/Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (fichero unico de 7,37 GiB); modelo base en GGUF |

## Arquitectura y entrenamiento

El modelo base Ternary Bonsai 2.5 27B emplea una arquitectura hibrida de 64 capas con proyecciones de texto ternarias y controles GDN (gated delta net) en BF16/FP32, segun los detalles del artefacto. Las proyecciones de texto, la cabecera de salida y la tabla de tokens usan el esquema `t2_g128_fp16`: codigos ternarios PQ2_0 con escalas binary16 por grupo de 128, almacenados con rotaciones Hadamard (con vectores de signos por anchura de entrada y por anchura oculta al recuperar filas del vocabulario). Los controles GDN (`A_log`, `dt_bias`), normas y convoluciones se conservan en BF16/FP32 restaurados desde las convenciones del exportador de llama.cpp.

La cabecera MTP proviene del bloque 64 del GGUF `-mtp` de PrismML, con matrices en bloques Q4_0 copiadas byte a byte; PrismML la ajusto a partir de la cabecera de Bonsai 2. La cabecera de propuesta reutiliza las filas del vocabulario para los 131.072 tokens mas frecuentes del ranking de NInfer, con la rotacion de la cabecera de salida. La torre de vision es la de Qwen3.8-27B en formatos Q4/Q5/Q6/Q8. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Bonsai 2.5 no incluye adaptador DFlash2.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 27B con contexto de 262.144 tokens.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), con torre de vision heredada de Qwen3.8-27B.
- Decodificacion especulativa mediante cabecera MTP con bloques Q4_0 y cabecera de propuesta de 131.072 tokens.
- Soporte de plantilla de chat `qwen3_8.jinja` fijada por NInfer (la release original trae la plantilla de Qwen3.8-27B).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o modo de razonamiento explicito.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente local multimodal en estacion de trabajo: con 7,37 GiB de pesos y 262.144 tokens de contexto, el modelo cabe en una RTX 4090 o RTX 5090 y permite conversaciones de imagen a texto con contexto largo sin depender de la nube.
- Analisis de documentos extensos con imagenes: la ventana de 256K tokens permite procesar informes, contratos o expedientes con figuras y tablas en una sola pasada, usando la torre de vision para las paginas escaneadas.
- Inferencia de bajo coste en servidor con GPU de consumo: el formato PQ2_0 de 2,125 bits por peso reduce la huella de memoria frente a cuantizaciones de 4 bits, lo que permite desplegar un modelo de 27B en GPUs de 24 GB (RTX 3090, RTX 4090) o 32 GB (RTX 5090) con margen para el contexto.
- Decodificacion especulativa en produccion: la cabecera MTP acelera la generacion con varias peticiones simultaneas y en prefill, segun el autor, lo que resulta adecuado para endpoints de chat con carga concurrente.
- Prototipado de investigacion en cuantizacion ternaria: el artefacto documenta la conversion desde GGUF con receta `bonsai2_27b_ternary`, sirviendo como referencia reproducible para estudiar rotaciones Hadamard y escalas por grupo de 128.
- Evaluacion de motores de inferencia alternativos: al requerir NInfer-all (fork de NInfer), permite comparar el rendimiento de NInfer frente a llama.cpp o vLLM en modelos ternarios con MTP.
- Vision por computador en local para entornos con requisitos de privacidad: al ejecutarse en hardware propio con pesos Apache 2.0, encaja en flujos donde las imagenes no pueden salir de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 7,37 GiB; con cabecera MTP, torre de vision y cache KV para 262.144 tokens, la VRAM total depende del contexto efectivo y del perfil de dispositivo, pero el modelo esta disenado para GPUs de 24 GB o mas.
- GPUs recomendadas por el autor: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000 (etiquetas del repositorio).
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) y RTX 5090 (32 GB), con margen para contexto reducido o moderado.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), disponible como releases de GitHub o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer original rechaza el fichero porque `t2_g128_fp16` y el uso auxiliar `hadamard_signs` solo existen en el fork.
- Requisitos de entorno: driver NVIDIA de la rama CUDA 13 (580 o superior) y NVIDIA Container Toolkit para la imagen Docker.
- Latencia y throughput: no disponibles en cifras concretas; el autor indica que PQ2_0 es mas rapido con MTP, con varias peticiones simultaneas y en prompts, mientras que PTQ1_0 decodifica una sola peticion mas rapido sin drafter y deja espacio para ventanas mas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B PQ2_0 (NInfer v3) | 27B | 262.144 | PQ2_0 ternario (2,125 bits/peso) | Apache 2.0 | Solo NInfer-all |
| Ternary Bonsai 2.5 27B PTQ1_0 (NInfer-all) | 27B | 262.144 | PTQ1_0 ternario | Apache 2.0 | NInfer-all |
| Ternary Bonsai 2.5 27B GGUF (PrismML) | 27B | 262.144 | GGUF ternario | Apache 2.0 | llama.cpp y derivados |
| Qwen3.8-27B (torre de vision origen) | 27B | no disponible | Q4/Q5/Q6/Q8 | no disponible | Amplia |

## Limitaciones y advertencias

- Dependencia de motor: el artefacto solo funciona en NInfer-all; el NInfer original y otros motores (llama.cpp, vLLM, Ollama, TGI) no soportan el formato `.ninfer` v3 ni las claves `t2_g128_fp16` y `hadamard_signs`.
- Formato propietario: no es un GGUF ni safetensors estandar, lo que complica la portabilidad y la integracion en pipelines existentes.
- Requisitos de driver: necesita driver NVIDIA de la rama CUDA 13 (580 o superior), lo que excluye entornos con drivers mas antiguos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la torre de vision heredan condiciones de Qwen3.8-27B que no se detallan en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks; un modelo ternario de 2,125 bits por peso puede degradar el razonamiento y la precision numerica respecto a versiones de mayor precision.
- Idiomas: no se especifican idiomas soportados; la plantilla de chat es la de Qwen3.8, pero no hay garantia documentada de cobertura multilingue.
- Contexto: aunque la ventana es de 262.144 tokens, el uso efectivo depende de la VRAM disponible para la cache KV; en GPUs de 24 GB habra que reducir el contexto.
- Sin adaptador DFlash2: Bonsai 2.5 no lo incluye, por lo que no se puede usar esa via de aceleracion.
- Sesgos: no disponibles en la informacion proporcionada.
- Mantenimiento: el autor solicita patrocinio para costear las GPUs de desarrollo, lo que introduce riesgo de continuidad del fork.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-v3
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Variante PTQ1_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-all
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer original: https://github.com/Neroued/ninfer
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/312a964da666fbc9b4ea9c5fbdcb488116c4fe3e
- Contacto del autor: https://selit.ski/#contact
