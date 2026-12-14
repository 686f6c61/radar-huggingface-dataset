# Q-P1NG/qdream-models

## Resumen

Q-Dream models es una coleccion de paquetes de inferencia (bundles) para generacion de imagenes texto-a-imagen en dispositivos Android, publicada por el usuario Q-P1NG como parte de su motor Q-Dream. No se trata de un modelo entrenado desde cero, sino de una redistribucion cuantizada y empaquetada de tres modelos de difusion de la familia Stable Diffusion 1.5: DreamShaper 8 LCM, Realistic Vision V6.0 B1 combinado con LCM-LoRA y CyberRealistic Final combinado con LCM-LoRA. El objetivo es ejecutar estos modelos de forma totalmente offline en el NPU Hexagon de los SoC Qualcomm Snapdragon o en la CPU de cualquier telefono arm64.

La propuesta de valor es la latencia: segun el autor, una imagen de 512x512 en 6 pasos LCM se genera en menos de un segundo en el NPU del Snapdragon 8 Elite, con estimaciones de 1,1 s en el 8 Gen 3 y 1,3 s en el 8 Gen 2 a partir de perfiles de Qualcomm AI Hub. Ademas, se ofrece una ruta CPU (MNN en int8 con decodificador TAESD) que funciona en cualquier telefono arm64 con 6 GB de RAM o mas. Todo el procesamiento ocurre en el dispositivo, sin servidor, por lo que los prompts y las imagenes no salen del telefono.

El repositorio ocupa 13,2 GB e incluye bundles autocontenidos con pesos, tokenizador, licencias y un manifiesto `bundle.json` con el SHA-256 de cada archivo. Cada bundle esta especializado por version de Hexagon (v73, v75, v79, v81) o por ejecucion en CPU. La licencia es propia (`q-dream-model-license`), distinta de las licencias de los modelos base, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP), destilada con Latent Consistency Models (LCM) |
| Parametros totales | no disponible (modelos SD 1.5, tipicamente ~860 M en UNet; el autor no publica el desglose) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; sin limite documentado) |
| Tipos de cuantizacion | int8 (CPU, MNN); pesos empaquetados para NPU Qualcomm QNN en bundles por version de Hexagon |
| Idiomas soportados | en (ingles) |
| Licencia | q-dream-model-license (licencia propia, `license: other`) |
| Formato de pesos | bundles propietarios del motor Q-Dream con `bundle.json` y SHA-256 por archivo; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

Los modelos subyacentes son Stable Diffusion 1.5, es decir, un UNet de difusion latente con un autoencoder VAE y un text encoder CLIP. Sobre esa base se aplica Latent Consistency Model (LCM): DreamShaper 8 LCM ya incorpora la destilacion LCM en el modelo base, mientras que Realistic Vision V6.0 B1 y CyberRealistic Final se combinan con LCM-LoRA para reducir el numero de pasos de muestreo a 6 con guidance 1.0 y sin prompt negativo. No hay entrenamiento propio por parte de Q-P1NG: el trabajo consiste en fusion de LoRA, cuantizacion y empaquetado para los runtimes QNN (NPU Hexagon) y MNN (CPU arm64).

La innovacion tecnica esta en el despliegue, no en el entrenamiento: bundles especificos por generacion de Hexagon (v73 para Snapdragon 8 Gen 2 y 7 Gen 4, v75 para 8 Gen 3, v79 para 8 Elite, v81 para 8 Elite Gen 5), decodificador TAESD para la ruta CPU, y un pipeline de referencia que replica el tokenizador, el sampler LCM y el decodificador de la app. El repositorio tambien incluye un modulo de super-resolucion basado en Real-ESRGAN, segun las etiquetas del modelo. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que corresponden a los modelos base originales.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512x512 en NPU y 384x384 por defecto en CPU, con 6 pasos LCM y guidance 1.0.
- Tres estilos diferenciados: DreamShaper 8 LCM (fantasia e ilustracion), Realistic Vision V6.0 B1 (fotografia realista) y CyberRealistic Final (retrato y escenas fotograficas).
- Inferencia totalmente offline en el dispositivo, sin llamadas a servidor.
- Ejecucion en NPU Hexagon de Snapdragon 8 Gen 2, 7 Gen 4, 8 Gen 3, 8 Elite y 8 Elite Gen 5 mediante bundles QNN especificos.
- Ejecucion en CPU de cualquier telefono arm64 con 6 GB o mas de RAM mediante MNN en int8.
- Super-resolucion de imagenes con Real-ESRGAN, segun las etiquetas del repositorio.
- Soporte unicamente de prompts en ingles.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo de difusion, no un LLM.

## Casos de uso

- Generacion de avatares en apps de mensajeria: el modelo produce retratos de 512x512 en menos de un segundo en NPU, lo que permite previsualizaciones instantaneas sin enviar la foto del usuario a un servidor.
- Edicion creativa offline en apps de fotografia: con la ruta CPU int8 y el modulo Real-ESRGAN, la app puede generar variaciones y reescalar resultados en telefonos de gama media sin conexion.
- Prototipado de ilustraciones para juegos indie: DreamShaper 8 LCM permite iterar rapidamente sobre conceptos de fantasia directamente en el movil del artista durante sesiones de ideacion.
- Filtros y fondos generativos en apps de videollamada: la latencia subsegundo en Snapdragon 8 Elite hace viable generar fondos personalizados bajo demanda en el propio dispositivo.
- Demostraciones y ferias sin conectividad: el caracter offline y autocontenido de los bundles permite desplegar estaciones de generacion de imagenes en entornos sin red ni servidores.
- Investigacion sobre inferencia en NPU movil: los bundles por version de Hexagon y el manifiesto con SHA-256 facilitan reproducir experimentos de latencia y cuantizacion en distintos SoC.
- Aplicaciones de privacidad estricta: al no salir prompts ni imagenes del telefono, encaja en escenarios regulados donde el envio a la nube es inviable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta estimaciones de latencia por dispositivo:

