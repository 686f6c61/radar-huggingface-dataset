# Xylolabs/MiniCPM-V-4.7-1B-QC

## Resumen

MiniCPM-V-4.7-1B-QC es un paquete de binarios de contexto QNN cuantizados del modelo multimodal openbmb/MiniCPM-V-4.7-1B (variante de 1.000 millones de parametros de la serie MiniCPM-V de OpenBMB), preparado por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime QNN. El modelo resuelve la inferencia de vision y lenguaje (image-text-to-text) en dispositivos con recursos limitados: codificador visual de 448x448 en W8A16 que produce 64 tokens visuales por imagen, acoplado a un decodificador hibrido Gated DeltaNet de 24 capas.

La relevancia actual de este paquete radica en su enfoque en eficiencia: la arquitectura combina 18 capas de Gated DeltaNet (atencion lineal con estado recurrente) y 6 capas de atencion GQA Partial-RoPE, con compresion temprana de tokens visuales dentro del propio ViT (tecnica de LLaVA-UHD v4) y compresion mixta 4x/16x. Todo ello se entrega como dos binarios de contexto con pesos compartidos (AR=8 y AR=1), estado recurrente en UINT16 y cache KV en UINT8, con una longitud de contexto de 1024 tokens y un peso total de binarios de aproximadamente 1.445 MB.

