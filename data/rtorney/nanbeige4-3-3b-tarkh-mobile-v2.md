# RTorney/Nanbeige4.3-3B-Tarkh-Mobile-v2

## Resumen

Nanbeige4.3-3B-Tarkh-Mobile-v2 es una cuantización agresiva del modelo Nanbeige4.3-3B, publicada por el usuario RTorney bajo el formato propietario `.tarkh` (TARKH001) y el motor Tarkh v2.0. El objetivo es ejecutar un transformer denso de 4.170 millones de parámetros en dispositivos móviles y de borde sin GPU discreta, con un peso total de 1,65 GiB (3,40 bits por peso), lo que supone un 36,5 % menos de tamaño que una cuantización `Q4_K_M` convencional (2,60 GiB).

El modelo base es un transformer denso con arquitectura "looped" de 44 capas lógicas (2 pasadas × 22 capas) y sin poda (0 % pruned). La cuantización combina TVQ (vector trellis quantization) con PV-Tuning y asigna precisión por rol: TVQ2 para las proyecciones MLP principales, TVQ3 para atención y MLP protegidas, TVQ4 para `lm_head`, INT8 para embeddings y BF16/FP32 exacto para las RMSNorm. Se distribuye junto a un borrador especulativo `DF2P v2` de 264 MiB.

