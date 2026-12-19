# sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA

## Resumen
LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA es un paquete de inferencia local para Windows que combina tres piezas: los pesos abliterados y cuantizados en UD-IQ4_XS de Qwen4-35B-A3B publicados por SC117, un adaptador Strata Loop que aplica inferencia recurrente sobre las capas centrales del modelo y un runtime Strata 0.2.34 con decodificacion especulativa MTP. El modelo subyacente es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, derivado de Qwen/Qwen4-35B-A3B bajo licencia Apache 2.0.

El objetivo del proyecto es ofrecer una via reproducible para ejecutar en una GPU de consumo (16 GB de VRAM) un modelo de 35B cuantizado a Q4, con un bucle de tres pasadas cuando el modo razonamiento esta activo y una sola pasada cuando esta desactivado. La "abliteracion" consiste en un trasplante de tensores P3 de SC117 que modifica 78 tensores y deja 834 sin cambios para atenuar el comportamiento de rechazo aprendido.

Es relevante porque documenta un flujo completo de despliegue local en Windows con CUDA 13, verificacion SHA-256 de los ficheros descargados y una API local compatible con OpenAI en `http://127.0.0.1:8194/v1`. No obstante, se trata de una modificacion no oficial del modelo base, sin evaluacion independiente publicada del conjunto Loop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con adaptador Loop recurrente de Strata |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura del modelo base) |
| Longitud de contexto | 133K configurados en la configuracion de referencia del mantenedor |
| Tipos de cuantizacion | UD-IQ4_XS (GGUF, dos shards de 32,0 GB / 29,8 GiB en total) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards) mas ficheros preparados por Strata |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35B parametros totales y unos 3B activos por token. Sobre esos pesos, SC117 aplica un trasplante de tensores P3 orientado a modificar el comportamiento de rechazo aprendido; su auditoria reporta 78 tensores modificados y 834 sin cambios, y una KLD macro de 0,040446 para UD-IQ4_XS frente a la cuantizacion oficial correspondiente. Esos datos son mediciones del autor upstream, no una evaluacion independiente del conjunto Loop.

El adaptador Strata Loop introduce inferencia recurrente sobre las capas centrales: tres pasadas (T=3) con razonamiento activado y una pasada (T=1) con razonamiento desactivado. Ademas, se habilita borrador especulativo MTP con `--spec 2` usando los pesos MTP actualizados de la revision fijada del modelo. La cuantizacion de la cache KV es int8 en la configuracion de referencia. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto con pipeline `text-generation`.
- Razonamiento en multiples pasadas mediante el bucle recurrente de Strata (T=3 en modo razonamiento).
- Modo sin razonamiento (T=1) para respuestas mas rapidas.
- Decodificacion especulativa MTP para acelerar la generacion.
- Servidor local con API compatible con OpenAI en `http://127.0.0.1:8194/v1`.
- Integracion con el cliente ShaetherLm 1.6.1 y con cualquier cliente compatible con la API local.
- Capacidades de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso
- Asistente local en Windows con GPU de 16 GB: el kit prepara los ficheros, instala Strata 0.2.34 y arranca el servidor, permitiendo usar el modelo sin servicios en la nube y con una ventana de contexto configurada de 133K.
- Razonamiento de varios pasos en local: el modo T=3 aplica tres pasadas sobre las capas centrales, adecuado para tareas de analisis donde interesa mas profundidad de computo que latencia.
- Generacion de codigo y texto en un IDE o cliente compatible con OpenAI: basta apuntar el cliente a `http://127.0.0.1:8194/v1` con el ID `qwen4-35b-a3b-aether-abliterated-ud-iq4_xs`.
- Procesamiento de documentos largos: la ventana de 133K configurada permite cargar contratos, informes o bases de codigo extensas en una sola peticion.
- Entornos con requisitos de privacidad: al ejecutarse integramente en la maquina local con SSD y GPU NVIDIA, los datos no salen del equipo.
- Investigacion sobre abliteracion y bucles recurrentes: el paquete expone de forma separada los pesos abliterados, el adaptador Loop y el runtime, lo que facilita experimentar con T=1 frente a T=3 y con la cuantizacion IQ4_XS.
- Despliegue reproducible en laboratorio: el instalador verifica SHA-256 de los ficheros y permite reutilizar shards GGUF ya descargados mediante `-GGUFDirectory`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es la KLD macro de 0,040446 para UD-IQ4_XS frente a la cuantizacion oficial, medida por SC117, y una velocidad observada de alrededor de 60 tokens/s en una ejecucion de tres pasadas sobre una RTX 5070 Ti de 16 GB, con 32 GB de RAM, cache KV int8 y MTP activado. Esa medicion procede de una build anterior del motor y puede variar en Strata 0.2.34.

