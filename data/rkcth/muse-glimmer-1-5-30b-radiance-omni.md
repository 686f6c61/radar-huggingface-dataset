# rkcth/Muse-Glimmer-1.5-30B-Radiance-Omni

## Resumen

Muse-Glimmer-1.5-30B-Radiance-Omni es un paquete de cuantizaciones de la familia Radiance Omni `v3.2.0` sobre el modelo base Muse-Glimmer-1.5-30B. Lo publica el usuario `rkcth` en Hugging Face como un unico archivo `.omni` v1.0 autocontenido, pensado para ejecutarse con el runtime Radiance Omni (motor propio, libreria `radiance`) en GPU AMD RDNA4 y NVIDIA Ada/Blackwell. Resuelve el problema de servir un modelo de 30 000 millones de parametros con vision en GPUs de 16 GB, algo inviable en formato de pesos completo, ofreciendo dos variantes de cuantizacion: una SuperQuant Hessiana de 17,24 GiB y una KTQ m500 de 25,20 GiB.

El modelo es multimodal (`image-text-to-text`), cubre generacion de texto, razonamiento, codigo y entrada de imagen, y declara una ventana de contexto efectiva muy superior a la nativa gracias al ahorro de memoria del potenciado KV cache: la variante de 16 GB reporta 219 184 tokens de capacidad KV con 13,0 GiB de VRAM estatica. Por debajo de la cuantizacion esta el modelo base Muse-Glimmer-1.5-30B, del que se declara relacion `quantized`; el detalle de su arquitectura, composicion de datos de entrenamiento y parametros activos no esta disponible en la informacion proporcionada.

