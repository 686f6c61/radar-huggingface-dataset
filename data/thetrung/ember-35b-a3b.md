# thetrung/Ember-35B-A3B

## Resumen

Ember-35B-A3B v1.0 es una republicación renombrada del payload de tensores verificado `merged-v11 GSQ-RCO IQ3_XXS` de la familia Ember, orientada a la ruta CUDA IQ de `qwen4_fast`. El autor, `thetrung`, publica un único GGUF de 27.058.172.256 bytes (25,20 GiB) que mantiene idénticos todos los descriptores, offsets y metadatos del GGUF de origen salvo `general.name` y `general.basename`.

El modelo deriva de Qwen4-35B-A3B y se etiqueta como arquitectura `qwen4exp` con 912 tensores y 56,38 mil millones de parámetros totales en los metadatos del Hub, lo que corresponde a un diseño de mezcla de expertos con activación reducida (nomenclatura A3B, es decir, del orden de 3.000 millones de parámetros activos). Su relevancia es acotada: el release no incluye binario de motor listo para ejecutar, no aporta resultados de benchmarks posteriores al renombrado y depende de assets externos fijados a un commit concreto de `chenwainuo/Qwen4-35B-A3B-qwen4_fast`.

La única evidencia de calidad publicada es una evaluación determinista multiturno previa al renombrado: 97/97 tareas superadas con auto-reparación, 81/97 al primer intento, 16/16 auto-reparaciones en el segundo intento y cero discrepancias en 113 recomprobaciones de volcado deterministas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (ruta CUDA IQ `qwen4_fast`, ruteo de expertos con mapa animado de expertos) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B en el modelo base |
| Parametros activos | no disponible (la nomenclatura A3B sugiere activación reducida, sin cifra publicada) |
| Longitud de contexto | 131.072 tokens (tope `max_tokens=131072` usado en la evaluación, es decir 128K) |
| Tipos de cuantizacion | IQ3_XXS (GGUF v3, 912 tensores, payload de pesos de 27.047.165.440 bytes); requiere n-gram IQ4_NL, DFlash2 `q4.q4iq`, perfil de expertos `q4ep` y `cvec.q4iq` externos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (v3); motor CUDA propio con `nvcc` y `libcublas.so.13` |

## Arquitectura y entrenamiento

El artefacto se publica como GGUF v3 con `general.architecture="qwen4exp"`, 912 tensores y 68 entradas de metadatos. La ruta de ejecución es un motor CUDA multi-arquitectura (`sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_120`) denominado `qwen4_fast`, que incorpora un mapa de ruteo de expertos y componentes auxiliares: un modelo n-gram cuantizado en IQ4_NL, un borrador DFlash2 en `q4.q4iq` (compatible con decodificación especulativa), un perfil de residencia de expertos `expert_profile_q4ep.bin` y un `cvec.q4iq`. No consta información sobre el dataset de entrenamiento, el número de tokens o si se aplicaron RLHF/DPO.

El único cambio verificable respecto al GGUF de origen `merged-v11` es el renombrado: `general.name` pasa a `Ember-35B-A3B GSQ-RCO` y `general.basename` a `Ember-35B-A3B`, mientras que el SHA-256 del payload de tensores (`af4c22a7f3bb40202ee51bd245ac0b6d2d0de53db90d80717abe85c2d5001e43`) y el SHA-256 del GGUF (`cabb32a23c6eb695d3bd485001bee143076b50d4c6730f8b8262d1336e2a499a`) quedan fijados. Los 33 ficheros de `engine/csrc` coinciden con el commit limpio `ecdada0cc54ed7d5627c0f42ea539677e41feeac` y compilan con CUDA 13.5.

## Capacidades

- Generación de texto conversacional, con prompt de chat propio (`chat_template.jinja` en los assets de tokenizador).
- Razonamiento multiturno con tool calling: el protocolo de evaluación determinista usa turnos múltiples y auto-reparación de hasta 3 intentos.
- Ejecución de tareas deterministas de larga duración con ventana de 128K tokens.
- Inferencia acelerada mediante decodificación especulativa opcional (borrador DFlash2) y modelo n-gram auxiliar.
- Ruteo de expertos gestionable mediante perfil de residencia (`expert_profile_q4ep.bin`).
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Evaluación de ingeniería de kernels CUDA: el release incluye las 33 fuentes `engine/csrc` con el comando de compilación verificado para `sm_120`, útil para reproducir o portar la ruta IQ a otras GPUs (`sm_80`, `sm_86`, `sm_89`, `sm_90`).
- Servicio local de chat conversacional: el binario `qwen4_fast_iq` expone `/health` y `/v1/models` y se lanza con `tools/serve.py --port 8081`, suficiente para pruebas de integración de API compatible con endpoints.
- Reproducción de evaluación determinista multiturno: el protocolo publicado (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `seed=42`, tope 131.072 tokens) permite repetir las 97 tareas de `verification/eval_v11_verified.json` y comparar contra el payload de origen.
- Auditoría de integridad de artefactos GGUF: los SHA-256 de payload y fichero completo permiten validar que un despliegue no ha modificado los pesos, algo habitual en entornos de cumplimiento interno.
- Investigación sobre cuantización IQ y residencia de expertos: el payload IQ3_XXS junto con n-gram IQ4_NL y `expert_profile_q4ep.bin` sirve para estudiar el compromiso entre tamaño en disco (25,20 GiB) y comportamiento de ruteo en GPU de consumo.
- Base para pruebas de decodificación especulativa: el borrador DFlash2 `dflash2_q4.q4iq` fijado a commit permite experimentar con velocidad de generación, aunque el release no publica cifras de throughput ni TTFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evidencia de evaluación es el protocolo determinista multiturno de 97 tareas, sin métricas de MMLU, HumanEval, GSM8K ni similares:

