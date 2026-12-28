# ridloabelian/Indonesian-Islamic-Edge-AI-All-Devices

## Resumen

Indonesian-Islamic-Edge-AI-All-Devices es un espacio de agregación y despliegue publicado por el usuario ridloabelian en Hugging Face, concebido como un punto único de acceso a su suite de modelos neuro-simbólicos orientados a RegTech indonesio e IA islámica. No se trata de un único modelo con pesos propios, sino de un hub que enumera artefactos heterogéneos (modelos MLX, ONNX, LiteRT, contenedores REST y datasets de evaluación) junto con comandos de descarga y un manifiesto de metadatos enrutables.

El objetivo declarado es ejecutar modelos de forma local en dispositivos con recursos limitados, desde navegadores con 0 GB de instalación hasta smartphones con 4-6 GB de RAM, portátiles Apple Silicon con 8-24 GB y servidores VPS con 256 MB de RAM, sin dependencia de APIs en la nube. La propuesta combina modelos generativos con "guards" deterministas (HalalGuard, MuamalahGuard, HisabGuard, LembagaGuard) que actúan como capas de validación simbólica sobre dominios normativos: certificación halal (BPJPH y fatuas MUI), finanzas islámicas (DSN-MUI y OJK DSN), ilmu falak (cálculo de qibla y astronomía islámica) y protección de datos indonesia (UU PDP y PP 33/2026).

