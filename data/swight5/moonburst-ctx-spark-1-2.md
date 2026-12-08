# Swight5/Moonburst-CTX-Spark-1.2

## Resumen

Moonburst CTX Spark 1.2 es un bundle multimodal publicado por Chuck Lee (usuario Swight5) que combina un backbone Qwen4-35B-A3B afinado con una serie de especialistas de vision, audio, OCR, grounding y reconstruccion 3D. El paquete se distribuye en formato MLX para Apple Silicon y suma aproximadamente 45,9 GB repartidos entre el cerebro principal (Qwen4-35B-A3B en variantes Balanced y PLE-Q8_0) y modulos auxiliares compactos en 4 bits. Se presenta como una actualizacion de la version 1.1 con mejoras medidas en pruebas internas de retencion.

El modelo resuelve el problema de disponer de un pipeline multimodal completo (percepcion visual, reconocimiento de voz, OCR, grounding de frases, reconstruccion 3D incremental) sobre hardware de consumo Apple, sin depender de servicios en la nube. La relevancia actual radica en que integra componentes de terceros bajo licencias permisivas (Apache-2.0 y MIT) y excluye explicitamente donantes con licencias no comerciales o AGPL.

La arquitectura subyacente es un transformer MoE (Qwen4-35B-A3B) con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, complementado con un bridge multimodal anclado por KL, un decoder 3D disperso y cabezas especializadas. La informacion publica no detalla la longitud de contexto nativa del backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con especialistas multimodales acoplados |
| Parametros totales | 35 mil millones (backbone) + especialistas compactos |
| Parametros activos | aproximadamente 3 mil millones (backbone MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PLE-Q8_0 (GGUF), especialistas en 4-bit MLX, FP16 MLX para depth/pose |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX, GGUF, safetensors, .strata |
| Tamano del repo | aproximadamente 45,9 GB (segun model card) |
| Libreria | mlx |
| Fecha de publicacion | 2026-12-08 |

## Arquitectura y entrenamiento

El nucleo es Qwen4-35B-A3B, un modelo de mezcla de expertos con 35B parametros totales y unos 3B activos por token, afinado en una variante denominada Balanced y empaquetado junto a un cerebro PLE-Q8_0 de 21,76 GB. Sobre ese backbone se monta un bridge multimodal Qwen 4 anclado por KL con DoRA, que conecta las representaciones visuales y auditivas con el espacio de tokens del modelo de lenguaje. La model card menciona ademas un modulo MTP (multi-token prediction) y un componente Loop en safetensors.

Los especialistas incluidos cubren vision rapida (SigLIP-4Block), grounding de frases con SAM-2.1, deteccion de escritura con Sharpness-FCN v5, audicion transitoria con cuatro expertos, reconocimiento de voz open-vocabulary y OCR con anclaje KL estricto. Para la parte 3D se integran geometria Molmo3-8B, cabeza RF-DETR-large, decoder TRELLIS.2-4B de O-Voxel disperso y un modulo de profundidad metrica y pose 6-DoF en FP16 MLX. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento sobre el backbone Qwen4-35B-A3B.
- Comprension visual multimodal con front-end SigLIP-4Block de baja latencia (2,99 ms por decision en frio de 20, 28,551 ms en p95).
- OCR de texto regular, irregular, artistico, manuscrito, cadenas de digitos, VQA de escena y documentos, y extraccion de informacion clave.
- Grounding de frases con SAM-2.1 (IoU@0.50 medido de 38/100 en ref_test all100).
- Reconocimiento de voz open-vocabulary y clasificacion de eventos sonoros (ESC-50 22/32, 192/192 comandos, 264/264 procedimientos).
- Deteccion de escritura visible mediante Sharpness-FCN v5.
- Profundidad metrica y pose 6-DoF en tiempo real (0,967 ms por frame a 256x256 en Metal).
- Construccion incremental de mundos 3D en glTF 2.0 (.glb) con Q&A espacial.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Digitalizacion de documentos: el modulo OCR v5 permite extraer texto de facturas, formularios y documentos escaneados con un rendimiento medido de 31/81 exactos en documentos retenidos, adecuado para pipelines de ingestion documental en local.
- Accesibilidad auditiva: el sistema de audicion transitoria con cuatro expertos clasifica eventos sonoros y comandos de voz (192/192 comandos reconocidos), util para subtitulado en tiempo real o alertas sonoras en entornos domesticos.
- Reconstruccion 3D de interiores: el modulo world3d genera archivos .glb incrementales a partir de capturas de camara, permitiendo escanear habitaciones y consultar la escena mediante preguntas espaciales en lenguaje natural.
- Robotica y navegacion asistida: la combinacion de profundidad metrica y pose 6-DoF a 0,967 ms por frame en Apple Silicon habilita odometria visual y mapeo en dispositivos con chip M-series.
- Analisis de imagenes medicas o tecnicas con grounding: el modulo SAM-2.1 permite localizar frases descriptivas sobre la imagen (38/100 en IoU@0.50), util para anotacion asistida y verificacion de regiones de interes.
- Asistentes multimodales en local: al ejecutarse integramente en MLX sobre Apple Silicon, el bundle sirve para desplegar un asistente que ve, oye y razona sin enviar datos a la nube, relevante en entornos con requisitos de privacidad.
- Investigacion en percepcion multimodal: los especialistas compactos en 4-bit permiten experimentar con combinaciones de vision, audio y 3D en un solo repositorio con licencia permisiva.

## Benchmarks y rendimiento

| Benchmark | Split / tamano | Resultado |
|---|---|---|
| OCRBench | test completo (1.000 preguntas) | 836/1.000 (83,6%) |
| MathVista | testmini (1.000 preguntas) | 509/1.000 (50,9%) |
| MMMU-Pro | vision-only (1.730 preguntas) | 333/1.730 (19,25%) |
| Bateria calibrada 461 decisiones | 461 retenidas | 384/461 (83,3%, ECE 0,02248) |
| SAM-2.1 grounding | ref_test all100 | 38/100 (IoU medio 0,4099) |
| ESC-50 audicion | 32 clips | 22/32 (+15,8% vs v2) |
| Comandos de voz | 192 comandos | 192/192 |
| Procedimientos de voz | 264 | 264/264 |
| Speech open-vocab | 10 utterances | 10/10 |
| OCR estricto KL | 81 documentos retenidos | 31/81 exactos (NLL 0,6536) |
| OCRBench-100 estratificado | 100 preguntas | 79/100 |
| Profundidad y pose 6-DoF | 256x256, p95 | 0,967 ms por frame |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el bundle completo ocupa aproximadamente 45,9 GB, por lo que requiere al menos 48 GB de memoria unificada para cargar todos los componentes.
- El backbone Balanced.strata (22,64 GB) y el PLE-Q8_0 (21,76 GB) pueden cargarse por separado si se necesita un perfil mas ligero.
- GPU recomendadas: chips Apple Silicon de gama alta (M2 Ultra, M3 Max, M4 Max) con 48 GB o mas de memoria unificada. No se menciona soporte para CUDA en la informacion disponible.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) por el tamano agregado del bundle, aunque el backbone en cuantizaciones mas agresivas podria evaluarse por separado.
- Opciones de despliegue: MLX (libreria principal), llama.cpp/Ollama para el componente GGUF PLE-Q8_0, y scripts propios del repositorio para los modulos world3d y depth/pose.
- Latencia medida: 2,99 ms por decision visual en frio, 28,551 ms en p95 de 20 decisiones, 0,967 ms por frame en profundidad y pose a 256x256.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con modelos de la misma categoria ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El repositorio muestra 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- El tamano del repo reportado por Hugging Face es 0,0 GB, incoherente con los 45,9 GB declarados en la model card; conviene verificar la integridad de los pesos antes de usarlos.
- Los benchmarks presentados son internos y auditados por el autor, sin evaluacion independiente ni juez externo.
- El rendimiento en MMMU-Pro (19,25%) y MathVista (50,9%) es modesto, lo que limita su uso en tareas de razonamiento visual complejo.
- El grounding SAM-2.1 obtiene 38/100 en IoU@0.50, insuficiente para aplicaciones que requieran localizacion precisa.
- La model card no documenta sesgos, composicion del dataset ni idiomas soportados.
- No se especifica la longitud de contexto nativa, lo que impide planificar casos de uso con contextos largos.
- Aunque la licencia es Apache-2.0, el autor excluye explicitamente donantes con licencias no comerciales (CC-BY-NC-4.0) y AGPL; es responsabilidad del usuario verificar THIRD_PARTY_NOTICES.txt.
- Dependencia de Apple Silicon y MLX: no hay soporte documentado para CUDA ni ROCm.
- Riesgo de alucinacion inherente al backbone Qwen4-35B-A3B, no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Swight5/Moonburst-CTX-Spark-1.2
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Modelo base MiniCPM-o-4_5: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Licencia Apache-2.0: ./LICENSE (dentro del repositorio)
- Avisos de terceros: ./THIRD_PARTY_NOTICES.txt (dentro del repositorio)