El empaquetado esta pensado para ejecucion en NPU Qualcomm (Hexagon HTP v68), con resultados medidos en una DragonWing QCS6490, y hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM hibrida: codificador visual ViT con compresion temprana de tokens + decodificador de 24 capas (18 Gated DeltaNet + 6 Partial-RoPE GQA) |
| Parametros totales | Aproximadamente 1B (modelo base MiniCPM-V-4.7-1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en el paquete QNN) |
| Tipos de cuantizacion | W8A16 (codificador visual, decodificador y LM head); estado recurrente UINT16; cache KV UINT8 |
| Idiomas soportados | Aleman, chino, coreano, multilingue (segun etiquetas del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN; repo de 2.0 GB con script de inferencia (run_minicpm_v47_qcs6490.py) |

## Arquitectura y entrenamiento

El paquete cuantiza el modelo base openbmb/MiniCPM-V-4.7-1B (revision ad9bf379feb7). El sistema completo se divide en dos componentes: un codificador visual de 448x448 en W8A16 aislado en un dominio de proteccion FastRPC, que genera 64 tokens visuales por imagen, y un decodificador hibrido de 24 capas que mezcla 18 capas de Gated DeltaNet con 6 capas de attention GQA Partial-RoPE. El decodificador se particiona en dos binarios de contexto con pesos compartidos, configurados para distintos grados de paralelismo (AR=8 y AR=1), mas un LM head tambien W8A16.

La innovacion principal del modelo base es la compresion intra-ViT temprana derivada de LLaVA-UHD v4, que reduce el coste computacional de las capas posteriores del codificador, junto con la compresion mixta 4x/16x de tokens visuales para ajustar el equilibrio entre detalle y coste. La parte de atencion lineal (Gated DeltaNet) mantiene un estado recurrente en UINT16, lo que reduce la huella de memoria frente a una cache KV completa. No se han publicado detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO en la informacion disponible.

## Capacidades

- Comprension de imagen y generacion de texto (image-text-to-text), incluida lectura de texto en imagenes (OCR), tablas y facturas.
- Comprension de imagen unica, multi-imagen y video (segun la documentacion del modelo base MiniCPM-V 4.7).
- Razonamiento basico y respuesta a preguntas cortas; la evaluacion de accuracy del paquete cubre sumas, conocimiento general y copia de lineas de texto.
- Soporte multilingue: ingles, chino, coreano y multilingue segun las etiquetas del repositorio; la evaluacion publicada se realizo en ingles y coreano.
- Compresion configurable de tokens visuales (4x/16x) para ajustar detalle frente a coste de inferencia.
- Ejecucion en NPU via ONNX Runtime QNN con script de inferencia incluido; no se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- OCR en dispositivos moviles: el paquete lee texto impreso en imagenes de 448x448; en la evaluacion del autor leyo 91 de 121 numeros en 22 imagenes (facturas, tablas y texto), con un coste de 697,7 ms por imagen en QCS6490, adecuado para terminales de mano o dispositivos de campo.
- Digitalizacion de facturas y formularios en el borde: imagenes de documentos procesadas localmente sin enviar datos a la nube, aprovechando la ejecucion en NPU Hexagon y el bajo consumo (RSS de 420 MB, 52,4 grados C en la prueba).
- Asistentes de accesibilidad en movil: descripcion de imagenes en ingles y coreano con 64 tokens visuales por imagen y una ventana de 1024 tokens, suficiente para respuestas breves en tiempo real.
- Inspeccion visual en industrial o logistica: clasificacion y lectura de etiquetas en dispositivos con Snapdragon, con inferencia de aproximadamente 14 tokens por segundo en decodificacion, util para flujos de trabajo con confirmacion humana.
- Preguntas y respuestas sobre capturas de pantalla: el modelo responde a preguntas cortas en ingles y coreano con 70 de 96 aciertos en el paquete cuantizado, apropiado para asistentes de soporte de primer nivel en aplicaciones integradas.
- Prototipado de aplicaciones VLM on-device: el paquete incluye script de arranque y guia de ejecucion, lo que permite validar pipelines de vision-lenguaje en hardware Qualcomm antes de comprometer una integracion en produccion.

## Benchmarks y rendimiento

Rendimiento de inferencia medido en QCS6490 DragonWing (Hexagon HTP v68, modo burst, un nucleo Cortex-A78 con taskset -c 4, vision 448x448, prefill pp128 y generacion tg32, ctx_len=1024, 2-PD, AR=1):

| Hardware | Precision | Binarios (vision+shards+head) | Vision (448x448) | Prefill (pp128) | Decode (tg32) | RSS / Temp |
|---|---|---:|---:|---:|---:|---|
| QCS6490 DragonWing | W8A16 | 1.445,0 MB | 697,7 ms | 17,54 tok/s | 14,21 tok/s | 420 MB / 52,4 grados C |

Precision frente al modelo base en BF16:

| Prueba | openbmb/MiniCPM-V-4.7-1B BF16 | Este paquete W8A16 (QCS6490) |
|---|---:|---:|
| 96 preguntas cortas (en/coreano) | 74 de 96 | 70 de 96 |
| Lectura de 121 numeros en 22 imagenes | 89 de 121 | 91 de 121 |

En las 96 preguntas, 66 de las 96 respuestas del paquete tienen el mismo texto que las del modelo original. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 recomendada (medicion en QCS6490 DragonWing); el paquete esta compilado especificamente para QNN y no es portable a GPU/CPU sin reconversion.
- Peso total de binarios de aproximadamente 1.445 MB (vision + shards + head); el repositorio completo ocupa 2,0 GB.
- Memoria residente medida: 420 MB (RSS) y temperatura de 52,4 grados C en la prueba publicada.
- Requiere ONNX Runtime con soporte QNN (onnxruntime-qnn), numpy, pillow, tokenizers<1 y huggingface-hub; se ejecuta con taskset -c 4 para fijar un nucleo Cortex-A78.
- No es un paquete para GPU de consumo tipo RTX 4090 ni para A100/H100: su despliegue objetivo es una NPU integrada en SoC Qualcomm.
- Opciones de despliegue: ONNX Runtime QNN con el script incluido (run_minicpm_v47_qcs6490.py) y la guia del Model Zoo de Xylolabs.
- Latencia y throughput medidos: 697,7 ms por imagen de 448x448, 17,54 tokens/s en prefill y 14,21 tokens/s en decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Destino | Licencia |
|---|---|---|---|---|
| Este paquete (MiniCPM-V-4.7-1B-QC) | ~1B | 1024 tokens | NPU Qualcomm Hexagon | Apache 2.0 |
| openbmb/MiniCPM-V-4.7-1B (BF16) | ~1B | No disponible | GPU/CPU (inferencia estandar) | Apache 2.0 |
| Qwen3.5 0.8B (referenciado por el autor) | 0,8B | No disponible | No disponible | No disponible |

El modelo base BF16 obtiene 74 de 96 en preguntas cortas frente a 70 de 96 del paquete cuantizado, y 89 de 121 en lectura de numeros frente a 91 de 121 del paquete; el modelo cuantizado intercambia precision en texto por ejecucion en NPU. El autor afirma que la variante de 1B de MiniCPM-V 4.7 supera a Qwen3.5 0.8B en puntuacion global y eficiencia, pero no se aportan cifras detalladas en la informacion disponible para verificar esa comparativa.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, lo que restringe el historial de conversacion y el tamano de los documentos procesados.
- La ventana de contexto y la salida estan calibradas para respuestas breves; no es adecuado para generacion de texto extensa.
- Riesgo de alucinacion en preguntas de conocimiento general; la evaluacion de 96 preguntas registra 26 fallos en el paquete.
- La evaluacion publicada se limita a ingles y coreano; el rendimiento en otros idiomas (incluido espanol) no esta verificado.
- La calibracion de la cuantizacion se corrigio el 25-12-2026: cuatro archivos fueron reemplazados y el test de texto paso de 50 a 70 de 96; quienes descargaron antes deben volver a descargar el paquete.
- Restricciones de portabilidad: los binarios QNN dependen de la arquitectura Hexagon concreta (HTP v68 en la medicion) y no se ejecutan en GPU ni en otros tipos de NPU.
- Compatibilidad: la guia de instalacion fija la libreria tokenizers a version menor que 1, lo que puede entrar en conflicto con otros entornos Python.
- Proyecto comunitario independiente no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache 2.0 heredada del modelo base: uso comercial permitido con las obligaciones de atribucion y avisos de la licencia.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM-V-4.7-1B-QC
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B (revision ad9bf379feb7)
- Variante DSpark del modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/minicpm-v-4-7-1b-qc/
- Repositorio de benchmarks de Xylolabs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio GitHub de MiniCPM-V: https://github.com/openbmb/MiniCPM-V
- Suite MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- LLaVA-UHD v4 (tecnica de compresion intra-ViT): https://github.com/THUMAI-Lab/LLaVA-UHD-v4
- Resultados de verificacion del paquete: archivo BENCHMARKS.md dentro del repositorio del paquete.