| Metrica | Valor |
|---|---|
| Tareas deterministas completadas | 97/97 con auto-reparación |
| Acierto al primer intento | 81/97 |
| Auto-reparaciones en el segundo intento | 16/16 |
| Recomprobaciones de volcado deterministas | 113, cero discrepancias |
| Throughput / TTFT / residencia de expertos | no disponible (no medido tras el renombrado) |

## Requisitos de hardware

- VRAM estimada: el GGUF ocupa 25,20 GiB en disco; a ello hay que sumar los assets auxiliares (n-gram IQ4_NL, DFlash2 `q4.q4iq`, `expert_profile_q4ep.bin`, `cvec.q4iq`), cuyo tamaño conjunto no está publicado. Como referencia, el repositorio completo ocupa 27,1 GB.
- GPU recomendadas: cualquier NVIDIA con `sm_80`, `sm_86`, `sm_89`, `sm_90` o `sm_120`; la máquina de verificación fue una RTX 5060 Ti (`sm_120`).
- Encaje en GPU de consumo: posible en tarjetas de 32 GB o más (por ejemplo, serie RTX 5090) o en configuraciones multi-GPU; en una RTX 5060 Ti de 16 GB el modelo completo no cabe y solo cabría recurriendo a residencia parcial de expertos, algo que el autor declara no haber probado.
- Software: Linux x86_64, CUDA 13.x con `nvcc` y `libcublas.so.13` visibles (compilado con CUDA 13.5), Python 3.13+, `tokenizers>=0.22,<1.0` y `jinja2>=3.1`.
- Despliegue: motor CUDA propio compilado desde `engine/csrc/engine_iq.cu` con `nvcc -O3 -std=c++17 --use_fast_math` y servidor `tools/serve.py`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica explícitamente que no se ejecutó ninguna prueba de velocidad ni de TTFT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ember-35B-A3B v1.0 (`thetrung`) | 56,38B totales; activos no disponible | 128K | Apache-2.0 | GGUF + fuentes del motor CUDA | Sin binario precompilado ni benchmarks publicados |
| Qwen4-35B-A3B (`Qwen`) | no disponible en esta ficha | no disponible | Apache-2.0 | Fuente upstream citada | Modelo base del que derivan los pesos |
| Qwen4-35B-A3B-qwen4_fast (`chenwainuo`) | no disponible en esta ficha | no disponible | no disponible | Repo con assets auxiliares y motor | Origen commit-pinned de tokenizador, DFlash2, perfil de expertos y `cvec` |

## Limitaciones y advertencias

- El release no incluye binario nativo listo para usar: hay que compilar el motor con `nvcc`, y la compilación produjo solo un binario temporal en `/tmp`.
- No se han publicado benchmarks de calidad, latencia o throughput tras el renombrado; los resultados de NemoChonk v11.1 no se aceptan como evidencia de Ember según el propio autor.
- No se realizó prueba de humo posterior al renombrado ni prueba de residencia de expertos o de comportamiento extremo a extremo.
- Dependencia crítica de terceros: `chenwainuo/Qwen4-35B-A3B-qwen4_fast` en el commit `19470ce0e2f23c891123b288879d9396980a437e`; si ese repositorio cambia o desaparece, el montaje queda roto.
- Restricción de versión de dependencias: `tokenizers>=1.0` elimina métodos usados por `tools/serve.py`; hay que instalar `tokenizers>=0.22,<1.0`.
- El flag `--iq-model` es obligatorio porque el valor por defecto de `iq3_xxs` apunta a `qwen4_iq.q4iq` y no al GGUF renombrado.
- Sesgos conocidos y comportamiento de alucinación: no disponible; al derivar de Qwen4-35B-A3B, hereda el perfil de sesgos del modelo base, no documentado en esta información.
- Idiomas soportados no documentados; no hay garantía de calidad multilingüe más allá del template de chat incluido.
- Uso comercial: permitido bajo Apache-2.0, con las obligaciones habituales de atribución y aviso de licencia; conviene verificar aparte la licencia de los assets auxiliares de terceros.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/thetrung/Ember-35B-A3B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor y assets: https://github.com/chenwainuo/qwen4_fast
- Assets auxiliares fijados a commit: https://huggingface.co/chenwainuo/Qwen4-35B-A3B-qwen4_fast/tree/19470ce0e2f23c891123b288879d9396980a437e
- Verificación del GGUF: `verification/eval_v11_verified.json`, `verification/engine_source_build.json`, `verification/support_files_verification.json` (rutas dentro del repositorio)
- Mapa animado de expertos: `assets/qwen4_expertmap.mp4` (1568×544, 60 fps, 556 frames, 9,266667 s) y vista previa `assets/qwen4_expertmap.webp`
