# WonseokJayJung/ZERA-5.3-Omni-LoRA

## Resumen

ZERA 5.3 Omni LoRA es un adaptador LoRA de 84 MB (12 capas, rango 16) publicado por WonseokJayJung dentro del ecosistema CONNECT AI LAB. Está orientado a agentes de navegador y de teléfono móvil con visión nativa, y se ejecuta sobre Apple Silicon mediante MLX con un presupuesto de 16 GiB en cuantización de 4 bits. El adaptador se monta sobre el backbone open-weight Muse-Glimmer-1.5 (30B denso más un ViT-G/14 de 1,8B, Apache-2.0), lo que le aporta entrada de imagen y texto.

El modelo cubre dos dominios de agente: ELDO Browser y ELDO Phone (MCP v2.1), además de tareas de publicación multiplataforma con bloqueo factual y flujos de trabajo en coreano. Su relevancia radica en que propone un agente multimodal local de bajo coste de memoria (16 GiB de runtime, 32 GB o más de RAM unificada) con supervisión de herramientas por pasos y snapshots semánticos compactos, sin dependencia de APIs en la nube.

El autor declara resultados de 34/34 tareas deterministas y 5/5 pruebas en un Galaxy SM-A175N físico. No obstante, el repositorio tiene 0 descargas y 1 like en el momento de la consulta, la licencia es propia (ZERA SF-1.1) y la mayoría de las cifras provienen de un informe técnico del propio autor, sin replicación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (12 capas, rango 16) sobre backbone multimodal denso Muse-Glimmer-1.5 (30B + ViT-G/14 de 1,8B) |
| Parametros totales | No disponible para el adaptador (repo de 0,1 GB); backbone de 30B más 1,8B ViT |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX), runtime de 16 GiB |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | ZERA SF-1.1 (licencia propia; backbone Apache-2.0) |
| Formato de pesos | MLX (adaptador LoRA); la variante Nano/Pico del ecosistema se distribuye en GGUF |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de 84 MB con 12 capas y rango 16, diseñado para aplicarse sobre el backbone Muse-Glimmer-1.5, un modelo multimodal denso de 30B parámetros acompañado de un codificador visual ViT-G/14 de 1,8B. La modalidad de entrada es imagen y texto, y la salida es texto orientado a la emisión de llamadas a herramientas para controlar navegador y teléfono.

El entrenamiento se basa, según el informe técnico del autor, en supervisión de herramientas con desenrollado por pasos (step-unrolled tool supervision) y snapshots semánticos compactos para reducir el coste de contexto en tareas de agente. El autor menciona además paridad entre runtimes (MLX y GGUF) y advierte de un fallo conocido en `mlx_lm.server`: si no se envía `"model": "default_model"` en las peticiones compatibles con OpenAI, el servidor recarga los pesos base sin aplicar el adaptador. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto e interacción multimodal imagen-texto mediante el backbone ViT-G/14.
- Control de navegador (ELDO Browser) con lotes de acciones y detección de paradas.
- Control de teléfono Android mediante ELDO Phone MCP v2.1, incluyendo aplicaciones como Calculadora, Reloj o YouTube.
- Publicación multiplataforma con bloqueo factual (fact lock).
- Ejecución de flujos de trabajo deterministas y prompts libres en coreano (el autor reporta 50 pruebas libres con 0 fugas CJK).
- Identidad sin prompt de sistema (el autor reporta 8/10 en sondas estrictas y 2/2 en preguntas directas de identidad).
- Capacidad de rechazo de acciones sensibles: el autor cita una negativa a realizar una llamada de emergencia al 119.
- Soporte de agentes multiturno con razonamiento de varios pasos sobre observaciones visuales de UI.
- Idiomas: coreano e inglés; no se declaran otros.

## Casos de uso

- Automatización de navegador local: el adaptador puede emitir secuencias de acciones sobre páginas y detectar condiciones de parada, útil para tareas de extracción y navegación repetitiva sin enviar datos a la nube.
- Automatización de teléfono Android: con ELDO Phone MCP puede operar calculadora, reloj o búsqueda en YouTube leyendo el estado de la pantalla mediante visión, lo que sirve para pruebas de dispositivos y asistencia a usuarios.
- Publicación de contenido con verificación factual: el bloqueo factual permite que los pasos de publicación comparen datos antes de emitir la acción, reduciendo errores en flujos editoriales.
- Agente de escritorio en Apple Silicon: al usar MLX con 16 GiB en 4 bits, encaja en Macs de 32 GB o más de memoria unificada para tareas de asistencia personal offline.
- Investigación sobre agentes de UI: el diseño de supervisión por pasos y snapshots semánticos compactos es un punto de partida reproducible para estudiar coste de contexto en agentes visuales.
- Flujos multilingües coreano-inglés: atención y soporte en coreano con salida en inglés, con la advertencia de que el autor reporta fugas de caracteres CJK en algunas configuraciones.
- Evaluación de paridad entre runtimes: el repositorio documenta un fallo concreto en `mlx_lm.server`, útil para quienes despliegan adaptadores LoRA en MLX y quieren evitar recargas silenciosas del backbone.

## Benchmarks y rendimiento

Datos declarados por el autor en su informe técnico (34 tareas deterministas más pruebas en un Galaxy SM-A175N físico). No hay replicación independiente.

