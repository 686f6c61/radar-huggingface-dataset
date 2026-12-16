# Xylolabs/gte-small-QC

## Resumen

`Xylolabs/gte-small-QC` es una conversión cuantizada del modelo de embeddings de texto `thenlper/gte-small`, empaquetada como binarios de contexto QNN para ejecutarse sobre la NPU Hexagon de Qualcomm mediante `onnxruntime-qnn`. Se trata de un encoder denso de 12 capas, con dimensión oculta de 384 y ventana de secuencia de 256 tokens, especializado en inglés y orientado a la extracción de características (feature extraction), es decir, a producir embeddings de frases y documentos.

El modelo resuelve el problema de ejecutar un encoder de embeddings de calidad en hardware Qualcomm de bajo consumo (SoC como el QCS6490 DragonWing) sin depender de la CPU ni de la GPU. La cuantización W8A16 reduce el binario del encoder a 40,9 MB, con una latencia medida de 38,7 ms por embedding (25,84 embeddings por segundo) y una paridad de 0,9886 de similitud coseno frente al modelo FP32 de referencia.

Su relevancia actual radica en que permite desplegar búsqueda semántica, recuperación aumentada (RAG) y clasificación de texto en dispositivos edge con aceleración NPU, manteniendo la licencia MIT del modelo base y un formato compatible con el stack de ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder denso, 12 capas, hidden=384 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256 tokens (seq_len) |
| Tipos de cuantizacion | W8A16 (pesos en 8 bits, activaciones en 16 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (heredada de thenlper/gte-small) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer denso de 12 capas con dimensión oculta de 384, derivado de `thenlper/gte-small` (commit `17e1f347d17f`). La salida se obtiene mediante mean pooling sobre la secuencia, con una longitud máxima de 256 tokens, y se utiliza para extracción de características (embeddings de texto).

La variante publicada por Xylolabs no reentrena el modelo: aplica cuantización W8A16 y lo compila como binarios de contexto QNN destinados a la NPU Hexagon (HTP v68) de Qualcomm. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni si hubo fases de RLHF o DPO, ya que la model card no lo detalla. La innovación técnica destacable es el empaquetado específico para `onnxruntime-qnn`, que permite ejecutar el encoder en modo `burst` sobre la NPU con una paridad de 0,9886 de similitud coseno respecto a FP32.

## Capacidades

- Generación de embeddings de texto en inglés para frases y documentos de hasta 256 tokens.
- Extracción de características (pipeline `feature-extraction`) con mean pooling.
- Ejecución acelerada en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- Integración con el ecosistema ONNX Runtime y Hugging Face Hub.
- Uso como base para búsqueda semántica, similitud coseno y recuperación de información.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No dispone de capacidades multimodales (visión, audio) ni modo de razonamiento extendido.

## Casos de uso

- Búsqueda semántica en dispositivos edge: el modelo genera embeddings de consultas y documentos en la NPU Hexagon con 38,7 ms de latencia, lo que permite indexar y recuperar información localmente en SoC Qualcomm sin conexión a la nube.
- RAG en dispositivos móviles o industriales: al producir embeddings de 384 dimensiones con paridad de 0,9886 frente a FP32, se puede usar como recuperador en pipelines de generación aumentada ejecutados íntegramente en el dispositivo.
- Clasificación y deduplicación de textos: los embeddings permiten agrupar o etiquetar documentos cortos (hasta 256 tokens) mediante similitud coseno en aplicaciones de moderación o gestión documental.
- Detección de similitud y plagio en corpus en inglés: el encoder compara fragmentos de texto mediante distancia coseno, adecuado para verificación de contenido en entornos con recursos limitados.
- Enrutamiento de consultas en asistentes locales: el modelo puede clasificar la intención de una consulta del usuario comparándola con embeddings de referencia antes de delegar en otro componente del sistema.
- Indexación offline en hardware Qualcomm: gracias al binario de 40,9 MB y a la aceleración NPU, es viable embeber lotes de documentos en equipos con QCS6490 DragonWing sin consumo elevado de CPU.

## Benchmarks y rendimiento

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256) | QCS6490 DragonWing (Hexagon HTP v68, modo burst) | W8A16 | 40,9 MB | 38,7 ms (25,84 emb/s) | 0,9886 cos vs FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo es un encoder de embeddings y no un modelo generativo, por lo que esas métricas no aplican.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el binario del encoder ocupa 40,9 MB en W8A16; el consumo de memoria en tiempo de ejecución no está detallado, pero es compatible con SoC de bajo consumo.
- GPU recomendadas: no aplica; el modelo está compilado para NPU Qualcomm Hexagon (HTP v68), no para GPU.
- Compatibilidad con GPU de consumo: no; requiere hardware Qualcomm con soporte QNN (por ejemplo, QCS6490 DragonWing).
- Opciones de despliegue: `onnxruntime` junto con `onnxruntime-qnn`, más `numpy`, `tokenizers` y `huggingface-hub`. El script de ejemplo es `run_gte_qc.py --bench`.
- Latencia y throughput estimados: 38,7 ms por embedding y 25,84 embeddings por segundo en QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gte-small-QC | no disponible (encoder 12 capas, hidden=384) | 256 tokens | 38,7 ms/emb en QCS6490, paridad 0,9886 cos vs FP32 | MIT | Hugging Face (ONNX Runtime QNN) |
| thenlper/gte-small (base) | no disponible | 512 tokens (modelo original) | Referencia FP32 | MIT | Hugging Face |
| Otros encoders de embeddings en inglés | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva; no se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni validado para otros idiomas.
- Ventana de contexto limitada a 256 tokens, inferior a la del modelo base original, lo que restringe el tamaño de los fragmentos a embeber.
- Es un encoder de embeddings: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- La cuantización W8A16 introduce una pérdida de paridad de aproximadamente 0,0114 en similitud coseno frente a FP32, que puede afectar a tareas sensibles a la precisión.
- Requiere hardware Qualcomm con NPU Hexagon y el stack `onnxruntime-qnn`; no es ejecutable en GPU de consumo ni en CPU convencional sin conversión adicional.
- Riesgo de sesgos heredados del modelo base `thenlper/gte-small`, no documentados en la model card.
- Licencia MIT permitida para uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gte-small-QC
- Modelo base: https://huggingface.co/thenlper/gte-small/tree/17e1f347d17fe144873b1201da91788898c639cd
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, dentro del repositorio)
- Aviso de licencia: NOTICE (referenciado en la model card, dentro del repositorio)
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
