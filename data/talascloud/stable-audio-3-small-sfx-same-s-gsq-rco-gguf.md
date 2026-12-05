# TalasCloud/Stable-Audio-3-Small-SFX-SAME-S-GSQ-RCO-GGUF

## Resumen

Stable Audio 3 Small SFX SAME-S GSQ-RCO GGUF es una cuantización del códec de audio SAME-S perteneciente al pipeline Stable Audio 3 Small SFX de Stability AI, publicada por el usuario TalasCloud. No se trata de un modelo generativo completo, sino del autoencoder de audio que acompaña al modelo de difusión (DiT) y al codificador de texto T5Gemma del pipeline original: el códec comprime y reconstruye el audio en un espacio latente sobre el que opera el DiT. El repositorio contiene un único fichero GGUF de 114,11 MB con los pesos del autoencoder cuantizados.

La relevancia de esta publicación es de nicho: está orientada a ejecutar el pipeline de efectos de sonido en hardware modesto, concretamente una CPU Intel Xeon E5-2696 v3 (Haswell, AVX2) y una GPU AMD Radeon RX 580 2048SP (Polaris, 8 GB) bajo Windows. El autor documenta un proceso de calibración (denominado GSQ y RCO) sobre 54 proyecciones matriciales, con una reducción del error de proyección de 8,771 a 2,333 en la muestra registrada.

El modelo base declara 108.243.441 parámetros en safetensors y una licencia Stability AI Community License. Esta ficha describe exclusivamente el artefacto GGUF publicado por TalasCloud; para el modelo generativo completo debe consultarse el repositorio de Stability AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder de audio SAME-S (códec del pipeline Stable Audio 3 Small SFX); el pipeline completo usa un DiT y un codificador de texto T5Gemma |
| Parametros totales | 108.243.441 (modelo base en safetensors) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (es un códec de audio, no un modelo de lenguaje) |
| Tipos de cuantizacion | Q8_0 y Q6_K mezclados con tensores F32; el fichero contiene 10 tensores Q6_K, 44 tensores Q8_0 y 189 tensores F32 |
| Idiomas soportados | No disponible |
| Licencia | Stability AI Community License |
| Formato de pesos | GGUF (fichero único de 114.107.680 bytes) |

## Arquitectura y entrenamiento

El artefacto es la parte de códec (autoencoder) de Stable Audio 3 Small SFX. En la arquitectura del pipeline, el autoencoder transforma audio en latentes y viceversa, mientras que un transformer de difusión (DiT) genera los latentes a partir de la condición de texto proporcionada por T5Gemma. Este repositorio no incluye ni el DiT ni el codificador de texto; el autor publica el DiT como repositorio complementario (Stable-Audio-3-Small-SFX-DiT-GSQ-RCO-GGUF).

El proceso de cuantización aplicado por TalasCloud combina dos técnicas documentadas por el autor: GSQ (calibración sobre 54 proyecciones matriciales, ejecutada en Vulkan sobre una RX 580) y RCO (que conserva tensores Q8_0 y Q6_K junto a tensores en FP32). El autor reporta que el error de proyección medido pasa de 8,771 a 2,333 sobre la carga de trabajo registrada. No se dispone de información sobre los datos de entrenamiento originales del códec ni sobre si el modelo base empleó RLHF, DPO u otras etapas de alineación; esa información corresponde a la model card de Stability AI, no incluida en la información proporcionada.

## Capacidades

- Codificación y decodificación de audio en el espacio latente del pipeline Stable Audio 3 Small SFX.
- Reconstrucción de efectos de sonido (SFX) generados por el DiT complementario.
- Ejecución en CPU con instrucciones AVX2 mediante el runtime sa3.cpp del autor.
- Ejecución en GPU AMD Polaris (RX 580) mediante calibración Vulkan.
- Integración con el runtime de medios koboldcpp publicado por el autor.
- No es un modelo de texto: no genera lenguaje, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el códec no procesa texto; el multilingüismo dependería del codificador T5Gemma del pipeline completo).

## Casos de uso