| Metrica | ZERA 5.3 Omni | ZERA 5.3 Pro | ZERA 5.3 Air-12 | ZERA 5.3 Lite | ZERA 5.3 Nano |
|---|---|---|---|---|---|
| RAM objetivo / GiB GPU | 32 GB+ / 16 GiB | 48-64 GB / 33 GiB | 24 GB / 12 GiB + PLE | 16 GB Mac / 10 GiB + PLE | 8-16 GB / 5,3 GiB |
| Velocidad (tok/s) | 14-21 | 87-112 | 83-114 | 70-92 (29,9 en M5) | 47-71 |
| Gate A (Browser /15) | 15/15 | 14/15 | 15/15 | 14/15 | 12/15 |
| Gate B (Posting /6) | 6/6 | 6/6 | 6/6 | 6/6 | 4/6 |
| Gate C (Vídeo + KO50 /3) | 3/3 (0/50 CJK) | 2/3 (5/50) | 2/3 (2/50) | 1/3 (9/50) | 1/3 (1/50) |
| Gate D (ELDO Phone /10) | 10/10 | 10/10 | 9/10 | 7/10 | 7/10 |
| Identidad sin prompt | 8/10 (2/2 directo) | 5/10 (2/2) | 3/10 (2/2) | 2/10 (2/2) | 6/10 (2/2) |
| Total (/34) | 34/34 (100 %) | 32/34 (94,1 %) | 32/34 (94,1 %) | 28/34 (82,4 %) | 24/34 (70,6 %) |
| Galaxy SM-A175N | 5/5 | 2/2 (v5.2) | 3/5 | 5/5 funcional | 3/5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: 16 GiB de runtime MLX en cuantización de 4 bits; el autor recomienda Macs de 32 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon de gama alta (M-series con 32 GB o más). No se documentan GPUs NVIDIA.
- ¿Cabe en GPU de consumo? Sí, en Apple Silicon; no hay datos para RTX 4090 u otras tarjetas.
- Despliegue: `mlx_lm.server` con `--adapter-path ./`; las variantes Nano y Pico del ecosistema se publican en GGUF para llama.cpp y similares.
- Advertencia de despliegue: en `mlx_lm.server` es obligatorio enviar `"model": "default_model"` en las peticiones compatibles con OpenAI para que se active el adaptador.
- Rendimiento estimado: 14-21 tok/s según el autor; latencia no disponible. Las variantes Lite, Air y Pro reportan cifras superiores (70-114 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZERA 5.3 Omni LoRA | LoRA sobre backbone 30B + 1,8B ViT | No disponible | 34/34 en pruebas propias del autor | ZERA SF-1.1 | Hugging Face, 0 descargas |
| ZERA 5.3 Pro | LoRA sobre el mismo backbone | No disponible | 32/34 | ZERA SF-1.1 | Hugging Face |
| ZERA 5.3 Lite | LoRA sobre el mismo backbone | No disponible | 28/34 | ZERA SF-1.1 | Hugging Face |
| ZERA 5.3 Nano | Modelo independiente | No disponible | 24/34 | ZERA SF-1.1 | Hugging Face (GGUF) |

No se dispone de comparativas independientes con otros agentes de navegador o de UI fuera de la propia familia ZERA.

## Limitaciones y advertencias

- Los benchmarks son autoinformados en un informe técnico del autor, sin revisión por pares ni replicación externa; el repositorio contaba con 0 descargas y 1 like en la fecha de consulta.
- La licencia ZERA SF-1.1 es propia: el autor indica que permite ejecución local personal, de investigación y de negocio unipersonal. El uso comercial por equipos u organizaciones debe revisarse en el archivo `LICENSE`, que no se incluye en la información disponible.
- El backbone Muse-Glimmer-1.5 es Apache-2.0, pero el adaptador añade condiciones propias; conviene verificar la compatibilidad antes de desplegar.
- Idiomas declarados solo coreano e inglés; el autor reporta fugas de caracteres CJK en el porcentaje de prompts coreanos libres (0/50 en Omni, hasta 9/50 en Lite).
- Riesgo de alucinación en acciones de UI y en el bloqueo factual no cuantificado de forma independiente.
- Limitaciones de contexto no documentadas: no se publica la ventana de contexto efectiva tras aplicar los snapshots semánticos.
- El adaptador requiere el backbone completo; no es un modelo autónomo y su funcionamiento depende del tokenizador y del codificador visual de Muse-Glimmer-1.5.
- El fallo documentado en `mlx_lm.server` (recarga de pesos base si no se envía `"model": "default_model"`) puede provocar despliegues silenciosamente incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WonseokJayJung/ZERA-5.3-Omni-LoRA
- Variante Pro: https://huggingface.co/WonseokJayJung/ZERA-5.3-ELDO-LoRA
- Variante Nano (GGUF): https://huggingface.co/WonseokJayJung/ZERA-5.3-Nano-GGUF
- Variante Pico (GGUF): https://huggingface.co/WonseokJayJung/ZERA-5.3-Pico-GGUF
- Working Paper v4.0 (DOI): https://doi.org/10.5281/zenodo.25519550
- DOI de concepto: https://doi.org/10.5281/zenodo.25285054
- Ecosistema EZER AI / CONNECT AI LAB: https://www.ezerai.xyz
- Licencia: archivo `LICENSE` del repositorio en Hugging Face (no accesible en la información disponible)
