# wrongnebula/finiteloop-halo-gptoss-20b-dapo

## Resumen

FiniteLoop-Halo es un ajuste fino del modelo gpt-oss-20b de OpenAI (partiendo de la versión BF16 publicada por unsloth) especializado en una tarea muy concreta: la superoptimización de funciones hoja x86_64 hacia palabras de código máquina ARM64 de 32 bits, sin ensamblador externo. Lo desarrolla el usuario wrongnebula en el contexto de la competición White Circle Halo, y su interés radica en que combina post-entrenamiento con RLVR (GRPO/DAPO) con un bucle de verificación formal mediante Z3 SMT que comprueba equivalencia bit-exacta sobre 2^384 entradas.

El modelo parte de la arquitectura nativa de gpt-oss-20b (transformer MoE con 20.914.757.184 parámetros totales según los pesos safetensors) y añade capacidades específicas de traducción de especificaciones en inglés plano y código x86_64 a secuencias de palabras u32 ARM64. La verificación se complementa con CryptoGate para detectar vulnerabilidades de tiempo constante, ejecutada en una flota paralela de verificadores en Modal.

Es relevante porque demuestra un pipeline completo de RL con recompensa verificable aplicado a un dominio de compiladores, con métricas de generalización fuera de distribución sobre dyld_shared_cache de Apple. La licencia Apache 2.0 y el formato safetensors facilitan su reutilización, aunque el alcance de la tarea es muy estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (gpt_oss), derivada de gpt-oss-20b |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 83,7 GB) |
| Idiomas soportados | no disponibles (la model card no los declara) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura gpt_oss de 20B parámetros del checkpoint base unsloth/gpt-oss-20b-BF16, sin cambios estructurales documentados. El post-entrenamiento se realizó en un clúster de 8×H100 con paralelismo de expertos EP=8, DeepEP y Grouped GEMM, bajo la infraestructura denominada White Circle Halo.

El entrenamiento combina tres fases: SFT v1 (3 épocas), SFT v2 (6 épocas con CEGIS y operación PATCH) y DAPO (GRPO con recompensa verificable). La versión final, Frontier DAPO v3, se entrenó con 386 grupos on-policy de frontera a lr=1.2e-6; versiones previas usaron 78 grupos on-policy (v2, lr=1.5e-6) y rollouts off-policy de SFT v1 (v1, lr=5e-6). La recompensa se calcula mediante verificación Z3 SMT sobre 2^384 entradas y un cribado de seguridad de tiempo constante con CryptoGate. El bucle CEGIS de 3 turnos permite reparaciones iterativas (PATCH) sobre las propuestas del modelo.

## Capacidades

- Traducción de funciones hoja x86_64 a palabras de código máquina ARM64 de 32 bits (u32_words) sin ensamblador externo.
- Traducción de especificaciones en inglés plano a código máquina ARM64.
- Generación de código verificable formalmente mediante Z3 SMT (equivalencia bit-exacta sobre 2^384 entradas).
- Razonamiento iterativo tipo CEGIS con hasta 3 turnos y operación PATCH para reparar contraejemplos.
- Detección de propiedades de tiempo constante (CryptoGate) para código criptográfico.
- Superoptimización estricta frente a clang -O2 (ahorro de bytes en casos verificados).
- No se documentan capacidades de tool calling, agentes generales, visión o audio en la información disponible.

## Casos de uso

- Superoptimización de rutinas criptográficas: el modelo puede proponer secuencias ARM64 más compactas que clang -O2 (hasta -8B en los casos reportados) y verificarlas con Z3 y CryptoGate antes de integrarlas en una librería.
- Portabilidad x86_64 a ARM64 en migraciones a Apple Silicon o servidores ARM: traducción de funciones hoja con verificación bit-exacta sobre el espacio completo de entradas de 384 bits.
- Generación de código a partir de especificaciones en inglés plano: útil para prototipar kernels de bajo nivel a partir de descripciones textuales, con validación formal automática.
- Auditoría de seguridad de tiempo constante: el cribado CryptoGate permite descartar implementaciones con fugas temporales antes de desplegarlas en entornos criptográficos.
- Investigación en RLVR aplicado a compiladores: el checkpoint sirve como referencia reproducible de un pipeline GRPO/DAPO con recompensa verificable sobre un dominio formal.
- Análisis de dyld_shared_cache de Apple: el modelo generaliza parcialmente a bibliotecas no vistas (21% Pass@1 OOD), útil para tareas de ingeniería inversa asistida con verificación.
- Evaluación de pipelines CEGIS: integración en bucles de reparación automática de código máquina con contraejemplos generados por SMT.

## Benchmarks y rendimiento

Resultados held-out reales Mach-O (grpo_test, n=100, k=4):

