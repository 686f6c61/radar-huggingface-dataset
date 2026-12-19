# toonist/AnuLM-Omni-400M

## Resumen

AnuLM-Omni-400M es un modelo multimodal "any-to-any" de 456 millones de parámetros (232 millones activos por token) desarrollado por toonist, diseñado para cubrir en un único decoder las tareas de chat, respuesta sobre pasajes, clasificación de intenciones, reconocimiento de voz en inglés e hindi, y descripción y respuesta visual sobre imágenes. La arquitectura es un transformer decoder con mezcla de expertos (MoE) de 20 capas y dimensión oculta 1024, entrenado desde cero para hindi, inglés y Python, y posteriormente ajustado de forma conjunta en las siete tareas.

El modelo destaca por su enfoque de eficiencia: en lugar de mantener copias separadas del decoder para cada habilidad (hasta cinco en versiones anteriores del proyecto), consolida todas en un solo modelo de 456M parámetros que puede exportarse a ExecuTorch para ejecutarse en CPU arm64 de teléfonos Android con cuantización mixta int8/int4 (508 MB). Para las modalidades no textuales utiliza dos proyectores entrenados (12,6M para audio, con pooling de 4 frames de Whisper; y otro para parches SigLIP con pooling 2x2) que conectan encoders congelados externos: Whisper-small para audio y SigLIP vit_base_patch16_siglip_224 para imagen.

Es relevante ahora porque demuestra que un modelo pequeño con MoE puede cubrir múltiples modalidades y tareas en un solo checkpoint, con licencia CC BY-SA 4.0 y datos de entrenamiento con permisos comerciales, apuntando a escenarios de despliegue en dispositivo (on-device) para usuarios de hindi e inglés, incluyendo código mixto hinglish.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con mezcla de expertos (MoE), 20 capas, hidden 1024 |
| Parametros totales | 456.391.056 (456M) |
| Parametros activos | 232M por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (pesos publicados); exportacion ExecuTorch con cuantizacion mixta int8/int4 (508 MB) |
| Idiomas soportados | hindi (hi), ingles (en); codigo mixto hinglish en adaptadores de agente |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors; ExecuTorch (.pte) para movil |
| Vocabulario | 61.445 ids (32.768 texto + ids de control de audio e imagen) |
| Encoders externos | Whisper-small (MIT, congelado) para audio; SigLIP vit_base_patch16_siglip_224 (Apache 2.0, congelado) para imagen |
| Modelo base | toonist/AnuLM-Base-v2-400M |
| Tamano del repo | 2,6 GB |
| Pipeline | any-to-any |

## Arquitectura y entrenamiento

El decoder es un transformer MoE de 20 capas con dimensión oculta 1024 y vocabulario de 61.445 ids que integra tokens de control para audio e imagen. El modelo se entrenó desde cero sobre un corpus que combina fineweb-edu, fineweb-2 Hindi (ODC-BY), Wikipedia en hindi (CC BY-SA), Python de codeparrot-clean, OpenCodeInstruct (CC BY 4.0) y opc-sft-stage1. Tras el preentrenamiento, se ajustó de forma simultánea sobre las siete tareas del sistema (chat, lectura sobre pasajes, clasificación de intenciones, ASR en inglés e hindi, captioning y VQA).

La integración multimodal se realiza mediante dos proyectores entrenados que mapean las salidas de encoders congelados al espacio del decoder: un proyector de audio de 12,6M parámetros que agrupa 4 frames de Whisper en una posición del decoder, y un proyector de imagen que aplica pooling 2x2 sobre parches de SigLIP. Whisper-small se carga con faster-whisper y SigLIP con timm. Sobre el modelo base se han publicado adaptadores LoRA (r 32, sobre atención) para uso como agente: `agent_multistep_v16` y `agent_multistep_v17`, orientados a selección de herramientas y razonamiento multi-paso con pasos de calculadora. La exportación a ExecuTorch mantiene paridad de argmax del 100 % con el modelo PyTorch.

## Capacidades

