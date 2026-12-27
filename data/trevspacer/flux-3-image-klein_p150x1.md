# TrevSpacer/flux-3-image-klein_p150x1

## Resumen

TrevSpacer/flux-3-image-klein_p150x1 es un bundle de runtime para Tenstorrent Blackhole P150, una tarjeta aceleradora RISC-V de la empresa Tenstorrent, que ejecuta el modelo generativo Black Forest Labs FLUX 3 Image Klein junto con su ampliador de prompts Qwen3.5 9B PUP y un codificador ViT de 27 capas. No es un modelo de pesos original: es un empaquetado de despliegue que no redistribuye pesos (utiliza referencias externas a los repositorios de Black Forest Labs), con kernels de dispositivo propios escritos en RISC-V y un runtime C++20 denominado flux3d que elimina la dependencia de Python.

El paquete es relevante porque demuestra por primera vez en un único acelerador P150 la convivencia simultánea de los seis modelos del flujo (FLUX 3, PUP, ViT y decodificadores VAE), con 18,3 GiB asignados y 14,1 GiB de DRAM libres, y reduce la generación 2K a 9,16 segundos frente a los habituales esquemas de inferencia sobre GPU. La combinación de text-to-image, image-to-image y ampliación de prompts en el propio dispositivo (38,0 tok/s en el PUP) permite pipelines de generación de imágenes de alta resolución autonomos, sin servidor GPU externo.

La licencia declarada en el repositorio es Apache-2.0, aunque el uso de los pesos base de FLUX 3 exige aceptar la licencia de Black Forest Labs en Hugging Face.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de difusión generativa; el runtime incluye ViT de 27 capas y PUP Qwen3.5 9B como ampliador de prompts) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (PUP genera a 38 tok/s; tamaño de ventana no especificado) |
| Tipos de cuantizacion | BFP4 en capas MLP intermedias (L4..27) del PUP; FP32 en GDN/KV; no se detallan cuantizaciones del modelo principal |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (bundle); los pesos base dependen de la licencia de Black Forest Labs |
| Formato de pesos | .ttflux3 (empaquetado propio); referencia a pesos safetensors de Hugging Face |

## Arquitectura y entrenamiento

El bundle está diseñado para el acelerador Tenstorrent Blackhole P150 con topología MeshShape(1, 1). La arquitectura del runtime flux3d es C++20 y se apoya en tt-metal (versión declarada v0.81.1 en el flujo Python), ttmetal_runtime y cero enlazado con libpython. Incluye seis kernels de dispositivo propios en RISC-V para el die: bh_v, bh_ln, bh_acm, bh_acmln_v2, bh_qkv_nrs_v2, además de un kernel FP32 bh_pup_gdn de 32 núcleos para el ampliador. El flujo cuenta con un decodificador VAE sin L1_SMALL y completamente Conv3d (546 ms en frío, 657 ms en caliente, 7,0 ms en consolidación D2H) y un codificador VAE de referencia con 0,999936 de PCC.

El entrenamiento no es propio: los pesos proceden de black-forest-labs/flux-3-image-klein y, opcionalmente, de flux-3-image-klein-pup. No se dispone de datos sobre el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO en las etapas formativas de los modelos base. La innovación técnica del paquete reside en la explotación de la tarjeta: carga en frío de 5,94 s mediante mmap de cero-copia sobre .ttflux3, configuración de trazas persistentes de 0,001 s y un esquema de variantes de generación configurables (ultra, ultra_exact, fast16, quality, direct10).

## Capacidades

