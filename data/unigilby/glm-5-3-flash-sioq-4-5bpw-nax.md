# unigilby/GLM-5.3-Flash-SiOQ-4.5bpw-nax

## Resumen

GLM-5.3-Flash-SiOQ-4.4bpw-nax es una cuantizacion empaquetada del modelo multimodal zai-org/GLM-5.3-Flash, publicada por el usuario unigilby bajo licencia MIT. No se trata de un modelo entrenado desde cero, sino de una redistribucion en formato propietario SiOQ (Silicon-Optimized Quantization) disenada especificamente para Apple Silicon de ultima generacion, en concreto el chip M5 Ultra con 256 GB de memoria unificada y Metal 4.1 con aceleracion NAX. El checkpoint ocupa 164,07 GiB distribuidos en 12 shards `.sioq` y contiene 321.323 millones de parametros totales con una precision efectiva de 4,386 bits por peso.

El modelo base es un transformer de tipo Mixture-of-Experts con capacidades de vision (pipeline image-text-to-text), etiquetas think para razonamiento y una ventana de contexto de 1.048.576 tokens segun la configuracion de servicio verificada. La relevancia de esta publicacion radica en su enfoque de cuantizacion mixta por tipo de tensor: los 288 tensores de expertos enrutados del MoE usan `HI4_ROW_U4`, mientras que los 529 tensores densos, KDA, expertos compartidos y `lm_head` usan `HI8_ROW+ROT_HWIDE`, dejando el embedding y el `kv_b_proj` del mecanismo MLA en INT8 sin rotar y los pesos de vision en BF16 sin perdida.

Se sirve exclusivamente mediante el runtime TensorFold (rama `sioq`), compilado con Zig 0.17.0, y requiere un drafter especulativo externo (incoai/GLM-5.3-Flash-DFlash2) para alcanzar las cifras de decodificacion publicadas. Es, por tanto, un artefacto de despliegue altamente especializado y no un modelo de proposito general para cualquier infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con vision; atencion MLA y capas KDA segun receta de cuantizacion |
| Parametros totales | 321.323 millones |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configuracion de servicio verificada) |
| Tipos de cuantizacion | SiOQ v0.9 mixta: `HI4_ROW_U4` (MoE enrutado), `HI8_ROW+ROT_HWIDE` (densos/KDA/shared experts/`lm_head`), INT8 sin rotar (`embed_tokens`, `kv_b_proj`), BF16 (vision); 4,386 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | 12 shards `SIOQ0001` v0.9.0 (`model-00000..00011.sioq`), 0 ficheros `.safetensors`, alineacion de pagina de 16 KiB, 1.747 tensores |

## Arquitectura y entrenamiento

El modelo subyacente es GLM-5.3-Flash de zai-org, un transformer de tipo Mixture-of-Experts con 321.323 millones de parametros totales y un mecanismo de atencion MLA (Multi-head Latent Attention), cuyo tensor `kv_b_proj` se conserva en INT8 sin rotar en esta cuantizacion. La receta de pesos distingue explicitamente entre tensores de expertos enrutados (288 tensores, cuantizados a 4 bits con `HI4_ROW_U4`), tensores densos, KDA, expertos compartidos y `lm_head` (529 tensores, a 8 bits con rotacion Hadamard `HI8_ROW+ROT_HWIDE`, semilla `rot_seed_right=0x510c000800000001`), y pesos de embedding y proyeccion KV que permanecen en INT8 sin rotacion. Los pesos de vision se mantienen en BF16 sin perdida.

