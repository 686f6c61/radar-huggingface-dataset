# rawanai966/jais-3-0.9b-sft-nothink-onnx

## Resumen

Jais-3-0.9B SFT (no-think) ONNX es una conversion a formato ONNX del modelo rawanai966/jais-3-0.9b-sft-nothink, que a su vez deriva de inception42/Jais-3-0.9B (rama SFT, commit ad64eea2a1846060fd85bb91bef7c49cd7873417). El modelo original pertenece a la familia Jais-3, orientada a generacion de texto en arabe e ingles, con 0,9 mil millones de parametros en una arquitectura densa denominada K2Horizon (K2HorizonForCausalLM). Esta variante concreta no ha sido entrenada ni evaluada: se limita a exportar los pesos a ONNX y a eliminar seis tokens de razonamiento del vocabulario (de 64.256 a 64.250 entradas).

El interes practico de esta publicacion es que ofrece grafos ONNX listos para inferencia con onnxruntime en tres precisiones (fp32, int8 dinamica e int4 con MatMulNBitsQuantizer), lo que facilita el despliegue en entornos sin PyTorch o con requisitos estrictos de portabilidad. Al tratarse de una arquitectura personalizada con trust_remote_code, el grafo ONNX requiere el fichero modeling_k2_horizon.py del repositorio base para poder interpretarse correctamente.

