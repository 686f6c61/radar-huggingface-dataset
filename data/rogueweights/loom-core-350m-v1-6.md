# RogueWeights/Loom-Core-350M-v1.6

## Resumen

Loom-Core-350M-v1.6 es un modelo de lenguaje de 335,2 millones de parametros desarrollado por RogueWeights. Se trata de un transformer con bucles (*looped transformer*) que combina una arquitectura radial asimetrica (`AsymRad`) con modulos de memoria denominados *Memory B* y un mecanismo de desplazamiento de claves (*KeyShift*). El modelo se distribuye como un *Core OS* neuronal, es decir, un nucleo base congelado al que se le acoplan cartuchos de conocimiento (*knowledge cartridges*) especializados y conos coprocesadores de silicio para tareas concretas.

La propuesta es relevante porque separa el conocimiento del nucleo: el modelo base ocupa 309,7 MiB en cuantizacion GeoQ4 y se complementa con una biblioteca de siete cartuchos de 15,15 MiB en total que anaden habilidades de SQL, Rust, Bash, matematicas, ciencia y literatura mitologica sin reentrenar el modelo. Su ejecucion se orienta a Apple Silicon mediante MLX y el runtime propio `loom`, con un servidor compatible con la API de OpenAI. La licencia es Apache-2.0.

El modelo se encuentra en fase temprana de publicacion: registra 0 descargas y 0 likes en Hugging Face en la fecha de creacion del repositorio (31 de diciembre de 2026), y no declara idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoomVResLoopV15AsymRad: 2 capas de preludio + 4 capas de nucleo en bucle (x k) + 2 capas de salida; profundidad efectiva de 12 a 68 capas; d=1536, 24 cabezas de query / 6 de KV |
| Parametros totales | 335,2M (aproximadamente 350M) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (1,25 GiB) y GeoQ4 de 4 bits con proteccion de salida y Memory B (309,7 MiB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cartuchos), GeoQ4, NPZ (conos de silicio), JSONL (banco Memory B) |

## Arquitectura y entrenamiento

El modelo implementa `LoomVResLoopV15AsymRad`, un transformer con peso compartido en su nucleo: dos capas de preludio, cuatro capas de nucleo que se ejecutan en bucle un numero variable de veces k (hasta 16 en las pruebas declaradas) y dos capas de salida, lo que da una profundidad efectiva de entre 12 y 68 capas. El vocabulario es un tokenizador BPE de 32K, la dimension del modelo es 1536 y la atencion usa 24 cabezas de query y 6 de clave-valor (GQA). La descripcion indica paridad arquitectonica exacta con la version v1.5, sin parametros nuevos.

El entrenamiento es *from-scratch* y el checkpoint corresponde al paso 3.815, con una perplejidad de validacion de 6,0319. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Entre las innovaciones declaradas estan los mecanismos Asymmetric-Radial, Memory B y KeyShift, un modulo de deteccion de conocimiento epistemico (Organ-4) con AUROC de 1,0000, cuantizacion GeoQ4 sensible a la geometria, y cinco conos coprocesadores de 13 KiB cada uno con 0/12 falsos disparos. Los cartuchos de conocimiento se comprimen con `scry` mediante Tucker 3D Q4 y Bal+Sort Q3 con un factor de empaquetado de 16,6x.

## Capacidades