La innovacion tecnica principal de esta publicacion no esta en el entrenamiento (del que no se aportan datos de tokens, composicion de dataset ni fases de RLHF/DPO) sino en el empaquetado: SiOQ es un formato de pesos con mmap de copia cero orientado a maximizar el ancho de banda de memoria por generacion de ISA. Incluye caracteristicas de runtime como cache de prefijo asincrono en NVMe (`.sioq-kv`, 8 stripes con `pread` GCD), cabeza drafter Q4, vocabulario drafter por rango de script, copy-share y muestreo especulativo Gumbel correlacionado por clave. La decodificacion especulativa se apoya en el drafter upstream sin modificar incoai/GLM-5.3-Flash-DFlash2 (2,182 GiB en BF16), cuantizado en runtime a 4 bits con `--drafter-bits 4`.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Razonamiento con etiquetas think, desactivable en servicio (`thinking=off` en las pruebas de calidad).
- Generacion de codigo, con decodificacion codiciosa medida a 101,80 tok/s en el hardware objetivo.
- Aritmetica y matematicas: el conjunto de calidad reporta 96/100 en `gsm8k` y una prueba aritmetica especifica a 124,16 tok/s.
- Vision e imagen-texto: pipeline `image-text-to-text` con pesos de vision conservados en BF16.
- Comprension de contexto largo: 8/8 en la categoria `long_context` del conjunto de calidad.
- Decodificacion especulativa mediante drafter externo DFlash2 para acelerar la generacion.
- Cache de prefijo persistente en disco NVMe para reutilizacion entre sesiones.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en estaciones de trabajo Apple Silicon de gama alta: el modelo decodifica codigo a 101,80 tok/s en modo codicioso sobre M5 Ultra, lo que permite integrarlo en editores o CLI locales sin depender de la nube, siempre que se acepte el runtime TensorFold como unica via de servicio.
- Analisis de repositorios completos o documentacion extensa: con 1.048.576 tokens de contexto y cache de prefijo en NVMe, es viable cargar arboles de codigo o manuales largos y mantener conversaciones de seguimiento sin recargar el prefijo desde cero.
- Procesamiento de documentos con imagenes: al conservar los pesos de vision en BF16, puede abordar tareas image-text-to-text como extraccion de datos de capturas, diagramas o PDFs escaneados, manteniendo fidelidad numerica en la torre visual.
- Razonamiento matematico y verificacion aritmetica: los resultados de `gsm8k` (96/100) y el throughput aritmetico (124,16 tok/s) lo hacen adecuado para asistentes de calculo, generacion de problemas resueltos o validacion de expresiones en pipelines internos.
- Servicio concurrente de baja escala: con `--parallel 3` mantiene 103,60 tok/s agregados en tres flujos concurrentes, suficiente para un equipo pequeno o un servicio interno con pocos usuarios simultaneos.
- Experimentacion en cuantizacion e investigacion de formatos: el paquete incluye sumas SHA256 deterministas, CRC32C embebidos por shard e identidad `weights_sha256`, lo que facilita la reproducibilidad en estudios sobre precision mixta y eficiencia de ancho de banda.
- Despliegue aislado en hardware local por requisitos de privacidad: al ejecutarse integramente en un unico equipo con 256 GB de memoria unificada, permite procesar datos sensibles sin salida a red, sujeto a la licencia MIT del checkpoint.

## Benchmarks y rendimiento

Resultados verificados por el autor en Apple M5 Ultra (256 GB, Metal 4.1 NAX) con `--parallel 3 --context 1048576` y drafter DFlash2 a 4 bits:

| Metrica | Resultado | Notas |
|---|---:|---|
| Decodificacion `T=1.0`, `c=1` (codigo / chat) | 88,23 / 78,30 tok/s | `top_p=0.95`, Gumbel correlacionado; pico 91,57 / 83,14 tok/s |
| Decodificacion codiciosa `T=0`, `c=1` (codigo / chat) | 101,80 / 78,27 tok/s | Con DFlash2; +4,2 % en codigo frente a v0.8 |
| Decodificacion aritmetica codiciosa | 124,16 tok/s | Conjunto aritmetico especifico |
| Decodificacion codiciosa concurrente `c=3` | 103,60 tok/s | 3 flujos, 7,41 s de tiempo de pared |
| Prefill en frio (`pp4.5K`) | 2.298,0 tok/s | +5,4 % frente a v0.8 |
| Huella en disco | 164,07 GiB | −4,45 GiB frente a v0.8 (168,52 GiB) |
| Conjunto de calidad de 228 items | 204/228 (89,5 %) | `T=0`, `thinking=off`, 168,5 s, 0 sin puntuar |
| — `gsm8k` / `mmlu` / `instructions` / `long_context` | 96/100 / 81/100 / 19/20 / 8/8 | 100 % en contexto largo |

No se han publicado comparaciones con modelos de referencia externos en la informacion disponible.

