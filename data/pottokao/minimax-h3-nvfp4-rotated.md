# pottokao/MiniMax-H3-NVFP4-rotated

## Resumen

MiniMax-H3-NVFP4-rotated es una cuantización NVFP4 con rotación Hadamard del modelo base MiniMax-H3 de MiniMaxAI, un DiT (Diffusion Transformer) de generación de vídeo con audio sincronizado. Lo publica el usuario pottokao como un único archivo safetensors de aproximadamente 12,5 GB que cabe íntegramente en una GPU Blackwell de 16 GB sin descarga a CPU, ejecutándose sobre el kernel nunchaku W4A4. El objetivo es hacer viable la inferencia de un modelo de vídeo de gran tamaño en hardware de consumo, manteniendo una nitidez cercana a bf16.

La innovación principal es la rotación: se aplica una transformada de Hadamard por bloques de 256 antes de la GEMM NVFP4 W4A4, al estilo QuaRot, para repartir los valores atípicos y evitar que la rejilla de 4 bits quede dominada por unos pocos valores grandes. Según el autor, esto mejora la nitidez medible (aproximadamente un 70 % en un proxy de varianza laplaciana) a costa de un 15 % de tiempo por paso.

Esta es la línea de calidad y estabilidad (8 pasos completos), pensada para escenas difíciles como neón nocturno, lluvia o agua, donde la línea FastH3 de 4 pasos presenta parpadeo temporal. El modelo se distribuye bajo la licencia comunitaria MiniMax-H3 y requiere un nodo personalizado de ComfyUI para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) para vídeo y audio sincronizado, con cuantización NVFP4 rotada (QuaRot-style, Hadamard por bloques de 256) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (generación de vídeo; límite práctico por resolución: 310 fotogramas a 480p, 124 a 768p) |
| Tipos de cuantizacion | NVFP4 (W4A4) con rotación; bloques NVFP4 completos, AdaLN con base de curva y "islas" en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax-H3 Community License (uso comercial con atribución; usuarios de EE. UU., Reino Unido, UE y Corea del Sur deben solicitar autorización a MiniMax; más de 20 M USD/año requiere autorización separada) |
| Formato de pesos | safetensors (archivo único `h3_base_T1.safetensors`, ~12,5 GB) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un Diffusion Transformer que genera vídeo con pista de audio sincronizada a 32 kHz estéreo, entrenado por MiniMaxAI. Esta publicación no reentrena el modelo: aplica una cuantización de pesos y activaciones a 4 bits (NVFP4, formato de coma flotante de 4 bits con escala por bloque) sobre los bloques lineales del DiT. El autor indica que se envuelven 200 capas lineales en la variante rotada, sin ninguna protegida en bf16, y que el AdaLN se mantiene con base de curva y algunas partes en bf16.

La técnica de rotación consiste en una transformada de Hadamard por bloques de 256 aplicada en tiempo de ejecución antes de la GEMM W4A4, siguiendo el enfoque QuaRot: al repartir los valores atípicos, la rejilla de cuantización de 4 bits no queda dominada por unos pocos valores grandes. El autor reporta una comparación con pesos y ajustes idénticos, activando y desactivando solo la rotación, en la que la rotación mantiene bordes nítidos donde la NVFP4 sin rotar produce velo, con una mejora de aproximadamente el 70 % en un proxy de nitidez por varianza laplaciana, a cambio de un 15 % de coste por paso y una semilla distinta por muestra. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (pipeline text-to-video) con resolución de 480p (832x480) y 768p.
- Generación de audio sincronizado con el vídeo, a 32 kHz estéreo.
- Generación de clips de hasta 310 fotogramas a 480p (aproximadamente 12,9 s) y 124 fotogramas a 768p (aproximadamente 5,17 s) en modo dinámico sobre una GPU de 16 GB.
- Muestreo en 8 pasos de denoising, con estabilidad temporal en escenas complejas (neón nocturno, lluvia, salpicaduras de agua).
- Integración con ComfyUI mediante el nodo personalizado H3RotNVFP4Loader.
- Ejecución con el codificador de texto en CPU (CLIPLoader con device=cpu) para liberar VRAM.
- Soporte de tool calling, agentes, razonamiento multi-paso, matemáticas, visión o modo thinking: no disponible (no es un modelo de lenguaje; es un modelo de difusión de vídeo).

## Casos de uso

- Generación de clips publicitarios de producto: el modelo produce vídeo con audio sincronizado en un solo paso de inferencia, adecuado para prototipos rápidos de anuncios de 5 a 13 segundos en 480p o 768p sobre una única GPU de 16 GB.
- Previsualización de storyboards para cine y animación: permite iterar sobre planos con iluminación compleja (neón, lluvia, reflejos) en unos 66 segundos por clip de 124 fotogramas a 480p en una RTX 5070 Ti, sin necesidad de un clúster.
- Creación de contenido para redes sociales: clips cortos con audio integrado generados localmente, sin depender de servicios en la nube, con la ventaja de privacidad y control sobre los datos de entrada.
- Prototipado de escenas de videojuegos o entornos virtuales: el modelo puede generar referencias visuales animadas de entornos (azoteas sci-fi, mar, calle lluviosa) para artistas técnicos que necesitan material de referencia rápido.
- Investigación en cuantización de modelos generativos: el repositorio sirve como caso de estudio reproducible de NVFP4 con rotación Hadamard sobre un DiT de vídeo, con métricas de nitidez y coste por paso documentadas por el autor.
- Demostraciones y pruebas de concepto en hardware de consumo: al caber en 16 GB sin offload, permite a desarrolladores con una RTX 5070 Ti o similar evaluar un modelo de vídeo de gran tamaño antes de invertir en infraestructura mayor.
- Generación de material de archivo (b-roll) para edición: clips de mar, lluvia o paisajes urbanos con audio ambiente, útiles como material de relleno en producciones de bajo presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta mediciones de rendimiento en inferencia sobre una RTX 5070 Ti de 16 GB:

| Metrica | Valor medido |
|---|---|
| Residencia en VRAM | 13,6 GB de pico, ~0,9 GB de offload a CPU |
| RAM del sistema para cargar | ~31 GB |
| Tiempo por paso | 5,7 s |
| Clip completo 480p (832x480), 124 fotogramas | ~66 s en caliente |
| Longitud máxima a 480p (modo dinámico) | ~12,9 s (310 fotogramas) |
| Longitud máxima a 768p (modo dinámico) | ~5,17 s (124 fotogramas) |
| Pasos de denoising | 8 |
| Coste de la rotación | ~15 % adicional por paso |
| Mejora de nitidez por rotación | ~+70 % en proxy de varianza laplaciana |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 13,6 GB de pico en el escenario medido (480p, 124 fotogramas, 8 pasos), con un offload a CPU de unos 0,9 GB.
- GPU recomendadas: RTX 5070 Ti de 16 GB (medida por el autor), otras GPU Blackwell de la serie RTX 50 y GB10; se requiere arquitectura Blackwell para el kernel NVFP4.
- Cabe en GPU de consumo: sí, en tarjetas Blackwell de 16 GB o más; no se ha verificado en arquitecturas anteriores (Ampere, Ada) porque el kernel nunchaku W4A4 NVFP4 está orientado a Blackwell.
- RAM del sistema: aproximadamente 31 GB para cargar el archivo único.
- Opciones de despliegue: ComfyUI con el nodo personalizado H3RotNVFP4Loader y el kernel nunchaku (verificado con torch 2.12.1+cu130 y una wheel de nunchaku para cu13/torch2.12 en Linux); el codificador de texto se ejecuta en CPU.
- Latencia y throughput: 5,7 s por paso; un clip de 124 fotogramas a 480p tarda unos 66 s en caliente en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-NVFP4-rotated (esta ficha) | no disponible | 480p y 768p; hasta 310 fotogramas a 480p | 8 pasos, 5,7 s/paso, 13,6 GB de VRAM en RTX 5070 Ti | MiniMax-H3 Community | Hugging Face, requiere nodo ComfyUI |
| MiniMax-H3-FastH3-NVFP4-rotated | no disponible | misma base | 4 pasos, aproximadamente 5 veces más rápido, con parpadeo en escenas de neón y agua | MiniMax-H3 Community | Hugging Face, mismo ecosistema |
| MiniMax-H3 (base, bf16) | no disponible | no disponible | referencia de calidad; no cabe en 16 GB | MiniMax-H3 Community | Hugging Face (MiniMaxAI) |

No se dispone de datos de benchmarks comparativos entre estas variantes más allá de las mediciones de tiempo y nitidez reportadas por el autor.

## Limitaciones y advertencias

- El modelo es una cuantización de 4 bits: aunque el autor reporta nitidez cercana a bf16, pueden aparecer artefactos en escenas de detalle fino no cubiertas por sus pruebas.
- La rotación introduce una semilla distinta por muestra; los resultados no son idénticos a los de la versión sin rotar con la misma semilla.
- El límite de longitud de clip depende de la resolución: a 768p el máximo es de aproximadamente 5,17 s en una GPU de 16 GB, lo que puede ser insuficiente para producciones que requieran planos más largos.
- Requiere hardware Blackwell y el kernel nunchaku; no funciona en GPU anteriores sin verificación, y la instalación depende de versiones concretas de torch y CUDA (torch 2.12.1+cu130 en Linux).
- La licencia comunitaria impone condiciones: uso comercial con atribución, solicitud de autorización a MiniMax para usuarios de EE. UU., Reino Unido, UE y Corea del Sur, y autorización separada para ingresos superiores a 20 M USD/año; conviene verificar el cumplimiento antes de usarlo en producción.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de seguridad del modelo base en la documentación proporcionada.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validación comunitaria es muy limitada.
- El modelo no es un modelo de lenguaje: no admite tool calling, agentes ni razonamiento multi-paso; su uso es exclusivamente de generación de vídeo y audio.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/pottokao/MiniMax-H3-NVFP4-rotated
- Variante rápida de 4 pasos: https://huggingface.co/pottokao/MiniMax-H3-FastH3-NVFP4-rotated
- Nodo cargador de ComfyUI: https://huggingface.co/pottokao/H3-RotNVFP4-ComfyUI-Loader
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
