# xgirls/flux-3-klein-openvino-int4-awq

## Resumen

FLUX.3 Klein OpenVINO INT4 es una conversión comunitaria del modelo de generación de imágenes text-to-image `black-forest-labs/flux-3-image-klein` de Black Forest Labs, empaquetada en formato OpenVINO IR con cuantización mixta INT4/INT8. El objetivo es permitir la inferencia local del modelo original de PyTorch sin necesidad de GPU dedicada, aprovechando el runtime de Intel OpenVINO sobre CPU, GPU integrada o GPU NVIDIA mediante plugin. El repositorio, publicado por el usuario `xgirls`, no contiene los pesos originales en PyTorch, sino únicamente los grafos XML y ficheros binarios de pesos convertidos, junto con el runner de inferencia.

La conversión ocupa aproximadamente 4,96 GiB repartidos en 37 ficheros, con el transformer y el text encoder cuantizados en INT4/INT8 y el codificador y decodificador VAE en INT8. Se distribuye como pipeline modular de Diffusers (`Flux3DistilledModularPipeline`) y está calibrada para generación text-to-image con prompts en inglés. La model card indica explícitamente "WIP - not ready", por lo que debe considerarse un artefacto en desarrollo y no una release estable.

Su relevancia actual radica en que demuestra la viabilidad de ejecutar un modelo de la familia FLUX.3 en hardware de consumo mediante OpenVINO, aunque con resultados de rendimiento y calidad todavía inconsistentes según la propia validación del autor. La licencia aplicable es la FLUX Kommunity License v1.0 del modelo fuente, no una licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (familia FLUX.3), exportado a OpenVINO IR |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica contexto de texto) |
| Tipos de cuantizacion | Transformer y text encoder mixtos INT4/INT8; VAE encoder y decoder INT8 |
| Idiomas soportados | en (ingles) |
| Licencia | flux-kommunity-license-v1.0 |
| Formato de pesos | OpenVINO IR (XML + bin); no incluye safetensors ni GGUF |
| Tamano del repo | 5,3 GB (aprox. 4,96 GiB en 37 ficheros) |
| Pipeline | text-to-image (`Flux3DistilledModularPipeline`) |
| Libreria | diffusers |
| Revision de export | `29897d55e25a132fa74892ea5ea605168b0da78b` |
| Modelo base | black-forest-labs/flux-3-image-klein |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de difusion de la familia FLUX.3 en su variante "Klein", destilada, según se deduce del nombre del pipeline (`Flux3DistilledModularPipeline`). La conversión no reentrena ni modifica la arquitectura: exporta los componentes originales (text encoder, transformer, VAE encoder, VAE decoder, tokenizer y scheduler) a grafos OpenVINO con cuantización post-entrenamiento mixta. El transformer y el text encoder usan INT4/INT8, mientras que el VAE usa INT8 tanto en codificador como en decodificador.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineación en el modelo fuente; la model card de esta conversión no los detalla. La innovación técnica destacable es el propio proceso de exportación a OpenVINO con reescrituras de compatibilidad BF16 para el plugin NVIDIA y solicitud de precisión FP32 en el transformer para dispositivos OpenVINO `GPU` y `NVIDIA`. El runner permite seleccionar dispositivo de scheduler y tensor de imagen (`--torch-device`) de forma independiente al dispositivo OpenVINO (`--ov-device`), con CPU como valor por defecto.

## Capacidades

- Generación de imágenes text-to-image a partir de prompts en inglés, con resoluciones validadas de 512×512, 768×768 y 1024×1024.
- Inferencia local sin dependencia de servicios en la nube, mediante runtime OpenVINO.
- Ejecución sobre CPU (dispositivo por defecto), GPU Intel y GPU NVIDIA mediante plugin OpenVINO.
- Control de seed para reproducibilidad y número de pasos de denoising configurable (validado a 16 pasos; también probado a 4 pasos con degradación de calidad).
- Integración con el ecosistema Diffusers a través de pipeline modular.
- No se documentan capacidades de edición de imagen, inpainting, controlnet, tool calling, agentes ni multimodalidad de entrada.
- Capacidad multilingüe limitada al inglés según el campo `language` de la model card.

## Casos de uso

- Generación de ilustraciones y fotografía sintética en local: el modelo permite crear imágenes de 1024×1024 a partir de prompts descriptivos en inglés sin enviar datos a terceros, útil en entornos con requisitos de privacidad.
- Prototipado rápido en equipos sin GPU dedicada: al ejecutarse sobre CPU mediante OpenVINO, permite validar ideas de producto o conceptos visuales en portátiles convencionales, aceptando latencias mayores.
- Pruebas de integración en pipelines Diffusers: sirve para verificar que un pipeline modular (`Flux3DistilledModularPipeline`) funciona con componentes OpenVINO antes de invertir en hardware o en una conversión propia.
- Evaluación de cuantización INT4/INT8: investigadores pueden comparar la calidad de esta exportación frente al checkpoint original en PyTorch para estudiar el impacto de la cuantización mixta en modelos de difusión.
- Despliegue en servidores con GPU NVIDIA mediante plugin OpenVINO: la ruta NVIDIA está validada en A100 a 512×512 y 1024×1024, por lo que puede emplearse en entornos donde ya exista infraestructura OpenVINO y se quiera evitar el stack PyTorch completo.
- Generación de material visual para documentación técnica o mockups internos: con seeds fijos y 16 pasos se obtienen resultados reproducibles para iterar sobre variaciones de un mismo prompt.
- Experimentación con GPU Intel Arc: aunque la validación del autor en B390 no alcanzó los objetivos de velocidad y calidad, el repositorio sirve como base para seguir ajustando la ruta Intel GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de latencia del autor:

