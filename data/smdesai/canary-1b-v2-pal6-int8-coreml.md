# smdesai/canary-1b-v2-pal6-int8-coreml

## Resumen

`smdesai/canary-1b-v2-pal6-int8-coreml` es una conversión a CoreML del modelo de reconocimiento automático del habla y traducción de voz `nvidia/canary-1b-v2`, optimizada para ejecutarse íntegramente en el Neural Engine de Apple (iPhone, iPad y Mac con Apple Silicon). El autor, `smdesai`, combina un encoder FastConformer cuantizado con una paleta k-means de 6 bits (grupos de 16 canales) y un decoder Transformer con estado, cuantizado a INT8 por canal, junto con una caché KV de atención cruzada también en INT8.

El resultado es la variante más ligera de la familia CoreML de Canary 1B v2: 0,77 GB de descarga y 910 MB de RAM en iOS mientras transcribe, frente a 1,89 GB y 1,9 GB del build FP16 de referencia, manteniendo según el autor una precisión equivalente al build FP16. El modelo base es un `EncDecMultiTaskModel` de NVIDIA NeMo con 1.000 millones de parámetros que cubre 25 idiomas europeos y realiza ASR y traducción de voz a texto.

Su relevancia radica en que permite transcripción y traducción multilingüe totalmente en dispositivo, sin conexión y sin enviar audio a servidores, en un rango de memoria compatible con aplicaciones móviles reales. La licencia CC-BY-4.0 se hereda del modelo base y exige atribución a NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer (32 capas, d=1024, subsampling 8) + decoder Transformer con estado (8 capas, LM head de 16384) + proyección cross-attention K/V (8 capas); familia NeMo `EncDecMultiTaskModel` |
| Parametros totales | 1B (modelo base `nvidia/canary-1b-v2`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 15 s por inferencia (128 mel bins, 16 kHz mono); no aplica contexto de texto |
| Tipos de cuantizacion | Encoder: paleta k-means de 6 bits, grupos de 16 canales; decoder y cross-KV: INT8 por canal; preprocesador en FP32; modelo auxiliar de timestamps en INT8 por canal |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 (heredada del modelo base; requiere atribución a NVIDIA) |
| Formato de pesos | CoreML (`.mlmodelc`), tokenizer SentencePiece (`.model`), `metadata.json` |

## Arquitectura y entrenamiento

El modelo base `nvidia/canary-1b-v2` es un `EncDecMultiTaskModel` de NVIDIA NeMo: un encoder FastConformer de 32 capas con dimensión 1024 y factor de subsampling 8, seguido de un decoder Transformer autorregresivo de 8 capas con un LM head de 16384 entradas que coincide con el vocabulario SentencePiece. El pipeline incluye un preprocesador mel en FP32 (128 bins, 16 kHz mono, ventana de 15 s) y una proyección cross-attention K/V que se ejecuta una vez por ventana.

Esta conversión concreta no reentrena el modelo: aplica cuantización post-entrenamiento. El encoder usa una paleta k-means de 6 bits con grupos de 16 canales (614 MB en disco, ~0,63 GB residentes), mientras que el decoder y la caché KV cruzada usan INT8 por canal (136 MB + 17 MB, ~134 MB residentes en el Neural Engine). El decoder es stateful y mantiene la caché KV entre pasos, con un coste de 2,4–3,3 ms por token. El autor indica que la precisión coincide con el build FP16 de referencia con menos de la mitad de RAM. No se dispone de detalles sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos, con ventanas de audio de 15 s.
- Traducción de voz a texto (speech translation) entre los idiomas soportados, gracias a la naturaleza multitarea del modelo base.
- Ejecución totalmente en dispositivo sobre el Neural Engine de Apple, sin conexión a red.
- Caché KV con estado en el decoder, que reduce el coste por token en decodificación autorregresiva.
- Timestamps a nivel de palabra opcionales mediante un modelo auxiliar CTC Conformer de 24 capas (INT8, 602 MB, no incluido en la descarga principal) y alineamiento forzado Viterbi con resolución de 80 ms.
- No dispone de tool calling, modo de razonamiento extendido, visión ni audio generativo: es un modelo específico de ASR y traducción.

## Casos de uso

- Transcripción de reuniones y notas de voz en iOS/macOS: el modelo procesa audio en ventanas de 15 s con 910 MB de RAM en iOS, lo que permite transcribir grabaciones largas por fragmentos dentro de una app móvil sin salir del dispositivo.
- Subtitulado y traducción de vídeo offline: combinando ASR y speech translation, se puede generar texto traducido de contenido en cualquiera de los 25 idiomas sin conexión, útil en viajes o entornos sin red.
- Dictado multilingüe en aplicaciones de productividad: la ventana de 15 s y la latencia del encoder (~43 ms por ventana en M3 Max) hacen viable la transcripción casi en tiempo real de dictados cortos.
- Accesibilidad y transcripción de conversaciones: aplicaciones de ayuda a personas con discapacidad auditiva que necesitan transcripción local y privada, sin enviar audio a la nube.
- Generación de subtítulos con marcas de tiempo: usando el modelo CTC auxiliar y el alineamiento Viterbi (resolución de 80 ms), se obtienen tiempos de inicio y fin por palabra para edición de vídeo.
- Procesamiento de archivos de audio en lote en Mac: scripts que transcriban y traduzcan carpetas de grabaciones aprovechando el Neural Engine y la caché KV, con coste marginal bajo por ventana.
- Integración en apps de atención al cliente con privacidad por diseño: transcripción local de llamadas o mensajes de voz antes de enviar solo el texto, reduciendo exposición de datos personales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas de eficiencia y fidelidad de la cuantización:

| Metrica | Valor |
|---|---|
| RAM en iOS transcribiendo | 910 MB (medido) frente a 1,9 GB del build FP16 |
| Descarga | 0,77 GB |
| Latencia del encoder | ~43 ms por ventana de 15 s (M3 Max, en caliente) |
| Paso del decoder | 2,4–3,3 ms por token |
| Timestamps INT8 vs PyTorch FP16 | 5 de 227 palabras desplazadas una trama de 80 ms (FP16: 3); ninguna más de una trama |
| Timestamps en iPhone 17 Pro (iOS 27.2) | ~31 ms por ventana de 15 s en el encoder, igual que FP16 |

## Requisitos de hardware

- VRAM/RAM estimada: ~910 MB en iOS durante la transcripción; ~0,63 GB del encoder + ~134 MB de decoder/cross-KV residentes en el Neural Engine.
- GPU/SoC recomendados: Apple Silicon (M3 Max medido por el autor; iPhone 17 Pro con iOS 27.2 para el modelo de timestamps). No está pensado para GPU NVIDIA.
- Cabe en dispositivos de consumo Apple: sí, en iPhone y iPad recientes con Neural Engine y en Mac con Apple Silicon.
- Opciones de despliegue: CoreML con `MLComputeUnits.cpuAndNeuralEngine` (el autor advierte que con `.all` el planificador prefiere la GPU para el decoder INT8). No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~43 ms por ventana de 15 s en el encoder (M3 Max, en caliente) y 2,4–3,3 ms por token en el decoder; ~31 ms por ventana en iPhone 17 Pro para el encoder de timestamps.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `canary-1b-v2-pal6-int8-coreml` (este) | 1B | 15 s de audio | CoreML | CC-BY-4.0 | Hugging Face, 0,77 GB, 910 MB RAM iOS |
| `canary-1b-v2-coreml` (FP16) | 1B | 15 s de audio | CoreML | CC-BY-4.0 | Hugging Face, 1,89 GB, 1,9 GB RAM iOS |
| `canary-1b-v2-int8-coreml` | 1B | 15 s de audio | CoreML | CC-BY-4.0 | Hugging Face, 1,10 GB, 1,2 GB RAM iOS |
| `canary-180m-flash-coreml` | 180M | 15 s de audio | CoreML | no disponible | Hugging Face, 0,37 GB, 470 MB RAM iOS |
| `nvidia/canary-1b-v2` (base) | 1B | 15 s de audio | NeMo/PyTorch | CC-BY-4.0 | Hugging Face |

Frente a los otros builds CoreML de la misma familia, este es el de menor huella (0,77 GB y 910 MB) a cambio de ~7 ms adicionales por ventana en el encoder y una compilación inicial más lenta, según el autor. Frente al modelo base en PyTorch, la conversión CoreML permite ejecución en dispositivo en Apple sin dependencias de NeMo.

## Limitaciones y advertencias

- La cuantización a 6 bits del encoder y a INT8 del decoder puede introducir degradaciones en casos límite; el autor afirma paridad con FP16, pero no se han publicado evaluaciones exhaustivas de WER por idioma.
- Ventana fija de 15 s por inferencia: audio más largo debe trocearse, lo que puede afectar a la coherencia en los límites de ventana.
- Los timestamps a nivel de palabra requieren descargar un modelo auxiliar CTC adicional de 602 MB no incluido en la descarga principal.
- Licencia CC-BY-4.0: uso comercial permitido con atribución a NVIDIA; es necesario revisar las condiciones de atribución en productos distribuidos.
- Requiere hardware Apple con Neural Engine; no es ejecutable en GPU NVIDIA ni en CPU genérica sin conversión adicional.
- Riesgo de errores de transcripción en audio con ruido, acentos no representados o idiomas fuera de los 25 soportados.
- El modelo es específico de ASR/traducción: no debe usarse para generación de texto libre, razonamiento ni tareas de agente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: conviene validar el comportamiento en producción antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smdesai/canary-1b-v2-pal6-int8-coreml
- Modelo base: https://huggingface.co/nvidia/canary-1b-v2
- Build FP16 de referencia: https://huggingface.co/smdesai/canary-1b-v2-coreml
- Build INT8 de encoder: https://huggingface.co/smdesai/canary-1b-v2-int8-coreml
- Build 6-bit de encoder: https://huggingface.co/smdesai/canary-1b-v2-pal6-coreml
- Build INT8 completo: https://huggingface.co/smdesai/canary-1b-v2-int8full-coreml
- Build 180M Flash: https://huggingface.co/smdesai/canary-180m-flash-coreml
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode.en
