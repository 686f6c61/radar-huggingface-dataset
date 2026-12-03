# Roland2531/MiniMax-H3-RDNA4-RX9070

## Resumen

MiniMax-H3-RDNA4-RX9070 es un paquete de pesos cuantizados y fusionados de MiniMax H3 FL2VA, el modelo de generacion conjunta de video a 24 fps y audio estereo a 32 kHz desarrollado originalmente por MiniMaxAI. Esta publicacion, firmada por el usuario Roland2531, no entrena un modelo nuevo: reconvierte los checkpoints oficiales de Comfy-Org/MiniMax-H3 a formatos nativos para GPUs AMD de arquitectura RDNA 4 (gfx1201, Radeon RX 9070 y RX 9070 XT de 16 GB), de modo que puedan ejecutarse en ComfyUI sobre ROCm sin depender de kernels CUDA ni de capas de emulacion.

El paquete incluye tres artefactos: un text encoder Qwen3-VL-32B convertido a W4A8 con las escalas AWQ plegadas en FP32, y dos variantes del DiT (4 pasos y 8 pasos) fusionadas offline con sus LoRA turbo correspondientes en formato W6A8. La motivacion es practica: en una RX 9070 de 16 GB, la combinacion original de pesos NVFP4 mas LoRA en tiempo de ejecucion provocaba desbordamientos a memoria GTT por PCIe y penalizaciones de hasta 35,7 veces; la fusion offline y la cuantizacion nativa reducen la latencia de generacion de forma sustancial.

El interes actual del paquete es que democratiza la generacion audio-video conjunta en hardware de consumo AMD, un segmento historicamente mal cubierto por el ecosistema de difusion. El repositorio ocupa 47,2 GB y acumula 565 descargas desde su publicacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base MiniMax H3 FL2VA (difusion para video y audio) con text encoder Qwen3-VL-32B; pesos reconvertidos a formatos nativos RDNA 4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 asimetrico (text encoder, g=16 en capas AWQ y g=32 en el resto), W6A8 INT8 (DiT, g=32, ConvRot-256), token_refiner INT8; VAE en INT8 y FP32 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (license: other) |
| Formato de pesos | safetensors (asym_w4a8_int8, w6a8_int8) |

## Arquitectura y entrenamiento

El modelo subyacente es MiniMax H3 FL2VA, un sistema de difusion que genera simultaneamente video a 24 fps y audio estereo a 32 kHz a partir de texto (T2VA) o de imagen mas texto (I2VA). La canalizacion se divide en tres etapas: un text encoder Qwen3-VL-32B que produce las condiciones, un transformer de difusion (DiT) que muestrea los latents de video y audio, y dos VAE separadas (una para video en INT8 con ConvRot y otra para audio en FP32). El paquete no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo RLHF o DPO.

La innovacion tecnica de esta publicacion esta en la conversion, no en el entrenamiento. El text encoder se obtuvo a partir del checkpoint oficial NVFP4-AWQ plegando las 100 escalas pre_quant_scale de ModelOpt en FP32 antes de recuantizar a W4A8, con una similitud coseno de 0,99980 tras 50 capas. Los dos DiT se generaron fusionando offline el checkpoint podado W6A8 con las LoRA turbo de 4 y 8 pasos en bf16, alcanzando coseno 0,99982 y relL2 0,0198 frente a la ejecucion con LoRA en tiempo de ejecucion. La atencion usa Sage INT8 nativo de RDNA 4 mediante CK attention, aproximadamente 3,19 veces mas rapido que AOTriton SDPA. Los scripts de conversion y fusion se publican bajo licencia MIT en el repositorio complementario.

## Capacidades

- Generacion de video a partir de texto (T2VA) con audio estereo sincronizado a 32 kHz.
- Generacion de video a partir de imagen mas texto (I2VA), incluida la variante de 8 pasos orientada a contenido anime.
- Salida conjunta de video y audio en una sola pasada, sin pipeline separado de sonorizacion.
- Resoluciones soportadas en los flujos verificados: 640x384, 864x480, 640x640 y 768p nativo (1344x768).
- Duraciones de clip verificadas: 56 fotogramas (2,33 s), 73 fotogramas (3,04 s) y 124 fotogramas (5,17 s) a 24 fps.
- Dos regimenes de muestreo: turbo de 4 pasos (mayor velocidad) y turbo de 8 pasos (mayor calidad).
- Ejecucion nativa en GPUs AMD RDNA 4 bajo ROCm 7.2 mediante el nodo personalizado ComfyUI-MiniMaxH3-RDNA4.
- Soporte de atencion Sage INT8 acelerada por hardware en RDNA 4.
- No se documentan capacidades de tool calling, agentes ni modo thinking, al tratarse de un modelo generativo de medios.