| Configuracion | Resolucion | Pasos | Tiempo | Notas |
|---|---|---|---|---|
| NVIDIA A100 (OpenVINO) | 1024×1024 | 16 | 7 min 57 s | Validado en Lambda A100 |
| NVIDIA A100 (OpenVINO) | 512×512 | 16 | no disponible | Validado, sin cifra publicada |
| Intel Arc B390, grafo fijo FP16 | 1024×1024 | 16 | 24,43 s (warm) | OpenVINO 2026.4.1, driver 32.0.101.9033 |
| Intel Arc B390, grafo fijo FP16 | 1024×1024 | 4 | 6,53 s (warm) | Con sobresaturacion, clipping y detalles distorsionados |
| Intel Arc B390, ruta FP32 dinamica | 1024×1024 | 16 | >123 s (primer paso) | No completó el primer paso de denoising |

## Requisitos de hardware

- VRAM/espacio en disco: el paquete completo ocupa aproximadamente 4,96 GiB; en memoria, la cuantización INT4/INT8 reduce sustancialmente los requisitos frente al checkpoint original en FP16, aunque no se publica una cifra exacta de VRAM pico.
- CPU: es el dispositivo OpenVINO por defecto; no se especifican requisitos mínimos de núcleos ni de instrucciones (AVX2, AVX-512, AMX).
- GPU NVIDIA: validado en A100; requiere el plugin OpenVINO para NVIDIA instalado y registrado. La ruta aplica reescrituras BF16 y solicita precisión FP32.
- GPU Intel: probado en Arc B390 bajo Windows; Iris Xe no ha sido validado. Los resultados en B390 no cumplieron los objetivos de velocidad y calidad.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU consumer; solo se documenta la validación en A100.
- Despliegue: runner propio `infer.py` con dependencias fijadas en `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline de difusión OpenVINO).
- Latencia: ver tabla de benchmarks; en A100 la generación 1024×1024 a 16 pasos tarda casi 8 minutos, lo que sugiere que la ruta OpenVINO no está optimizada para throughput en esta revisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flux-3-klein-openvino-int4-awq (este) | no disponible | no aplica | OpenVINO IR INT4/INT8 | flux-kommunity-license-v1.0 | Hugging Face, repo ungated |
| black-forest-labs/flux-3-image-klein (fuente) | no disponible | no aplica | PyTorch (safetensors) | flux-kommunity-license-v1.0 | Hugging Face, presumiblemente gated |
| Otras conversiones OpenVINO de FLUX | no disponible | no aplica | OpenVINO IR | según modelo fuente | no disponible en la información proporcionada |

No se dispone de datos de benchmarks que permitan comparar calidad frente a la versión original en PyTorch ni frente a otras conversiones OpenVINO de la familia FLUX. La comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card indica "WIP - not ready": el artefacto está en desarrollo y no debe tratarse como una release estable para producción.
- La licencia FLUX Kommunity License v1.0 impone restricciones; es necesario revisar `LICENSE.md` y `NOTICE.md` antes de cualquier uso comercial. El repositorio es ungated, pero la licencia del modelo fuente sigue aplicando.
- Solo se declara soporte de inglés; los prompts en otros idiomas pueden degradar la calidad o no funcionar correctamente.
- En Intel Arc B390, la configuración de 4 pasos produce sobresaturación, clipping y detalles distorsionados; a 768×768 un control FP32 del VAE no corrigió los artefactos, lo que apunta a limitaciones del propio transformer cuantizado o del grafo.
- La ruta FP32 dinámica en B390 no completó el primer paso de denoising en 123 segundos, lo que la hace inviable en ese hardware.
- La latencia en A100 (7 min 57 s para 1024×1024 a 16 pasos) es alta para un modelo destilado; no se garantiza throughput adecuado para servicios interactivos.
- No hay información sobre sesgos del modelo fuente ni sobre tasas de alucinación visual; al ser un modelo de difusión, el riesgo principal es la generación de contenido inexacto, estereotipado o no fiel al prompt.
- No se incluyen los pesos originales en PyTorch; para comparar con la fuente hay que descargar el modelo base por separado.
- No es una release oficial de Black Forest Labs ni de Intel; ambas marcas no están afiliadas ni respaldan el repositorio.
- No se documentan requisitos mínimos de CPU ni compatibilidad con GPU consumer, lo que dificulta planificar despliegues fuera de los entornos validados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xgirls/flux-3-klein-openvino-int4-awq
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Licencia (incluida en el repo): `LICENSE.md`
- Aviso legal (incluido en el repo): `NOTICE.md`
- Runner de inferencia (incluido en el repo): `infer.py`
- Dependencias (incluidas en el repo): `requirements.txt`
- OpenVINO (runtime): https://github.com/openvinotoolkit/openvino
- Diffusers (librería): https://github.com/huggingface/diffusers
