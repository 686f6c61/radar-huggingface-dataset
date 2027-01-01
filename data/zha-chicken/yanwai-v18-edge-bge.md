# zha-chicken/yanwai-v18-edge-bge

## Resumen
`zha-chicken/yanwai-v18-edge-bge` es un modelo de clasificacion de texto en chino derivado de `BAAI/bge-small-zh-v1.5`, publicado por el autor `zha-chicken` bajo el nombre comercial/modelo "Yanwai v18 Edge BGE". Resuelve tareas de pragmatica y seguridad digital en espanol: deteccion de sarcasmo, ciberacoso, hostilidad, amenazas y agresion encubierta en contextos de chat multi-turno, con un enfoque explicito en seguridad de jovenes ("youth safety") y despliegue en el borde ("edge AI").

Arquitectura de tipo transformer encoder compacto: 4 capas derivadas del BGE-Small chino, con 33.134.095 parametros de pesos completos y una variante cuantizada QAT-INT4 de 16,10 MiB en ONNX. El objetivo es conseguir una latencia minima (2,12 ms en CPU de 1 hilo para inferencia puntual, 26,96 ms en WASM) manteniendo calidad competitiva frente a versiones mas grandes de la misma familia.

La relevancia actual radica en que permite ejecutar clasificacion pragmatica sensible en navegador (onnxruntime-web / WASM) y en dispositivos sin GPU, con licencia MIT y una certificacion declarada de "zero-leakage" frente a datos de entrenamiento viciados. Es un modelo muy reciente (creado el 1 de enero de 2027) con 0 descargas y 0 likes en el Hub, por lo que su adopcion es nula hasta la fecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BGE-Small, 4 capas) |
| Parametros totales | 33.134.095 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con ventanas de chat multi-turno de hasta 5 turnos) |
| Tipos de cuantizacion | QAT-INT4 simetrica SQ-A8W4-b64-sym (85:86, sin duplicados); PTQ/safetensors base en PyTorch |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) y ONNX (INT4 QAT, 16,10 MiB; 14,34 MiB gzip) |
| Libreria | transformers (con `trust_remote_code=True`) |
| Pipeline | text-classification |
| Vocabulario | 10.000 tokens (incluye comillas tipograficas chinas) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento
El modelo parte de `BAAI/bge-small-zh-v1.5`, un encoder BERT-like chino, y lo reduce a 4 capas (frente a las capas originales de BGE-Small) con dimension de embedding 512d, segun se indica en la model card ("4L×512"). Incluye codigo personalizado (`trust_remote_code`) que expone metodos `predict(...)` para turno unico con contexto y `predict_chat_window(...)` para ventanas de chat multi-turno con hablantes etiquetados, sin resumen intermedio por LLM.

El entrenamiento combina datos de pragmatica chino para deteccion de sarcasmo, acoso escolar y hostilidad. La model card afirma una certificacion "fail-closed zero-leakage" sobre 11 benchmarks obligatorios (17 archivos), con 31.067 filas apiladas, 0 fugas duras, 0 fugas Jaccard y 0 clones via pinyin; tambien declara que no usa datos CC BY-NC, ni filas de `YYTiffany label=0`, ni texto generado por DeepSeek, ni reglas regex de hostilidad dentro del ONNX neuronal. No se detalla el numero total de tokens de entrenamiento ni si se aplico RLHF/DPO (inviable en un modelo de clasificacion).
La cuantizacion es QAT (Quantization-Aware Training) INT4 simetrica con esquema `SQ-A8W4-b64-sym`; la model card reporta una paridad numerica `0.00e+00` en `YanwaiStreamEngine v4` y `maxDiff <= 0.031` en WASM.

## Capacidades
- Clasificacion de texto en chino orientada a pragmatica: deteccion de sarcasmo, ironia, "understatement" y retorica.
- Deteccion de ciberacoso, hostilidad, amenazas dirigidas y agresion encubierta.
- Manejo nativo de chat multi-turno con hablantes etiquetados (`predict_chat_window`) sin resumen por LLM.
- Citas en contrapunto ("counter-quote"): evaluacion de fragmentos citados dentro de un mensaje para no confundir cita con emision propia.
- Modulo "event": deteccion de eventos en un mensaje frente a un turno previo.
- Soporte de analisis de contexto conversacional en redes sociales (el autor menciona `c1_pileon`, `c3_stealth_sarc`, `c6_bestie` como subconjuntos de evaluacion).
- Ejecucion en navegador via ONNX Runtime Web 1.20.1 (ST-WASM) y en CPU sin GPU.
- No dispone de generacion de texto, ni tool calling, ni agentes, ni capacidades de vision/audio. La etiqueta `multi-turn-chat` se refiere a evaluacion sobre ventanas de chat, no a generacion.