- Generación de texto conversacional en hindi e inglés, con soporte de contexto multi-turno.
- Respuesta a preguntas sobre pasajes (lectura extractiva/comprensiva) en inglés y hindi.
- Clasificación de intención de mensajes (BANKING77 en inglés, MASSIVE hi-IN en hindi).
- Reconocimiento automático de voz (ASR) en inglés e hindi, con soporte de streaming en hindi mediante sherpa-onnx.
- Descripción de imágenes (captioning) y respuesta visual a preguntas (VQA) sobre fotos.
- Capacidad "any-to-any": combinación de entrada/salida texto, audio e imagen en un mismo modelo.
- Soporte de tool calling y uso como agente multi-paso mediante adaptadores LoRA (`agent_multistep_v16`, `agent_multistep_v17`), incluyendo razonamiento con pasos de calculadora.
- Capacidad de ejecución en dispositivo (on-device) en Android arm64 CPU con cuantización int8/int4.
- Cobertura de código mixto hinglish en tareas de selección de herramientas (adaptador v17).

## Casos de uso

- Asistente de voz en dispositivo para usuarios de hindi: el modelo integra ASR en hindi (con sherpa-onnx para streaming) y generación de respuesta en un único checkpoint de 508 MB exportado a ExecuTorch, adecuado para apps Android sin conexión.
- Atención al cliente con clasificación de intenciones: la tarea `intent_banking77` (F1 85,0) y `intent_massive_hi` (80,33) permiten enrutar mensajes entrantes a intenciones predefinidas en inglés e hindi antes de escalar a un sistema mayor.
- Sistema de preguntas y respuestas sobre documentación: la tarea de lectura sobre pasajes (SQuAD en inglés, MLQA en hindi) permite construir un lector extractivo sobre artículos o bases de conocimiento, con la ventaja de un solo modelo para ambos idiomas.
- Descripción y accesibilidad de imágenes: el modelo genera captions (loss de validación 2,9986) y responde preguntas sobre fotos (VQA acc 12,6), útil en apps de accesibilidad o catalogación de imágenes en dispositivo.
- Agente móvil con herramientas: los adaptadores `agent_multistep_v16`/`v17` habilitan razonamiento multi-paso con calculadora (98,9-99,1 % de acierto en validación) y selección de herramientas (87,0-93,6 %), útil para asistentes que ejecutan acciones como temporizadores o consultas.
- Dictado y transcripción bilingüe en inglés e hindi: el ASR integrado (WER 7,9 % en inglés; 41,9 % de media en hindi) permite transcribir audio en ambas lenguas sin cargar un modelo Whisper completo en el dispositivo.
- Prototipado de investigación en modelos MoE pequeños y multimodalidad: al ser un modelo compacto con código, scripts de datos y app de demostración públicos, sirve como base para experimentar con proyectores multimodales y destilación de tareas.

## Benchmarks y rendimiento

El model-index oficial no declara resultados (`results: []`), pero la model card incluye mediciones propias del autor sobre los pesos publicados (copia bfloat16 exportada, ejecución de 2026-11-06). Se reproducen tal cual:

| Medida | Omni | Modelo de chat de partida | Modelo separado anterior | Umbral | Pasa |
|---|---|---|---|---|---|
| chat_heldout_loss | 3,2555 | 3,146 | - | <= 3,3 | si |
| read_squad_en | 37,8 | - | 57,2 (pointer reader) | >= 30,0 | si |
| read_mlqa_hi | 11,9 | - | - | - | - |
| intent_banking77 | 85,0 | 5,0 | 89,0 (Decide adapter) | >= 80,0 | si |
| intent_massive_hi | 80,33 | 3,0 | - | - | - |
| wer_en | 7,9 | - | 7,1 (asr_en_v3) | <= 9,0 | si |
| wer_hi_fleurs | 41,6 | - | 36,5 (asr_hi_v3); 39,6 (v5) | <= 43,0 | si |
| wer_hi_kathbath | 31,1 | - | 37,0 (asr_hi_v3); 24,9 (v5) | - | - |
| wer_hi_mucs | 53,0 | - | 79,2 (asr_hi_v3); 55,6 (v5) | - | - |
| wer_hi_mean | 41,9 | - | 50,9 (asr_hi_v3); 40,0 (v5) | <= 50,9 | si |
| vqa_acc | 12,6 | - | - | >= 10,0 | si |
| caption_heldout_loss | 2,9986 | - | - | - | - |