- Generacion de texto conversacional mediante el cartucho `chat_v5`: 6/6 trampas no vistas con abstención, 0/12 disparos de plantilla y 0/10 sobre-rechazo.
- Generacion y validacion de SQL sobre bases SQLite reales: `sql_analyst_v2` alcanza 24/24 consultas validas y 15/24 exactas en tres bases de varias tablas.
- Programacion en Rust (`rust_systems_v1`): 13/15 salidas validas frente a 3/15 del nucleo base.
- Generacion de comandos Linux Bash (`linux_bash_v1`): 47/50 comandos validos con `bash -n` y 3/50 exactos.
- Razonamiento aritmetico y matematico con el cartucho `gsm8k_math_v1` y el coprocesador ALU de silicio.
- Preguntas de ciencia (`science_arc_v1`): 22/100 en ARC-Challenge con una mejora de 33,3% a 75,0% en consistencia de orden de opciones.
- Recuperacion y respuesta sobre conocimiento mitologico (`myth_literature_v2`): 11/16 en preguntas parafraseadas no vistas.
- Memoria factual en lenguaje natural (*Memory B*): carga en caliente de hechos sin SGD, con R@1 de 78,1% y R@K de 100% sobre N=1.024.
- Razonamiento multi-paso: trazas de Python de 4 pasos con 67,2% y de 8 pasos con 35,9%; copia exacta de 100% y cadenas de 1/2/3 saltos con 100/100/98,4%.
- Enrutado sin datos (*zero-data routing*) de cartuchos con 7/7 aciertos top-1.
- Servidor HTTP/SSE compatible con la API de OpenAI con intercambio en caliente de cartuchos y paquetes (`/v1/packs`, `/v1/cartridges`).
- Soporte de *tool calling* y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- **Asistente conversacional en local para Apple Silicon**: el modelo ejecuta chat en streaming con `loom native chat --model v1.6` sobre MLX y auto-descarga los 310 MiB de GeoQ4, adecuado para equipos con memoria unificada y sin GPU dedicada.
- **Analisis de bases de datos SQLite**: con el cartucho `sql_analyst_v2` y la bandera `--db ./shop.sqlite`, el modelo traduce preguntas en lenguaje natural a SQL valido sobre esquemas de varias tablas, con 24/24 consultas sintacticamente correctas en las pruebas declaradas.
- **Generacion de scripts de administracion Linux**: el cartucho `linux_bash_v1` produce comandos que superan la validacion sintactica `bash -n` en 47 de 50 casos, util como borrador previo a revision humana.
- **Asistencia en programacion de sistemas en Rust**: `rust_systems_v1` eleva la tasa de compilacion valida del 20% al 86,7% sobre el nucleo base, por lo que sirve como ayuda de autocompletado en proyectos con tipado estatico.
- **Memoria factual en produccion sin reentrenar**: el banco *Memory B* permite insertar hechos en caliente (`--fact "The launch code for Station Vega is ORION-94."`) con recuperacion R@K del 100% en N=1.024, util para datos internos que cambian con frecuencia.
- **Tutoria educativa de ciencias y matematicas**: los cartuchos `science_arc_v1` y `gsm8k_math_v1`, junto al coprocesador ALU, atienden preguntas de nivel escolar; el modelo base en solitario rinde 0/40 en GSM8K, por lo que la precisión depende del cartucho activo.
- **Sustitucion de API en entornos aislados**: el servidor compatible con OpenAI permite integrar el modelo en clientes existentes sin salida a internet, con 310 MiB de huella en disco.
- **Aplicaciones sobre conocimiento mitologico o literario**: `myth_literature_v2` responde paráfrasis no vistas con 11/16 de acierto, adecuado para demos culturales o editoriales con ese dominio cerrado.

## Benchmarks y rendimiento

| Metrica (nucleo congelado, k=4) | v1.5 | v1.6 (paso 3.815) |
|---|---:|---:|
| Perplejidad de validacion (held-out) | 6,0961 | 6,0319 |
| V0 Split-RAM / cabezas muertas | 44,88x / 0 de 192 | 44,95x / 0 de 192 |
| Organ-4 AUROC m_t / p_null | 0,968 / 0,982 | 1,0000 / 1,0000 |
| S_5 en 4 pasos (N=128, crudo / EOS en pos2) | 22/128 (9,4% EOS) | 30/128 (0,0% EOS) |
| 1/2/3 saltos no vistos; copy3x | 100/100/98,4%; 100% | 100/100/98,4%; 100% |
| Trazas Python selladas de 4 y 8 pasos | 64,1% / 32,8% | 67,2% / 35,9% |
| Memory B en prosa natural R@1 / R@K (N=1.024) | 28,0% / 50,0% | 78,1% / 100,0% |
| Memory B estructurado, EM con intercambio (N=1.024, GeoQ4) | 15/16 | 15/16 |
| Memory B estructurado, EM con intercambio (N=10.000) | 93,1% | 56,2% FP16 / 50,0% GeoQ4 |

