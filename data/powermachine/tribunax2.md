# PowerMachine/TRIBUNAX2

## Resumen

TRIBUNAX2 es un proyecto de modelo de lenguaje experimental publicado por el usuario PowerMachine en Hugging Face. No se trata de un transformer convencional: la model card describe una arquitectura propia denominada NCHPA v4, que combina capas ConvGRU/BiGRU, mecanismos JEPA, estructuras de mapas auto-organizados (GHSOM, CPN, BKN) y busqueda en arbol con L-TAI-MCTS, todo implementado en Rust puro con drivers en ensamblador x86-64 que explotan las extensiones AVX-512 (FMA, VNNI, FP16, BF16, AMX) y F16C.

El modelo se presenta como una evolucion auditada de un baseline anterior llamado `tribuna`, de caracter claramente de laboratorio. El foco del repositorio no es tanto el rendimiento cognitivo del modelo como la ingenieria del motor de inferencia y entrenamiento: microkernels GEMM propios, drivers con deteccion de CPU y sondas en procesos hijos, y un corpus de entrenamiento en portugues de Brasil extraido de Project Gutenberg y Wikipedia.

La relevancia actual es limitada y muy nicho: se trata de un artefacto de investigacion sin descargas ni interacciones en el momento de redactar esta ficha, sin licencia declarada y sin resultados de benchmarks estandar. Resulta interesante como ejemplo de implementacion de bajo nivel (Rust mas Assembly) y de metodologia A/B con errata documentada, pero no como alternativa practica a modelos de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NCHPA v4: ConvGRU/BiGRU, JEPA, GHSOM/CPN/BKN y L-TAI-MCTS, en Rust con drivers Assembly x86-64 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP16 en la cabeza W (W cuantizada); no se detallan otros formatos |
| Idiomas soportados | portugues de Brasil (corpus de entrenamiento); no se declara soporte multilingue |
| Licencia | no disponible |
| Formato de pesos | safetensors (referenciado en el comando `benchgen runs/ab/ctrl/modelo.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura NCHPA v4 no es un transformer denso al uso. Segun la model card, encadena capas recurrentes convolucionales (ConvGRU y BiGRU), un componente JEPA (Joint Embedding Predictive Architecture), estructuras de mapas auto-organizados y redes asociativas (GHSOM, CPN, BKN) y un modulo de busqueda en arbol con L-TAI-MCTS para la generacion. El motor esta escrito en Rust puro, con una capa de drivers en ensamblador x86-64 que incluye un microkernel GEMM de 4x64 con AVX-512 FMA y soporte VNNI/BF16/FP16, ademas de un kernel vectorial de exponencial. La deteccion de CPU se complementa con sondas en procesos hijos porque, segun el autor, el CPUID de la maquina virtual no es fiable.

El entrenamiento se realizo sobre un corpus en portugues de Brasil de 22 MB (27 libros de Project Gutenberg, con scripts para construir el corpus desde Wikipedia). El unico resultado de entrenamiento reportado es un A/B de 500 pasos con validacion de control de 3,5749 y perplejidad de 35,7. No se documentan numero total de tokens, composicion detallada del dataset, ni fases de RLHF o DPO. La metodologia del proyecto exige que cada mejora supere un A/B; las que no lo hacen se registran como opt-in en la errata (E-X2-1 a E-X2-6) en lugar de eliminarse.

## Capacidades

- Generacion de texto en portugues de Brasil, con decodificacion asistida por busqueda MCTS.
- Entrenamiento e inferencia autocontenidos: el repositorio incluye pipeline de entrenamiento (`train --data-dir --out --steps`) y benchmark de generacion (`benchgen`).
- Inferencia acelerada por hardware: kernels GEMM y exponencial vectorizados con AVX-512, medicion de 2324 tok/s en generacion (2053 tok/s con MCTS).
- Soporte de cuantizacion en BF16 y FP16 de la matriz de pesos, con error relativo medido de aproximadamente 1e-3 y 4e-4 respectivamente.
- Suite de pruebas de kernel: 9 tests que comparan cada kernel contra una referencia escalar.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion en arquitecturas no transformer: el codigo permite reproducir y modificar el pipeline ConvGRU/JEPA/GHSOM y comparar frente a baselines, con una metodologia A/B ya instrumentada.
- Estudio de optimizacion de bajo nivel en CPU: los microkernels GEMM 4x64 con AVX-512 FMA y las rutas VNNI/BF16/FP16 sirven como referencia para quien implemente inferencia en Rust o ensamblador.
- Experimentacion con decodificacion por busqueda en arbol: el modulo L-TAI-MCTS permite medir el coste y la calidad de la generacion guiada por busqueda frente a decodificacion greedy.
- Generacion de texto en portugues de Brasil a pequena escala: con un corpus de 22 MB y perplejidad de validacion de 35,7, es adecuado para prototipos y demos, no para produccion.
- Docencia y formacion: el repositorio separa biblioteca, drivers, tests, scripts y documentacion de memoria, lo que lo convierte en material didactico sobre integracion Rust/Assembly y validacion de kernels.
- Evaluacion de portabilidad en maquinas virtuales: las sondas de CPUID en procesos hijos documentan el problema de deteccion de caracteristicas AVX-512 en entornos virtualizados, util para ingenieros de plataforma.
- Reproduccion de experimentos con trazabilidad: el ledger A/B y la errata permiten auditar que cambios mejoran y cuales quedan como opt-in.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones internas del autor, no benchmarks estandar de la comunidad:

| Metrica | Valor reportado |
|---|---|
| GEMM f32 frente a referencia escalar | 8,08x (tijolo 4x64, AVX-512 FMA) |
| Exponencial vectorial frente a libm | 7,3x |
| Generacion (cabeza W a BF16) | 2324 tok/s |
| Generacion con MCTS | 2053 tok/s |
| Error relativo GEMM inferencia BF16 | ~1e-3 |
| Error relativo GEMM inferencia FP16 | ~4e-4 |
| Entrenamiento A/B, 500 pasos, corpus PT 22 MB | validacion control 3,5749; perplejidad 35,7 |
| Tests de kernel | 9/9 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras evaluaciones estandar, por lo que no es posible comparar su calidad con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible; el proyecto esta orientado a CPU x86-64, no a GPU.
- CPU recomendada: procesador con AVX-512 FMA y, preferiblemente, VNNI, FP16, BF16 y AMX para aprovechar las rutas optimizadas; sin estas extensiones el rendimiento cae a las rutas escalares.
- GPU: no aplica segun la informacion disponible; no se documenta backend CUDA, ROCm ni Metal.
- Cabe en hardware de consumo: si, al ejecutarse en CPU, aunque el rendimiento depende de las extensiones del procesador.
- Despliegue: binarios propios compilados con `cargo build --release` (`driver_x86`, `tribunax2 bench-gemm`, `tribunax2 train`, `benchgen`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2324 tok/s en generacion y 2053 tok/s con MCTS, medidos por el autor; no se especifica la CPU empleada en la medicion.

## Comparativa con modelos similares

No disponible. No se conocen modelos publicos directamente comparables: TRIBUNAX2 no es un transformer denso ni un MoE con parametros declarados, y su enfoque (Rust mas Assembly, arquitectura NCHPA) no encaja en las categorias habituales de modelos de lenguaje. Como referencia de categoria, se podria situar junto a otros proyectos experimentales de investigacion, pero la informacion disponible no permite una comparacion cuantitativa de parametros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- Ausencia total de datos clave: sin licencia declarada, sin numero de parametros, sin longitud de contexto y sin idiomas formalmente soportados.
- Corpus de entrenamiento muy pequeno (22 MB) y monolingue (portugues de Brasil), lo que limita drasticamente la calidad y generalidad del texto generado.
- Perplejidad de validacion de 35,7 en un A/B de solo 500 pasos: insuficiente para inferir calidad conversacional o de razonamiento.
- Sin resultados en benchmarks estandar, por lo que no hay evidencia externa de sus capacidades.
- Riesgo elevado de alucinacion y de degeneracion del texto fuera del dominio del corpus.
- Cero descargas y cero interacciones en Hugging Face en el momento de redactar la ficha; no hay validacion por parte de la comunidad.
- Dependencia fuerte de extensiones AVX-512 y AMX: en maquinas virtuales o CPU sin estas instrucciones el rendimiento puede degradarse de forma severa.
- Uso comercial no recomendado mientras no se publique una licencia explicita.
- La model card esta redactada en portugues y el proyecto se documenta como laboratorio; no hay garantias de mantenimiento ni de estabilidad de la API.

## Enlaces

- Hugging Face: https://huggingface.co/PowerMachine/TRIBUNAX2
- Documentacion interna citada en la model card: `docs/MEMORIA.md` (ledger A/B, benchmarks y errata E-X2-1 a E-X2-6)
- Script de construccion de corpus: `scripts/construir_corpus.py` (27 libros de Project Gutenberg)
- No se han encontrado en la busqueda web papers, blogs, repositorios independientes ni demos adicionales.
