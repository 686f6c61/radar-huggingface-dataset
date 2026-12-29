# Xylolabs/kanana-2-o-1.3b-QCS6490

## Resumen

kanana-2-o-1.3b-QCS6490 es una cuantizacion y empaquetado en ONNX Runtime QNN de kanana-2-o-1.3b, un modelo multimodal omnicanal (texto, imagen y audio) desarrollado originalmente por Kakao Corp. La version publicada por Xylolabs convierte los pesos del modelo base en binarios de contexto QNN ejecutables sobre la NPU Hexagon de Qualcomm, concretamente sobre el chip QCS6490 DragonWing (HTP v68).

El paquete incluye tres componentes diferenciados: un decodificador de texto cuantizado en W4A16 con KV cache en UINT8 y longitud de contexto de 1024 tokens (739 MB, con auto-regresion AR=1), una torre de vision W8A16 a 384x384 píxeles (129,2 MB) y una torre de audio W8A16 de 5,12 segundos de ventana (121,8 MB). El repo ocupa 1,9 GB e incluye codigo de inferencia propio (`run_kanana_omni.py`) junto con dependencias de `onnxruntime-qnn`.

Es relevante porque muestra un flujo completo de despliegue on-device de un modelo multimodal con 1.300 millones de parametros sobre hardware de borde (SoC QCS6490, habitual en dispositivos IoT, camaras y terminales industriales), priorizando la latencia y el tamano del binario sobre la precision numerica. La actualizacion del 29 de diciembre de 2026 mejoro la calidad del decodificador de texto al recalibrar con fotos y voz: paso de responder correctamente 60 a 76 de 96 preguntas cortas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + torre de vision + torre de audio), empaquetado en ONNX para Qualcomm QNN |
| Parametros totales | 1.3B (heredados de kakaocorp/kanana-2-o-1.3b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en el decodificador de texto cuantizado |
| Tipos de cuantizacion | W4A16 (texto) + KV cache UINT8; W8A16 (vision y audio) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Kanana Open License Agreement (campo `license: other`, licencia personalizada) |
| Formato de pesos | Binarios de contexto QNN cargados via ONNX Runtime QNN; repo con `custom_code` y librería `onnxruntime` |

## Arquitectura y entrenamiento

El modelo base `kakaocorp/kanana-2-o-1.3b` es un modelo "omni" que combina un decodificador de texto tipo transformer de 1.300 millones de parametros con torres perceptivas para imagen y audio, generando salidas condicionadas a entradas de texto e imagen (pipeline `image-text-to-text`). Xylolabs no ha reentrenado el modelo: ha cuantizado y empaquetado los pesos para ejecutarse con `onnxruntime-qnn`. El decodificador de texto usa W4A16 (pesos de 4 bits, activaciones de 16 bits) con una KV cache de 8 bits y un factor de auto-regresion AR=1; las torres de vision y audio usan W8A16.

No hay en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por RLHF, DPO o SFT con preferencias. Como innovacion tecnica destacable del empaquetado, el decodificador de texto ha sido calibrado (post-training quantization) incluyendo en su calibracion tanto fotos como voz, lo que permitio corregir un comportamiento patologico del binario anterior (el modelo cortaba descripciones de imagen y emitia asteriscos hasta agotar el limite de tokens). Metricas de paridad reportadas en QCS6490 DragonWing: minimo coseno de 0,9860 en la torre de vision y 0,9907 en la torre de audio respecto al modelo sin cuantizar, y un 79,2 % de acierto (76/96) en preguntas cortas para el decodificador W4A16 frente al 62,5 % (60/96) previo.

## Capacidades

- Generacion de texto en coreano e ingles con ventana de 1024 tokens.
- Comprension de imagen: la torre de vision procesa entradas de 384x384 píxeles, con coseno 0,9860 respecto al modelo sin cuantizar.
- Comprension de audio: torre de audio con ventana de 5,12 segundos y coseno 0,9907.
- Dialogo conversacional multimodal (texto + imagen; la card menciona tambien que la calibracion incluyo voz).
- Pensamiento multimodal combinado: el script de ejemplo `run_kanana_omni.py` acepta imagen y prompt de texto.
- No hay informacion disponible sobre tool calling, function calling, uso de etiquetas think, agentes o razonamiento multi-paso en esta cuantizacion.
- Soporte editorial: no hay datos sobre capacidades de codigo o matematicas especificas en la info proporcionada.

## Casos de uso

- Asistente visual en dispositivos de borde: integrando el binario en una terminal con SoC QCS6490 se pueden describir imagenes en local (por ejemplo, "que hay en esta captura de camara") con una torre de vision de 129 MB y sin conexion a la nube, gracias a que todo el pipeline cabe en el almacenamiento del dispositivo y se ejecuta en la NPU Hexagon.
- Transcripcion y descripcion de clips cortos de audio: la torre de audio de 121,8 MB cubre ventanas de 5,12 segundos y permite resumir o etiquetar fragmentos de voz en escenarios industriales (sensores acusticos, notas de voz en kioscos).
- Accesibilidad on-device: describir entornos y objetos a usuarios con discapacidad visual en movilidad con un modulo de vision de bajas prestaciones que corre en NPU y deja libre la CPU.
- Inspeccion visual en linea de produccion: integrar el modelo en camaras industriales para clasificar o describir imagenes pequenas (384x384) segun prompts de texto en coreano o ingles con una latencia de 748,3 ms para la torre de vision.
- Evaluacion y benchmark de cuantizacion: usar el repo como referencia reproducible para medir paridad numerica (coseno, precision en 96 preguntas) y rendimiento (pp128 = 129,76 tokens/s, tg32 = 6,74 tokens/s) en QCS6490.
- Prototipado de agentes multimodales con `run_kanana_omni.py`: sirve como base para scripts que combinan imagen y prompt de texto en aplicaciones de escritorio o embebidas con ONNX Runtime QNN.
- Clasificacion y anotacion de imagenes en corpus coreano/ingles: el 79,2 % de acierto en preguntas cortas permite tareas de etiquetado asistido en ambos idiomas en entornos con restricciones de conectividad.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Velocidad / latencia | Paridad |
|---|---|---|---|---|---|
| Decodificador de texto | QCS6490 DragonWing | W4A16 + UINT8 KV | 739 MB (`AR=1`) | `pp128` 129,76 tok/s / `tg32` 6,74 tok/s | 76 de 96 preguntas |
| Torre de vision | QCS6490 DragonWing | W8A16 | 129,2 MB | 748,3 ms | 0,9860 cos |
| Torre de audio | QCS6490 DragonWing | W8A16 | 121,8 MB | 63,9 ms | 0,9907 cos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de calidad son la paridad numerica frente al modelo sin cuantizar y el conteo de 76/96 preguntas cortas del decodificador.

## Requisitos de hardware

- Hardware objetivo primario: Qualcomm QCS6490 con NPU Hexagon HTP v68 (modo `burst`). Es un SoC de borde, no una GPU discreta.
- No es directamente ejecutable sobre GPU consumer convencional (RTX, A100, H100): los binarios son contextos QNN para Hexagon. La informacion disponible no asta sobre un equivalente GGUF o safetensors en este repo.
- Tamano de binarios en disco: decodificador de texto 739 MB (W4A16, `AR=1`), vision 129,2 MB, audio 121,8 MB; repo total 1,9 GB.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` (las dependencias listadas en la guia de inicio son `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `pillow`, `soundfile`, `huggingface-hub`); script `run_kanana_omni.py` incluido. No hay informacion sobre vLLM, llama.cpp, Ollama o TGI para esta cuantizacion especifica.
- Latencia y throughput medidos en QCS6490 (Hexagon HTP v68, `burst`): prefill `pp128` de 129,76 tok/s; decodificacion `tg32` de 6,74 tok/s para el decodificador de texto; 748,3 ms por imagen en vision; 63,9 ms por ventana de 5,12 s en audio.
- No hay datos de VRAM porque el modelo no se despliega en GPU; el contexto de ejecucion es memoria del SoC y memoria de la NPU.

