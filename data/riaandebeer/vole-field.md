# riaandebeer/vole-field

## Resumen

`riaandebeer/vole-field` no es un modelo de lenguaje en el sentido habitual, sino un repositorio de investigación en Rust que contiene un modelo recurrente mínimo (un ConvLSTM de una sola capa con cabeza residual y 3.937 parámetros) junto con un experimento reproducible sobre persistencia de estado. El autor, riaandebeer, lo publica como prueba de una única proposición: que el estado generativo útil de un modelo local abierto puede sobrevivir a la terminación del proceso, persistirse mediante un sistema llamado EntropyFS y restaurarse después para reducir el cómputo repetido en observaciones futuras relacionadas.

El repositorio está vinculado a un artículo titulado *VOLE-Field — Deterministic Multimodal Field-State Representation, Inverse Compilation, Entropy-Native Persistence, and Late Materialization* (DOI 10.5281/zenodo.22805773), aunque el propio autor aclara de forma explícita que esta implementación no implementa los mecanismos del artículo, no es un runtime ni un framework, sino un experimento pequeño con una línea base justa, una ruta de persistencia real y un control negativo honesto. El checkpoint congelado (`assets/tiny_convlstm.safetensors`, 17.036 bytes) se distribuye junto al código y se ejecuta sobre una escena sintética (`moving-shape-01`: una estela que se mueve sobre un campo de 32×32).

Su relevancia es metodológica más que de rendimiento: sirve como banco de pruebas reproducible para estudiar la persistencia de estado entre procesos, la recuperación desde disco y la reducción de cómputo en modelos recurrentes, con métricas de bytes y MAC contabilizadas desde cuatro ángulos y un `results.json` de unos 60 campos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM de una sola capa con cabeza residual (modelo recurrente) |
| Parametros totales | 3.937 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (estado recurrente H, C y carry; sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (estado persistido en `f32` exacto) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`assets/tiny_convlstm.safetensors`, 17.036 bytes) y checkpoint embebido en el binario |

## Arquitectura y entrenamiento

El modelo es un ConvLSTM de una sola capa con una cabeza residual, con 3.937 parámetros en total. Opera sobre una escena sintética de 32×32 píxeles (`moving-shape-01`, una estela en movimiento) y mantiene un estado recurrente compuesto por `H`, `C` y el carry, serializado en `f32` exacto con un tamaño de 73.728 bytes. El checkpoint está congelado y se distribuye tanto en `assets/` como embebido en el binario compilado, de modo que `cargo install vole-field` funciona desde cualquier directorio.

El repositorio incluye además un entrenador y un evaluador offline (`cargo run --release --locked -- train` y `-- eval`), que no se ejercitan en la demo. El entrenamiento completo del checkpoint se estima en unos 15 minutos de CPU. No se documenta en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, algo esperable dado que no es un modelo de lenguaje. La innovación técnica destacable no está en la arquitectura sino en el mecanismo de persistencia: tres rutas de recuperación (replay-from-scratch, fichero de tensores crudo y blob de EntropyFS) más un caso negativo en el que se rechaza la petición de una escena no relacionada.

## Capacidades

- Predicción de estado sobre una escena sintética de 32×32 (`moving-shape-01`), no generación de texto ni de imágenes generales.
- Persistencia de estado entre procesos: el estado `H`, `C` y el carry sobrevive a la terminación del proceso y se restaura en una ejecución posterior.
- Tres rutas de recuperación verificadas: replay-from-scratch, carga desde fichero de tensores crudo y carga desde blob de EntropyFS.
- Control negativo: el sistema rechaza peticiones de una escena no relacionada, lo que valida que la recuperación no es indiscriminada.
- Contabilidad de coste: registro de bytes y MAC desde cuatro ángulos, con un `results.json` de aproximadamente 60 campos y una tabla impresa de resultados.
- Verificación de procesos: el experimento lanza 159 procesos hijo, cada uno comprobado como proceso de sistema operativo distinto.
- No dispone de tool calling, function calling, capacidades de agente, multilingüismo ni modo de razonamiento extendido.

## Casos de uso

