# svpak/Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt

## Resumen

Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt es un empaquetado cuantizado del modelo Qwen4-35B-A3B en su variante "abliterated" (sin rechazos), elaborado por el usuario svpak a partir del modelo base orcarouter/Qwen4-35B-A3B-abliterated. Se distribuye como un unico fichero `.basalt` de 23,75 GiB destinado al motor de inferencia Basalt (version 0.7.3 o superior) y esta disenado para ejecutarse en tarjetas NVIDIA Blackwell (RTX 50xx, sm_120). El modelo es un MoE de 35B parametros totales con aproximadamente 3B activos, lo que permite velocidades de decodificacion muy altas en hardware de consumo.

El proposito principal del pack es ejecutar un modelo de lenguaje sin censura simultaneamente con ComfyUI en una tarjeta de 16 GB: la reserva de VRAM limita al LLM a unos 7,5 GB mientras deja libre la otra mitad para generacion de imagen y video. Los expertos enrutados estan cuantizados con STQ-Trellis PAIR1 a 2,25 bits por peso (8,58 GiB), mientras que el resto de componentes (tronco de atencion, tabla PLE de n-gramas, MTP, DFlash 2 y vision) conservan el empaquetado NVFP4 sin modificar.

Es relevante ahora porque la combinacion de cuantizacion extrema de expertos MoE, decodificacion especulativa MTP, cache KV NVFP4 y streaming del PLE desde disco permite sostener 128K de contexto en 7,5 GB de VRAM con tasas de 220-232 tok/s, cifras muy superiores a las alternativas GGUF de su categoria en la misma ventana de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (35B totales / ~3B activos), con atencion, tabla PLE de n-gramas, cabezal especulativo MTP, DFlash 2 y vision |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | 128K (131.072 tokens); la cache KV se gestiona de forma elastica |
| Tipos de cuantizacion | STQ-Trellis PAIR1 2,25 bpw en expertos enrutados; NVFP4 en tronco de atencion, tabla PLE, MTP, DFlash 2 y vision; cache KV NVFP4 |
| Idiomas soportados | Ingles (en), ruso (ru), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (unico fichero de 23,75 GiB), motor Basalt >= 0.7.3 |
| Tamano del repositorio | 25,5 GB |
| Fecha de creacion | 2026-12-13 |
| Descargas | 164.744 |
| Likes | 6 |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un Mixture-of-Experts con 35.000 millones de parametros totales y cerca de 3.000 millones activos por token. Sobre el se construyo la variante "abliterated" de orcarouter, que elimina los mecanismos de rechazo del modelo original; no se dispone de informacion sobre el procedimiento exacto de abliteracion ni sobre los datos de entrenamiento originales. El pack mantiene intactos, sin recuantizar, el tronco de atencion, la tabla PLE de n-gramas, el cabezal MTP, DFlash 2 y la torre de vision, que proceden del paquete NVFP4 de referencia.