## Requisitos de hardware
- VRAM estimada: los shards GGUF suman 32,0 GB / 29,8 GiB, por lo que la inferencia requiere descargar los pesos a VRAM o a memoria del sistema; la configuracion de referencia funciona con 16 GB de VRAM en una RTX 5070 Ti.
- GPU recomendadas: NVIDIA con driver compatible con CUDA 13; la configuracion reportada usa RTX 5070 Ti de 16 GB. No se especifican otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, segun el mantenedor, en una RTX 5070 Ti de 16 GB con 32 GB de RAM.
- Almacenamiento: unos 65 GB de SSD libres para una instalacion nueva; el ZIP del kit ocupa aproximadamente 115 MB.
- Sistema operativo: Windows de 64 bits.
- Opciones de despliegue: kit de Windows con Strata 0.2.34 (Control 0.1.84 y motor q4-lite CUDA 13 0.1.84), servidor local con API compatible con OpenAI y cliente ShaetherLm 1.6.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: alrededor de 60 tokens/s en una ejecucion de tres pasadas reportada por el mantenedor con una build anterior del motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA | 35B totales / 3B activos (MoE) | 133K configurados | Apache 2.0 | Paquete Windows con pesos abliterados IQ4_XS, adaptador Loop y runtime Strata |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Modelo base oficial sin abliterar ni bucle recurrente |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Pesos abliterados y cuantizados upstream, sin adaptador Loop |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos (MoE) | no disponible | no disponible | Cuantizaciones GGUF upstream; el segundo shard se reutiliza sin cambios en el trasplante |

## Limitaciones y advertencias
- La abliteracion modifica el comportamiento de rechazo; el propio autor advierte de que no garantiza que todas las capacidades permanezcan intactas ni que ninguna peticion vaya a evitar un rechazo.
- La KLD de 0,040446 y la auditoria de 78/834 tensores son mediciones upstream de SC117, no una evaluacion independiente del conjunto Loop.
- No hay benchmarks publicados de MMLU, HumanEval, GSM8K ni similares para esta combinacion.
- El rendimiento de 60 tokens/s procede de una build anterior del motor; puede variar con el hardware, la longitud del prompt, el uso de contexto y los ajustes de razonamiento.
- Requiere Windows de 64 bits, GPU NVIDIA con driver CUDA 13 y unos 65 GB de SSD libre.
- El modo de tres pasadas multiplica el coste de computo frente al modo de una pasada.
- Los idiomas soportados no estan documentados en la informacion disponible.
- La licencia Apache 2.0 se hereda del modelo base y de las fuentes upstream; conviene revisar las condiciones de cada componente por separado.
- El kit usa la ruta de texto de Qwen4 en Strata; no se documentan capacidades multimodales.
- No se debe lanzar el servidor simultaneamente desde ShaetherLm y desde `START.cmd`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos abliterados upstream (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Revision fuente de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/tree/a12118c9f9bdc8eb20f02122acd881a3762b2abe
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Release ShaetherLm 1.6.1: https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.6.1
- SHA-256 del kit Windows: https://github.com/sebast242-creator/ShaetherLm/releases/download/1.6.1/ShaetherLm_Strata_Qwen4-35B-A3B-abliterated-UD-IQ4_XS_LOOPED_Windows_Kit_v1.0.zip.sha
- Guia del kit para Windows: https://github.com/sebast242-creator/Qwen4-35B-A3B-Abliterated-UD-IQ4_XS-for-Strata-on-Windows
- Space de ShaetherLm: https://huggingface.co/spaces/sebast242/ShaetherLm
