# TEAM12509/aicup2026-solar-hotspot-weights

## Resumen

El repositorio `TEAM12509/aicup2026-solar-hotspot-weights` contiene los pesos entrenados por el equipo TEAM_12509 para la competicion AI CUP 2026, centrada en la deteccion de defectos en paneles solares a partir de imagenes termicas (IR) capturadas por drones (UAV) y en el analisis de causa raiz. No es un modelo de lenguaje: es una coleccion de diez checkpoints de vision por computador orientados a tareas de deteccion de puntos calientes (hotspots), segmentacion por mapas de calor y clasificacion de artefactos termicos.

Los pesos se organizan en cuatro capas funcionales (v6, v8, v9/v10, v11 y v12) que combinan backbones ConvNeXtV2, DINOv3 ConvNeXt-Base, Swin-Base y CAFormer-B36, algunos de ellos adaptados para aceptar entradas de 3, 4 o 6 canales. La contribucion mas relevante es la integracion de conocimiento fisico (LUT INFERNO, alineacion de dominio a alta altitud, contraste anillo blanco vs sobreexposicion) dentro de un pipeline de deteccion, algo poco habitual en modelos genericos de vision.

El modelo alcanzo una puntuacion publica de 0,8685452 y privada de 0,8360559 en el leaderboard final (puesto 102 de 368), con un pico publico de 0,8703571. Su interes practico radica en que documenta una receta completa y reproducible para inspeccion termica de plantas fotovoltaicas, con pesos liberados bajo licencia MIT y codigo asociado en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble heterogeneo de CNN y transformers: ConvNeXtV2-Base, DINOv3 ConvNeXt-Base, Swin-Base, CAFormer-B36 (con FPN en capas de heatmap) |
| Parametros totales | no disponible (diez checkpoints independientes; el tamano del repo es de 3,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en `.pt` de PyTorch, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (state dicts) |

## Arquitectura y entrenamiento

El pipeline se estructura en cuatro capas. La capa 2 (checkpoints v6 y v8) actua como veto termico previo usando una LUT INFERNO de 4 canales sobre backbones ConvNeXtV2-Base y DINOv3 ConvNeXt-Base; la v8 anade Swin-Base para formar un ensemble heterogeneo de tres arquitecturas. La capa 3 (v9 y v10) implementa cabezas FPN sobre ConvNeXtV2-Base y CAFormer-B36 para generar mapas de calor de alta resolucion con stride 2, incluyendo una variante alineada al dominio de alta altitud. La v11 introduce un clasificador contrastivo de 6 canales que distingue anillos blancos legitimos de sobreexposicion uniforme. La capa 4 (v12) es una red residual de 6 canales sobre una rejilla de 36x54 que modela la diferencia entre el panel y sus vecinos (`T - N`) para refinar la deteccion.

No se detalla en la informacion disponible el volumen de tokens ni la composicion exacta del dataset de entrenamiento, aunque por el contexto se trata de imagenes termicas IR de paneles solares capturadas con UAV en distintas altitudes. Tampoco se especifica si hubo etapas de RLHF, DPO o ajuste fino supervisado mas alla del entrenamiento supervisado implicito en las tareas de deteccion y clasificacion. La innovacion principal es la incorporacion de priors fisicos (LUT termica, contraste de vecindad, alineacion de dominio) en lugar de confiar unicamente en el ajuste de pesos.

## Capacidades

- Deteccion de puntos calientes (hotspots) en imagenes termicas IR de paneles solares.
- Veto termico basado en LUT INFERNO de 4 canales para filtrar falsos positivos.
- Segmentacion mediante mapas de calor de alta resolucion (stride 2) sobre rejillas densas.
- Clasificacion contrastiva de artefactos: anillo blanco frente a sobreexposicion uniforme.
- Refinamiento por vecindad de rejilla (36x54) para corregir detecciones aisladas.
- Ensemble heterogeneo de tres arquitecturas para robustez ante variaciones de altitud y captura.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad de generacion de texto.

## Casos de uso

- Inspeccion automatizada de plantas fotovoltaicas: los checkpoints v6/v8 permiten filtrar falsos positivos termicos antes de pasar a etapas mas costosas, reduciendo el numero de candidatos a revisar por operarios.
- Mantenimiento predictivo en parques solares: la capa v9/v10 genera mapas de calor de alta resolucion que localizan celdas con sobrecalentamiento, utiles para programar limpieza o sustitucion de modulos.
- Analisis de causa raiz en informes de O&M: la v11 distingue entre un anillo blanco real (defecto) y una sobreexposicion uniforme (artefacto de captura), evitando falsos positivos en los informes.
- Procesamiento de vuelos UAV a alta altitud: la variante v10 alineada al dominio de alta altitud permite usar el modelo con imagenes capturadas a mayor altura, donde la resolucion por panel es menor.
- Refinamiento de detecciones en post-proceso: la v12, con su red residual sobre rejilla 36x54, corrige detecciones puntuales comparando cada panel con sus vecinos, mejorando la coherencia espacial del resultado.
- Integracion en pipelines de inspeccion con ensemble: combinar los diez checkpoints en un ensemble ponderado permite obtener una puntuacion final mas robusta, como demuestra el resultado de 0,8685 en el leaderboard publico.
- Reproduccion de la competicion AI CUP 2026: el codigo en GitHub y los pesos permiten reproducir el envio final (`gdl_0870_v12p2.json`) y servir como base para equipos que afronten retos similares.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las puntuaciones del leaderboard de la competicion:

| Envio | Public LB | Private LB | Puesto |
|---|---|---|---|
| `gdl_0870_v12p1.json` (pico publico) | 0,8703571 | no disponible | no disponible |
| `gdl_0870_v12p2.json` (envio final) | 0,8685452 | 0,8360559 | 102 / 368 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, mAP, IoU) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio completo ocupa 3,6 GB, por lo que cargar un unico checkpoint en FP32 requiere del orden de 1-2 GB de VRAM, y el ensemble completo varios GB.
- GPU recomendadas: no especificadas por el autor; por el tamano de los backbones (ConvNeXtV2-Base, Swin-Base, CAFormer-B36) es razonable esperar que quepan en GPUs de consumo como RTX 3060/4060 en FP16, y que se beneficien de A100/H100 para procesar lotes grandes.
- Compatibilidad con GPU de consumo: probable en cuantizacion FP16 para checkpoints individuales; el ensemble completo requiere planificacion de memoria.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a vision); el codigo de referencia esta en el repositorio de GitHub del equipo y se espera PyTorch como framework de ejecucion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de deteccion de defectos en paneles solares ni con backbones genericos de vision.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto ni mantiene conversaciones; no debe evaluarse con criterios de LLM.
- Entrenado para un dominio muy concreto (imagenes termicas IR de paneles solares con UAV); el rendimiento fuera de ese dominio no esta garantizado.
- Los pesos estan en formato `.pt` de PyTorch y dependen de las definiciones de arquitectura del codigo del equipo; sin ese codigo, los checkpoints no son directamente utilizables.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez fuera de la competicion.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio objetivo antes de desplegarlo en produccion.
- El rendimiento en el leaderboard privado (0,836) es inferior al publico (0,8685), lo que sugiere cierto sobreajuste al conjunto publico de la competicion.
- No se especifican requisitos de preprocesado (normalizacion, LUT INFERNO, resolucion de entrada) mas alla de lo descrito en la model card; es imprescindible replicar el pipeline del codigo para obtener resultados comparables.

## Enlaces

- Hugging Face: https://huggingface.co/TEAM12509/aicup2026-solar-hotspot-weights
- Repositorio de codigo: https://github.com/AICUP-TEAM12509/aicup2026-solar-defect-detection