Rendimiento de los cartuchos sobre el modelo congelado en GeoQ4:

| Cartucho | Resultado en test no visto |
|---|---|
| `chat_v5` | 6/6 trampas con abstención, 0/12 plantilla, 100% recall en 5 turnos |
| `sql_analyst_v2` | 24/24 validas, 15/24 exactas (base: 0/24) |
| `rust_systems_v1` | 13/15 validas (base: 3/15) |
| `linux_bash_v1` | 3/50 exactas, 47/50 con `bash -n` |
| `myth_literature_v2` | 0/16 a 11/16 en paráfrasis no vistas |
| `science_arc_v1` | 22/100 en ARC-Challenge (+1,0 pp sobre base) |
| `gsm8k_math_v1` | 0/40 a 2/40 exactas en GSM8K |

## Requisitos de hardware

- **VRAM/memoria**: 309,7 MiB en cuantizacion GeoQ4 (4 bits) y 1,25 GiB en FP32; el bundle completo del repositorio ocupa 1,7 GB.
- **GPU recomendadas**: la model card solo documenta soporte de Apple Silicon mediante MLX; no se mencionan A100, H100 ni RTX 4090.
- **GPU de consumo**: la huella de 310 MiB cabe en cualquier GPU de consumo moderno y en memoria unificada de Apple Silicon, aunque el runtime oficial depende de MLX.
- **Opciones de despliegue**: `loom` v0.9.0 o superior con extra `[mlx,compress]`, escáner `scry` v0.8.0 o superior, y servidor `loom native serve` compatible con OpenAI en el puerto 8790. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. La model card solo contrasta v1.6 con la propia version v1.5 (ver tabla de benchmarks). Las alternativas de tamano comparable (modelos de 300-400M parametros) no se citan en el material proporcionado.

## Limitaciones y advertencias

- **Riesgo de alucinacion**: la perplejidad de validacion de 6,0319 sobre un vocabulario BPE de 32K indica un modelo pequeno con capacidad de generalizacion limitada; en GSM8K sin cartucho solo logra 2/40 exactos.
- **Precision por dominio**: las habilidades dependen fuertemente del cartucho activo; con el paquete `bare` el nucleo, sin cartuchos, obtiene 0/24 en SQL y 3/15 en Rust.
- **Regresion en Memory B estructurado a N=10.000**: el EM cae del 93,1% en v1.5 al 56,2% en FP16 y 50,0% en GeoQ4 en v1.6.
- **Idioma**: la model card no declara idiomas soportados; todos los benchmarks documentados estan en ingles, por lo que el rendimiento en castellano no esta verificado.
- **Contexto**: no se declara la longitud de contexto, lo que impide valorar el comportamiento en prompts largos.
- **Dependencia de plataforma**: el runtime oficial documentado es MLX sobre Apple Silicon; no se ofrece soporte alternativo de despliegue.
- **Madurez**: 0 descargas y 0 likes en la fecha de publicacion, con un repositorio creado y actualizado el mismo dia; el modelo no tiene validacion de la comunidad.
- **Licencia**: Apache-2.0 permite uso comercial, pero el codigo de `loom` y `scry` se distribuye en repositorios separados cuya licencia no se detalla en la informacion disponible; las condiciones de esos componentes deben revisarse por separado.
- **Exactitud en lineas de comandos**: solo 3/50 comandos Bash exactos en el test NL2SH-ALFA; la validez sintactica no garantiza la correccion funcional.
- **Verificacion de integridad**: la model card recomienda ejecutar `loom native inspect Loom-Core-350M-v1.6 --verify` para comprobar los SHA-256 de todos los ficheros antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/RogueWeights/Loom-Core-350M-v1.6
- Repositorio del runtime: https://github.com/rogueweights/loom
- Repositorio del escaner: https://github.com/rogueweights/scry
- Sitio del proyecto: https://rogueweights.com/loom-core/
