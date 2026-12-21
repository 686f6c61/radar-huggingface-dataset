# Tomoali/MOSS-Image-SFT-4-steps-ryzen-ai-npu

## Resumen

MOSS-Image-SFT-4-steps-ryzen-ai-npu es un port no oficial del modelo de generación de imágenes MOSS-Image-SFT en su variante destilada a 4 pasos de denoising (LoRA fusionada), empaquetado específicamente para ejecutarse sobre la NPU XDNA 2 de los procesadores AMD Ryzen AI 300. Lo publica el usuario Tomoali en Hugging Face a partir del checkpoint akhaliq/MOSS-Image-SFT-4-steps, que a su vez deriva del modelo original OpenMOSS-Team/MOSS-Image-SFT.

El repositorio contiene únicamente el transformer compilado con las herramientas DynamicDispatch de Ryzen AI Software 1.8.0 en formato ONNX, no el pipeline completo. El text encoder, el VAE y el tokenizer se descargan aparte desde el modelo original mediante los scripts del repositorio de GitHub asociado. Genera imágenes cuadradas o rectangulares de hasta 1.048.576 píxeles (1024×1024), con dimensiones múltiplos de 16, y admite también image-to-image experimental.

Su relevancia es acotada pero concreta: permite ejecutar un modelo de difusión de texto a imagen íntegramente en la NPU integrada de un portátil o mini-PC con Ryzen AI 300, sin GPU dedicada, con tiempos de generación de decenas de segundos por imagen y consumo de CPU muy bajo (0,48–0,73 de un núcleo lógico de 16 en las mediciones del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (text-to-image), compilado como grafo ONNX para NPU XDNA 2; 42 bloques con FFN y atención separados |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; límite de tokens de texto: hasta 192 tokens en el frame 512 y hasta 256 tokens en el frame 1024 |
| Tipos de cuantizacion | Pesos en BFP16 para la pipeline NPU; el autor indica que puede diferir de la pipeline bf16 original del upstream |
| Idiomas soportados | No disponible (prompts de texto; el modelo base no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime), organizado en carpetas `common/ffn`, `512/attention` y `1024/attention` |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión para texto a imagen con 42 bloques. El port separa cada bloque en dos partes: la red feed-forward (`common/ffn/layer_00` a `layer_41`, 9,0 GB, 256 filas por llamada) compartida entre ambos tamaños de atención, y la parte de atención, con dos variantes: `512/attention` (3,8 GB) para hasta 262.144 píxeles, con 1.024 slots de imagen y hasta 192 tokens de texto, y `1024/attention` (4,1 GB) para hasta 1.048.576 píxeles, con 4.096 slots de imagen y hasta 256 tokens de texto. El generador elige automáticamente la variante de atención más pequeña que cubra el número de píxeles solicitado.

El checkpoint base es la variante SFT de 4 pasos de MOSS-Image con una LoRA fusionada, lo que reduce el proceso de denoising a 4 pasos. No se dispone de información sobre el dataset de entrenamiento, el número de tokens de imagen ni si hubo etapas de RLHF o DPO. Como innovación técnica del port, el modo `-Fast` mantiene 42 sesiones feed-forward activas entre pasos de denoising, reutilizando el FFN en lugar de recargarlo; según el autor, esto reduce el tiempo total de dos prompts de 1024×1024 con texto cacheado de 173,0 s y 197,1 s a 106,9 s y 98,9 s, con las mismas imágenes de salida, a costa de subir la memoria compartida pico de la NPU de 5,66 GiB a 7,07 GiB.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en resoluciones cuadradas y rectangulares de hasta 1.048.576 píxeles, con ambas dimensiones múltiplos de 16.
- Generación en 4 pasos de denoising gracias a la LoRA fusionada del checkpoint base.
- Image-to-image experimental mediante el parámetro `-InitImage` y un valor de `-Strength` (por ejemplo 0,90 en el ejemplo de la model card).
- Decodificación VAE en CPU en general, y en NPU cuando la salida es exactamente 1024×1024 usando el decodificador FLUX.2 compilado de AMD (`amd/FLUX.2-klein-4B-amdnpu`).
- Integración con ComfyUI mediante nodos propios (MOSS-Image y MOSS-Image Advanced con ancho, alto e imagen fuente opcional).
- Verificación de repetibilidad de la atención en NPU mediante `--verify-attention`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio: es exclusivamente un modelo de síntesis de imagen.

## Casos de uso

- Generación de ilustraciones y assets en un portátil con Ryzen AI 300 sin GPU dedicada: el transformer corre en la NPU y el text encoder en CPU, con un uso de CPU de 0,48–0,73 de un núcleo lógico, lo que deja el resto del sistema libre para otras tareas.
- Prototipado rápido de prompts en local: con 4 pasos de denoising y texto cacheado, dos imágenes de 1024×1024 se generan en torno a 100 s cada una en modo `-Fast` sobre un Ryzen AI 7 PRO 350 con 32 GB de RAM.
- Iteración image-to-image sobre un resultado previo: el ejemplo de la model card genera una taza y luego la usa como `-InitImage` con `-Strength 0.90` para cambiar su color, un flujo útil para variaciones controladas de un diseño.
- Integración en flujos de ComfyUI: los nodos MOSS-Image y MOSS-Image Advanced permiten encadenar el modelo con otros nodos del ecosistema para composición, retoque o lotes de imágenes.
- Generación de imágenes rectangulares para banners o miniaturas: el generador admite dimensiones como 640×384 con la instalación de 512, seleccionando automáticamente la atención adecuada.
- Evaluación de despliegue en NPU para equipos corporativos: permite medir latencia, memoria compartida pico (5,66–7,07 GiB) y repetibilidad en hardware Ryzen AI antes de decidir una arquitectura de inferencia en producción.
- Experimentación académica con modelos de difusión destilados a 4 pasos en hardware de bajo consumo, comparando la pipeline BFP16 en NPU con la pipeline bf16 del upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU u otros) en la información disponible. El autor sí publica mediciones de tiempo de ejecución en un Ryzen AI 7 PRO 350 con 32 GB de RAM:

| Escenario | Configuracion | Tiempo |
|---|---|---|
| 1024×1024, texto cacheado, modo `-Fast` | Driver 32.0.20102.4480 | 106,9 s y 98,9 s (dos prompts) |
| 1024×1024, texto cacheado, modo por defecto anterior | Driver 32.0.20102.4480 | 173,0 s y 197,1 s |
| 1024×1024, texto sin cachear, modo `-Fast` | Driver 32.0.20102.4480 | 144,3 s |
| 512×512, runtime original | Driver 32.0.203.329 | 117 s de carga + 32 s por imagen |
| 1024×1024, runtime original | Driver 32.0.203.329 | 143 s de carga + 65 s por imagen |
| Memoria compartida pico de la NPU | Modo `-Fast` frente a modo anterior | 7,07 GiB frente a 5,66 GiB |

## Requisitos de hardware

- NPU XDNA 2 de un procesador AMD Ryzen AI 300-series; el autor ha medido sobre un Ryzen AI 7 PRO 350 con 32 GB de RAM.
- Windows 11 con el driver de NPU correspondiente (32.0.20102.4480 o 32.0.203.329 en las mediciones publicadas).
- Ryzen AI Software 1.8.0 para compilar y ejecutar los grafos ONNX con DynamicDispatch.
- Almacenamiento: 12,9 GB para la instalación de 512 (`common` + `512`) y 13,1 GB para la de 1024 (`common` + `1024`); con `setup.ps1 -Size all` se descargan ambas.
- Memoria compartida de NPU: 5,66 GiB en el modo por defecto y 7,07 GiB en modo `-Fast`.
- No requiere GPU dedicada; el autor reporta un uso de GPU integrada del 0 %.
- Despliegue mediante los scripts de PowerShell del repositorio de GitHub (`setup.ps1`, `gen.ps1`) o mediante los nodos de ComfyUI del repositorio del autor. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al ser un modelo de difusión en ONNX para NPU.
- Latencia y throughput: ver la tabla de benchmarks (32 s por imagen a 512×512 y 65 s por imagen a 1024×1024 en el runtime original, más el tiempo de carga inicial de 117–143 s).

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion maxima | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tomoali/MOSS-Image-SFT-4-steps-ryzen-ai-npu | No disponible | 1.048.576 px | NPU AMD Ryzen AI 300 (XDNA 2) | Apache-2.0 | Hugging Face, port no oficial |
| akhaliq/MOSS-Image-SFT-4-steps | No disponible | No disponible | GPU (bf16) | No disponible en la informacion | Hugging Face |
| OpenMOSS-Team/MOSS-Image-SFT | No disponible | No disponible | GPU (bf16) | No disponible en la informacion | Hugging Face |
| amd/FLUX.2-klein-4B-amdnpu | 4B (según el nombre del repositorio) | No disponible | NPU AMD | No disponible en la informacion | Hugging Face; usado aquí solo como decodificador VAE a 1024×1024 |