| Etapa | Z3 2^384 Pass@1 | Z3 2^384 Pass@4 | Constant-Time Pass@4 | Victorias superopt estrictas | CEGIS 3 turnos | White Circle Policy Score |
|---|---:|---:|---:|---:|---:|---:|
| Base gpt-oss-20b | 0,0% | 0,0% | 0,0% | 0 | — | — |
| Halo SFT v1 (3 ep) | 6,0% | 11,0% | 11,0% | 0 | 11,0% | 0,710 |
| Halo SFT v2 (6 ep + CEGIS PATCH) | 24,0% | 27,0% | 27,0% | 1 (-4B) | 25,0% | 0,793 |
| Halo DAPO v1 (off-policy, lr=5e-6) | 13,0% | 19,0% | 19,0% | 0 | 12,0% | 0,828 |
| Halo DAPO v2 (78 grupos on-policy, lr=1.5e-6) | 22,0% | 25,0% | 25,0% | 1 (-4B) | 22,0% | 0,803 |
| Halo Frontier DAPO v3 (386 grupos, lr=1.2e-6) | 25,0% | 30,0% | 30,0% | 2 (-8B) | 21,0% | 0,818 |

Generalización fuera de distribución sobre dyld_shared_cache de Apple no visto (grpo_test_dsc, n=100, k=4):

| Checkpoint | Z3 2^384 Pass@1 | Z3 2^384 Pass@4 | Constant-Time Pass@4 |
|---|---:|---:|---:|
| Base gpt-oss-20b | 0,0% | 0,0% | 0,0% |
| Halo SFT v2 | 19,0% | 24,0% | 24,0% |
| Halo On-Policy DAPO v2 | 20,0% | 22,0% | 22,0% |
| Halo Frontier DAPO v3 | 21,0% | 23,0% | 23,0% |

## Requisitos de hardware

- El repo safetensors ocupa 83,7 GB, coherente con pesos BF16 de ~20,9B parámetros; la inferencia en BF16 requiere del orden de 42 GB de VRAM solo para pesos, más caché KV.
- GPU recomendadas para BF16: A100 80GB, H100 80GB o configuraciones multi-GPU. El entrenamiento se realizó en 8×H100.
- En GPU de consumo (RTX 4090 24GB) no cabe en BF16; sería necesaria cuantización a 4-8 bits, cuyos ficheros no se publican en el repo.
- Opciones de despliegue: no se documentan en la model card; por herencia de gpt-oss-20b cabría esperar compatibilidad con vLLM, llama.cpp u Ollama, pero no está confirmado para estos pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| FiniteLoop-Halo (este) | 20,9B | no disponible | Superoptimización ARM64 verificada | Apache 2.0 |
| gpt-oss-20b (base) | 20,9B | no disponible | Propósito general | Apache 2.0 |
| Halo SFT v2 | 20,9B | no disponible | Superoptimización ARM64 | Apache 2.0 |

La comparación directa con el modelo base está documentada en la propia model card: el ajuste eleva el Pass@1 verificado con Z3 del 0,0% al 25,0% en held-out y al 21,0% en OOD. No se dispone de datos de otros superoptimizadores neuronales comparables en la información proporcionada.

## Limitaciones y advertencias

- Tasa de acierto verificada moderada: 25% Pass@1 y 30% Pass@4 en held-out; el 70-75% de las propuestas no superan la verificación formal.
- Dominio muy estrecho: solo funciones hoja x86_64 y especificaciones en inglés plano hacia ARM64; no cubre otras arquitecturas ni funciones con llamadas.
- La generalización OOD es limitada (21% Pass@1 sobre dyld_shared_cache), con caída respecto a held-out.
- El DAPO v1 off-policy empeoró el Pass@1 respecto a SFT v2 (13% frente a 24%), lo que indica sensibilidad a la configuración de RL.
- No se documentan idiomas soportados ni sesgos; al ser un ajuste sobre gpt-oss-20b hereda los sesgos del modelo base en usos generales.
- Riesgo de alucinación en código máquina: las secuencias u32 generadas pueden ser sintácticamente plausibles pero incorrectas; la verificación Z3/CryptoGate es obligatoria antes de cualquier uso.
- Uso comercial permitido por Apache 2.0, pero sin garantías del autor sobre corrección del código generado.
- Solo 31 descargas y 0 likes en el momento de la consulta; ecosistema de validación externa prácticamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/wrongnebula/finiteloop-halo-gptoss-20b-dapo
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- gpt-oss (OpenAI): no disponible en la información proporcionada
- White Circle Halo Competition: no disponible en la información proporcionada
- Modal: no disponible en la información proporcionada
- Z3 SMT: no disponible en la información proporcionada