Su relevancia radica en que demuestra que una compresión sub-3,5 bits puede mantener el 100 % de acierto en una batería de 16 tareas de tool calling multilingüe, aunque con degradación notable en MMLU (42,72 % frente a 59,74 % del BF16) y GSM8K (35,00 % frente a 67,00 %), un compromiso que el propio autor documenta explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso "looped" (44 capas lógicas = 2 × 22), sin poda |
| Parametros totales | 4,17 B (4.170 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 128K (según la model card) |
| Tipos de cuantizacion | TVQ2 (38,0 %), TVQ3 (37,5 %), TVQ4 (12,2 %), INT8 (12,2 %), BF16/FP32 exacto en RMSNorm (<0,1 %); 3,40 bpw en total |
| Idiomas soportados | Multilingüe (no se detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` (TARKH001, 1,65 GiB) + `.pack` especulativo DF2P v2 (264 MiB) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea un transformer denso con arquitectura "looped": 22 capas físicas que se recorren dos veces, dando 44 capas lógicas, con 4.170 millones de parámetros sin poda. Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo; el autor no publica detalles sobre el dataset, el número de tokens ni si hubo RLHF o DPO en el modelo base.

La innovación técnica de esta variante es el esquema de cuantización por rol: TVQ (vector trellis quantization) con PV-Tuning aplicado de forma diferenciada a cada componente, más un decodificador especulativo `DF2P v2` de 3 capas con lista corta multilingüe de 16K tokens embebida y verificación 100 % sin pérdida. El autor reporta un delta de perplejidad de +0,79 % frente a BF16 en un conjunto held-out de 6 dominios, divergencia KL de 0,4373 y acuerdo top-1/top-5 de 76,07 %/94,61 %. El motor de ejecución es Tarkh v2.0 (C++20, `quanta_core`), orientado a CPU ARM64 (Android, iOS, Raspberry Pi 5).

## Capacidades

- Generación de texto en modo conversacional y completado.
- Tool calling / function calling multilingüe: 16/16 (100 %) en la batería de evaluación del autor, con 100 % de JSON válido, nombre de herramienta correcto y argumentos exactos.
- Razonamiento multi-paso y agentes: soportado parcialmente; el rendimiento en tareas aritméticas multi-paso (GSM8K 35 %) es bajo.
- Capacidades multilingües: la lista corta del borrador especulativo es multilingüe de 16K tokens, pero no se detalla el conjunto de idiomas.
- Decodificación especulativa integrada mediante el paquete `DF2P v2` con verificación sin pérdida.
- Ejecución en CPU sin GPU (ARM64: Android, iOS, Raspberry Pi 5).
- No se mencionan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente local en móvil Android o iOS: el modelo cabe en 1,65 GiB y se ejecuta solo en CPU, por lo que puede integrarse en aplicaciones nativas para respuestas offline sin conexión a la nube, con tool calling fiable para acciones locales (calendario, contactos, ajustes).
- Automatización de dispositivos de borde en Raspberry Pi 5: con 8–16 GB de RAM y contexto de hasta 128K, sirve para agentes domésticos que interpretan comandos en lenguaje natural y llaman a funciones del sistema.
- Enrutamiento de herramientas en pipelines sin GPU: la tasa del 100 % en tool calling con JSON válido lo hace apto como capa de selección de función en entornos donde no hay acelerador.
- Prototipado y demos offline: útil para mostrar un LLM funcional en hardware de 4–6 GB sin dependencias de red.
- Evaluación de cuantizaciones: sirve como referencia reproducible para comparar esquemas de compresión sub-3,5 bits frente a BF16 y GGUF.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en el dispositivo, evita enviar datos a servicios externos, adecuado para asistentes personales con datos sensibles.
- Generación de código ligera en entornos embebidos: HumanEval del 15,24 % (96,2 % del BF16) permite autocompletado básico, no generación de código complejo.

## Benchmarks y rendimiento

Resultados publicados por el autor (protocolo congelado `seed=42`, `sha256=e5a5ec12`; generativos ejecutados en `quanta_core` con `temp=0.0, top_k=1`):

| Variante | Tamano | MMLU (1.140) | ARC-C (1.172) | HellaSwag (1.000) | WinoGrande (1.267) | Media 4-bench | GSM8K (200) | HumanEval (164) | PPL WT2 60×512 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 oficial | 7,77 GiB | 59,74 ± 1,45 % | 47,70 ± 1,46 % | 61,60 ± 1,54 % | 58,25 ± 1,39 % | 56,82 % | 67,00 ± 3,32 % | 15,85 ± 2,85 % | 34,987 |
| Q4_K_M oficial | 2,60 GiB | 58,16 ± 1,46 % | 47,95 ± 1,46 % | 60,80 ± 1,54 % | 58,64 ± 1,38 % | 56,39 % | 62,50 ± 3,42 % | 14,02 ± 2,71 % | 30,806 |
| Q3_K_M comunidad | 2,02 GiB | 52,02 ± 1,48 % | 40,53 ± 1,43 % | 58,60 ± 1,56 % | 58,25 ± 1,39 % | 52,35 % | 51,00 ± 3,53 % | 15,85 ± 2,85 % | 33,649 |
| Tarkh v2.0 | 1,65 GiB | 42,72 ± 1,47 % | 41,38 ± 1,44 % | 53,60 ± 1,58 % | 57,85 ± 1,39 % | 48,89 % | 35,00 ± 3,37 % | 15,24 ± 2,81 % | 37,931 |

Tool calling en vivo (16 tareas multilingües, greedy `temp=0.0`, plantilla HF nativa, vocabulario completo):

| Variante | Tamano | Acierto | JSON valido | Nombre herramienta | Argumentos exactos | Abstención |
|---|---:|---:|---:|---:|---:|---:|
| Tarkh v2.0 | 1,65 GiB | 16/16 (100,0 %) | 100,0 % | 100,0 % | 100,0 % | 100,0 % |
| BF16 oficial | 7,77 GiB | 15/16 (93,8 %) | 100,0 % | 100,0 % | 92,3 % | 100,0 % |
| Q4_K_M oficial | 2,60 GiB | 15/16 (93,8 %) | 100,0 % | 100,0 % | 92,3 % | 100,0 % |
| Q3_K_M comunidad | 2,02 GiB | 14/16 (87,5 %) | 92,3 % | 92,3 % | 84,6 % | 100,0 % |

Fidelidad frente a BF16: delta de perplejidad +0,79 %, KL 0,4373, acuerdo top-1 76,07 %, top-5 94,61 %.

## Requisitos de hardware

- VRAM/RAM para inferencia: 1,65 GiB de pesos más 264 MiB del paquete especulativo; el autor indica que cabe en teléfonos de 4–6 GB y Raspberry Pi 5 de 8–16 GB, con espacio para contexto de 128K.
- GPU recomendadas: no requiere GPU; el motor está orientado a CPU ARM64.
- Cabe en GPU de consumo: no aplica directamente; el formato `.tarkh` no se distribuye como GGUF ni safetensors estándar.
- Opciones de despliegue: motor Tarkh v2.0 (`quanta_core`, C++20) con paquete `DF2P v2` para decodificación especulativa; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|---|
| Nanbeige4.3-3B Tarkh v2.0 | 4,17 B denso | 128K | 42,72 % | 15,24 % | Apache 2.0 | `.tarkh` (1,65 GiB) |
| Nanbeige4.3-3B BF16 | 4,17 B denso | 128K | 59,74 % | 15,85 % | Apache 2.0 | BF16 (7,77 GiB) |
| Nanbeige4.3-3B Q4_K_M | 4,17 B denso | 128K | 58,16 % | 14,02 % | Apache 2.0 | GGUF (2,60 GiB) |
| Nanbeige4.3-3B Q3_K_M | 4,17 B denso | 128K | 52,02 % | 15,85 % | Apache 2.0 | GGUF (2,02 GiB) |

El autor menciona además `MiniCPM5-15B` (4,04 GiB) y `Qwen4-35B` (8,79 GiB) como alternativas para dispositivos de 8–12 GB, sin publicar datos comparativos detallados.

## Limitaciones y advertencias

- Degradación severa en MMLU (42,72 % frente a 59,74 % del BF16) y GSM8K (35,00 % frente a 67,00 %): no es adecuado para razonamiento complejo ni aritmética multi-paso.
- La perplejidad en el conjunto WT2 es peor que la del BF16 y la del Q4_K_M (37,931 frente a 34,987 y 30,806).
- El formato `.tarkh` es propietario y solo lo soporta el motor Tarkh v2.0; no es compatible con llama.cpp, vLLM ni Ollama, lo que limita su portabilidad.
- La model card no detalla sesgos conocidos, idiomas exactos ni riesgos de alucinación.
- El autor advierte de que no pretende superar a cuantizadores establecidos (Unsloth, Bartowski, llama.cpp); la comparativa es interna.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del motor Tarkh v2.0 puede implicar restricciones o requisitos adicionales no detallados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/Nanbeige4.3-3B-Tarkh-Mobile-v2
- Repositorio Tarkh v2.0: https://github.com/RubenTorney/tarkh
- Documento de calidad: https://github.com/RubenTorney/tarkh/blob/main/docs/QUALITY-PAPER-v2.md
- Protocolo de benchmarks: https://github.com/RubenTorney/tarkh/blob/main/benchmarks/QUALITY-PROTOCOL.md
- Modelo base: Nanbeige/Nanbeige4.3-3B (referenciado en la model card; sin URL directa en la información proporcionada)