| Dispositivo | Ruta | Resolucion | Pasos | Latencia estimada |
|---|---|---|---|---|
| Snapdragon 8 Elite (Hexagon v79) | NPU | 512x512 | 6 LCM | menos de 1 s |
| Snapdragon 8 Gen 3 (Hexagon v75) | NPU | 512x512 | 6 LCM | 1,1 s (estimado) |
| Snapdragon 8 Gen 2 (Hexagon v73) | NPU | 512x512 | 6 LCM | 1,3 s (estimado) |
| Cualquier arm64 con 6 GB+ RAM | CPU MNN int8 | 384x384 | 6 LCM | no disponible |

No hay datos de FID, CLIP score ni comparaciones cuantitativas de calidad frente a los modelos base.

## Requisitos de hardware

- NPU: Snapdragon 8 Gen 2, 7 Gen 4 (Hexagon v73), 8 Gen 3 (v75), 8 Elite (v79) y 8 Elite Gen 5 (v81), con el bundle correspondiente a cada version.
- CPU: cualquier telefono arm64 con 6 GB o mas de RAM, usando los bundles int8 con MNN.
- VRAM: no aplica; el consumo es de memoria unificada del SoC. Los bundles NPU ocupan 1,01 GB y los CPU int8 entre 1,10 GB (CyberRealistic) y un tamano no disponible para DreamShaper, truncado en la model card.
- GPU de escritorio: no soportado de forma nativa; no se documentan rutas para A100, H100 ni RTX 4090.
- Despliegue: motor Q-Dream con runtimes QNN (NPU) y MNN (CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput y latencia: segun las estimaciones de la tabla anterior; no se publica throughput agregado ni consumo energetico.

## Comparativa con modelos similares

| Modelo | Base | Resolucion | Pasos | Licencia | Despliegue movil |
|---|---|---|---|---|---|
| Q-Dream (este repo) | SD 1.5 + LCM | 512 px (NPU), 384 px (CPU) | 6 | q-dream-model-license | NPU Hexagon y CPU arm64 via QNN y MNN |
| DreamShaper 8 LCM (Lykon) | SD 1.5 + LCM | 512-768 px | 4-8 | CreativeML OpenRAIL-M (segun el modelo base) | Requiere runtime propio; no incluye bundles moviles |
| Realistic Vision V6.0 B1 | SD 1.5 | 512-768 px | 20-30 (o LCM-LoRA) | CreativeML OpenRAIL-M (segun el modelo base) | No orientado a movil |
| CyberRealistic Final | SD 1.5 | 512-768 px | 20-30 (o LCM-LoRA) | CreativeML OpenRAIL-M (segun el modelo base) | No orientado a movil |

La ventaja diferencial de Q-Dream es el empaquetado listo para NPU y CPU movil; en calidad de imagen, los tres modelos base son la referencia y Q-Dream no publica metricas propias que permitan comparar cuantitativamente.

## Limitaciones y advertencias

- Licencia propia (`q-dream-model-license`) distinta de las licencias de los modelos base; es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- Solo admite prompts en ingles; no hay soporte multilingue documentado.
- Resolucion limitada a 512x512 en NPU y 384x384 por defecto en CPU; no se documenta soporte de resoluciones mayores sin super-resolucion.
- Al derivar de Stable Diffusion 1.5, hereda los sesgos de sus datasets de entrenamiento y el riesgo de generar contenido estereotipado o inapropiado; no se documentan filtros de seguridad en el pipeline.
- Riesgo de alucinacion visual: anatomias incorrectas, texto ilegible y artefactos propios de SD 1.5 con solo 6 pasos LCM.
- Dependencia de hardware Qualcomm para la ruta NPU; en otros SoC solo queda la ruta CPU, con latencia no publicada.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y fue creado en octubre de 2026; se trata de un proyecto muy reciente y con poca validacion externa.
- La model card aparece truncada en la tabla de bundles (falta el tamano del bundle `dreamshaper8-lcm-int8`), lo que impide verificar el inventario completo.
- No se ofrece informacion sobre el proceso de cuantizacion ni sobre la perdida de calidad respecto a los pesos originales en fp16.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Q-P1NG/qdream-models
- Perfil del autor: https://huggingface.co/Q-P1NG
- Modelo base DreamShaper 8 LCM: https://huggingface.co/Lykon/dreamshaper-8-lcm
- Modelo base Realistic Vision V6.0 B1 noVAE: https://huggingface.co/SG161222/Realistic_Vision_V6.0_B1_noVAE
- Modelo base CyberRealistic: https://huggingface.co/cyberdelia/CyberRealistic
- Qualcomm AI Hub (perfiles de latencia citados por el autor): https://aihub.qualcomm.com
- Licencia del modelo: https://huggingface.co/Q-P1NG/qdream-models/blob/main/LICENSE.md