## Comparativa con modelos similares

No hay en la informacion proporcionada comparativas contra otros modelos de la misma categoria. Los unicos datos relacionados son el modelo base `kakaocorp/kanana-2-o-1.3b` (referencia de paridad de este paquete) y las cifras de mejora internas respecto a la version anterior del binario W4A16 (60/96 frente a 76/96 en preguntas cortas). Se indica "no disponible" para otros modelos comparables de 1.3B multimodales o cuantizados para NPU.

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-o-1.3b-QCS6490 | 1.3B | 1024 | 76/96 preguntas; cos 0,986/0,991 | Kanana Open License | Hugging Face (repo actual) |
| kakaocorp/kanana-2-o-1.3b | 1.3B | no disponible | no disponible (modelo de referencia) | Kanana Open License | Hugging Face |
| Otros modelos 1.3B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es la Kanana Open License Agreement de Kakao Corp., no una licencia estandar tipo Apache 2.0 o MIT; hay que revisar sus terminos antes de uso comercial y cumplir las directrices de IA responsable de Kakao, obligacion que se traslada a terceros que reciban los archivos.
- Los binarios QNN estan atados a la NPU Hexagon de QCS6490 (HTP v68); no hay garantia de que funcionen en otros calibres de NPU Hexagon sin recompilar.
- El contexto es solo de 1024 tokens, muy corto para conversaciones multi-turno o documentos largos.
- El decodificador de texto W4A16 tiene una tasa de acierto de 76/96 en preguntas cortas, con una degradacion no trivial respecto al modelo sin cuantizar; no se recomienda para tareas sensibles a precision numerica.
- La version anterior del binario tenia un fallo conocido (cortes a mitad de descripcion y asteriscos hasta el limite de tokens); lo arregló en la revision del 29 de diciembre de 2026, por lo que hay que asegurarse de descargar la version actualizada.
- Solo dos idiomas soportados (coreano e ingles); no hay cobertura documentada para castellano.
- El repo es un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; "Qualcomm", "Dragonwing" y "Hexagon" son marcas registradas.
- No hay informacion sobre sesgos, alucinacion ni evaluaciones de seguridad; los riesgos habituales de generacion generativa no estan mitigados explicitamente en la card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-QCS6490
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Revision del modelo base referenciada: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion BFP-GPTQ (assets del proyecto): https://github.com/XylolabsInc/tensix-bfp-gptq
- Directrices de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