- Generación de imágenes texto-a-imagen (text-to-image) en resoluciones 1K (1024×1024) y 2K (2048×1120), con verificación limpia hasta 3072×2048.
- Generación de imágenes imagen-a-imagen (image-to-image) con 1 referencia, usando el ViT de 27 capas en el propio dispositivo.
- Ampliación de prompts (prompt upsampling) mediante el modelo PUP Qwen3.5 9B ejecutado también en la tarjeta, con tasa de 38,0 tok/s (26,3 ms por token).
- Perfiles de generación seleccionables en tiempo de ejecución: ultra, ultra_exact, fast16, quality y direct10, con distintos compromisos entre fidelidad y latencia.
- Decodificación VAE de alta eficiencia y codificación VAE de referencia para image-to-image.
- Interfaz de servicio HTTP local en el puerto configurable (ejemplo 127.0.0.1:8199).
- Integración con ComfyUI mediante nodos personalizados del repositorio fuente.
- Ejecución autocontenida en hardware Tenstorrent sin GPU.

## Casos de uso

- Generación de imágenes de alta resolución en entornos de borde: el modelo puede operar en una única tarjeta Blackhole P150 generando 2048×1120 en 9,16 s con el perfil ultra, lo que resulta adecuado para instalaciones sin GPU dedicada.
- Pipelines de creación de contenido editorial: con 3,92 s para 1024×1024 y un ampliador de prompts integrado (38,0 tok/s), el flujo puede convertir descripciones breves en composiciones de alta fidelidad sin un servicio de reescritura externo.
- Prototipado de imagen-a-imagen con referencia: el ViT de 27 capas y el codificador VAE (0,999936 de PCC) permiten transformar imágenes de referencia con control estructural en 6,24 s end-to-end.
- Servicio local de generación para equipos de investigación: el runtime C++20 evita Python y reduce la carga a 5,94 s, lo que facilita despliegues reproducibles con las mismas versiones de tt-metal declaradas.
- Integración en ComfyUI para artistas y diseñadores: los nodos personalizados permiten encadenar FLUX 3 con el ampliador PUP dentro de flujos gráficos estándar.
- Evaluación comparativa de pilas Tenstorrent: los perfiles ultra, fast16 y direct10 ofrecen distintos niveles de fidelidad y latencia para medir el impacto de la cuantización BFP4 de las capas MLP del PUP en la calidad final.
- Pruebas de carga y latencia en producción con GPU offload nulo: el bundle mide el rendimiento real de memoria y cómputo del P150 útil para dimensionar nodos de inferencia en centros de datos.

## Benchmarks y rendimiento

Los datos de rendimiento publicados por el autor se resumen en la siguiente tabla. No se han publicado resultados de benchmarks sobre conjuntos estándar como MMLU, HumanEval o GSM8K, al no tratarse de un modelo de lenguaje.

| Metrica | Valor |
|---|---|
| Carga en frío (flux3d C++20) | 5,94 s |
| DRAM asignada / libre | 18,3 GiB / 14,1 GiB |
| Generación 2K ultra (39,04 dB / 0,9903 SSIM8) | 9,16 s |
| Generación 2K ultra_exact | 9,995 s |
| Generación 2K fast16 | 8,49 s |
| Generación 2K quality | 7,82 s |
| Generación 2K direct10 | 5,51 s |
| Generación 1K ultra | 3,92 s |
| Generación 1K direct10 | 2,46 s |
| PUP Qwen3.5 9B (tokens/segundo) | 38,0 tok/s (26,3 ms/token) |
| PUP en t2i / 1-Ref ViT i2i | 6,54 s / 6,24 s |
| End-to-end auto_upsample + 2K ultra | 15,36 s |
| Decodificador VAE (frío / caliente) | 546 ms / 657 ms |
| Codificador VAE de referencia | 0,999936 PCC |
| Configuración de traza persistente | 0,001 s |

## Requisitos de hardware

