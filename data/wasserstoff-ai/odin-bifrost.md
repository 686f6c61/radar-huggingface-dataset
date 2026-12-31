# Wasserstoff-AI/odin-bifrost

## Resumen

Odin-Bifröst es un motor de generación de vídeo de código abierto publicado por Wasserstoff Innovation bajo licencia Apache 2.0, disponible en Hugging Face como `Wasserstoff-AI/odin-bifrost`. No es un modelo entrenado desde cero, sino un pipeline orquestado sobre pesos base de la familia Wan (Wan2.2-I2V-A14B, Wan2.2-S2V-14B, Wan2.1-VACE-14B y Wan2.2-TI2V-5B) que combina generación de vídeo, imagen-a-vídeo, lip-sync guiado por audio, superresolución y control 3D.

La versión `v2.0-wip` (Path B) sustituye el flujo anterior de marioneta 3D por fotograma y máscara bucal 2D por un pipeline "keyframe-first" de 14B: Wan2.2-I2V-A14B para locomoción y acción (MoE de 27B con 14B activos, cuantizado en FP8 con swap perezoso de expertos) y Wan2.2-S2V-14B para diálogo sin máscara facial, usando `wav2vec2-large-xlsr-53` como codificador de audio.

Su relevancia radica en que empaqueta en un único repositorio (3,9 GB) herramientas que normalmente se despliegan por separado: control de primer y último fotograma, lip-sync de cuadro completo, auditoría automática de rostro/boca/manos, superresolución FlashVSR y puntuación de atención multimodal para 1080p a 24 fps. Está orientado a escenas estilizadas (cartoon 3D, anime 2D, claymation) y a contenido en hindi, con soporte declarado de inglés, hindi y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de difusión vídeo sobre Wan (Wan2.2-I2V-A14B MoE, Wan2.2-S2V-14B, Wan2.2-TI2V-5B, Wan2.1-VACE-14B) con LoRA y codificador de audio `wav2vec2-large-xlsr-53` |
| Parametros totales | 27B en el componente Wan2.2-I2V-A14B (MoE); 14B en Wan2.2-S2V-14B; 5B en Wan2.2-TI2V-5B |
| Parametros activos | 14B (Wan2.2-I2V-A14B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 con dequantizacion en GPU (componente I2V-A14B); no se detallan otras |
| Idiomas soportados | en, hi, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, PyTorch (`library_name: pytorch`) |

## Arquitectura y entrenamiento

El modelo se organiza como un pipeline modular (`bifrost/pathb/pipeline.py`) que delega cada tarea en un especialista neuronal. Para acción y locomoción emplea Wan2.2-I2V-A14B, un modelo de difusión vídeo con arquitectura mixture-of-experts de 27B parámetros totales y 14B activos, cargado en FP8 con dequantización en GPU y swap perezoso de expertos para encajar en 48 GB de VRAM; incluye decodificación VAE por teselas y bloqueo de primer y último fotograma. Para diálogo emplea Wan2.2-S2V-14B, que toma audio codificado con `wav2vec2-large-xlsr-53` y genera movimiento facial completo (ojos, dientes, boca y cabeza) sin pegar una máscara bucal 2D sobre el fotograma. El nivel rápido usa Wan2.2-TI2V-5B a 1280×704 y 24 fps, con ampliación posterior a 1920×1056 mediante FlashVSR-v1.1.

No se documenta en la información disponible el volumen de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO; el autor no entrena los modelos base, sino que aporta LoRA, herramientas de control y verificación. Entre las innovaciones técnicas declaradas destacan el arnés de auditoría por fotograma (`bifrost/qa/stage1_audit.py`) para rostro, boca y manos, la representación 3DGS de escena neutral (`bifrost/scene3d/rendered_scene_3dgs.py`), el control de esqueleto de 96 huesos implementado en Rust con Vulkan (`bifrost-stage-rs`) para corregir artefactos de marcha y, en la versión 1.0, gestos de cuerpo y manos a partir de un único fotograma de plano medio.

## Capacidades

- Generación de texto a vídeo y de imagen a vídeo con bloqueo simultáneo de primer y último fotograma.
- Generación de vídeo guiada por audio con lip-sync de cuadro completo y sin máscara facial, incluyendo dientes, ojos y movimiento de cabeza.
- Sincronización labial y de habla en hindi, con soporte declarado de inglés y multilingüe.
- Superresolución de vídeo a 1080p mediante FlashVSR-v1.1.
- Control de movimiento y locomoción con esqueletos articulados de 96 huesos (rigs vestidos) implementados en Rust y Vulkan.
- Control 3D y representación de escenas mediante gaussianas 3D (3DGS).
- Auditoría automática de calidad por fotograma (rostro, boca, manos).
- Ajuste fino mediante LoRA sobre los modelos base Wan.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso: es un modelo generativo de vídeo, no un modelo de lenguaje conversacional.

## Casos de uso

- Producción de diálogo sincronizado en hindi: el pipeline toma una imagen de personaje y una pista de voz y genera un plano con movimiento facial y labial completo sin máscara bucal, adecuado para doblaje de escenas ya rodadas o generadas.
- Series animadas y contenido infantil estilizado: los dominios cartoon 3D, anime 2D y claymation obtienen resultados limpios sin el efecto de valle inquietante típico del fotorrealismo humano, con identidad de personaje bloqueada y 73 a 81 fotogramas auditados en los ejemplos publicados.
- Previsualización rápida de planos (animática): el nivel de 5B a 1280×704 y 24 fps con ampliación FlashVSR permite iterar sobre un plano de 3,4 s en aproximadamente 2 minutos 47 segundos, útil para validar encuadre antes de gastar cómputo con el modelo de 14B.
- Publicidad y vídeo de producto con superresolución: el bloque FlashVSR-v1.1 lleva salidas de 1280×720 a 1080p, lo que permite generar en resolución moderada y entregar piezas Full HD.
- Locomoción y animación de personajes: el control con rigs de 96 huesos y `motion_physics_v3` corrige articulaciones invertidas y marcha robótica, pensado para secuencias de caminar, girar y sentarse con continuidad de identidad.
- Prototipado de escenas multi-plano: el repositorio incluye un ejemplo de historia de parque en 1080p con transición de plano abierto a primer plano con diálogo sincronizado, reutilizable como plantilla para cortometrajes.
- Investigación en vídeo generativo: la inclusión de arneses de auditoría por fotograma y de scripts de verificación facilita medir artefactos de boca, manos y rostro de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta métricas internas de sus demos, no comparables con suites estándar:

| Métrica interna | Valor reportado |
|---|---|
| Fotogramas auditados, cartoon 3D (Wan2.2-I2V-A14B, 1080p 24 fps) | 81/81 limpios |
| Fotogramas auditados, anime 2D (Wan2.2-S2V-14B, 24 fps) | 73/73 |
| Fotogramas auditados, claymation (Wan2.2-S2V-14B, 24 fps) | 70/70 |
| Tiempo de generación, nivel 5B + FlashVSR a 1920×1056 | ~2 min 47 s para 81 fotogramas (3,4 s) |
| Resolución y duración del clip de referencia 5B | 1280×704 @ 24 fps, 81 fotogramas |

## Requisitos de hardware

- VRAM estimada: el pipeline Path B está diseñado para 48 GB de VRAM mediante FP8 con dequantización en GPU y swap perezoso de expertos para Wan2.2-I2V-A14B (27B totales, 14B activos); Wan2.2-S2V-14B y el nivel 5B requieren menos, aunque el autor no publica cifras exactas por componente.
- GPU recomendadas: A100 80 GB o H100 80 GB para el pipeline de 14B con holgura; A6000 o L40S de 48 GB como mínimo para el modo con swap de expertos. No se confirma funcionamiento en GPU de consumo.
- GPU de consumo: no hay datos que confirmen ejecución en RTX 4090 (24 GB) u otras tarjetas de consumo para los componentes de 14B; el componente Wan2.2-TI2V-5B es el candidato más razonable, pero no se documenta su consumo de VRAM.
- Opciones de despliegue: PyTorch con los módulos propios del repositorio (`bifrost/fill/wan22_i2v_14b.py`, `bifrost/fill/wan22_s2v_14b.py`, `bifrost/pathb/pipeline.py`), FlashVSR-v1.1 para superresolución y el componente `bifrost-stage-rs` en Rust sobre Vulkan para el control de esqueletos. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, coherente con un modelo de difusión vídeo y no de lenguaje.
- Latencia y throughput: única cifra publicada, ~2 min 47 s para un clip de 81 fotogramas a 1920×1056 con el nivel 5B más FlashVSR.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| Odin-Bifröst (este) | 27B MoE / 14B activos + 14B S2V + 5B TI2V | 1080p @ 24 fps; contexto no disponible | Apache 2.0 | Hugging Face, 15 descargas, 0 likes |
| Wan2.2-I2V-A14B (base, Wan-AI) | 27B MoE / 14B activos | no disponible en esta ficha | según model card de Wan-AI | Hugging Face |
| Wan2.2-S2V-14B (base, Wan-AI) | 14B | audio a vídeo, no disponible | según model card de Wan-AI | Hugging Face |
| Wan2.2-TI2V-5B (base, Wan-AI) | 5B | 1280×704 @ 24 fps en los ejemplos | según model card de Wan-AI | Hugging Face |

Frente a sus modelos base, Odin-Bifröst no mejora la arquitectura generativa, sino que añade orquestación, auditoría de calidad, superresolución, control 3D y una capa de LoRA orientada al hindi y a estilos estilizados. No se dispone de datos de rendimiento objetivo que permitan afirmar ventaja cuantitativa sobre los modelos base.

## Limitaciones y advertencias

- Estado del proyecto: la versión vigente es `2.0-wip` (trabajo en progreso); el propio autor reconoce limitaciones abiertas.
- Continuidad de atrezo: en sus ejemplos fotorrealistas falta continuidad de objetos entre planos (un libro en el primer plano).
- Movimiento de manos: desenfoque en movimiento rápido de manos a la tasa base de 16 fps.
- Identidad de personaje: necesita más ajuste fino y trabajo de LoRA para mantener la identidad entre planos.
- Audio de ejemplo: la demo del plano 2 usa audio de marcador de posición.
- Fotorrealismo humano: los dominios estilizados se recomiendan explícitamente porque el fotorrealismo humano produce artefactos de valle inquietante.
- Riesgo de alucinación y sesgo: no se documentan evaluaciones de sesgo ni tasas de error; al ser un modelo generativo de vídeo, puede producir anatomías, texto en escena y físicas incoherentes.
- Idioma: la documentación y las demos se centran en hindi e inglés; otros idiomas no están validados.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias y condiciones de los modelos base Wan y del codificador `wav2vec2-large-xlsr-53` antes de desplegar.
- Cómputo: el pipeline principal exige 48 GB de VRAM, lo que excluye GPUs de consumo para el nivel de 14B.
- Madurez: 15 descargas y 0 likes indican un proyecto muy reciente sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Wasserstoff-AI/odin-bifrost
- Web del autor: https://thewasserstoff.com
- Modelos base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers, https://huggingface.co/Wan-AI/Wan2.2-S2V-14B, https://huggingface.co/Wan-AI/Wan2.1-VACE-14B, https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Recursos y demos del repositorio (rutas relativas de la model card): `assets/pathb_v2/stylized/odin_bifrost_v2_stylized_reel_1080p_24fps.mp4`, `assets/pathb_v2/park_story_pathb_final_1080p.mp4`, `assets/pathb_v2/shot01_flf_720p.mp4`, `assets/pathb_v2/shot02_ananya_cu_1080p.mp4`, `assets/v5_3_market_scene_hindi_conversation_25fps_FlashVSR_1080p.mp4`, `assets/v5_fast5b_market_720p_24fps_FlashVSR_HD.mp4`
- No se han encontrado paper, blog técnico ni repositorio independiente en la información disponible.
