# rkcth/Muse-Glimmer-1.5-30B-Radiance-Omni

## Resumen

Muse-Glimmer-1.5-30B-Radiance-Omni es un paquete de inferencia en formato `.omni` (versión v1.0, empaquetado con Radiance Omni v3.1.0) publicado por el usuario rkcth sobre el modelo base Muse-Glimmer-1.5-30B. Se trata de una cuantización KTQ `m500-tp1` (5.000 bits por peso, KLD 0.0046) que integra en un único fichero autoverificable los pesos trellis-cuantizados, la torre de visión ViT-G/14 y un borrador especulativo DFlash2 por difusión de bloques (`d=15`).

El objetivo del artefacto es ofrecer un despliegue "plug-and-play" multimodal (image-text-to-text) en una sola GPU de 32 GB, con 22,88 GiB de VRAM residente y hasta 128K tokens de contexto usando caché KV en `i8`. El autor reporta una media de 80,16% en cinco benchmarks y una tasa de aprobación total del 86,40% (1.144/1.324) sobre el mismo hardware, superando en +3,17 puntos porcentuales a la versión stock con la misma cuantización.

Es relevante porque demuestra una estrategia de optimización de inferencia local (cuantización de bajo bit, decodificación especulativa y perfiles de control embebidos) orientada a GPUs de consumo y estaciones de trabajo AMD RDNA4 y NVIDIA Blackwell, sin depender de infraestructura de servidor dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Muse-Glimmer-1.5-30B) con torre de visión ViT-G/14 y borrador especulativo DFlash2 por difusión de bloques (`d=15`) |
| Parametros totales | 30B (según el nombre del modelo base; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (131.072, con caché KV en `i8`) |
| Tipos de cuantizacion | KTQ `m500-tp1` (5.000 bpw, KLD 0.0046); el repositorio menciona también EXL3 en las etiquetas, pero no se detalla su uso en este artefacto |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.omni` v1.0 (un único fichero de 25,19 GiB / 27.052.630.592 bytes, SHA-256 `b412628cfe99ce675b291973c2146a70a7f9fbeb254208a11bff9db41bec993a`); pesos internos en formato `.rad` trellis-cuantizado |

## Arquitectura y entrenamiento

El artefacto no describe el entrenamiento del modelo base, sino el proceso de cuantización y empaquetado. Los pesos se cuantizan mediante KTQ en el esquema `m500-tp1` a 5.000 bits por peso, con una divergencia KL de 0,0046 respecto al modelo original. Se incluye la torre de visión ViT-G/14 para tareas image-text-to-text y un borrador especulativo DFlash2 (`d=15`) con verificación por bloques (`draft-verify: block`) y acoplamiento activado (`draft-coupling: on`), lo que permite decodificación especulativa sobre el modelo cuantizado.

El contenedor embebe perfiles HATS de la versión v3.1.0. El perfil `auto` (por defecto) aplica un `think_exit` consciente de canal con etiqueta `<|eom|>` y `reserve_output_tokens=2048`, sin dirección residual sobre los pesos, para evitar bucles de razonamiento y respuestas vacías. El perfil `auto_uncensored` es opcional por petición y aplica una proyección Rank-1 de rechazo en las capas L14..38 (escala 1.0), derivada de `alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction` (Apache-2.0). Los valores por defecto verificados incluyen caché KV en `i8`, embeddings y torre de visión en RAM, y muestreo oficial con T=1.0, top_p=1.0 y min_p=0.005.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Modo de razonamiento con esfuerzo configurable (`reasoning_effort="high"` en las evaluaciones) y etiquetas think gestionadas por el perfil `auto`.
- Decodificación especulativa integrada mediante DFlash2, con verificación por bloques.
- Perfil opcional `auto_uncensored` activable por petición mediante el campo `control_vector` en la API `/v1/chat/completions`.
- API compatible con el esquema de chat completions de OpenAI (`/v1/chat/completions`) servida por Radiance Omni.
- Capacidades multilingües: no disponible.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local multimodal en una sola GPU de 32 GB: el contenedor `.omni` arranca con un único comando Docker y configura automáticamente caché KV en `i8`, borrador especulativo y perfiles HATS, lo que simplifica la puesta en marcha de un asistente de visión y texto en estaciones de trabajo AMD RDNA4 o NVIDIA Blackwell.
- Análisis de documentos e imágenes con contexto largo: con 128K tokens de ventana, el modelo puede procesar informes extensos acompañados de figuras o capturas y responder preguntas sobre el conjunto completo en una sola pasada.
- Asistente de programación con razonamiento extendido: los resultados reportados en LiveCodeBench v6 (84,57% con el perfil `auto` frente a 72,57% en stock) lo sitúan como candidato para generación y revisión de código en entornos locales sin conexión a servicios en la nube.
- Resolución de problemas matemáticos y de razonamiento: el 93,33% reportado en AIME con el perfil `auto` indica utilidad en tareas de matemáticas competitivas y razonamiento multi-paso, con `reasoning_effort="high"`.
- Evaluación y benchmarking de cuantizaciones: el artefacto incluye métricas reproducibles (semilla 42, muestreo fijo) y verificación de integridad con `omni-cvec verify`, lo que lo hace adecuado como referencia para comparar esquemas de cuantización sobre el mismo modelo base.
- Servicio de chat con control de contenido por petición: la API permite activar o desactivar el perfil `auto_uncensored` por solicitud (`control_vector`), útil en entornos de investigación que necesitan comparar comportamientos con y sin dirección de rechazo sin reiniciar el servidor.
- Prototipado de agentes con decodificación especulativa: el borrador DFlash2 acoplado y la verificación por bloques reducen la latencia de generación en secuencias largas, escenario habitual en bucles de razonamiento y llamadas encadenadas.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el mismo hardware (AMD Radeon AI PRO R9700, 1× 32 GB, dos instancias independientes `tp=1`, caché KV `i8`, `draft-coupling=on`, `draft-verify=block`, `reasoning_effort="high"`, T=1.0, top_p=1.0, min_p=0.005, seed=42, max_tokens=16384). La única diferencia entre columnas es el perfil de control: desactivado (stock) frente a `auto` embebido.

| Benchmark | Muse 1.5 Stock `m500-tp1` | Muse 1.5 Omni v3.1.0 `m500-tp1` | Delta |
|---|---:|---:|---:|
| LiveCodeBench v6 | 72,57% | 84,57% | +12,00 pp |
| AIME | 88,33% | 93,33% | +5,00 pp |
| IFEval | 95,93% | 95,93% | 0,00 pp |
| Media 5 benchmarks | 76,99% | 80,16% | +3,17 pp |
| Tasa de aprobación total (1.144/1.324) | no disponible | 86,40% | no disponible |

El autor indica además que las respuestas vacías pasan de 45 a 0, que no hay fugas del parser y que la mejora global es estadísticamente significativa (p = 0,0170); para LiveCodeBench v6 se reporta p = 1,9 × 10⁻⁵. La tabla original de la model card está truncada en la información proporcionada, por lo que no se dispone de las filas restantes de los cinco benchmarks.

## Requisitos de hardware

- VRAM estimada: 22,88 GiB residentes en una GPU de 32 GB con embeddings y torre ViT-G/14 en RAM; el fichero ocupa 25,19 GiB en disco.
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA4, 32 GB) y NVIDIA RTX 5090 (Blackwell, 32 GB) con `tp=1`; también compatible con NVIDIA RTX PRO 6000 (96 GB) para residencia completa en VRAM.
- No cabe en GPU de 16 GB según el propio autor, que remite a otros artefactos (`qwen3.8-27b-exl3-3.50bpw-16gb-v1.omni` o `nemochonk-nano-95b-a7b-iq8r-v1.omni` con 64 GB de RAM).
- Despliegue: imágenes Docker `ghcr.io/rkcth/radiance-omni:v3.1.0` (AMD) y `ghcr.io/rkcth/radiance-omni:blackwell-v3.1.0` (NVIDIA), con configuración opcional mediante `radiance.yaml` y parámetros `--max-model-len 131072 --max-num-seqs 4`.
- Verificación de integridad: `omni-cvec verify muse-glimmer-1.5-30b-ktq-m500-tp1-v1.omni --full`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Radiance-Omni (este) | 30B (KTQ 5,00 bpw) | 128K | 80,16% media 5 benchmarks; 86,40% tasa de aprobación | Apache-2.0 | Contenedor `.omni` en Hugging Face, 25,19 GiB |
| Muse-Glimmer-1.5-30B stock `m500-tp1` | 30B | no disponible | 76,99% media 5 benchmarks | no disponible | Referencia de comparación en la propia model card |
| `qwen3.8-27b-exl3-3.50bpw-16gb-v1.omni` | 27B (EXL3 3,50 bpw) | no disponible | no disponible | no disponible | Citado como alternativa para GPUs de 16 GB |
| `nemochonk-nano-95b-a7b-iq8r-v1.omni` | 95B (A7B, IQ8R) | no disponible | no disponible | no disponible | Citado como alternativa para GPUs de 16 GB con 64 GB de RAM |

Los dos artefactos alternativos se mencionan únicamente como opciones para hardware de 16 GB; no se proporcionan sus métricas ni sus especificaciones completas.

## Limitaciones y advertencias

- Requiere una GPU de al menos 32 GB; no es desplegable en GPUs de consumo de 16 GB ni en configuraciones sin suficiente memoria del sistema para alojar embeddings y torre de visión en RAM.
- El perfil `auto_uncensored` aplica una proyección de rechazo sobre capas L14..38; su uso tiene implicaciones éticas y de cumplimiento que deben evaluarse antes de exponerlo en producción.
- El perfil `auto` introduce un `think_exit` con `<|eom|>` y `reserve_output_tokens=2048`, lo que modifica el comportamiento de razonamiento respecto al modelo stock; los resultados de benchmarks corresponden a esa configuración concreta.
- Los benchmarks reportados proceden del propio autor, con una única semilla (42) y un conjunto de 1.324 elementos; no se dispone de replicación independiente.
- La model card no detalla sesgos conocidos, riesgos de alucinación, cobertura idiomática ni restricciones adicionales más allá de la licencia Apache-2.0.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.
- El artefacto depende del runtime Radiance Omni v3.1.0 y de su imagen Docker; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- El modelo base es una cuantización de un modelo de terceros; la trazabilidad del entrenamiento original no está documentada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/rkcth/Muse-Glimmer-1.5-30B-Radiance-Omni
- Repositorio Radiance Omni: https://github.com/rkcth/radiance-omni
- Repositorio upstream Radiance: https://codeberg.org/StillDeadcode/radiance
- Dirección de rechazo referenciada: `alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction` (Apache-2.0; sin URL directa en la información proporcionada)
- Imagen Docker AMD: `ghcr.io/rkcth/radiance-omni:v3.1.0`
- Imagen Docker NVIDIA Blackwell: `ghcr.io/rkcth/radiance-omni:blackwell-v3.1.0`