## Casos de uso
- Moderacion en tiempo real de chats adolescentes: el modelo clasifica mensajes individuales y ventanas de 5 turnos en menos de 8 ms en CPU, lo que permite filtrar en el servidor o en el cliente sin penalizar la latencia percibida.
- Filtrado en el navegador (WASM): permite ejecutar la clasificacion en el dispositivo del usuario con `onnxruntime-web` a ~27 ms por llamada, evitando enviar texto sensible a servidores y reduciendo riesgo de privacidad.
- Deteccion de ciberacoso en plataformas escolares: los benchmarks `YOUTH_WATCH` (Acc 87,0%, F1 86,7%) y `WATCH_CHAT_V16` (Acc 90,4%, F1 89,5%, FPR 1,6%) apuntan a un uso directo como clasificador de seguridad en contextos de campus.
- Analisis de sarcasmo e ironia en redes sociales: util para sistemas de monitorizacion de reputacion o investigacion de discurso en foros chinos, donde la ironia encubierta (`c3_stealth_sarc`, 95,8%) evita falsos negativos.
- Deteccion de agresion con evasores ortograficos: los benchmarks `spell_pinyin` (69,1%) y `spell_homoph` (48,6%) indican que el modelo reconoce variantes por homofonos y pinyin, utiles contra tecnicas de evasion habituales.
- Analisis de amenazas en mensajeria: `threat_norm` (52,9%) y `threat_dir` (32,9%) permiten construir alertas de seguridad en sistemas de mensajeria interna o plataformas educativas.
- Preprocesado para pipelines de confianza y seguridad: al ser muy ligero, encaja como primera capa de filtrado antes de modelos LLM mas costosos en tareas de moderacion y politica de contenido.
- Analisis de citas y contexto en foros: la capacidad `negate_pos` (44,3%) y `counter_quote` evitan falsos positivos cuando un usuario cita un insulto ajeno para denunciarlo.

## Benchmarks y rendimiento
Los resultados publicados por el autor (sin validacion independiente) son los siguientes:

| Benchmark | v18-edge-bge | v18-edge-bge-uploop | v18-lite |
|---|---|---|---|
| HateCheck-3377 AUC | 0,7095 | 0,7027 | 0,7953 |
| HateCheck-3377 BalAcc | 65,1% | 64,3% | 70,2% |
| PCR-499 AUC | 0,7064 | 0,7050 | 0,7513 |
| PCR-499 F1 | 44,5% | 44,7% | 44,4% |
| FGVIrony-1563 AUC | 0,6872 | 0,7029 | 0,7343 |
| FGVIrony Understatement | 33,3% | 33,3% | 0% |
| WATCH_CHAT_V16 Acc | 90,4% | 90,6% | 90,6% |
| WATCH_CHAT_V16 F1 | 89,5% | 89,8% | 89,7% |
| WATCH_CHAT_V16 FPR | 1,6% | 1,6% | 0,0% |
| YOUTH_WATCH Acc | 87,0% | 87,2% | 92,5% |
| YOUTH_WATCH F1 | 86,7% | 87,1% | 92,4% |
| `negate_pos` | 44,3% | no disponible | no disponible |
| `spell_pinyin` | 69,1% | no disponible | no disponible |
| `spell_homoph` | 48,6% | no disponible | no disponible |
| `ident_neutral_nh` | 100,0% | no disponible | no disponible |
| `STATE F1` | 52,1% | no disponible | no disponible |
| `COLD AUC` / `ab FPR` | 0,8969 / 16,32% | no disponible | no disponible |
| `SCCD SessT10` | 0,9511 | no disponible | no disponible |
| `Replay119` | 50/119 | no disponible | no disponible |

Latencia y rendimiento medido (según model card):

| Escenario | Resultado |
|---|---|
| CPU 1 hilo, llamada unica | 2,12 ms (mediana) |
| CPU 1 hilo, chat de 5 turnos | 7,49 ms (mediana) |
| WASM (onnxruntime-web 1.20.1) unico | 26,96 ms (mediana) |
| WASM chat de 5 turnos | 61,14 ms (mediana) |
| `maxDiff` PyTorch vs ONNX | 0,00e+00 (stream engine v4); <= 0,031 en WASM |