La relevancia actual es limitada: el repositorio tiene 0 descargas y 0 likes, la model card no aporta resultados de benchmarks y las variantes fp16 y bf16 no llegan a cargarse por errores del exportador de torch.onnx sobre esta arquitectura. Es, por tanto, un artefacto de conversion tecnica mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (k2_horizon densa, transformer causal) |
| Parametros totales | 0,9B (segun nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, int8 (dynamic quantization, QuantType.QUInt8), int4 (MatMulNBitsQuantizer, block_size 32, is_symmetric True, accuracy_level 4) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | ONNX (opset 17, exportado con torch.onnx.export) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura K2HorizonForCausalLM, una implementacion densa de transformer causal con atencion estandar, identificada en la model card como "dense k2_horizon". Se trata de una arquitectura personalizada que requiere trust_remote_code y el fichero modeling_k2_horizon.py del repositorio base para cargarse. El grafo ONNX exportado tiene 2.175 nodos, con input_ids como entrada y logits como salida, y se genero con opset 17.

No se dispone de informacion sobre el entrenamiento del modelo base: no se indican numero de tokens, composicion del dataset, ni si hubo fases de RLHF, DPO o SFT con datos especificos. La unica intervencion documentada en esta derivada es la eliminacion de seis tokens de razonamiento del vocabulario (de 64.256 a 64.250 entradas), lo que sugiere que el modelo base tenia un modo de razonamiento con etiquetas think que aqui se ha recortado. No se realizo ningun tipo de entrenamiento adicional ni evaluacion de calidad sobre esta conversion ONNX.

## Capacidades

- Generacion de texto en arabe e ingles (segun los tags de idioma del modelo).
- Inferencia en tres precisiones ONNX: fp32 (referencia), int8 dinamica e int4 con cuantizacion por bloques de 32.
- Ejecucion mediante onnxruntime, sin dependencia de PyTorch en tiempo de inferencia.
- Compatibilidad con la plantilla de chat del modelo base (tokenizer.apply_chat_template), verificada con generacion greedy de 24 tokens en arabe.
- Modo "no-think": los seis tokens de razonamiento han sido eliminados del vocabulario, por lo que no se emiten etiquetas think.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.
- No se documenta soporte multilingue mas alla de arabe e ingles.

## Casos de uso

- Despliegue en entornos sin PyTorch: el formato ONNX permite ejecutar el modelo con onnxruntime en servidores, contenedores o dispositivos donde no se quiere instalar el stack completo de PyTorch, usando el grafo int8 (1,08 GB) o int4 (1,01 GB) para reducir huella.
- Generacion de texto en arabe en aplicaciones ligeras: el modelo esta verificado generando texto en arabe con la plantilla de chat del modelo base, por lo que puede usarse como generador de respuestas cortas o completado de texto en productos con requisitos de baja latencia y poca memoria.
- Prototipado rapido de pipelines de inferencia: al existir tres precisiones (fp32, int8, int4), se puede comparar el impacto de la cuantizacion en la salida de un mismo modelo sin cambiar de framework.
- Integracion en aplicaciones de escritorio o edge con onnxruntime: el grafo int4 ocupa aproximadamente 1 GB, lo que permite incluirlo en distribuciones locales con requisitos moderados de RAM.
- Evaluacion comparativa de exportadores ONNX: el repositorio documenta explicitamente los errores de exportacion en fp16 y bf16, lo que lo convierte en un caso de referencia para depurar el exportador de torch.onnx sobre arquitecturas personalizadas.
- Base para fine-tuning posterior en ONNX o vuelta a PyTorch: al heredar la licencia Apache-2.0 y mantener la arquitectura original, puede servir como punto de partida para adaptaciones en arabe o ingles, aunque requerira cargar modeling_k2_horizon.py.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las comprobaciones realizadas son de carga y generacion ("load-and-generate checks, not quality evaluations") con 24 tokens generados de forma greedy en arabe, sin metricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,3 GB en fp32 (fichero jais-fp32.onnx.data de 4.313.069.568 bytes), aproximadamente 1,08 GB en int8 (jais-int8.onnx de 1.082.854.399 bytes) y aproximadamente 1,01 GB en int4 (jais-int4.onnx.data de 1.007.284.608 bytes), mas el grafo y los buffers de activacion.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo int8 e int4 caben en GPUs consumer con 4-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070); la variante fp32 requiere al menos 8 GB.
- Cabe en GPU consumer: si, en las variantes int8 e int4; la fp32 es mas ajustada pero viable en tarjetas de 8 GB o mas.
- Opciones de despliegue: onnxruntime (verificado en la model card). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| rawanai966/jais-3-0.9b-sft-nothink-onnx (este) | 0,9B | no disponible | ar, en | Apache-2.0 | ONNX (fp32, int8, int4) | Conversion sin entrenamiento ni evaluacion; requiere modeling_k2_horizon.py |
| inception42/Jais-3-0.9B | 0,9B | no disponible | ar, en | Apache-2.0 | PyTorch (safetensors) | Modelo base original; arquitectura K2Horizon personalizada |
| rawanai966/jais-3-0.9b-sft-nothink | 0,9B | no disponible | ar, en | Apache-2.0 | PyTorch | Derivada SFT sin los seis tokens de razonamiento |
| Otros modelos arabes de ~1B | no disponible | no disponible | ar, en | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No se ha realizado ninguna evaluacion de calidad sobre esta conversion: las pruebas documentadas son solo de carga y generacion de 24 tokens, por lo que no hay garantia de que la cuantizacion int8 o int4 preserve la calidad del modelo fp32.
- Las variantes fp16 y bf16 no estan publicadas porque fallan al cargarse: fp16 por un error de tipos en el nodo MatMul del exportador de torch.onnx, y bf16 por un desajuste de tipos en el nodo _to_copy. Ambas proceden del exportador, no del checkpoint, pero impiden usar esas precisiones.
- Requiere trust_remote_code y el fichero modeling_k2_horizon.py del repositorio base para interpretar el grafo, lo que anade una dependencia externa y riesgo de ejecucion de codigo de terceros.
- La eliminacion de seis tokens del vocabulario (de 64.256 a 64.250) implica que cualquier tokenizador o pipeline que espere el vocabulario original puede producir desajustes.
- La licencia Apache-2.0 se hereda del modelo base; no se documentan restricciones adicionales para uso comercial, pero tampoco se ofrece garantia alguna sobre el origen de los datos de entrenamiento del modelo base.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible (no hay evaluaciones).
- Limitaciones de contexto: la longitud de contexto no esta documentada, por lo que no se puede asumir un valor concreto en produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (23 de diciembre de 2026), lo que indica un artefacto reciente y sin validacion comunitaria.
- El tamano del repositorio (6,4 GB) es considerablemente mayor que la suma de los ficheros ONNX listados, lo que puede deberse a ficheros adicionales no documentados en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rawanai966/jais-3-0.9b-sft-nothink-onnx
- Derivada SFT no-think: https://huggingface.co/rawanai966/jais-3-0.9b-sft-nothink
- Modelo base: https://huggingface.co/inception42/Jais-3-0.9B