- Banco de pruebas para investigación en persistencia de estado: el repositorio permite reproducir en unos 8 segundos de tiempo de pared (tras compilación) un experimento completo con línea base, ruta de persistencia y control negativo, útil para validar hipótesis sobre reutilización de estado entre procesos.
- Evaluación de sistemas de ficheros especializados: EntropyFS se ejercita como ruta de almacenamiento de blobs de estado, por lo que el proyecto sirve para medir latencia y corrección de una capa de persistencia concreta frente a un fichero de tensores crudo.
- Docencia y formación en sistemas: con 6.985 líneas en `src/` y un desglose explícito de líneas de implementación por módulo, el código funciona como material didáctico sobre contabilidad de cómputo, verificación de procesos hijo y diseño de experimentos con control negativo.
- Validación de reproducibilidad en CI: el toolchain está fijado por `rust-toolchain.toml`, el grafo de dependencias por `Cargo.lock` y `--locked` impide movimientos, lo que permite usar el proyecto como caso de prueba de builds deterministas en pipelines de integración continua.
- Prototipado de modelos recurrentes pequeños: el par `scene.rs` y `model.rs` (junto con `state.rs`, 2.368 líneas no vacías con comentarios) constituye una base mínima para experimentar con ConvLSTM y cabezas residuales sin arrastrar un framework completo.
- Estudio de reducción de cómputo repetido: el experimento mide si restaurar estado persistido reduce el cómputo frente a recalcular desde cero, un patrón trasladable a otros modelos recurrentes en los que el estado es costoso de reconstruir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados son de ejecución del propio experimento:

| Metrica | Valor |
|---|---|
| Tiempo de pared del experimento (16 núcleos CPU, tras compilar) | ~8 segundos |
| Procesos hijo lanzados y verificados | 159 |
| Build release limpio desde cero (16 núcleos CPU) | ~28 segundos |
| Build en Colab CPU gratuito | ~10-20 minutos |
| Entrenamiento offline del checkpoint | ~15 minutos de CPU |
| Tamaño del checkpoint | 17.036 bytes |
| Tamaño del estado persistido (`H`, `C`, carry en `f32`) | 73.728 bytes |

## Requisitos de hardware

- VRAM: no aplica. El experimento se ejecuta en CPU; el entorno canónico es Colab gratuito con acelerador de hardware en modo "None", sin GPU, sin clave de API y sin servicio de inferencia externo.
- GPU recomendadas: no disponible; no se requiere GPU.
- Cabe en cualquier equipo consumer: el modelo tiene 3.937 parámetros y el estado persistido ocupa 73.728 bytes.
- CPU de referencia: 16 núcleos para los tiempos indicados (~8 s de experimento, ~28 s de build release). El autor advierte que nada depende de un modelo de CPU, número de núcleos, cantidad de RAM ni duración de runtime concretos.
- Despliegue: binario Rust instalable con `cargo install vole-field`, ejecutable con `vole-field run`; también `cargo build --release --locked` y `cargo run --release --locked`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este proyecto.
- Latencia y throughput: no disponible más allá de los tiempos de pared del experimento citados.

## Comparativa con modelos similares

No disponible. El proyecto no es un modelo de lenguaje ni un modelo multimodal de propósito general, sino un experimento de investigación con un ConvLSTM de 3.937 parámetros, por lo que no existen alternativas directamente comparables en la misma categoría dentro de la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta instrucciones en lenguaje natural.
- El propio autor aclara que no implementa los mecanismos del artículo VOLE-Field, no es un runtime y no es un framework; es un único experimento.
- Alcance mínimo: una sola escena sintética (`moving-shape-01`) de 32×32 píxeles; no hay evidencia de generalización a otras escenas, resoluciones o dominios.
- La licencia no está disponible, por lo que no puede confirmarse si se permite uso comercial.
- No hay datos de sesgos, alucinación ni comportamiento multilingüe porque el modelo no procesa lenguaje.
- El repositorio supera el techo de líneas que el propio autor se fijó (2.000 líneas frente a 6.985 en `src/`, de las cuales 4.574 son de implementación), desviación que el autor declara explícitamente.
- En Colab gratuito el build domina el tiempo total (10-20 minutos), y Google modifica los recursos gratuitos sin aviso, por lo que los tiempos pueden variar.
- El entrenador y el evaluador offline no se ejercitan en la demo, por lo que su corrección no queda cubierta por la ejecución canónica.

## Enlaces

- Hugging Face: https://huggingface.co/riaandebeer/vole-field
- Repositorio GitHub: https://github.com/infinityabundance/vole-field
- Notebook de demostración en Colab: https://colab.research.google.com/github/infinityabundance/vole-field/blob/main/colab/vole_field_demo.ipynb
- Artículo (DOI): https://zenodo.org/records/22805773
- Artículo de referencia citado en los tags (arXiv): https://arxiv.org/abs/1506.04214