La comparación cuantitativa de calidad de imagen entre estas variantes no está disponible en la información proporcionada; el autor solo indica que la pipeline BFP16 en NPU puede producir una composición distinta a la pipeline bf16 del upstream con la misma semilla.

## Limitaciones y advertencias

- Port no oficial: el autor lo declara explícitamente y remite a un fichero NOTICE.md; no hay garantía de soporte ni de paridad con el modelo original.
- Solo contiene el transformer; el text encoder, el VAE y el tokenizer deben descargarse aparte desde MOSS-Image-SFT mediante los scripts del repositorio.
- Repetibilidad: a 512×512, llamadas repetidas de atención en NPU produjeron resultados diferentes con el driver 32.0.20102.4480; existe una comprobación opcional `--verify-attention`, pero no elimina el problema.
- La pipeline BFP16 en NPU puede generar composiciones distintas a la pipeline bf16 del upstream con la misma semilla, lo que complica reproducir resultados entre entornos.
- Restricción de resolución: ambas dimensiones deben ser múltiplos de 16 y el total no puede superar 1.048.576 píxeles.
- Límite de texto: hasta 192 tokens en el frame 512 y hasta 256 en el frame 1024, lo que limita prompts largos o muy descriptivos.
- Dependencia estricta de Windows 11, Ryzen AI Software 1.8.0 y drivers concretos de NPU; no hay ruta documentada para Linux ni para GPU.
- El modo image-to-image está marcado como experimental.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del port.
- No se dispone de información sobre sesgos del modelo base, tasas de alucinación visual ni evaluación de calidad de las imágenes generadas.
- Licencia Apache-2.0 en el port; conviene verificar la licencia del checkpoint base y del modelo original antes de un uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tomoali/MOSS-Image-SFT-4-steps-ryzen-ai-npu
- Modelo base del port: https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
- Modelo original: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Scripts de instalación y generación: https://github.com/tomhda/moss-image-ryzen-ai-npu
- Nodos y flujos de ComfyUI: https://github.com/tomhda/ComfyUI-tomhda-RyzenAI-NPU
- Aviso legal del port: https://github.com/tomhda/moss-image-ryzen-ai-npu/blob/main/NOTICE.md
- Notas técnicas: https://github.com/tomhda/moss-image-ryzen-ai-npu/blob/main/docs/how-it-works.md
- Decodificador FLUX.2 de AMD: https://huggingface.co/amd/FLUX.2-klein-4B-amdnpu
- Documentación de Ryzen AI Software 1.8.0: https://ryzenai.docs.amd.com/en/1.8/inst.html
