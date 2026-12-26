# ramy4r/Neutrino-2-QUARTZ-Windows-CPU

## Resumen

Neutrino-2 QUARTZ (Windows x86_64 CPU) es un reempaquetado derivado de `FermionResearch/Neutrino-2`, un modelo de razonamiento MoE con 26.400 millones de parametros y arquitectura "looped" (con bucles de iteracion interna) que, segun la model card del derivado, esta basado en `thinkingmachines/Inkling-2-Mini` (Apache-2.0). Lo publica el usuario `ramy4r` en una fecha muy reciente (26 de diciembre de 2026) y su proposito es convertir el modelo original en un formato que pueda ejecutarse en portatiles Windows x86_64 sin GPU NVIDIA ni Apple Silicon.

La contribucion tecnica no es el entrenamiento, sino el formato y el runtime: un contenedor `QUARTZ01` de 7.07 GiB alineado a paginas de 4.096 bytes para acceso mediante `mmap` sin copia, con 817 tensores; y un motor en Rust puro (`quartz_engine.dll`) con kernels AVX2+FMA3, grupo de hilos persistente y una GEMM agrupada trellis fusionada que, segun las mediciones del autor, reduce la escritura a DRAM y acelera el kernel de 8 expertos de 481,8 ms a 17,84 ms (4 hilos).

Es relevante porque demuestra que un modelo MoE de este tamano puede cargarse en un portatil de 15 W con 16 GB de RAM en 0,20 s (frente a 65,8 s de la linea base en PyTorch), con 0,52 GB de RSS en carga y 4,53 GB en pico de decodificacion, aunque la velocidad de generacion sigue siendo muy baja (0,30 tok/s). La licencia es la Fermion Community License 1.1, no la Apache-2.0 del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE "looped" basada en `thinkingmachines/Inkling-2-Mini` (26,4 B parametros segun el autor); expertos trellis compactos `hyb_l16` en 24 capas |
| Parametros totales | 26,4 B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Reparto mixto: `embed_w`, `head_w` y proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `o_gate`, `rpb_proj`) en `float16`; expertos MoE trellis sin perdida en contenedor `QUARTZ01` (7,07 GiB / 7,59 GB); incluye `head_hot_w` de 151 MB para los 32.826 tokens de mayor frecuencia (tier 1 + especiales) |
| Idiomas soportados | no disponible |
| Licencia | Fermion Community License 1.1 (derivado de `FermionResearch/Neutrino-2`); aviso previo de Apache-2.0 de `thinkingmachines/Inkling-2-Mini` conservado en NOTICE |
| Formato de pesos | `neutrino-2.quartz` (`QUARTZ01`, `mmap` alineado a 4.096 bytes, sin copia, 817 tensores); regenerable desde `neutrino-2-server.weights` (`FERMV510`); runtime `quartz_engine.dll` (x64 Windows, Rust AVX2+FMA3) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con iteracion en bucle (looped) de 24 capas en las que los expertos MoE se almacenan en codificacion trellis compacta `hyb_l16` y se mantienen sin perdida dentro del contenedor `mmap`. Las matrices que no son de expertos (embeddings de entrada y salida y proyecciones de atencion) se guardan en `float16`, y las proyecciones de atencion incluyen ademas `o_gate` y `rpb_proj`, lo que sugiere sesgos o puertas relativas de posicion. La model card no detalla la geometria de cabezas de atencion ni el numero de expertos activos por token.

No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre RLHF, DPO o cualquier fase de alineamiento. El derivado tampoco entrena: repackagea los pesos oficiales y anade optimizaciones de ejecucion, entre ellas un drafter de decodificacion especulativa `SuffixAutomatonDrafter` con rollback exacto de la cache KV, una inhibicion lateral cortical opcional (`--top-k-min 4..8`) que protege a los "Super Experts" podando los expertos de cola de baja masa, un gobernador termico de 3 hilos por defecto para portatiles de 15 W y un parche reversible `--surgery` de amortiguamiento espectral estatico en las capas de puerta del bucle.

## Capacidades

- Generacion de texto y conversacion multirriunario mediante el runner `quartz_chat.py` (modos `--prompt` y `--chat`).
- Razonamiento con esfuerzo configurable: `--effort none|low|medium|high` en modo chat. La model card no detalla el mecanismo interno ni menciona etiquetas think.
- Generacion de codigo: el ejemplo del autor usa un prompt de funcion Python (`def subtract_numbers(a, b)`).
- Decodificacion especulativa sin perdida para continuaciones repetitivas, activable con `--spec` (drafter de automata de sufijos).
- Ajuste de expertos activos por token (`--top-k-min` de 4 a 8) para reducir trabajo computacional a costa de exactitud.
- Ejecucion en CPU x86_64 con AVX2+FMA3 sin GPU, sobre Windows.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni multilingueismo.

## Casos de uso