- Tipo de dispositivo: 1 tarjeta Tenstorrent Blackhole P150 con topología MeshShape(1, 1); no requiere GPU x86 ni CUDA.
- Memoria: el bundle ocupa 18,3 GiB de DRAM y deja 14,1 GiB libres en el caso C++20, con 1,5 GiB más de margen que la versión Python.
- GPU recomendadas: no aplica; una P150 es suficiente y obligatoria para esta ejecución; soporte en otras tarjetas Tenstorrent no está declarado.
- Opciones de despliegue: demonio C++20 flux3d como ruta recomendada; servidor Python Ultra-v2 (tt-flux3-server) como alternativa; nodos ComfyUI; no se mencionan vLLM, llama.cpp, Ollama ni TGI al no ser arquitecturas de lenguaje estándar.
- Latencia y throughput: ver tabla de benchmarks; el flujo completo auto_upsample más 2K ultra se sitúa en 15,36 s.
- Entorno de software: tt-metal v0.81.1 para la ruta Python; variables TT_VISIBLE_DEVICES=0 y TT_METAL_INSPECTOR=0 como ejemplo de configuración.

## Comparativa con modelos similares

No hay alternativas equivalentes en Tenstorrent documentadas en la información disponible. Como referencia del modelo base se puede comparar con las versiones oficiales de FLUX 3 Image Klein y su variante PUP publicadas por Black Forest Labs en Hugging Face, pero no se dispone de datos de rendimiento de esas variantes en esta ficha.

| Modelo | Tipo | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|
| TrevSpacer/flux-3-image-klein_p150x1 | Bundle de runtime Text-to-Image | Tenstorrent Blackhole P150 | Apache-2.0 (bundle); pesos dependientes de BFL | Hugging Face y GitHub TrevSpacer/tt-flux3-1p150 |
| black-forest-labs/flux-3-image-klein | Modelo base | GPU estándar | Licencia de Black Forest Labs | Hugging Face |
| black-forest-labs/flux-3-image-klein-pup | Modelo base (ampliador de prompts) | GPU estándar | Licencia de Black Forest Labs | Hugging Face |

## Limitaciones y advertencias

- No redistribuye pesos: es obligatorio aceptar previamente la licencia de Black Forest Labs en Hugging Face para poder descargar los modelos base.
- La licencia Apache-2.0 se aplica al bundle de código y binarios; el uso comercial de las imágenes generadas queda condicionado por los términos de la licencia de FLUX 3 Image Klein, que pueden ser más restrictivos.
- Dependencia total de hardware Tenstorrent Blackhole P150: no hay soporte CUDA documentado en la información disponible; la portabilidad a otros aceleradores es nula por diseño.
- Versión de tt-metal sujeta a cambios: el ejemplo Python declara v0.81.1, por lo que versiones dispares pueden romper la compatibilidad de kernels.
- Las métricas de calidad (39,04 dB, 0,9903 SSIM8) provienen de una prueba concreta ("Deep Stars") y no garantizan un comportamiento uniforme en otros dominios.
- No se especifican idiomas ni se documentan sesgos conocidos del flujo generativo; el ampliador de prompts puede introducir sesgos propios de Qwen3.5.
- El proyecto no declara haberse entrenado o ajustado: las limitaciones conocidas de FLUX 3 Image Klein en cuanto a alucinación visual y adherencia a prompts muy específicos siguen aplicando.
- Repositorio de nueva creación (20 de diciembre de 2026) con cero descargas y cero likes en el momento de redacción; ausencia de auditoría externa y de reportes de la comunidad.
- Uso en producción exige asumir latencias medidas en la configuración del autor; no hay degradación publicada bajo carga concurrente.

## Enlaces

- Hugging Face: https://huggingface.co/TrevSpacer/flux-3-image-klein_p150x1
- Repositorio fuente: https://github.com/TrevSpacer/tt-flux3-1p150
- Release v2.0.0: https://github.com/TrevSpacer/tt-flux3-1p150/releases/tag/v2.0.0
- Instrucciones del runtime C++20: https://github.com/TrevSpacer/tt-flux3-1p150/blob/main/cpp/README.md
- Hilo de discusión en tt-metal: https://github.com/tenstorrent/tt-metal/discussions/70654
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Modelo base PUP: https://huggingface.co/black-forest-labs/flux-3-image-klein-pup