La innovacion tecnica del empaquetado reside en la cuantizacion STQ-Trellis PAIR1 a 2,25 bits por peso aplicada exclusivamente a los expertos enrutados, el componente dominante en memoria. La inferencia usa decodificacion especulativa con el cabezal MTP (mas rapida y unos 0,5 GB mas ligera en VRAM que DFlash 2), cache KV en NVFP4 (unos 1 GB para 128K de contexto) y streaming directo desde NVMe de la tabla PLE de 10,7 GiB mediante `--ple-io direct`. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con niveles configurables de esfuerzo (`reasoning-effort`); segun el autor, el nivel `low` puntua igual que `high` o `xhigh` con menor latencia.
- Capacidades de codigo y generacion de respuestas largas, con decodificacion de 220-232 tok/s en el setup medido.
- Modo de razonamiento por peticion mediante el parametro `reasoning_effort`.
- El pack incluye vision, aunque no fue habilitada ni probada en la configuracion publicada; se activa con `--vision dynamic` a cambio de VRAM adicional.
- Compatibilidad de API con OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`).
- Multilingue con soporte declarado de ingles, ruso y otros idiomas.
- Modelo "abliterated" o uncensored: el autor no reporta rechazos con las mismas instrucciones que otros packs censurados rechazan.
- No se documenta explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Escritura creativa y narrativa sin filtros: el modelo genera historias largas a 220-232 tok/s con un contexto de 128K, suficiente para mantener arcos narrativos completos sin recortar el historial.
- Copiloto de programacion en local: el pack resuelve peticiones de codigo a 179 tok/s (medido en el test del autor), permitiendo asistencia de codigo sin depender de la nube y con politicas de contenido permisivas.
- Generacion de imagen y video con LLM activo en paralelo: con `--vram-reserve-mib 8400`, ComfyUI dispone de la mitad de la tarjeta mientras el LLM ocupa ~7,5 GB, evitando descargar el modelo entre renderizados.
- Investigacion sobre alineacion y censura: al ser un modelo abliterated, permite estudiar el comportamiento de rechazo y las diferencias de seguridad frente al Qwen4 original en un entorno reproducible.
- Despliegue monopeticion en estacion de trabajo: con `--max-running 1` y la API OpenAI-compatible, sirve a un investigador o desarrollador que necesita un unico usuario con razonamiento controlable.
- Experimentacion con cuantizacion extrema en MoE: el pack sirve como caso de estudio de STQ-Trellis PAIR1 y decodificacion especulativa MTP sobre GPU Blackwell de consumo.
- Prototipado multilingue en ingles y ruso: las llamadas pueden alternar idioma sin reentrenamiento ni reinicio del servidor.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos. Si incluye mediciones de rendimiento (KLD y velocidad de decodificacion) sobre una RTX 5080 de 16 GB con 30 GB de RAM y Linux:

| Metrica | Este pack | Alternativa |
|---|---|---|
| KLD frente al modelo original | 0,310 | 0,173 (STQ 2.500bpw-8GB) / 0,268 (STQ 2.000bpw-6GB-8GB) |
| Decodificacion en historia (tok/s) | 222 | 188 (STQ 2.500bpw) / 154 (STQ 2.000bpw) |
| Decodificacion en codigo (tok/s) | 179 | 89 (STQ 2.500bpw) / 132 (STQ 2.000bpw) |

| Modelo / motor (8 GB de tope) | Censura | tok/s | VRAM | RAM |
|---|---|---:|---:|---:|
| Este pack (abliterated, STQ 2,25 bpw, Basalt) | no | 220-232 | 7,4-7,8 GB | 16,6 GB |
| florian862-art Qwen4 STQ-2.5bpw-8GB (stock), Basalt | si | 171 | 7,4 GB | 12,6 GB |
| Qwen4 stock UD-IQ3_XXS (GGUF), PolyStrata | si | 114-118 | 7,5 GB | 16,2 GB |
| Qwen4 Unbound RCO-IQ3_XXS (GGUF), PolyStrata | no | 116 | 7,5 GB | no disponible |
| Inkling 2 Mini Heretic IQ3_S (GGUF), PolyStrata | no | 118 | ~7,5 GB | 14,9 GB |
| Inkling 2 Mini Uncensored NVFP4 (ykarout), Basalt | no | 75 | ~7,5 GB | 24,4 GB |

En el scenario de LLM concurrente con renderizado de video en ComfyUI, la model card presenta una tabla adicional que aparece truncada en la informacion disponible; el clip de video de referencia tarda unos 430 s con la tarjeta completa sin LLM. No hay datos comparativos completos para ese escenario.

## Requisitos de hardware

- GPU: NVIDIA Blackwell obligatoria para el motor oficial (RTX 50xx, sm_120). Existen forks de la comunidad para RTX 40xx (Basalt-Ada) y RTX 30xx (Basalt-Ampere), no probados por el autor.
- VRAM: el LLM cabe en ~7,5 GB con `--vram-reserve-mib 8400` en una tarjeta de 16 GB, dejando ~8,4 GB para ComfyUI. En una tarjeta real de 8 GB usar una reserva pequena (por ejemplo, `700`).
- RAM: 32 GB recomendados; ~17 GB de pico en solitario, ~27 GB mas swap en concurrencia con ComfyUI. Con `--ple-io ram` se requieren al menos 48 GB.
- Disco: NVMe recomendado; con `--ple-io direct` la tabla PLE de 10,7 GiB se lee de disco y no consume RAM ni VRAM.
- Motor: Basalt >= 0.7.3, compatible con `experts v8` / STQ PAIR1. No aplica vLLM, llama.cpp, Ollama ni TGI: el formato `.basalt` es especifico del motor.
- Requisito del fichero: un unico `Qwen4-35B-A3B-orcarouter-abl-STQ-2.25bpw.basalt` de 23,75 GiB, sha256 `36d469dce8369f365af56e94124ca03b262628100f789571bffb0797894c57b2`.
- Rendimiento medido: 220-232 tok/s de decodificacion con respuesta caliente de 600 tokens en solitario.
- Vision opcional con `--vision dynamic`, con coste adicional de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estrategia de cuantizacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este pack (svpak, orcarouter) | 35B MoE, ~3B activos | 128K | STQ-Trellis PAIR1 2,25 bpw + NVFP4 | 220-232 tok/s, KLD 0,310 | Apache-2.0 | HF, fichero `.basalt`, Basalt >= 0.7.3 |
| Qwen4-35B-A3B-Uncensored-STQ-2.500bpw-8GB (svpak) | 35B MoE | 128K | STQ 2,5 bpw | 188 tok/s, KLD 0,173 | Apache-2.0 | HF, Basalt |
| Qwen4-35B-A3B-Uncensored-STQ-2.000bpw-6GB-8GB (svpak) | 35B MoE | 128K | STQ 2,0 bpw | 154 tok/s, KLD 0,268 | Apache-2.0 | HF, Basalt |
| Qwen4 stock UD-IQ3_XXS (GGUF) | 35B MoE | 128K (no verificado en pack) | IQ3_XXS (GGUF) | 114-118 tok/s | Apache-2.0 | HF, PolyStrata |
| Inkling 2 Mini Uncensored NVFP4 (ykarout) | no disponible | no disponible | NVFP4 | 75 tok/s | no disponible | HF, Basalt |

Frentes al resto de packs del propio autor, este destaca en velocidad (222 frente a 188 tok/s en historia y 179 frente a 89 en codigo) pero con peor fidelidad al modelo original (KLD 0,310 frente a 0,173). Frente al GGUF IQ3_XXS de stock casi duplica la decodificacion con la misma ventana de memoria. Es el pack probado junto a ComfyUI; los dos mas recientes del autor no lo estan.

## Limitaciones y advertencias

- Sesgos y riesgos de contenido: el modelo es "abliterated" (uncensored) y el autor reporta ausencia de rechazos. No se han documentado evaluaciones de seguridad, sesgos ni tasas de alucinacion.
- Fidelidad: el KLD de 0,310 frente al modelo original es peor que el de los packs STQ 2.500bpw-8GB (0,173) y STQ 2.000bpw-6GB-8GB (0,268) del mismo autor.
- Hardware restringido: el motor oficial solo funciona en Blackwell; los forks para Ada y Ampere no estan probados por el autor.
- Formato propietario: solo Basalt (>= 0.7.3). No hay versiones GGUF, safetensors ni compatibles con vLLM, llama.cpp, Ollama o TGI.
- Concurrencia: la configuracion probada usa `--max-running 1`; no hay datos de throughput con varios usuarios.
- Vision no probada: el autor la deja desactivada en su setup y requiere VRAM adicional en concurrencia con ComfyUI.
- Memoria y disco: 32 GB de RAM en solitario, ~27 GB mas swap en concurrencia con ComfyUI; NVCC/NVMe practicamente obligatorio por la lectura de la tabla PLE de 10,7 GiB.
- Licencia Apache-2.0 declarada; el modelo base proviene de orcarouter y no se detalla si la abliteration cambia obligaciones de atribucion.
- Idiomas: soporte declarado de ingles, ruso y multilingue, pero sin datos comparativos de calidad por idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/svpak/Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Perfil del autor: https://huggingface.co/svpak
- Packs STQ de referencia (stock Qwen4): https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Fork Basalt-Ada (RTX 40xx): https://github.com/KurrynDev13/Basalt-Ada
- Fork Basalt-Ampere (RTX 30xx): https://github.com/dunkman/Basalt-Ampere
- Pack mas preciso (2.500bpw): https://huggingface.co/svpak/Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt
- Pack mas pequeno (2.000bpw): https://huggingface.co/svpak/Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt
