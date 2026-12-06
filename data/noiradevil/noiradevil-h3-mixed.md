# NoiraDEVIL/NoiraDEVIL-H3-Mixed

## Resumen

NoiraDEVIL-H3-Mixed es una compilación de precisión mixta (BF16 + INT8) del modelo MiniMax H3 FL2VA, un modelo de generación de vídeo con audio a partir de texto. Lo publica el usuario NoiraDEVIL como adaptación para ComfyUI de los pesos oficiales de MiniMax, sin reentrenamiento: cada tensor se copia byte a byte desde los ficheros BF16 o INT8 ConvRot de Comfy-Org. El objetivo es acercarse a la calidad de BF16 con la velocidad de INT8 en una GPU de 16 GB de VRAM.

La innovación no está en la arquitectura (heredada íntegramente de MiniMax H3) sino en la selección de capas: las más sensibles a la cuantización (todas las `attn.out_proj`, las `adaln_proj` y los bloques 0, 1, 48 y 49) se mantienen en BF16, mientras que el resto usa los pesos INT8 ConvRot oficiales. Se ofrecen dos variantes: una completa de 50,3 GB para flujos de 50 pasos y otra podada de 24,3 GB para el flujo turbo de 2 pasos con adaptadores pi-H3.

Es relevante ahora porque demuestra una vía práctica para ejecutar un modelo de vídeo de gran tamaño en hardware de consumo (RTX 4070 Ti SUPER de 16 GB), con tiempos medidos de entre 2 y 7 minutos por clip de 124 fotogramas a 1376 × 768 con audio. La licencia, no obstante, impone restricciones territoriales severas que condicionan por completo su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniMax H3 FL2VA, difusión para vídeo con audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 + INT8 ConvRot en precisión mixta; variante podada con curva AdaLN |
| Idiomas soportados | no disponibles |
| Licencia | minimax-h3-community-license (MiniMax H3 Community License Agreement) |
| Formato de pesos | safetensors (dos ficheros: 50,3 GB completo y 24,3 GB podado) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base MiniMax H3 FL2VA más allá de que es un modelo de difusión para generación de vídeo con audio (pipeline text-to-video). El repositorio no documenta número de parámetros, composición del dataset de entrenamiento, número de tokens ni procesos de alineación como RLHF o DPO.

Lo que sí está documentado es el proceso de construcción de esta compilación: no hay reentrenamiento. Cada tensor se copia directamente desde los ficheros oficiales de Comfy-Org (BF16 o INT8 ConvRot) y se seleccionan en BF16 las capas sensibles a la cuantización. El script `tools/make_mixed_fl2va.py` permite reconstruir ambos ficheros desde los originales. La variante podada emplea una forma de curva AdaLN, requisito de los adaptadores pi-H3 para el flujo turbo. El codificador de texto asociado es Qwen3-VL-32B, bajo licencia Apache 2.0.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución de 1376 × 768 y 124 fotogramas a 24 FPS.
- Generación de audio sincronizado junto con el vídeo en una sola pasada.
- Flujo de alta calidad con 50 pasos Euler y caché V4 Curve.
- Flujo turbo de 2 pasos mediante adaptadores pi-H3 1.5 (DWD) sobre la variante podada.
- Compatibilidad con el nodo Cache V4 Curve y el H3 Power LoRA Stack de NoiraDEVILNodes.
- Deflicker RAFT integrado en los flujos de trabajo medidos.
- Carga directa en ComfyUI mediante el nodo estándar Load Diffusion Model (`UNETLoader`).

## Casos de uso

