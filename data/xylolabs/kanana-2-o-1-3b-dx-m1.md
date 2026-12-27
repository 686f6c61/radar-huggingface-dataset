# Xylolabs/kanana-2-o-1.3b-DX-M1

## Resumen

Kanana-2-o-1.3b-DX-M1 es un empaquetado en formato DXNN v9 e INT8 del modelo base kakaocorp/kanana-2-o-1.3b, preparado por Xylolabs para ejecutarse sobre NPU DEEPX DX-M1 con el runtime dx-open-runtime. El modelo original es un modelo omnimodal de 1.300 millones de parámetros con torre de texto, torre de visión y torre de audio, orientado a razonamiento, generación de texto y procesamiento de voz e imágenes, con soporte de coreano además de inglés.

La relevancia de este paquete es de despliegue: incluye 432 grafos NPU que cubren las tres modalidades (texto, visión y audio) y permite ejecutar el modelo íntegramente en una NPU de borde, de modo que no se necesita GPU para la inferencia. El objetivo es mover inferencia multimodal de baja latencia a dispositivos con restricciones de consumo y tamaño, con un runtime C++ abierto y un flujo de arranque documentado paso a paso.

Este repositorio no contiene los pesos originales en formato estándar, sino el pack troceado y compilado para DX-M1. Por tanto, no es un reemplazo genérico del modelo base para vLLM o transformers, sino un artefacto específico de plataforma con cuantización INT8 y grafos precompilados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador multimodal (torre de texto decoder, torre de visión y torre de audio) empaquetado en grafos DXNN v9 para NPU |
| Parametros totales | 1.300 millones (heredados del modelo base kanana-2-o-1.3b) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma oficial; los ejemplos de benchmark usan `--ctx 512` con 128 tokens de entrada y 128 de salida |
| Tipos de cuantizacion | INT8 (packes DXNN v9; audio_front en NPU) |
| Idiomas soportados | inglés y coreano (según benchmarks EN/KO); resto no disponible |
| Licencia | kanana-open-license (Kanana Open License Agreement de kakaocorp, con obligaciones adicionales de uso responsable) |
| Formato de pesos | Pack DXNN (m/pack, m/graphs, m/audio_pack, m/audio_graphs), con tokenizer.json; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformador multimodal con tres torres: un decoder de texto, un encoder de visión y un encoder de audio. El empaquetado DX-M1 cuantiza a INT8 las tres modalidades y traduce cada bloque a grafos DXNN ejecutables sobre la NPU. El pack incluye 432 grafos NPU y separa el prefill del decode de texto, así como el front-end de audio; dos de las tres convoluciones del front-end de audio se han movido a la NPU en la revisión del 25 de diciembre de 2026. La entrada de audio se especifica como log-mel de dimensión 128 x frames, y la de visión como imágenes procesadas por la torre de visión.

No se han publicado en la información disponible detalles sobre el dataset de entrenamiento, el número de tokens, la composición de datos, o información sobre RLHF/DPO del modelo base. Tampoco se documentan innovaciones de decodificación especulativa, atención lineal u otras; el foco técnico de este repositorio es la cuantización INT8 y la compilación a NPU, no el entrenamiento. La fidelidad numérica frente a FP32 se mide con KL y top-1 frente al modelo original (véase la sección de benchmarks), lo que indica una cuantización post-entrenamiento orientada a preservar la distribución de salida.

## Capacidades

- Generación de texto en inglés y coreano.
- Razonamiento y respuestas conversacionales: los benchmarks reportan preguntas greedy EN/KO.
- Procesamiento de visión: la torre de visión procesa imágenes (pruebas con 4 imágenes COCO) y la salida se compara por coseno con FP32.
- Procesamiento de audio y transcripción de voz: el encoder de audio procesa 11 s de habla en 288,2 ms y en pruebas simuladas sobre 120 clips obtiene un 3,76 % de errores.
- Splice de embeddings con `--embeds` y `--splice-token` en el runtime, para composición del prompt con representaciones externas.
- Inferencia sobre NPU DX-M1 vía dx-open-runtime (C++), con drivers dxm1-open; no se documenta tool calling ni function calling.
- No se documenta modo de razonamiento con etiquetas think, ni capacidades de agente multi-paso.

## Casos de uso

- Asistente de voz en borde: el encoder de audio transcribe clips cortos con latencia de milisegundos (288,2 ms para 11 s de habla) y el decoder genera respuestas en coreano e inglés; encaja en dispositivos sin GPU para dictado o interacción por voz.
- Transcripción de voz en tiempo real en dispositivos: 120 clips simulados con 3,76 % de errores; adecuado para un post-procesado local que no envíe audio a la nube.
- Análisis de imágenes en dispositivos de borde: la torre de visión ocupa 0,100 GiB en la NPU y permite clasificación o descripción de imágenes en local, con coseno 0,9892 frente a FP32 en 4 imágenes COCO.
- Asistencia conversacional en coreano: el modelo preserva el comportamiento del modelo base EN/KO (28/33 respuestas greedy iguales a BF16), lo que permite chats embebidos en hardware de bajo consumo.
- Integración en pipelines de NPU para fabricantes: los 432 grafos y la separación texto/visión/audio permiten componer flujos de inferencia en C++ usando dx-open-runtime y driver dxm1-open, con gestión explícita de contexto y tokens.
- Entornos con restricción de red o privacidad: el pack se descarga una vez y la inferencia se realiza íntegramente en local, evitando el envío de voz e imágenes a servicios externos.
- Evaluación de fidelidad de cuantización: los datos de KL frente a FP32 permiten a equipos de ML validar si INT8 y DXNN conservan la calidad del modelo base antes de desplegarlo en producción.