## Casos de uso

- Prototipado de clips publicitarios cortos: con 124 fotogramas a 24 fps se generan piezas de algo mas de 5 segundos con audio incorporado, suficientes para pruebas de concepto y maquetas de anuncio sin salir de una unica GPU de consumo.
- Sonorizacion automatica de video generado: al producir video y audio estereo en la misma pasada, elimina el paso separado de sincronizacion labial y efectos, util para creadores que iteran rapido sobre storyboards.
- Animacion de ilustraciones (I2VA): la variante de 8 pasos sobre imagenes de entrada permite animar personajes de estilo anime a 640x640 durante 3 segundos, un flujo habitual en produccion de contenido para redes.
- Previsualizacion en estaciones de trabajo AMD: estudios con equipos Radeon RX 9070 pueden ejecutar el pipeline completo en local sin depender de servicios en la nube, gracias a los 16 GB de VRAM y al umbral de reserva de 4 GB configurado para WDDM.
- Generacion de material de archivo para edicion: clips cortos en 864x480 o 768p con audio permiten rellenar transiciones y recursos B-roll en proyectos de edicion no lineal.
- Investigacion sobre cuantizacion de modelos de difusion: los scripts MIT de conversion y fusion permiten reproducir los pesos y estudiar el impacto de W4A8 y W6A8 en la fidelidad temporal del video (medida L1 temporal reportada entre 2,11 y 3,90).
- Evaluacion comparativa de aceleradores: el paquete sirve como banco de pruebas reproducible para medir latencias de atencion INT8 y de offload de LoRA en hardware RDNA 4 frente a CUDA.

## Benchmarks y rendimiento

Datos verificados por el autor en una Radeon RX 9070 de 16 GB con 32 GB de RAM, Windows 11 y ROCm 7.2:

| Carga | Configuracion | Etapa 1 (Qwen3-VL-32B) | Etapa 2 (muestreo DiT) | s/it estable | Etapa 3 (VAEs) | L1 temporal |
|---|---|---:|---:|---:|---:|---:|
| 640x384, 56f, 4 pasos T2VA | Stock W6A8 + LoRA + SDPA | 142,1 s | 61,0 s | 7,38 | 4,1 s | 3,40 |
| 640x384, 56f, 4 pasos T2VA | Este paquete (W6A8 fusionado + Sage INT8) | 18,2 s (7,8x) | 19,8 s | 1,53 (4,8x) | 4,2 s | 3,90 |
| 864x480, 124f, 4 pasos T2VA | Stock W6A8 + LoRA + SDPA | 142,1 s | 348,2 s | 80,7 | 6,2 s | 3,26 |
| 864x480, 124f, 4 pasos T2VA | Stock W6A8 + LoRA en runtime (resv 4.0) | 18,2 s | >800 s | 246,5 | no disponible | no disponible |
| 864x480, 124f, 4 pasos T2VA | Este paquete (W6A8 fusionado + Sage INT8 + resv 4.0) | 18,2 s (7,8x) | 43,7 s (27,1 s puro) | 6,76 (11,9x) | 6,3 s | 2,11 |
| 768p nativo 1344x768, 124f, 4 pasos | Este paquete (W6A8 fusionado + Sage INT8 + resv 4.0) | 18,2 s | 110,1 s (95 s puro) | 23,73 | 10,4 s | 3,10 |
| I2VA 640x640, 73f, 8 pasos anime | Stock NVFP4 + W6A8 + LoRA | >360 s (timeout) | no disponible | no disponible | no disponible | no disponible |
| I2VA 640x640, 73f, 8 pasos anime | Este paquete (W6A8 8 pasos fusionado + Sage INT8 + resv 4.0) | 19,7 s (>18x) | 47,3 s | ~4,0 | 5,2 s | movimiento suave |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo es generativo de medios y no de lenguaje.

## Requisitos de hardware

