# rootonchair/SANA-Video_2.5-nunchaku-lite-int4

## Resumen

SANA-Video 2.5 es un modelo de generacion de video a partir de texto desarrollado por NVIDIA Labs (NVlabs), que produce clips de 1344x768 con audio estereo sincronizado. El modelo base cuenta con 16.900 millones de parametros y utiliza un pipeline de difusion para generar video y audio de forma conjunta.

Esta ficha corresponde a la version cuantizada a INT4 publicada por el usuario rootonchair mediante la tecnica SVDQuant de Nunchaku Lite, sin datos de calibracion. La cuantizacion reduce el transformer de 33,9 GB a 10,0 GB, lo que facilita su despliegue en GPUs de consumo. El repositorio incluye variantes base y few-step, con y sin rotacion de Hadamard.

La relevancia actual reside en que permite ejecutar un modelo de generacion de video-audio de gran tamano en hardware mas accesible, aunque requiere la libreria nunchaku-lite y no es compatible con Diffusers. El modelo soporta ingles y chino, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para generacion de video y audio (SANA-Video 2.5) |
| Parametros totales | 16.900 millones (modelo base); el transformer cuantizado ocupa 10,0 GB en INT4 (33,9 GB en bf16) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (SVDQuant, grupos de 64, rama low-rank de rango 32, weight-span smoothing); variante NVFP4 disponible por separado para RTX 50 o superior |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer de difusion que genera video de 1344x768 con audio estereo sincronizado. El modelo base tiene 16.900 millones de parametros y se ofrece en dos modos: base (30 pasos con CFG) y few-step (8 o 4 pasos sin CFG), con variantes adicionales que aplican una rotacion de Hadamard a los pesos cuantizados. Solo el transformer esta cuantizado; el codificador de texto y ambos VAE se descargan de sus repositorios originales en el primer uso.

La cuantizacion SVDQuant se realizo sin datos de calibracion, combinando weight-span smoothing, una rama low-rank de rango 32 y grupos INT4 de 64 elementos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto con resolucion de 1344x768.
- Generacion de audio estereo sincronizado con el video (audio-video conjunto).
- Seguimiento de prompts estructurados con campos como `integrated_multimodal_description`, `overall_soundscape` y `non_diegetic_music`.
- Modo few-step para generacion rapida en 8 o 4 pasos sin CFG.
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generacion de clips promocionales con audio: el modelo produce video y sonido sincronizado en una sola pasada, adecuado para prototipos de anuncios o contenido de redes sociales.
- Creacion de escenas de dialogo: el formato de prompt estructurado permite indicar lineas de dialogo con idioma e identificador de hablante, util para demos narrativas.
- Prototipado rapido en investigacion: la variante few-step en 8 pasos reduce el coste computacional para iterar sobre prompts y semillas.
- Despliegue en GPUs de consumo: la version INT4 de 10,0 GB permite ejecutar el transformer en tarjetas con menos VRAM que la version bf16.
- Generacion de video con efectos sonoros: el campo `overall_soundscape` permite describir ambientes sonoros, util para contenido de naturaleza o escenas de accion.
- Produccion de contenido educativo o divulgativo: clips de corta duracion con narracion y sonido generados a partir de descripciones textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el transformer INT4 ocupa 10,0 GB; hay que sumar el codificador de texto y los VAE, cuyo consumo no se detalla en la informacion disponible.
- GPU recomendadas: no se especifican modelos concretos; la variante NVFP4 esta pensada para RTX 50 o superior.
- Compatibilidad con GPU de consumo: probable en tarjetas con al menos 16 GB de VRAM para la variante INT4, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: nunchaku-lite (instalado desde GitHub, version 0.6.1 de PyPI no funciona) junto con el repositorio SANA de NVlabs; no compatible con Diffusers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SANA-Video 2.5 (bf16) | 16,9B | No disponible | No disponible | Apache 2.0 | Hugging Face (Efficient-Large-Model/SANA-Video_2.5) |
| SANA-Video 2.5 NVFP4 | 16,9B (cuantizado NVFP4) | No disponible | No disponible | Apache 2.0 | Hugging Face (rootonchair/SANA-Video_2.5-nunchaku-lite-nvfp4) |
| Este modelo (INT4) | 16,9B (transformer INT4 de 10,0 GB) | No disponible | No disponible | Apache 2.0 | Hugging Face (rootonchair/SANA-Video_2.5-nunchaku-lite-int4) |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de otros autores.

## Limitaciones y advertencias

- Los checkpoints solo cargan con nunchaku-lite, no con Diffusers, que carece de clase para SANA-Video 2.5.
- Las variantes `hadamard` requieren nunchaku-lite porque ningun otro cargador aplica su rotacion de Hadamard.
- La version 0.6.1 de nunchaku-lite en PyPI no ejecuta este modelo; es necesario instalar desde GitHub.
- Solo se cuantiza el transformer; el codificador de texto y los VAE se descargan de repositorios originales en el primer uso.
- Idiomas limitados a ingles y chino.
- Riesgo de alucinacion y sesgos: no se documenta informacion especifica.
- Uso comercial permitido bajo Apache 2.0, pero deben respetarse las licencias de los componentes descargados por separado.
- El contenido generado es sintetico; la model card advierte de que los videos y el audio son generados por IA.

## Enlaces

- Hugging Face: https://huggingface.co/rootonchair/SANA-Video_2.5-nunchaku-lite-int4
- Modelo base: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5
- Variante NVFP4: https://huggingface.co/rootonchair/SANA-Video_2.5-nunchaku-lite-nvfp4
- Repositorio SANA (NVlabs): https://github.com/NVlabs/Sana
- Repositorio nunchaku-lite: https://github.com/rootonchair/nunchaku-lite