- Generación de efectos de sonido en local sobre hardware antiguo: el códec, junto con el DiT complementario, permite sintetizar SFX en una RX 580 de 8 GB sin depender de servicios en la nube, gracias al tamaño reducido del GGUF (114 MB).
- Prototipado en CPU sin GPU dedicada: el runtime sa3.cpp ejecuta el códec en un Xeon Haswell con AVX2, lo que permite montar un pipeline de pruebas en servidores sin acelerador gráfico.
- Integración en herramientas de creación de contenido para videojuegos: el códec reconstruye efectos cortos que pueden incorporarse a motores como Godot o Unity tras la generación con el DiT.
- Sustitución de librerías de SFX comerciales en proyectos con presupuesto limitado: al ejecutarse en hardware de gama baja, reduce el coste de infraestructura frente a APIs de audio generativo.
- Investigación sobre cuantización de códecs de audio: el repositorio documenta la metodología GSQ/RCO y publica los resultados de calibración, lo que sirve como referencia reproducible para estudiar el impacto de Q8_0/Q6_K en autoencoders de audio.
- Despliegue dentro de koboldcpp: el runtime de medios del autor permite encadenar el códec con el resto de componentes en un flujo de trabajo de escritorio bajo Windows.
- Evaluación comparativa de calidad de reconstrucción: al conservar tensores F32 junto a los cuantizados, permite medir la degradación introducida por la cuantización en un códec concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es el error de proyección de la calibración (8,771 antes y 2,333 después) sobre la muestra registrada, que mide el ajuste de la calibración y no la calidad perceptual del audio.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el códec en solitario (fichero de 114 MB); el pipeline completo requiere además el DiT y T5Gemma, cuyos requisitos no están disponibles en la información proporcionada.
- GPU objetivo declarada por el autor: AMD Radeon RX 580 2048SP (Polaris, 8 GB) con calibración Vulkan.
- CPU objetivo declarada: Intel Xeon E5-2696 v3 (Haswell, AVX2) mediante el runtime sa3.cpp.
- Cabe en cualquier GPU de consumo con al menos 1 GB de VRAM para el códec; para el pipeline completo se necesita consultar los requisitos del DiT.
- Opciones de despliegue: runtime sa3.cpp del autor y pipeline de medios de koboldcpp (versión v2026.11.17-r5). No se documenta soporte para vLLM, llama.cpp estándar ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stable Audio 3 Small SFX SAME-S GSQ-RCO GGUF (este) | Códec de audio cuantizado | 108.243.441 | No aplica | Stability AI Community License | GGUF en Hugging Face |
| stabilityai/stable-audio-3-small-sfx | Pipeline completo (códec + DiT + T5Gemma) | No disponible | No aplica | Stability AI Community License | Pesos originales en Hugging Face |
| thepatch/stable-audio-3-small-sfx-GGUF | Conversión GGUF de referencia del mismo modelo base | No disponible | No aplica | No disponible | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene únicamente el códec; no es utilizable por sí solo para generar audio sin el DiT complementario y el codificador de texto.
- La licencia Stability AI Community License puede imponer restricciones al uso comercial; debe revisarse el texto completo antes de desplegar en producción.
- El artefacto está calibrado específicamente para una RX 580 (Polaris) y un Xeon Haswell; el rendimiento en otras GPU o CPU no está verificado por el autor.
- El error de proyección reportado mide el ajuste de la calibración, no la calidad perceptual del audio reconstruido; no hay evaluación subjetiva publicada.
- El repositorio tiene 200 descargas y 0 likes, con una única revisión (17-18 de noviembre de 2026), por lo que la validación comunitaria es prácticamente inexistente.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas del códec en la información disponible; estas consideraciones corresponden al pipeline completo de Stability AI.
- El autor publica el repositorio bajo licencia "other" en las etiquetas, remitiendo a la licencia de Stability AI; conviene verificar la compatibilidad antes de redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TalasCloud/Stable-Audio-3-Small-SFX-SAME-S-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/stabilityai/stable-audio-3-small-sfx
- Licencia del modelo base: https://huggingface.co/stabilityai/stable-audio-3-small-sfx/blob/main/LICENSE.md
- Componente DiT complementario: https://huggingface.co/TalasCloud/Stable-Audio-3-Small-SFX-DiT-GSQ-RCO-GGUF
- Conversión GGUF de entrada: https://huggingface.co/thepatch/stable-audio-3-small-sfx-GGUF/tree/fcbd756cde8f9cc4d0213433d868063593d6ca22
- Resultados de calibración: https://github.com/aktalascloud/gguf-converter/blob/v1.9.0/benchmarks/2026-11-17-whole-gsq-rco-rx580.json
- Runtime de medios koboldcpp: https://github.com/aktalascloud/koboldcpp-media-pipeline/releases/tag/v2026.11.17-r5