## Requisitos de hardware

- Memoria: el autor indica `GLM_LOAD_LIMIT_GB=240` y el checkpoint pesa 164,07 GiB, por lo que se requiere un equipo con al menos 256 GB de memoria unificada. No cabe en ninguna GPU de consumo convencional ni en Apple Silicon de menos de 256 GB.
- GPU objetivo: Apple M5 Ultra con 256 GB de memoria unificada y Metal 4.1 con aceleracion NAX. No hay soporte documentado para A100, H100, RTX 4090 ni otras GPU discretas.
- Cabe en GPU de consumo: no. El formato `.sioq` y el runtime estan ligados a Apple Silicon y Metal.
- Despliegue: exclusivamente mediante TensorFold, rama `sioq`, compilado con Zig 0.17.0 (`zig build native -Doptimize=ReleaseFast`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Drafter: requiere incoai/GLM-5.3-Flash-DFlash2 (2,182 GiB en BF16) descargado aparte y cuantizado en runtime a 4 bits.
- Almacenamiento: 164,07 GiB para los pesos mas espacio adicional para la cache de prefijo NVMe (`TF_SIOQ_KV_MAX_GIB=8` en la configuracion de referencia).
- Latencia y throughput: 101,80 tok/s en decodificacion de codigo codiciosa, 2.298,0 tok/s en prefill en frio y 103,60 tok/s agregados con tres flujos concurrentes, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Plataforma |
|---|---|---|---|---|---|
| GLM-5.3-Flash-SiOQ-4.4bpw-nax (este) | 321.323 M totales | 1.048.576 | 4,386 bpw SiOQ mixta | MIT | Apple M5 Ultra, TensorFold |
| zai-org/GLM-5.3-Flash (base) | 321.323 M totales | no disponible | BF16 sin cuantizar | no disponible | Multiples, segun runtime del autor base |
| incoai/GLM-5.3-Flash-DFlash2 | no disponible (drafter, 2,182 GiB) | no disponible | BF16, cuantizable a 4 bits en runtime | Apache-2.0 | Acoplado al runtime TensorFold |
| Version previa SiOQ 4.5bpw | 321.323 M totales | 1.048.576 | 4,5 bpw | MIT | Apple M5 Ultra, TensorFold |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato, licencia y plataforma.

## Limitaciones y advertencias

- Dependencia total del runtime TensorFold: el formato `SIOQ0001` v0.9.0 no es compatible con safetensors, GGUF ni ningun otro ecosistema de inferencia. Sin compilar la rama `sioq` con Zig 0.17.0 el checkpoint es inutilizable.
- Hardware unico: disenado y verificado exclusivamente para Apple M5 Ultra con 256 GB. No hay garantia de funcionamiento en otras configuraciones de Apple Silicon ni en GPU discretas.
- Requiere un drafter externo para las cifras de rendimiento publicadas; sin DFlash2 el throughput de decodificacion sera previsiblemente inferior al reportado.
- El autor no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad. La puntuacion de 81/100 en `mmlu` y 19/20 en `instructions` sobre 228 items es una muestra reducida y no sustituye a una evaluacion estandarizada completa.
- Idiomas soportados no declarados: no hay informacion sobre cobertura multilingue ni sobre el comportamiento en castellano.
- Capacidades de tool calling y de agente no confirmadas en la informacion disponible; no deben asumirse en produccion sin validacion previa.
- La licencia MIT del checkpoint no exime de verificar la licencia del modelo base zai-org/GLM-5.3-Flash, cuyo termino no se detalla en la informacion proporcionada.
- La cuantizacion a 4 bits en los expertos enrutados puede degradar tareas sensibles a precision numerica; el autor solo reporta agregados del conjunto de calidad, no comparaciones por tarea frente al BF16 original.
- El modelo tiene 26 descargas y 0 likes en el momento de la consulta, con publicacion muy reciente (diciembre de 2026); no existe validacion independiente de las cifras reportadas.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/unigilby/GLM-5.3-Flash-SiOQ-4.4bpw-nax
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Drafter especulativo: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Runtime TensorFold (rama `sioq`): https://github.com/gilby/TensorFold/tree/sioq
