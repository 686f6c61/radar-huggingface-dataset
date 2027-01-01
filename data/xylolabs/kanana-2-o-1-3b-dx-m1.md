# Xylolabs/kanana-2-o-1.3b-DX-M1

## Resumen

`Xylolabs/kanana-2-o-1.3b-DX-M1` es un paquete cuantizado en INT8 y compilado en formato DXNN v9 de Xenova2/kanana-2-o-1.3b de Kakao, publicado por Xylolabs para ejecutarse sobre el acelerador NPU DEEPX DX-M1 mediante el runtime abierto `dx-open-runtime`. El paquete cubre las tres modalidades del modelo base (decodificador de texto, torre de visión y torre de audio) en 432 grafos NPU, con un tamaño de repositorio de 3,0 GB.

El modelo base es un modelo omnímodo de 1.300 millones de parámetros con enfoque en coreano e inglés, orientado a cargas de trabajo en el borde (edge). Esta variante no modifica los pesos de forma creativa: aplica una cuantización INT8 con calibración (GPTQ/BFP según el repositorio de herramientas de Xylolabs) y un empaquetado específico para la NPU DX-M1, de modo que el modelo pueda ejecutarse en hardware de bajo consumo sin GPU.

Su relevancia reside en que demuestra que un modelo multimodal de 1,3B puede desplegarse íntegramente en una NPU de borde con pérdida de calidad medida y documentada frente a FP32 (KL de 0,0057 en WikiText-2, 94,96 % de top-1), lo que interesa a quienes integran IA generativa en dispositivos con restricciones térmicas y de potencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + torre de visión + torre de audio), empaquetada en DXNN v9 |
| Parametros totales | 1,3 mil millones (modelo base `kakaocorp/kanana-2-o-1.3b`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 tokens en el ejemplo de ejecución; máximo no disponible |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | Coreano e inglés (según evaluación EN/KO); el resto no disponible |
| Licencia | Kanana Open License Agreement (`other`, heredada del modelo base) |
| Formato de pesos | DXNN (paquete propio de DEEPX) y grafos por NPU; no se publican safetensors ni GGUF |
| Libreria | `dxrt` (dx-open-runtime) |
| Hardware objetivo | DEEPX DX-M1 (M.2, PCIe 3.0 x4) |
| Tamaño del repositorio | 3,0 GB |

## Arquitectura y entrenamiento

El modelo base `kakaocorp/kanana-2-o-1.3b` es un modelo omnímodo de 1,3B parámetros que combina un decodificador de lenguaje con torres específicas de visión y audio. Esta variante de Xylolabs no aporta entrenamiento nuevo: toma los pesos del modelo base, los cuantiza a INT8 y los compila en 432 grafos DXNN v9 para la NPU DX-M1, incluyendo el decodificador de texto, la torre de visión y la torre de audio. Según el changelog, dos de las tres convoluciones de front-end de audio se ejecutan en la NPU (`audio_front/`).

La evaluación publicada compara la salida INT8 frente a FP32: la divergencia es pequeña en todas las modalidades (KL de 0,0057 en WikiText-2, KL de 0,0049 en chat, similitud coseno de 0,989 en visión y 0,999 en audio), y la precisión en tareas de reconocimiento de voz simulada es incluso ligeramente superior a la del modelo en FP32 (3,76 % frente a 3,84 % de errores). No se detallan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto en inglés y coreano.
- Razonamiento conversacional multi-turno (evaluado en modo chat con KL frente a FP32).
- Comprensión de imágenes: la torre de visión se ejecuta en la NPU con similitud coseno de 0,989 frente a FP32 sobre cuatro imágenes COCO.
- Reconocimiento de voz y procesamiento de audio: la torre de audio acepta entradas log-mel de `128 x frames` y ha sido evaluada con 120 clips de voz simulados.
- Procesamiento multimodal en el dispositivo, sin necesidad de GPU ni de servicios en la nube.
- Ejecución totalmente en NPU DX-M1 con runtime C++ de código abierto (`dx-open-runtime`), incluyendo prefill y decodificación.
- Capacidad de entremezclar embeddings de audio y texto mediante las opciones `--embeds` y `--splice-token` del runtime.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistentes de voz en el borde: la torre de audio se ejecuta en la NPU en 288,2 ms para 11 segundos de habla, lo que permite integrar un pipeline de reconocimiento de voz en dispositivos sin GPU, con un error medido del 3,76 % en 120 clips simulados.
- Descripción de imágenes en dispositivos empotrados: la torre de visión consume 0,100 GiB de memoria en la NPU DX-M1, lo que la hace apta para cámaras inteligentes o terminales de inspección con bajo consumo.
- Asistencia conversacional en coreano e inglés: el modelo responde correctamente 28 de 33 preguntas greedy en EN/KO con prefill, igual que la versión BF16, lo que respalda su uso en interfaces de chat para usuarios coreanohablantes.
- Prototipado y validación de modelos cuantizados en NPU: el paquete sirve como referencia reproducible para medir el impacto de INT8 en calidad (KL, top-1, PPL), útil para equipos que evalúan hardware de borde antes de comprar.
- Integración en kioscos o terminales interactivos con restricciones de potencia: al consumir 1,212 GiB de memoria para decodificación de texto (2,269 GiB con prefill), el modelo cabe holgadamente en la NPU DX-M1 y en un chasis pasivo.
- Aplicaciones de accesibilidad: transcripción de voz (error del 3,76 %) combinada con generación de texto en el mismo dispositivo, sin enviar datos a la nube, para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Los siguientes datos proceden de la model card y se midieron en un DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X y `dxm1-open 3.2.2`, con 128 tokens de entrada y salida para texto.

| Metrica | Valor |
|---|---:|
| Memoria DX-M1 (texto, decode) | 1,212 GiB |
| Memoria DX-M1 (texto, con prefill) | 2,269 GiB |
| Memoria DX-M1 (visión) | 0,100 GiB |
| Memoria DX-M1 (audio) | 0,132 GiB |
| TTFT (texto) | 840,68 ms |
| Velocidad de decodificación (texto) | 19,12 tok/s |
| KL en WikiText-2 frente a FP32 | 0,005708 (top-1 94,96 %, PPL 35,597) |
| KL en chat frente a FP32 | 0,004941 (top-1 93,95 %) |
| Respuestas greedy EN/KO (`--prefill`) | 28/33 (BF16: 28/33) |
| Similitud coseno visión frente a FP32 | 0,989223 (4 imágenes COCO) |
| Similitud coseno audio frente a FP32 | 0,999242 (139 tokens) |
| Codificador de audio (11 s de habla) | 288,2 ms (fw 2.8.1, `dxm1-open 3.2.3`, 6 hilos) |
| Voz a texto (120 clips, simulado) | 3,76 % de errores (FP32: 3,84 %) |

No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por lo que no se incluyen datos comparativos frente a otros modelos.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 con enlace PCIe 3.0 x4 y firmware 2.7.6 o superior (se citan además firmwares 2.8.1 y runtime 3.2.3 para el front-end de audio).
- Memoria de la NPU: 1,212 GiB para el decodificador de texto en modo decode; 2,269 GiB incluyendo prefill; 0,100 GiB para visión; 0,132 GiB para audio.
- CPU de soporte: el benchmark usa un Ryzen 5 9600X con 6 hilos en el codificador de audio; no se detallan requisitos mínimos de CPU.
- No es un modelo pensado para GPU; no se documentan requisitos ni rendimiento en CUDA, ROCm ni Metal.
- Despliegue: runtime C++ `dx-open-runtime` (rama `cpp-runtime-3.2.2`) y controlador `dxm1-open` 3.2.2 (o 3.2.3 para audio). No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en DX-M1: TTFT de 840,68 ms y decodificación de 19,12 tok/s en texto; 288,2 ms para 11 s de audio en el codificador.
- El flujo de inicio rápido requiere clonar `dx-open-runtime`, compilar los binarios `dxm1_new_rt`, `kanana_vis_enc` y `kanana_aud_enc` con `g++ -O3 -std=c++20` y descargar el paquete desde Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Hardware |
|---|---|---|---|---|---|
| `Xylolabs/kanana-2-o-1.3b-DX-M1` | 1,3B | 512 tokens en el ejemplo (máximo no disponible) | Texto, visión, audio | Kanana Open License (`other`) | NPU DX-M1 |
| `kakaocorp/kanana-2-o-1.3b` | 1,3B | no disponible | Texto, visión, audio | Kanana Open License | GPU o CPU genérica |
| Otras variantes cuantizadas de Kanana 2 Omni 1.3B | no disponible | no disponible | no disponible | Kanana Open License | no disponible |

El paquete DX-M1 es una reempaquetado de INT8 del modelo base; frente a este, la comparación relevante es de precisión y eficiencia (KL de 0,0057 en WikiText-2, 19,12 tok/s en la NPU) más que de capacidades. No se dispone de datos de modelos comparables de la misma categoría (omnímodos de 1,3B en NPU de borde) en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización INT8 con calibración: la calidad no es idéntica a la del modelo base en FP32, aunque la divergencia medida es pequeña (KL de 0,0049 en chat, top-1 del 93,95 %).
- El modelo se evaluó únicamente en inglés y coreano; no hay datos sobre otros idiomas.
- La ventana de contexto documentada en el ejemplo es de 512 tokens; el máximo real no se indica, por lo que no debe asumirse un contexto mayor sin verificación.
- El paquete está atado al hardware DEEPX DX-M1 y al runtime `dx-open-runtime`; no es portable a GPU ni a CPU con los formatos habituales (no hay safetensors ni GGUF).
- Licencia `other` (Kanana Open License Agreement) heredada de Kakao: el uso debe cumplir las leyes aplicables y las guías de IA responsable de Kakao, y esas obligaciones se trasladan a terceros que reciban los ficheros. Conviene revisar el texto de `LICENSE` y `NOTICE` antes de un uso comercial.
- Proyecto comunitario e independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.
- Como todo modelo generativo, mantiene riesgo de alucinación; los resultados de evaluación son de tareas concretas (WikiText-2, chat, COCO, voz) y no garantizan comportamiento en dominios abiertos.
- No se documentan soporte de tool calling, function calling ni capacidades de agente; no asumir estas funciones en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la ficha, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-DX-M1
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Controlador NPU: https://github.com/XylolabsInc/dx-open-driver
- Guía de ejecución: https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-deepx/
- Benchmarks cruzados entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guías de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Ficheros `BENCHMARKS.md`, `LICENSE` y `NOTICE` dentro del repositorio del modelo.