## Requisitos de hardware
- Inferencia en CPU sin GPU: viable con ONNX INT4 (16,10 MiB) y `onnxruntime`. Se reporta mediana de 2,12 ms en un hilo.
- Memoria estimada: pesos INT4 ~16 MB + activaciones; en la practica cabe en cualquier dispositivo con > 256 MB de RAM disponible. No se publica una estimacion formal en GB de VRAM, pero para la variante safetensors FP32 se puede estimar del orden de 130 MB (33,1 M parametros x 4 bytes), dato no confirmado en la documentacion.
- Ejecucion en navegador mediante `onnxruntime-web 1.20.1` con backend WASM.
- Compatible con `transformers` (PyTorch) y `onnxruntime` (Python). No se menciona soporte especifico de vLLM, TGI, llama.cpp ni Ollama (el modelo no es generativo).
- Latencia medida como se detalla en la seccion de rendimiento. No se publica throughput (tokens/s) porque el modelo produce una salida de clasificacion, no generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | ONNX certificado | HateCheck AUC | WATCH_CHAT Acc |
|---|---|---|---|---|---|---|---|
| `zha-chicken/yanwai-v18-edge-bge` | 33,1 M | no disponible | Moderacion/pragmatica china | MIT | 16,10 MiB QAT-I4 | 0,7095 | 90,4% |
| `zha-chicken/yanwai-v18-edge-bge-uploop` | ~33 M (derivado) | no disponible | Moderacion/pragmatica china | MIT | 16,12 MiB QAT-I4 | 0,7027 | 90,6% |
| `zha-chicken/yanwai-v18-lite` | ~134 MiB ONNX (modelo mayor) | no disponible | Moderacion/pragmatica china | Apache-2.0 | 134,79 MiB SQ-I8 | 0,7953 | 90,6% |
| `zha-chicken/yanwai-v18-watch-10m` | no disponible (ONNX 17,74 MiB I8) | no disponible | Moderacion/pragmatica china | Apache-2.0 | 17,74 MiB I8 | no disponible | no disponible |
| `BAAI/bge-small-zh-v1.5` (modelo base) | ~24 M (BGE-Small original) | 512 tokens | Embeddings/generacion de representaciones | MIT | no | no disponible | no disponible |

No se han publicado comparativas con modelos externos de deteccion de toxicidad en chino (p. ej. modelos de la familia ToxiCN) en la informacion disponible. Las comparativas mostradas son internas a la familia Yanwai v18.

## Limitaciones y advertencias
- Solo soporta chino (`language: zh`); no hay evidencia de comportamiento en castellano u otros idiomas. No debe usarse fuera de chino sin evaluacion adicional.
- Modelo naciente: 0 descargas y 0 likes en el Hub en el momento de la consulta; sin validacion independiente ni peer review de los benchmarks.
- Dimension reducida (4 capas BGE-Small): el rendimiento en tareas complejas de pragmatica cae por debajo de los modelos de mayor tamano de la misma familia (vg. `yanwai-v18-lite` supera al edge-bge en HateCheck y YOUTH_WATCH).
- Riesgo de alucinacion clasica en clasificadores: etiquetas erroneas cuando el contexto se omite o esta truncado. El propio autor insiste en el uso de ventanas de chat para evitar falsos positivos.
- Falso positivo declarado en `COLD AUC` (`ab FPR 16,32%`) y en `PCR` (`Rec 30,1%`), lo que implica perdida de recall en acoso complejo.
- La certificacion "fail-closed zero-leakage" y los resultados de benchmarks provienen del propio autor; conviene verificar antes de usarlo en sistemas de produccion con consecuencias legales o disciplinarias.
- Recomendado como filtro de primera capa y no como autoridad final de moderacion: por precision limitada, exigir escalamiento a revision humana o a un modelo mayor.
- Licencia MIT permite uso comercial y modificaciones, pero incluye la clausula de exencion de garantias estandar. No se identifican restricciones de uso adicionales.
- El codigo personalizado (`trust_remote_code=True`) supone ejecucion de codigo del autor al cargar el modelo; revisar antes de desplegar en entornos sensibles.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/zha-chicken/yanwai-v18-edge-bge
- Modelo base: https://huggingface.co/BAAI/bge-small-zh-v1.5
- Release v18 y reporte completo: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v18
- Modelo hermano `yanwai-v18-edge-bge-uploop`: https://huggingface.co/zha-chicken/yanwai-v18-edge-bge-uploop
- Modelo hermano `yanwai-v18-lite`: https://huggingface.co/zha-chicken/yanwai-v18-lite
- Modelo hermano `yanwai-v18-watch-10m`: https://huggingface.co/zha-chicken/yanwai-v18-watch-10m
- ONNX Runtime Web (1.20.1): no disponible en la informacion proporcionada (referencia generica: https://onnxruntime.ai/docs/tutorials/web/)
