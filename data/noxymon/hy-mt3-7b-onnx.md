# noxymon/Hy-MT3-7B-ONNX

## Resumen

Hy-MT3-7B-ONNX es una conversión a ONNX de 4 bits (int4) del modelo de traducción Tencent Hy-MT3-7B, publicada por el usuario noxymon. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: los pesos bf16 originales se han convertido al formato ONNX con cuantización MatMulNBits de 4 bits para poder ejecutar el modelo en un navegador mediante WebGPU, concretamente a través de ONNX Runtime Web y, presumiblemente, Transformers.js.

El modelo base pertenece a la familia Hunyuan (arquitectura `hunyuan_v1_dense`, densa, sin mezcla de expertos) y está especializado en traducción automática. Esta conversión mantiene la licencia Apache-2.0 del original y reduce el peso descargable a unos 4,01 GiB repartidos en doce archivos, de los cuales tres contienen los datos externos del grafo ONNX.

La relevancia de esta ficha es acotada: es un artefacto de cuantización orientado a inferencia en cliente, sin métricas de calidad publicadas ni validación más allá de una prueba de carga en Microsoft Edge con `onnxruntime-web` 1.30.0. El autor advierte explícitamente de que las salidas difieren del original en bf16 y de que no se ha verificado la carga mediante Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`, clase ONNX `HunYuanDenseV1ForCausalLM`); 32 nodos `GroupQueryAttention`, 64 `RotaryEmbedding`, 129 `MatMulNBits` |
| Parametros totales | 7B (heredado del modelo base `tencent/Hy-MT3-7B`; no se detalla el recuento exacto en la información disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada; la dimensión simbólica de caché KV se fijó estáticamente a 128 |
| Tipos de cuantizacion | Int4 (MatMulNBits, block size 32, simétrica, `accuracy_level=4`, escalas float16); entradas y salidas en float16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (copyright 2026 Tencent) |
| Formato de pesos | ONNX (`model_q4f16.onnx` + tres archivos de datos externos); tokenizer en JSON; plantilla de chat en Jinja |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Hunyuan, con atención por grupos de consultas (GQA), normalización de query y key tras la rotación posicional, proyección QKV fusionada y proyección gate/up fusionada seguida de `Split`. El grafo ONNX resultante tiene 129 nodos `MatMulNBits` de 4 bits con block size 32 y escalas float16, incluido el `lm_head`; el embedding de tokens se implementa como `GatherBlockQuantized` sobre el mismo peso, de modo que solo se almacena una vez.

El proceso de conversión, documentado por el autor, consistió en convertir los safetensors bf16 del commit `769b1a2c00af445807aa1b623a43f21549b9feae` con el model builder de `onnxruntime-genai` 0.20.0, dividir el archivo de datos externos en tres partes de menos de 2 GiB, fijar la dimensión simbólica de caché KV a 128 y añadir las claves `transformers.js_config` en `config.json` y `chat_template` en `tokenizer_config.json`. No hubo fine-tuning, calibración ni entrenamiento adicional de ningún tipo.

## Capacidades

- Traducción automática de texto (pipeline `translation` declarado en el repositorio).
- Generación de texto autoregresiva con caché KV estática de 128 posiciones.
- Conversación con plantilla de chat Jinja incluida en `tokenizer_config.json`.
- Ejecución en navegador mediante ONNX Runtime Web con el proveedor de ejecución WebGPU, con entradas y salidas en float16.
- Ejecución en CPU mediante el proveedor CPU de ONNX Runtime (probado en Python con la versión 1.32.0).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción en el navegador sin backend: el modelo puede cargarse con `onnxruntime-web` y WebGPU para traducir texto directamente en la página, evitando enviar contenido a un servidor y reduciendo costes de infraestructura.
- Extensiones de navegador para traducción de páginas: al ejecutarse en cliente, permite traducir contenido de forma privada siempre que el adaptador WebGPU exponga `shader-f16` y se soliciten límites de buffer ampliados.
- Aplicaciones de escritorio tipo Electron o Tauri: el grafo ONNX puede integrarse en un runtime local con soporte WebGPU o CPU, útil para herramientas de traducción offline.
- Prototipado rápido de pipelines de traducción: la licencia Apache-2.0 y el formato ONNX facilitan pruebas en entornos Python con `onnxruntime` sin depender de GPUs dedicadas.
- Evaluación comparativa de cuantización int4 frente al bf16 original: sirve para medir la degradación de calidad en tareas de traducción, aunque el autor no publica puntuaciones.
- Demostraciones educativas de inferencia en WebGPU: el repositorio documenta el proceso de conversión y los requisitos del runtime, lo que lo hace útil como referencia técnica para reproducir el flujo con otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la model card no incluye puntuaciones de calidad ni métricas de rendimiento para esta conversión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el peso descargable es de 4,01 GiB y el mayor peso individual (`lm_head.MatMul.weight_Q4`) ocupa 250,3 MiB.
- GPU recomendadas: no se especifican modelos concretos; se requiere un adaptador WebGPU con la característica `shader-f16`.
- GPU de consumo: no confirmado; el autor solo verificó la carga en Microsoft Edge con WebGPU, sin detallar la GPU utilizada.
- Límite de buffer WebGPU: el peso mayor supera el `maxStorageBufferBindingSize` por defecto de 128 MiB, por lo que el dispositivo debe solicitarse con límites ampliados.
- Opciones de despliegue: ONNX Runtime Web (`onnxruntime-web` 1.30.0 probado), ONNX Runtime Python con proveedor CPU (1.32.0 probado); Transformers.js no verificado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT3-7B-ONNX (esta ficha) | 7B | No disponible | ONNX int4 | Apache-2.0 | Conversión comunitaria para WebGPU; sin benchmarks |
| tencent/Hy-MT3-7B | 7B | No disponible | Safetensors bf16 | Apache-2.0 | Modelo original de Tencent; referencia de calidad |
| Otros modelos de traducción de 7B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es una versión modificada del modelo original: los pesos están cuantizados a 4 bits y las salidas difieren del bf16 de referencia.
- No se publican métricas de calidad, por lo que no es posible cuantificar la degradación introducida por la cuantización.
- La carga mediante Transformers.js no está verificada; solo se probó la generación en Microsoft Edge con `onnxruntime-web` 1.30.0. Otros navegadores, GPUs y versiones del runtime no se han probado.
- Requiere un adaptador WebGPU con `shader-f16`; los adaptadores sin esta característica no están soportados según la documentación.
- El peso mayor supera el límite por defecto de buffer de almacenamiento de WebGPU (128 MiB), lo que obliga a solicitar límites ampliados al dispositivo.
- La dimensión de caché KV está fijada estáticamente a 128, lo que limita la longitud efectiva de contexto en esta conversión.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática; el repositorio no lista idiomas soportados.
- La licencia Apache-2.0 permite uso comercial, pero al ser una conversión comunitaria conviene verificar el `NOTICE` y los términos del modelo base antes de desplegarla en producción.
- El script de post-procesado no se ha publicado, lo que dificulta la reproducción exacta del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/noxymon/Hy-MT3-7B-ONNX
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