Resultados de los adaptadores de agente en validación (no test):

| Medida | v16 | v17 |
|---|---|---|
| Razonamiento con pasos de calculadora | 98,9 % (638/645) | 99,1 % |
| Seleccion de herramienta (hindi, ingles) | 87,0 % | 93,6 % |
| Seleccion de herramienta (hindi, ingles, hinglish) | - | 93,6 % |
| Seleccion de herramienta (solo hinglish) | 71,6 % | 88,8 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint bfloat16 ocupa aproximadamente 0,9 GB en pesos (456M parámetros); el repo completo ocupa 2,6 GB. En cuantización mixta int8/int4 el artefacto ExecuTorch es de 508 MB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM puede cargar el modelo en bfloat16; para lotes grandes se recomienda RTX 4090 o superior. En servidor, A100/H100 son suficientes con margen amplio, aunque el modelo está claramente optimizado para despliegue pequeño.
- Cabe en GPU consumer: sí, en tarjetas de gama media como RTX 3060/4060 con 8 GB o incluso inferiores con cuantización.
- Opciones de despliegue: PyTorch (pesos safetensors), ExecuTorch (`v16/anulm.pte`, `v17/anulm.pte`) para Android arm64 CPU, y faster-whisper/timm para los encoders congelados. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card indica que la app Android ejecuta el modelo en CPU arm64 del teléfono (OPPO) y que las comprobaciones de v16 pasan todas, pero no se publican cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos externos en la información proporcionada. Como referencia interna del propio autor, la model card compara la versión unificada Omni con los modelos separados anteriores del proyecto (por ejemplo, `asr_en_v3` con WER 7,1 % frente al 7,9 % de Omni; `asr_hi_v3` con WER medio 50,9 % frente al 41,9 % de Omni; el pointer reader con F1 57,2 frente al 37,8 de Omni en SQuAD). No hay comparaciones con modelos de terceros de tamaño similar (por ejemplo, modelos MoE pequeños o modelos multimodales compactos) en la información disponible.

## Limitaciones y advertencias

- Riesgo de alucinación: el modelo es pequeño (456M) y de entrenamiento desde cero; la loss de chat en held-out (3,2555) y el F1 de lectura en hindi (11,9 en MLQA hi) indican margen de mejora en precisión y fidelidad.
- Rendimiento en hindi inferior al inglés: el WER medio en hindi es 41,9 %, con casos como MUCS en 53,0 %, muy por encima del WER inglés (7,9 %). El VQA accuracy (12,6 %) es bajo en términos absolutos.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar usos con documentos largos.
- Idiomas: solo hindi e inglés están declarados; el soporte de hinglish aparece únicamente en los adaptadores de agente, no en el modelo base.
- Licencia: CC BY-SA 4.0, que exige atribución y compartir bajo la misma licencia las obras derivadas; conviene revisar implicaciones para uso comercial de adaptaciones. Los datos de entrenamiento tienen permisos comerciales según el autor, con distintas licencias por fuente (CC BY-SA, CC BY, Apache 2.0, ODC-BY).
- Despliegue móvil: la versión v17 aún no tiene comprobaciones en dispositivo (OPPO); v16 es la build probada en teléfono hasta la fecha. La app requiere colocar los archivos en `Android/data/ai.anulm.mobile/files/`.
- Dependencias externas congeladas: Whisper-small (MIT) y SigLIP (Apache 2.0) se cargan aparte mediante faster-whisper y timm; su disponibilidad y licencias deben gestionarse por separado.
- El proyecto no está afiliado a AI4Bharat, BharatGen ni al Gobierno de India, según aclara el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/toonist/AnuLM-Omni-400M
- Modelo base: https://huggingface.co/toonist/AnuLM-Base-v2-400M
- Repositorio GitHub del proyecto AnuLM (rama `restructure`): https://github.com/MOBIRIZER-TECHNOLOGY/AnuLM
- App de demostración referenciada: `anulm/apps/app_omni.py` dentro del repositorio anterior
- sherpa-onnx (librería opcional de ASR en streaming para hindi): https://github.com/k2-fsa/sherpa-onnx