## Benchmarks y rendimiento

Medidos en DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6) con Ryzen 5 9600X y dxm1-open 3.2.2, para texto con 128 tokens de entrada y 128 de salida:

| Metrica | Valor |
|---|---:|
| Memoria DX-M1 (decode de texto) | 1,212 GiB |
| Memoria DX-M1 (con prefill) | 2,269 GiB |
| Memoria DX-M1 (visión) | 0,100 GiB |
| Memoria DX-M1 (audio) | 0,132 GiB |
| TTFT de texto / velocidad de decode | 840,68 ms / 19,12 tok/s |
| KL de WikiText-2 frente a FP32 | 0,005708 (94,96 % top-1, PPL 35,597) |
| KL de chat frente a FP32 | 0,004941 (93,95 % top-1) |
| Respuestas greedy EN/KO (`--prefill`) | 28/33 (BF16: 28/33) |
| Coseno de visión / audio frente a FP32 | 0,989223 (4 imágenes COCO) / 0,999242 (139 tokens) |
| Encoder de audio, 11 s de habla | 288,2 ms (fw 2.8.1, dxm1-open 3.2.3, 6 hilos) |
| Voz a texto, 120 clips simulados | 3,76 % de errores (modelo FP32: 3,84 %) |

Nota del autor: la salida del encoder de audio no es bit a bit idéntica a la versión anterior, y las transcripciones individuales pueden diferir (12 de 120 clips, 4 en palabras). No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU: DEEPX DX-M1 (formato M.2, PCIe 3.0 x4 probado), con firmware 2.7.6 o superior (se reportan pruebas con 2.8.1).
- Memoria en dispositivo: 1,212 GiB para decode de texto (2,269 GiB con prefill), 0,100 GiB para visión y 0,132 GiB para audio.
- CPU: se probó con Ryzen 5 9600X; el audio usa 6 hilos en la medición de referencia.
- Software: dx-open-runtime (rama cpp-runtime-3.2.2), driver dxm1-open 3.2.2/3.2.3, g++ con C++20 y OpenMP para compilar los ejecutables, y uv para descargar el pack.
- GPU: no aplica; este pack está destinado a NPU DX-M1, no a GPU consumer ni de centro de datos.
- Opciones de despliegue: runtime C++ propio de Xylolabs (`dx-open-runtime`) con binarios `dxm1_new_rt`, `kanana_vis_enc` y `kanana_aud_enc`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 840,68 ms y 19,12 tok/s en decode de texto (128/128 tokens) sobre DX-M1 M.2; 288,2 ms para el encoder de audio sobre 11 s de habla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Plataforma de despliegue |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-o-1.3b-DX-M1 (este) | 1,3 B | no disponible (usado a 512) | texto, visión, audio | kanana-open-license | NPU DEEPX DX-M1 (DXNN v9, INT8) |
| kakaocorp/kanana-2-o-1.3b (base) | 1,3 B | no disponible | texto, visión, audio | kanana-open-license | GPU/CPU (weights FP/BF16; formato no detallado aquí) |
| Alternativas de 1-2 B omnimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base del que deriva: misma licencia y mismas modalidades, pero este pack está cuantizado a INT8 y compilado solo para DX-M1, mientras que el base es un checkpoint estándar exportable a otras plataformas. No se dispone de datos de alternativas comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de plataforma: solo funciona en NPU DEEPX DX-M1 con dx-open-runtime y firmware compatible; no es portable a GPU ni a otros NPUs sin recompilación.
- Cuantización INT8: las métricas de fidelidad indican KL de 0,0057 sobre WikiText-2 y 94,96 % de top-1; puede haber degradaciones en tareas de razonamiento o generación sensible fuera de los conjuntos evaluados.
- Contexto reducido en los ejemplos provistos (512 tokens y 128 de salida); no consta una ventana de contexto oficial para el pack.
- Idiomas: probado en inglés y coreano; el comportamiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación: el modelo base puede alucinar; no se documentan salvaguardas específicas más allá de las directrices de uso responsable de Kakao.
- Licencia: Kanana Open License Agreement con obligaciones de cumplimiento legal y de las Guidelines for Responsible AI de Kakao, que también aplican a terceros a los que se redistribuyan los archivos; revise el texto de la licencia antes de uso comercial.
- Audio: la salida puede no ser bit a bit idéntica entre versiones del pack; 12 de 120 transcripciones simuladas difirieron, 4 de ellas en palabras.
- Marca y afiliación: proyecto comunitario independiente, no afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Fecha de creación reciente (2026-12-14) y 0 descargas: el historial de mantenimiento y soporte es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-DX-M1
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Revision base citada: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Runtime abierto dx-open-runtime (rama cpp-runtime-3.2.2): https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-DX-M1/resolve/main/BENCHMARKS.md
- Datos comparativos entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Licencia: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-DX-M1/resolve/main/LICENSE
- Aviso NOTICE: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-DX-M1/resolve/main/NOTICE
- Guías de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Repositorio tensix-bfp-gptq (activos gráficos): https://github.com/XylolabsInc/tensix-bfp-gptq