- VRAM: el paquete esta disenado para GPUs AMD RDNA 4 de 16 GB (RX 9070 y RX 9070 XT). En Windows WDDM se recomienda `--reserve-vram 4.0` para mantener las reservas por debajo del umbral de ~12,5 GiB de GDDR6 dedicada y evitar el desbordamiento silencioso a GTT por PCIe.
- Memoria del sistema: 32 GB de RAM en la configuracion verificada.
- GPU recomendadas: Radeon RX 9070 y RX 9070 XT (gfx1201). No se documenta compatibilidad con otras arquitecturas AMD ni con NVIDIA en esta publicacion.
- Cabe en GPU de consumo: si, en RX 9070 de 16 GB, que es el objetivo declarado.
- Sistema operativo y driver: Windows 11 con ROCm 7.2; se requiere el nodo ComfyUI-MiniMaxH3-RDNA4 para habilitar la ejecucion HIP W4A8 nativa y calibrar la estimacion de VRAM.
- Opciones de despliegue: ComfyUI con el nodo personalizado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Variables de entorno relevantes: `TORCH_ROCM_AOTRITON_ENABLE_EXPERIMENTAL=1` y `--use-ck-attention` para activar la atencion Sage INT8 nativa.
- Latencia y throughput: en 640x384 y 56 fotogramas, 1,53 s/it en muestreo y 18,2 s en la etapa del text encoder; en 864x480 y 124 fotogramas, 6,76 s/it; en 768p nativo y 124 fotogramas, 23,73 s/it. La etapa de VAE tarda entre 4,1 y 10,4 s segun resolucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| MiniMax-H3-RDNA4-RX9070 | no disponible | no disponible | Video + audio conjunto, pesos nativos RDNA 4 | MiniMax H3 Community License | AMD RX 9070 / 9070 XT 16 GB |
| Comfy-Org/MiniMax-H3 (oficial) | no disponible | no disponible | Video + audio conjunto, pesos NVFP4/W6A8 | MiniMax H3 Community License | NVIDIA (CUDA) |
| MiniMaxAI/MiniMax-H3 (original) | no disponible | no disponible | Modelo base de video + audio | MiniMax H3 Community License | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de generacion audio-video en la informacion proporcionada, por lo que la comparativa se limita a la relacion con los checkpoints upstream de los que deriva.

## Limitaciones y advertencias

- Pesos derivados: no son un modelo entrenado desde cero, sino una recuantizacion y fusion de los checkpoints oficiales; cualquier sesgo del modelo base se hereda intacto.
- Licencia restrictiva: se rige por la MiniMax H3 Community License Agreement, no por una licencia open source permisiva; es imprescindible revisar sus terminos antes de cualquier uso comercial.
- Compatibilidad limitada: solo se ha verificado en GPUs AMD RDNA 4 (gfx1201) bajo Windows 11 y ROCm 7.2; no hay garantias en otras arquitecturas, en Linux ni en configuraciones con menos de 16 GB de VRAM.
- Dependencia de un nodo de terceros: requiere ComfyUI-MiniMaxH3-RDNA4, mantenido por el mismo autor, lo que anade un riesgo de mantenimiento y de seguridad en la cadena de dependencias.
- Perdida de fidelidad por cuantizacion: la similitud coseno reportada (0,99980 y 0,99982) es alta pero no perfecta; el L1 temporal varia entre configuraciones (2,11 a 3,90), lo que puede traducirse en ligeras diferencias de suavidad de movimiento.
- Riesgo de alucinacion visual y sonora: como todo modelo generativo de difusion, puede producir artefactos, incoherencias temporales o audio desincronizado, especialmente en resoluciones altas o duraciones largas.
- Idiomas: no se documenta que idiomas acepta el text encoder para las indicaciones, por lo que la cobertura multilingue es desconocida.
- Contexto: no se especifica la longitud maxima de prompt ni la ventana del text encoder.
- Rendimiento dependiente de la configuracion: sin `--reserve-vram 4.0` y `--use-ck-attention`, las latencias pueden degradarse hasta 11,9 veces segun las mediciones del autor.
- Repositorio con pocas senales de validacion comunitaria: 565 descargas y 0 likes en el momento de la consulta; conviene validar los resultados en el propio entorno antes de adoptarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Roland2531/MiniMax-H3-RDNA4-RX9070
- Modelo base en Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- Modelo original de MiniMaxAI: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax H3 Community License Agreement: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Nodo personalizado ComfyUI-MiniMaxH3-RDNA4: https://github.com/ruina37520198-a11y/ComfyUI-MiniMaxH3-RDNA4