- Ejecucion local en portatiles Windows sin GPU: el contenedor `mmap` de 7,07 GiB permite cargar el modelo en 0,20 s y mantener un RSS en decodificacion de 4,53 GB sobre 16 GB de RAM, de modo que se puede usar en equipos Intel de 15 W como el Core i5-8350U.
- Prototipado de codigo en local: con `--spec` y `--threads 4`, el drafter de automata de sufijos acelera continuaciones donde el codigo repite patrones, sin cambiar la salida por ser una decodificacion especulativa exacta.
- Experimentos de investigacion sobre MoE y decodificacion especulativa: el codigo del runner y del motor permiten probar inhibicion lateral (`--top-k-min`), damping espectral (`--surgery`) y gobernadores de hilos, con comparativas medibles frente a PyTorch.
- Evaluacion de la viabilidad de CPU frente a GPU: con 0,30 tok/s de velocidad de decodificacion en 3 hilos frente a 0,21 tok/s en la linea base PyTorch de 4 hilos, permite cuantificar la ganancia real del runtime Rust sobre un procesador concreto.
- Generacion interactiva en entornos educativos o de escritorio, donde la latencia de inicio (0,20 s frente a 65,8 s) importa mas que el throughput y el modelo puede lanzarse en segundos por sesion.
- Despliegue en equipos con restricciones termicas: el gobernador de 3 hilos por defecto limita la carga a un presupuesto de 15 W, permitiendo ejecuciones prolongadas sin refrigeracion activa.
- Empaquetado y reutilizacion de pesos MoE trellis: `build_quartz.py` permite regenerar el contenedor a partir de `neutrino-2-server.weights` y `neutrino-2-mac.weights`, util para pipelines de distribucion de modelos en formatos alineados a pagina.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en un portatil Windows x64 con Intel Core i5-8350U (4C/8T, 15 W TDP, AVX2+FMA3), 16 GB de RAM y sin GPU:

| Metrica | PyTorch / linea base oficial | QUARTZ (este repo) | Notas |
|---|---:|---:|---|
| Tiempo de arranque | 65,8 s | 0,20 s | 329x mas rapido mediante `mmap` sin copia |
| RAM (RSS) | ~9,5 GB | 0,52 GB en carga / 2,87 GB en prefill / 4,53 GB en pico de decodificacion | Cabe en portatiles de 16 GB |
| Exactitud ("The capital of France is") | ' Paris' (logit=27,522) | ' Paris' (logit=27,525) | Continuacion greedy identica |
| Velocidad de decodificacion exacta 8/8 | 0,21 tok/s (4 hilos) | 0,30 tok/s (3 hilos) | Presupuesto termico de 3 nucleos |
| Kernel GEMM trellis 8 expertos fusionado | 481,8 ms (fallback PyTorch) | 17,84 ms (4 hilos) | 27,0x mas rapido, sin escritura a DRAM |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- RAM: 0,52 GB en carga, 2,87 GB durante prefill y 4,53 GB de pico en decodificacion segun el autor; el contenedor ocupa 7,07 GiB (7,59 GB) en disco. Cabe en un portatil de 16 GB.
- VRAM: no aplica, es un runtime de CPU sin GPU; el autor indica que no se redistribuyen DLL de GPU ni binarios `.pyd` propietarios.
- CPU recomendada: x86_64 Windows con AVX2 y FMA3. El entorno medido es un Intel Core i5-8350U de 15 W. No se documentan requisitos para otros procesadores.
- GPU recomendadas: no disponible; el repositorio no cubre despliegue en A100, H100 ni RTX 4090.
- Opciones de despliegue: el runner `quartz_chat.py` y el motor `quartz_engine.dll` (Rust, recompilable con `cargo build --release`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque de 0,20 s y 0,30 tok/s en decodificacion con 3 hilos; 0,21 tok/s en la linea base PyTorch con 4 hilos.
- Dependencias: Python con `huggingface_hub` y `requirements.txt`, mas el paquete publico `fermion-research` instalado por `pip`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Neutrino-2 QUARTZ Windows CPU (este repo) | 26,4 B (MoE) | no disponible | 0,30 tok/s en i5-8350U; arranque 0,20 s; RSS pico 4,53 GB | Fermion Community License 1.1 | Hugging Face, 0 descargas, 1 like |
| FermionResearch/Neutrino-2 (base) | 26,4 B (MoE) | no disponible | 65,8 s de arranque; ~9,5 GB RSS; 0,21 tok/s | Fermion Community License 1.1 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Velocidad de generacion muy baja: 0,30 tok/s en el hardware medido, lo que hace inviable cualquier uso interactivo con respuestas largas.
- El benchmark de exactitud se limita a una unica frase ("The capital of France is"); no hay evaluacion de calidad en tareas complejas.
- El contenedor `QUARTZ01` no es un formato estandar: solo se ejecuta con el runtime Rust incluido y depende de la plataforma Windows x86_64 con AVX2+FMA3.
- Requiere instalar el paquete `fermion-research` por `pip`; los binarios propietarios del SDK no se redistribuyen en el repositorio.
- La licencia Fermion Community License 1.1 es "other" y no equivale a la Apache-2.0 del modelo base original; cualquier uso comercial queda sujeto a sus terminos, que deben revisarse en `LICENSE.md`.
- No se documentan idiomas soportados, sesgos conocidos, riesgo de alucinacion ni longitud de contexto.
- El repo es muy reciente (creado el 26 de diciembre de 2026) y tiene 0 descargas y 1 like; no hay validacion externa de las cifras publicadas.
- La opcion `--surgery` es experimental y reversible, y `--top-k-min` por debajo de 8 altera la exactitud del modelo al podar expertos.
- No hay informacion sobre el entrenamiento del modelo base, por lo que no se pueden evaluar sesgos de datos ni composicion del corpus.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ramy4r/Neutrino-2-QUARTZ-Windows-CPU
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
- Licencia (LICENSE.md): https://huggingface.co/ramy4r/Neutrino-2-QUARTZ-Windows-CPU/blob/main/LICENSE.md
- Modelo upstream citado (referencia, no enlazado en la model card): thinkingmachines/Inkling-2-Mini (Apache-2.0)
- No se proporcionan enlaces a papers, blogs, demos ni repositorios adicionales.