Su relevancia actual es que el autor ha calibrado meticulosamente una cuantizacion de 16 GB con matrices de Hessian por capa y la certifica con pruebas de competencia y NIAH (`6/6` en 32K/64K/128K), un nivel de rigor poco comun en cuantizaciones comunitarias. Licencia Apache-2.0 y descargas 0 en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B; manifold `image-text-to-text` multimodal con vision) |
| Parametros totales | 30B (segun nombre del modelo base; `no disponible` el desglose exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | 219 184 tokens de capacidad KV en configuracion de 16 GB (contexto nativo `no disponible`); prefill a 32K y 64K certificado |
| Tipos de cuantizacion | SuperQuant Hessiano 16 GB (`i6-4r`), KTQ m500 32 GB; etiquetas adicionales: `exl3`, `ktq`, `superquant`, `i6-4r` |
| Idiomas soportados | no disponibles (perfiles HATS: `prose_en`, `prose_de`) |
| Licencia | apache-2.0 |
| Formato de pesos | `.omni` v1.0 (fichas unico autocontenido), con parches delta `.omnipatch` |

Datos de los ficheros publicados:

| Variante | Fichero | Tamano | SHA-256 |
|---|---|---|---|
| 16 GB SuperQuant | `muse-glimmer-1.5-30b-superquant-16gb-v1.omni` | 18 506 101 568 B (17,24 GiB) | `a10dc874...d5ba` |
| 32 GB KTQ m500 | `muse-glimmer-1.5-30b-ktq-m500-tp1-v2.omni` | 27 054 056 256 B (25,20 GiB) | `671e7cc4...e325` |
| Parche delta v2->v3 | `patches/...-v1_to_v2.omnipatch` | 3 968 B (3,9 KiB) | `db006c5a...13b8` |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (no se indica si es transformer denso o MoE, atencion lineal o completa, ni el numero de capas). Si se conoce que el modelo dado a la luz tiene vision, con pipeline `image-text-to-text`, y que la cuantizacion KTQ m500 se aplico con apoyo de `@Hero422` (EXL3-V3 `mad` quantization), mientras la SuperQuant de 16 GB se inspiro en el diseno `IQ4R-S-V4` de `@dannybastos`.

Lo mas destacable tecnicamente es el proceso de cuantizacion: la variante de 16 GB se cuantizo localmente con matrices de Hessian `RADGRAM2` sobre las 52 capas, con 395 533 tokens disjuntos y 209 sitios de medida, sin ninguna perdida (`0 misses`). Segun el autor, esto elimina la deriva no calibrada de los MLP en U3, con una mejora de +4,38 puntos porcentuales (`p = 0,0066`) y una puntuacion de 292/320 = 91,25 % en Disjoint-Dev, igualando o superando a la variante `m500` de 32 GB (288/320 = 90,00 %). Se incorporan ademas cuatro perfiles HATS por peticion (`auto`, `auto_uncensored`, `prose_en`, `prose_de`) seleccionables mediante `control_vector` sin reiniciar el servidor, con `--hats-tools-neutral off` por defecto. La informacion proporcionada no confirma el uso de RLHF, DPO ni detalles del dataset de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, por lo que acepta imagen y texto como entrada.
- Codigo y uso de herramientas: la variante m500 reporta metricas de codigo (LCB6 84,57 %, SWE-60) y de llamada a funciones (BFCL 92,50 %), lo que implica soporte de tool calling en el modelo base.
- Razonamiento matematico y de agente: AIME 93,33 % y BFCL 92,50 % en el benchmark QualityBench de la variante m500.
- Instrucciones complejas: IFEval 95,93 % en la variante m500.
- Contexto largo: NIAH `6/6` en 32K, 64K y 128K, con capacidad KV de 219 184 tokens en la configuracion de 16 GB.
- Perfiles de comportamiento por peticion: `auto`, `auto_uncensored`, `prose_en`, `prose_de` mediante HATS, sin reinicio del servidor.
- Decodificacion acelerada: soporte de `dflash2` y flags `i6-4r` / `i6r` en el runtime Radiance Omni.
- Idiomas: no disponibles; los perfiles indican cobertura al menos de ingles y aleman para prosa.

## Casos de uso

- Atencion al cliente multimodal: el modelo procesa imagen y texto y dispone de 219 184 tokens de capacidad KV en 16 GB, lo que permite conversaciones multi-turno extensas con historial de imagenes adjuntas en un solo servidor local.
- Asistente de codigo con llamada a funciones: la variante m500 obtiene 84,57 % en LCB6 y 92,50 % en BFCL; encaja como backend de agentes que ejecutan herramientas en un entorno de desarrollo.
- Extraccion de informacion de documentos escaneados: por su naturaleza `image-text-to-text` y su ventana larga, permite procesar informes, formularios o contratos con imagenes de pagina en una sola pasada.
- Razonamiento matematico y cientifico asistido: AIME 93,33 % en m500 es suficiente para tutoria interactiva o verificacion de ejercicios en entornos educativos.
- Despliegue en estacion de trabajo de 16 GB: la SuperQuant cabe en GPUs de 16 GB con 13,06 GiB de VRAM estatica y prefill de 32K a 1 666,5 tok/s, adecuado para un asistente personal de codigo y vision sin servidor externo.
- Servicio de inferencia local multiusuario: la variante de 16 GB entrega 221,85 tok/s a concurrencia 8 y la m500 261,74 tok/s en 32 GB, permitiendo servir a varios usuarios desde una sola GPU.
- Generacion de prosa en ingles o aleman con ajuste de estilo: los perfiles HATS `prose_en` y `prose_de` permiten fijar un estilo editorial sin reentrenar ni cambiar de modelo en produccion.

## Benchmarks y rendimiento

Datos publicados por el autor (BetterBench `26.12.2.2`, 1x R9700, perfil `i6-4r` automatico):

| Metrica | 16 GB SuperQuant | 32 GB KTQ m500 | Stock |
|---|---|---|---|
| Throughput c=1 | 174,20 tok/s (+29,55 % vs stock) | 128,87 tok/s (+24,81 % vs stock 103,25) | 134,47 tok/s (16 GB) / 103,25 (32 GB) |
| Throughput c=8 | 221,85 tok/s (+4,59 %) | 261,74 tok/s (+20,60 %) | no disponible |
| Throughput c=4 | no disponible | 224,75 tok/s (+19,12 %) | no disponible |
| Capacidad KV | 219 184 tokens (13,0x stock 16 880) | 1 048 736 tokens (solo 4,57 GiB, 6,61 GiB VRAM libre) | 16 880 tokens (16 GB) |
| Prefill 32K / 64K | 1 666,5 / 1 578,3 tok/s | no disponible | no disponible |
| Disjoint-Dev | 292/320 = 91,25 % (+4,38 pp vs U3, p=0,0066) | 288/320 = 90,00 % | no disponible |
| QualityBench | no disponible | 80,16 % (record local) | no disponible |
| IFEval | no disponible | 95,93 % | no disponible |
| LCB6 | no disponible | 84,57 % | no disponible |
| AIME | no disponible | 93,33 % | no disponible |
| BFCL | no disponible | 92,50 % | no disponible |
| NIAH 32K/64K/128K | 6/6 | no disponible | no disponible |

Certificaciones cruzadas: AMD RDNA4 con `libr4d` (`i6-4r`) obtiene empate exacto en Disjoint-Dev 290/320 (`p = 1,0`) y 6/6 NIAH; NVIDIA Ada `sm_89` y Blackwell `sm_120` con `libbw` (`i6r`) logran +70,0 % en decodificacion a 32K y 6/6 NIAH. No se han publicado resultados de benchmarks independientes del autor en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: variante SuperQuant 16 GB, 13,06 GiB de VRAM estatica y 17,24 GiB en disco; variante KTQ m500 32 GB, 25,20 GiB en disco y unos 6,61 GiB de VRAM libres informados tras respaldar 1 048 736 tokens KV.
- GPUs recomendadas: AMD Radeon R9700 (RDNA4, `libr4d`), NVIDIA Ada `sm_89` y Blackwell `sm_120` (`libbw`).
- GPU de consumo: cabe en GPUs de 16 GB o superiores; el instalador selecciona automaticamente la SuperQuant en GPUs de 16-24 GB y la `m500` en 32 GB o mas.
- Opciones de despliegue: runtime Radiance Omni `v3.2.0` con instalacion nativa Linux (CUDA 12 o ROCm) o CLI Docker; se ejecuta con `radiance-omni run muse`.
- Latencia y throughput: 174,20 tok/s a concurrencia 1 en 16 GB y 128,87 tok/s en 32 GB; prefill de 32K a 1 666,5 tok/s y de 64K a 1 578,3 tok/s en 16 GB; decodificacion a 32K un 70,0 % mas rapida en NVIDIA con `libbw i6r`.
- Requisito adicional: el formato `.omni` v1.0 es exclusivo del motor Radiance Omni, no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion proporcionada.

## Comparativa con modelos similares

No hay modelos comparables detallados en la informacion proporcionada; la propia card compara contra el propio modelo sin cuantizar ("Stock") y contra su variante previa `v3.1.x`.

| Variante | Parametros | Contexto KV | Throughput c=1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B SuperQuant 16 GB | 30B (base) | 219 184 tokens | 174,20 tok/s | apache-2.0 | Hugging Face, 17,24 GiB |
| Muse-Glimmer-1.5-30B KTQ m500 32 GB | 30B (base) | 1 048 736 tokens | 128,87 tok/s | apache-2.0 | Hugging Face, 25,20 GiB |
| Muse-Glimmer-1.5-30B Stock | 30B (base) | 16 880 tokens (16 GB) | 134,47 tok/s (16 GB) | no disponible | no disponible |
| Alternativas externas | no disponibles | no disponibles | no disponibles | no disponibles | no disponibles |

## Limitaciones y advertencias

- Dependencia de motor: el formato `.omni` v1.0 solo se ejecuta con Radiance Omni; no es convertible directamente a GGUF, safetensors ni al ecosistema de vLLM, llama.cpp, Ollama o TGI segun la informacion proporcionada.
- Modelo comunitario sin auditoria externa: 0 descargas y 2 likes en el momento de la consulta, con benchmarks solo del autor; los resultados no estan replicados por terceros.
- Idiomas no declarados: solo se documentan perfiles de prosa para ingles y aleman; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion: es un modelo generativo multimodelo; no hay informacion sobre tasas de alucinacion ni sobre mitigaciones del modelo base.
- Perfil `auto_uncensored`: el propio modelo ofrece un perfil sin censura por peticion, lo que exige controles de moderacion en aplicaciones de cara al usuario.
- Sesgos: no hay informacion sobre la composicion del dataset de entrenamiento ni sobre evaluaciones de sesgo.
- Limitaciones de contexto: los 219 184 tokens son capacidad KV del runtime tras cuantizacion, no necesariamente la ventana nativa del modelo; con contextos por encima de 64K solo se certifica via NIAH `6/6` y no se documenta calidad de recuperacion.
- Hardware soportado restringido: solo AMD RDNA4 y NVIDIA Ada/Blackwell tienen certificacion explicitada; otras familias de GPU no estan validadas.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Muse-Glimmer-1.5-30B es un derivado del que no se proporciona la licencia en la informacion dada; conviene verificar el repositorio de origen antes de llevarlo a produccion.
- Requisito de disco: 17,24 GiB o 25,20 GiB por fichero, y el parche `.omnipatch` de 3,9 KiB solo aplica a propietarios previos de `v3.1.x`.

## Enlaces

- Hugging Face: https://huggingface.co/rkcth/Muse-Glimmer-1.5-30B-Radiance-Omni
- Fichero SuperQuant 16 GB: https://huggingface.co/rkcth/Muse-Glimmer-1.5-30B-Radiance-Omni/resolve/main/muse-glimmer-1.5-30b-superquant-16gb-v1.omni
- Fichero KTQ m500 32 GB: https://huggingface.co/rkcth/Muse-Glimmer-1.5-30B-Radiance-Omni/resolve/main/muse-glimmer-1.5-30b-ktq-m500-tp1-v2.omni
- Parche delta: https://huggingface.co/rkcth/Muse-Glimmer-1.5-30B-Radiance-Omni/resolve/main/patches/muse-glimmer-1.5-30b-ktq-m500-tp1-v1_to_v2.omnipatch
- Release Radiance Omni v3.2.0: https://github.com/rkcth/radiance-omni/releases/tag/v3.2.0
- Notas de version v3.2.0: https://github.com/rkcth/radiance-omni/blob/v3.2.0/docs/RELEASE_NOTES_v3.2.0.md
- Repositorio Radiance (upstream): https://codeberg.org/StillDeadcode/radiance
- Instalador: https://raw.githubusercontent.com/rkcth/radiance-omni/main/install.sh
