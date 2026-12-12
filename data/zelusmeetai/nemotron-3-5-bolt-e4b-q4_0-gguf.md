# zelusmeetai/Nemotron-3.5-Bolt-E4B-Q4_0-GGUF

## Resumen

Nemotron-3.5-Bolt-E4B-Q4_0-GGUF es una cuantizacion GGUF en Q4_0 puro del modelo NVIDIA-Nemotron-3.5-Bolt-E4B-4GB, publicado por el usuario zelusmeetai. El objetivo de esta ficha no es tanto ofrecer una nueva variante mas de cuantizacion, sino garantizar que todos los pesos de bloque esten en Q4_0, requisito que exigen el backend Qualcomm Hexagon (NPU) de llama.cpp y las rutinas de autodiagnostico en GPU del autor. Los GGUFs publicados previamente mezclan tipos de cuantizacion, lo que rompe esa compatibilidad.

El modelo base es un modelo conversacional de NVIDIA con aproximadamente 7.518 millones de parametros totales (segun los datos reales de safetensors), disenado para ejecucion on-device y con capacidad multimodal, ya que el repositorio incluye un proyector de vision (mmproj) en Q8_0. La cuantizacion ocupa 4.286.256.512 bytes (unos 4,29 GB) para los pesos del modelo y 556.794.208 bytes (unos 557 MB) para el proyector de vision.

Es relevante ahora porque permite desplegar un modelo de ~7,5B con vision en hardware de consumo y en aceleradores NPU Hexagon mediante llama.cpp, manteniendo una unica politica de cuantizacion homogenea. La licencia es OpenMDW-1.1, y el modelo deriva de Gemma 4 (Apache-2.0) segun las notas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base NVIDIA Nemotron-3.5-Bolt-E4B; pesos en formato GGUF) |
| Parametros totales | 7.518.069.290 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (pesos del modelo); Q8_0 (proyector de vision mmproj) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (derivado de Gemma 4, Apache-2.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (si es transformer denso, MoE o hibrido), ni el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo unico confirmado es que el modelo base NVIDIA-Nemotron-3.5-Bolt-E4B-4GB es conversacional y multimodal (incluye proyector de vision), y que esta variante es una cuantizacion derivada, no un reentrenamiento.

El proceso de cuantizacion esta documentado con precision: se parte del GGUF Q8_0 de ggml-org (commit 7d73a6d3071674a4600b03ba49cfb975e13bd820, SHA-256 0c0a29a1660ce33bb26e41c7967448682776121c6ab149bfc64398a6cb7a972e) y se aplica `llama-quantize --allow-requantize --pure ... Q4_0` con la release b13042 de llama.cpp. El proyector de vision se convierte a Q8_0 desde el BF16 original de NVIDIA (commit f42033d1f1cbbb6c01610ee05d33644e7a611f49). La innovacion practica es la homogeneidad de tipos de bloque, que habilita el backend Hexagon y simplifica el autodiagnostico en GPU.

## Capacidades

- Generacion de texto conversacional multi-turno (el tag del repositorio incluye `conversational`).
- Procesamiento de vision: el repositorio incluye un proyector mmproj Q8_0, por lo que el modelo base admite entrada de imagenes.
- Ejecucion on-device: disenado para correr en llama.cpp, incluido el backend NPU Hexagon de Qualcomm.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con APIs de inferencia tipo servidor.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en dispositivos con NPU Qualcomm Hexagon: el formato Q4_0 puro es requisito del backend Hexagon de llama.cpp, por lo que este GGUF permite ejecutar el modelo en moviles, portatiles ARM o placas con Snapdragon sin recompilar ni reconvertir pesos.
- Asistente conversacional local en hardware de consumo: con ~4,29 GB de pesos, cabe en GPUs de 8 GB o menos y en equipos con memoria unificada, lo que permite un chatbot privado sin conexion.
- Analisis de imagenes en el borde: gracias al proyector mmproj Q8_0 (~557 MB), se puede usar para descripcion de imagenes, OCR asistido o respuesta visual a preguntas en entornos sin nube.
- Autodiagnostico y validacion de pipelines de cuantizacion: el autor lo emplea para sus pruebas de GPU; sirve como referencia de cuantizacion homogenea para verificar que un backend acepta Q4_0 puro.
- Prototipado rapido con llama.cpp: al ser un unico fichero GGUF mas el mmproj, se integra en scripts de `llama-cli` o `llama-server` sin pasos de conversion adicionales.
- Investigacion sobre cuantizacion: permite comparar el comportamiento de un Q4_0 puro frente a GGUFs mixtos del mismo modelo base, aislando el efecto del tipo de bloque en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,3 GB para los pesos Q4_0, mas ~557 MB del proyector de vision si se usa multimodalidad, mas la memoria de contexto y buffers de llama.cpp.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU con 8 GB o mas deberia poder alojar el modelo cuantizado.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB (por ejemplo, gama RTX xx60/xx70 con 8 GB o superior), aunque el autor no publica una lista verificada.
- Opciones de despliegue: llama.cpp (incluido el backend Hexagon para NPU Qualcomm) y cualquier runtime compatible con GGUF; vLLM, TGI y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-E4B-Q4_0 (este) | 7.518.069.290 | no disponible | GGUF Q4_0 puro | OpenMDW-1.1 | Incluye mmproj Q8_0 para vision |
| NVIDIA-Nemotron-3.5-Bolt-E4B-4GB (base) | no disponible | no disponible | safetensors / BF16 | OpenMDW-1.1 | Modelo original de NVIDIA, multimodal |
| ggml-org NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF (Q8_0) | no disponible | no disponible | GGUF Q8_0 (tipos mixtos) | OpenMDW-1.1 | Fuente de esta cuantizacion; no garantiza Q4_0 puro |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q4_0 introduce perdida de precision frente al modelo original en BF16 o Q8_0; la calidad puede degradarse en tareas sensibles al detalle numerico o de razonamiento fino.
- El repositorio no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- No se especifican los idiomas soportados; no se debe asumir un rendimiento multilingue sin validacion previa.
- La longitud de contexto no esta documentada en esta ficha; conviene consultar la model card del modelo base de NVIDIA antes de usarlo en produccion con contextos largos.
- Licencia OpenMDW-1.1: es una licencia "other", no una licencia permisiva estandar; es imprescindible revisar el fichero LICENSE y las notas de origen (NOTICE) antes de un uso comercial.
- El modelo deriva de Gemma 4 (Apache-2.0); se deben respetar las condiciones de atribucion y los avisos de origen incluidos en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.
- El backend Hexagon y el autodiagnostico en GPU son requisitos especificos del autor; otros entornos pueden no beneficiarse de la pureza Q4_0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/Nemotron-3.5-Bolt-E4B-Q4_0-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
- GGUF de referencia de ggml-org: https://huggingface.co/ggml-org/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- llama.cpp (release b13042): https://github.com/ggml-org/llama.cpp