- Prototipado rápido de vídeo generativo en estación de trabajo: con una RTX 4070 Ti SUPER de 16 GB se obtiene un clip de 124 fotogramas con audio en 6-7 minutos usando el modelo mixto completo, lo que permite iterar sobre prompts sin acceso a clúster.
- Producción de clips cortos para redes sociales: el flujo turbo de 2 pasos entrega un clip en unos 2 minutos, adecuado para tomas calmadas donde la nitidez por fotograma se mantiene dentro del 1 % respecto a BF16.
- Previsualización de storyboards animados: el modelo genera escenas con audio, lo que permite evaluar ritmo y ambiente sonoro antes de una producción final con herramientas de mayor coste.
- Generación de material de referencia para VFX: la similitud SSIM de 0,78 frente a BF16 en escenas de tejado ofrece tomas coherentes para composición posterior.
- Investigación sobre cuantización en modelos de difusión de vídeo: los ficheros y el script de reconstrucción permiten estudiar el impacto de mantener capas concretas en BF16 frente a INT8 puro (SSIM 0,75) o podado (0,73).
- Automatización de contenido audiovisual en pipelines ComfyUI: la integración con `UNETLoader` y los flujos JSON publicados facilita encadenar generación, decodificación y deflicker en un grafo reproducible.
- Evaluación comparativa de adaptadores LoRA: el H3 Power LoRA Stack incluido en los flujos permite medir el efecto de distintos adaptadores sobre la misma base mixta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible. El autor sí reporta mediciones propias de tiempo y similitud en una RTX 4070 Ti SUPER de 16 GB con 32 GB de RAM, a 1376 × 768, 124 fotogramas, 24 FPS, con audio y deflicker RAFT:

| Configuracion | Pasos | Tiempo extremo a extremo |
|---|---:|---:|
| BF16 original, mismo grafo y cache | 50 | ~9 min 15 s |
| NoiraDEVIL Mixed + Cache V4 Curve | 50 | 6 min 04 s a 7 min 16 s |
| NoiraDEVIL Pruned Mixed + pi-H3 1.5 | 2 | 1 min 58 s (primera ejecución) |

| Metrica de calidad | Valor |
|---|---|
| SSIM frente a render BF16 (escena de tejado) | 0,78 (vs. 0,75 INT8 completo, 0,73 INT8 podado) |
| Nitidez por fotograma en escena de acción rápida | dentro del 1 % respecto a BF16 |
| Fidelidad bit a bit frente a BF16 | no (misma semilla y prompt dan una toma relacionada, no idéntica) |

## Requisitos de hardware

- VRAM: el autor apunta a un objetivo de 16 GB; el fichero completo pesa 50,3 GB y el podado 24,3 GB, por lo que se requiere descarga en disco y carga por capas o descarga parcial según el grafo de ComfyUI.
- GPU recomendadas: RTX 4070 Ti SUPER 16 GB es la configuración medida por el autor; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, al menos en la RTX 4070 Ti SUPER de 16 GB con 32 GB de RAM del sistema.
- Despliegue: ComfyUI con el nodo estándar Load Diffusion Model (`UNETLoader`) y los nodos NoiraDEVILNodes (Cache V4 Curve). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 6-7 minutos por clip de 124 fotogramas con el flujo de 50 pasos mixto y ~2 minutos con el turbo de 2 pasos, en el hardware indicado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparación más directa posible es con las variantes del propio modelo base:

| Version | Tamano | Precision | SSIM vs BF16 | Tiempo (50 pasos) |
|---|---:|---|---:|---:|
| MiniMax H3 BF16 original | no disponible | BF16 | 1,00 (referencia) | ~9 min 15 s |
| NoiraDEVIL Mixed completo | 50,3 GB | BF16 + INT8 | 0,78 | 6 min 04 s - 7 min 16 s |
| NoiraDEVIL Pruned Mixed | 24,3 GB | BF16 + INT8 podado | 0,73 | no medido a 50 pasos |

## Limitaciones y advertencias

- Restricción territorial grave: la licencia MiniMax H3 Community License solo permite uso y redistribución fuera de la Unión Europea, el Reino Unido, la República de Corea y los Estados Unidos. No debe descargarse ni usarse en esos territorios.
- La redistribución debe incluir los ficheros LICENSE y NOTICE.
- Todo contenido generado publicado debe declararse explícitamente como generado por máquina.
- El modelo mixto no es idéntico bit a bit a BF16: con la misma semilla y prompt produce una toma relacionada pero distinta, lo que invalida la reproducibilidad exacta respecto al original.
- El flujo turbo de 2 pasos muestra smear en movimiento muy rápido; solo es adecuado para tomas calmadas.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de los resultados reportados.
- El codificador de texto Qwen3-VL-32B está bajo Apache 2.0, licencia distinta a la del modelo de difusión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoiraDEVIL/NoiraDEVIL-H3-Mixed
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Pesos oficiales en Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- Adaptadores pi-H3: https://huggingface.co/Lakonik/pi-H3
- Nodos y flujos ComfyUI: https://github.com/NoiraDEVIL/NoiraDEVILNodes