La relevancia actual radica en que la model card documenta que los LLM puros de 8B obtienen resultados muy bajos en estas tareas normativas (42,1 % de media en cuatro suites de 200 ítems), mientras que las capas deterministas alcanzan el 100 % en el mismo conjunto. El repositorio declara licencia Apache 2.0, soporte para indonesio, inglés y árabe, y referencia dos preprints de arXiv (2612.31735 y 2612.34617).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hub multiartefacto; no es un único modelo. Incluye transformadores (Qwen3-4B, Gemma, Nemotron, Qwen 9B, Whisper Base) y capas deterministas neuro-simbólicas |
| Parametros totales | No disponible de forma agregada; los artefactos enlazados cubren desde 4B hasta 9B (Gemma-SEA-LION-v5-E2B, Nemotron-SEA-LION-v5-E4B, Qwen-SEA-LION-v5-9B, Qwen3-4B Guard, Whisper Base) |
| Parametros activos | No disponible (los artefactos referenciados no son MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX, INT4 LiteRT, ONNX (precision no especificada en la model card) |
| Idiomas soportados | Indonesio (id), inglés (en), árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX, ONNX, LiteRT (`.litertlm`), contenedores OCI (`cr.hf.co`), datasets JSONL; manifiesto `manifest.json` con `checksums.sha256` |

## Arquitectura y entrenamiento

El hub agrupa artefactos producidos o convertidos por el autor, según su nota de transparencia, en organizaciones comunitarias de Hugging Face (`litert-community`, `mlx-community`, `onnx-community`, `hugging-science`). Los modelos base identificados son:

- **TamengNusa mmBERT Guard ONNX** (300,8 MB): clasificador basado en mmBERT ejecutado con ONNX Runtime, orientado a CPU de borde y navegador (2-4 GB de RAM), descrito como "guardrail" para contenido indonesio.
- **TamengNusa Qwen3-4B Guard INT4** (2,19 GB): modelo Qwen3 de 4B cuantizado en INT4 y empaquetado en LiteRT `.litertlm` para Android e iOS.
- **Qur'anic Arabic Whisper Base MLX** (137 MB): Whisper Base ajustado para árabe coránico, en formato MLX Audio para Apple Silicon.
- **Gemma-SEA-LION-v5-E2B-MLX-4bit** (3,31 GB): variante Gemma E2B en 4-bit MLX, ejecutable con `mlx-vlm`.
- **Nemotron-SEA-LION-v5-E4B-MLX-4bit** (3,91 GB): Nemotron E4B en 4-bit MLX, para `mlx-lm`.
- **Qwen-SEA-LION-v5-9B-MLX-4bit** (5,54 GB): Qwen 9B en 4-bit MLX, para `mlx-vlm`.
- **Islamic Guards Zero-Dep HTTP REST API** (~55 MB): contenedor con la API REST autocontenida de los guards deterministas HalalGuard, MuamalahGuard y HisabGuard, y presumiblemente LembagaGuard, ejecutable en VPS de 256 MB.

No se proporcionan en la información disponible datos sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones de atención o decodificación. Los dos preprints citados (**NusaStack v2.4 & NusaBench 1.0**, arXiv:2612.31735, y **Turath-Nusantara**, arXiv:2612.34617) describen, según sus títulos, un benchmark Unicode 16.0 en entorno limpio y un toolkit neuro-simbólico para kitab kuning, pegon, jawi y pesantren makna gandul, lo que sugiere énfasis en escritura arabo-javanesa y validación simbólica sobre texto normativo.

## Capacidades

- Generación de texto multilingüe en indonesio, inglés y árabe mediante los modelos SEA-LION convertidos a MLX y LiteRT.
- Validación determinista de cumplimiento halal (HalalGuard), finanzas islámicas (MuamalahGuard), ilmu falak y qibla (HisabGuard) y normativa PDP indonesia (LembagaGuard).
- Reconocimiento de voz en árabe coránico con Whisper Base en MLX.
- Capacidades multimodales a través de los modelos invocados con `mlx-vlm` (Gemma-SEA-LION-v5-E2B y Qwen-SEA-LION-v5-9B); la model card no detalla las tareas concretas.
- Ejecución local en dispositivos de borde con enrutamiento por RAM, incluido un playground HTML/JS de 9 pestañas y 0 MB de instalación.
- API REST autocontenida en contenedor Docker para exponer los guards en servidores de baja capacidad.
- Suite de evaluación reproducible: 800 ítems JSONL en cuatro benchmarks validados.
- No se documentan en la información disponible tool calling, function calling, uso como agente multi-paso ni modo de razonamiento explícito.

## Casos de uso

- **Verificación de cumplimiento halal en aplicaciones de consumo:** integrar HalalGuard como microservicio en un flujo de moderación de etiquetas o descripciones de productos; según la model card, alcanza 100 % en HalalBench-ID v0.1 frente al 55,5 % de Qwen3-8B-4bit.
- **Asistente financiero conforme a DSN-MUI y OJK:** usar MuamalahGuard como capa de validación de respuestas en un chatbot bancario; obtiene 100 % en SyariahFin-Bench ID v0.1 según los datos del autor, frente al 51 % del LLM puro.
- **Cálculo de orientación y calendario islámico:** HisabGuard como componente determinista en apps móviles de qibla o calendario; 100 % en FalakBench-ID v0.1 frente al 44 % del LLM puro.
- **Cumplimiento de UU PDP en sistemas de atención al ciudadano:** LembagaGuard en un pipeline de validación normativa antes de responder consultas regulatorias; 100 % en IndoRegBench-PDP v0.1 frente al 18 % del LLM QR3-8B.
- **Transcripción de recitación coránica en local:** Qur'anic Arabic Whisper Base MLX (137 MB) en un Mac con 8 GB de RAM para transcripción offline sin enviar audio a servicios externos.
- **Despliegue de chatbot en smartphone sin nube:** TamengNusa Qwen3-4B Guard INT4 (2,19 GB) empaquetado en `.litertlm` para aplicaciones Android/iOS con 4-6 GB de RAM, ideal para casos donde no se puede salir de la red local.
- **Evaluación y benchmark reproducible:** sincronizar los 800 ítems con `hf buckets sync` y ejecutar la suite en un pipeline CI para validar que una actualización del modelo no degrada el cumplimiento normativo.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden a los cuatro benchmarks propios del autor, medidos en Apple M4 con `mlx-community/Qwen3-8B-4bit`, 200 ítems por suite y 0 errores de parseo en Halal/SyariahFin/Falak.

| Benchmark | LLM puro (Qwen3-8B-4bit) | Guard determinista | Dataset |
|---|---:|---:|---|
| HalalBench-ID v0.1 (BPJPH y fatuas MUI) | 55,5 % (111/200) | 100,0 % (`HalalGuard`) | `ridloabelian/halalbench-id` |
| SyariahFin-Bench ID v0.1 (DSN-MUI y OJK DES) | 51,0 % (102/200) | 100,0 % (`MuamalahGuard`) | `ridloabelian/syariahfin-bench-id` |
| FalakBench-ID v0.1 (ilmu falak y qibla) | 44,0 % (88/200) | 100,0 % (`HisabGuard`) | `hugging-science/falakbench-id` |
| IndoRegBench-PDP v0.1 (UU PDP y PP 33/2026) | 18,0 % (36/200) | 100,0 % (`LembagaGuard`) | `ridloabelian/indoregbench-pdp` |
| **Media macro (800 ítems)** | **42,1 %** | **100,0 %** | Hub interactivo |

No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM y RAM estimadas (según tamaños declarados):** Whisper Base MLX 137 MB; TamengNusa mmBERT Guard ONNX 300,8 MB; API REST de guards ~55 MB de imagen y ejecutable en VPS con 256 MB+ de RAM; TamengNusa Qwen3-4B Guard INT4 2,19 GB; Gemma-SEA-LION-v5-E2B-MLX-4bit 3,31 GB (Mac de 8 GB); Nemotron-SEA-LION-v5-E4B-MLX-4bit 3,91 GB (Mac de 16-24 GB); Qwen-SEA-LION-v5-9B-MLX-4bit 5,54 GB (Mac de 16-24 GB).
- **GPU recomendadas:** Apple Silicon M-series (M4 es la plataforma de las mediciones publicadas). El hub no cita requisitos para NVIDIA A100, H100 ni RTX 4090.
- **Consumer GPU:** los modelos de 137 MB a 3,9 GB pueden ejecutarse en Mac con 8 GB o más de memoria unificada; en smartphones de 4-6 GB de RAM se recomienda el artefacto LiteRT de 2,19 GB. No se documenta compatibilidad con GPUs consumer NVIDIA.
- **Opciones de despliegue:** `mlx-lm` y `mlx-vlm` para Apple Silicon; Google LiteRT para Android/iOS; ONNX Runtime para navegador y CPU de borde; Docker con `cr.hf.co/ridloabelian/islamic-guards-api:latest` y `hf download`/`hf buckets sync` para el contenido auxiliar.
- **Latencia y throughput:** no se aportan cifras en la información disponible.

## Comparativa con modelos similares

| Modelo comparado | Tipo | Parametros | Contexto | Rendimiento descrito | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Indonesian-Islamic-Edge-AI-All-Devices | Hub de artefactos (MLX/ONNX/LiteRT/Docker) | 4B-9B en modelos base referenciados | No disponible | 100 % en 4 suites propias vía guards; 42,1 % LLM puro | Apache 2.0 | Hugging Face (este repositorio; 0 descargas, 0 likes) |
| Qwen3-8B-4bit (`mlx-community`) | LLM cuantizado 4-bit | 8B | No disponible en la información | 55,5 % / 51,0 % / 44,0 % / 18,0 % en las mismas suites | Apache 2.0 | mlx-community |
| Gemma-SEA-LION-v5-E2B-MLX-4bit | LLM 4-bit MLX | E2B | No disponible | No publicado | No disponible | Repositorio del autor |
| TamengNusa Qwen3-4B Guard INT4 | LLM 4B guardrail LiteRT | 4B | No disponible | No publicado | No disponible | `litert-community` |

La comparativa detallada con modelos de la misma categoría (guards simbólicos para cumplimiento islámico o normativo en indonesio) no está disponible en la información consultada.

## Limitaciones y advertencias

- **Resultados auto-reportados:** los benchmarks son creados y evaluados por el propio autor; no hay comparativa independiente ni revisión por pares confirmada en la información disponible.
- **Cobertura normativa reducida:** los datasets tienen 200 ítems por suite; el 100 % de los guards deterministas no implica cobertura universal de la normativa, solo del conjunto de evaluación.
- **Riesgo de alucinación en la parte generativa:** los LLM puros usados en los baselines caen hasta el 18 % en IndoRegBench-PDP, por lo que no se recomienda usar el modelo generativo sin capa de validación en contextos regulatorios.
- **Idiomas limitados:** solo indonesio, inglés y árabe; no se declaran otros idiomas.
- **Contexto y arquitectura no documentados:** no hay información sobre longitud de contexto, datos de entrenamiento ni procesos de alineación.
- **Licencia:** Apache 2.0 en el repositorio; las licencias de los modelos base referenciados (Gemma, Qwen, Nemotron) deben verificarse por separado antes de uso comercial.
- **Estado del repositorio:** 0 descargas y 0 likes a fecha de consulta; el ecosistema citado debe evaluarse con cautela por su escasa adopción pública.
- **Dependencias de plataforma:** los artefactos MLX requieren Apple Silicon; LiteRT requiere Android/iOS; ONNX Runtime no garantiza el mismo rendimiento en todas las CPUs.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ridloabelian/Indonesian-Islamic-Edge-AI-All-Devices
- Playground neuro-simbólico (9 pestañas): https://huggingface.co/spaces/ridloabelian/mizan-takhrij-playground
- Hub interactivo de benchmarks: https://huggingface.co/spaces/ridloabelian/islamic-guards-benchmark-hub
- TamengNusa mmBERT Guard ONNX: https://huggingface.co/onnx-community/tamengnusa-mmbert-guard-ONNX
- TamengNusa Qwen3-4B Guard LiteRT: https://huggingface.co/litert-community/tamengnusa-qwen3-4b-guard-litert-lm
- Whisper Base árabe coránico MLX: https://huggingface.co/mlx-community/whisper-base-ar-quran-mlx
- Gemma-SEA-LION-v5-E2B-MLX-4bit: https://huggingface.co/ridloabelian/Gemma-SEA-LION-v5-E2B-MLX-4bit
- Nemotron-SEA-LION-v5-E4B-MLX-4bit: https://huggingface.co/ridloabelian/Nemotron-SEA-LION-v5-E4B-MLX-4bit
- Qwen-SEA-LION-v5-9B-MLX-4bit: https://huggingface.co/ridloabelian/Qwen-SEA-LION-v5-9B-MLX-4bit
- Contenedor API REST de guards: https://huggingface.co/containers/ridloabelian/islamic-guards-api
- Bucket de benchmarks: https://huggingface.co/buckets/ridloabelian/islamic-ai-benchmarks
- Dataset HalalBench-ID: https://huggingface.co/datasets/ridloabelian/halalbench-id
- Dataset SyariahFin-Bench ID: https://huggingface.co/datasets/ridloabelian/syariahfin-bench-id
- Dataset FalakBench-ID: https://huggingface.co/datasets/hugging-science/falakbench-id
- Dataset IndoRegBench-PDP: https://huggingface.co/datasets/ridloabelian/indoregbench-pdp
- Artículo técnico (blog): https://huggingface.co/blog/ridloabelian/islamic-indonesian-neuro-symbolic-benchmarks-mlx
- Colección de 10 ítems: https://huggingface.co/collections/ridloabelian/indonesian-regtech-and-islamic-neuro-symbolic-ai-suite-6b29a96cdb19b869525be46d
- Preprint NusaStack v2.4 y NusaBench 1.0: https://arxiv.org/abs/2612.31735
- Preprint Turath-Nusantara v0.2: https://arxiv.org/abs/2612.34617
