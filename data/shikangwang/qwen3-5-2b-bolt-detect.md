# ShikangWang/Qwen3.5-2B-bolt-detect

## Resumen

Qwen3.5-2B-bolt-detect es un modelo de vision-lenguaje especializado en deteccion de objetos de una sola clase, concretamente tornillos (螺栓, "bolt"), sobre fotografias de inspeccion industrial. Lo desarrolla el usuario ShikangWang y parte del modelo base Qwen/Qwen3.5-2B, sobre el que se aplico un ajuste fino con LoRA (r=16, all-linear) que posteriormente se fusiono en pesos completos. El resultado es un checkpoint de 2.213.241.664 parametros en bf16 (4,43 GB) que se carga directamente con transformers o vLLM, sin necesidad de adaptadores.

El modelo resuelve un problema muy acotado: dada una imagen RGB y un prompt fijo en chino ("找到图像中所有的螺栓", "encuentra todos los tornillos de la imagen"), devuelve una lista de pares de coordenadas `(x1,y1),(x2,y2)` normalizadas en el rango 0-1000 que delimitan cada tornillo detectado. No es un detector de proposito general ni un modelo conversacional: es una herramienta de grounding visual de una sola clase, pensada para integrarse en pipelines de inspeccion automatizada.

Su relevancia actual radica en que demuestra que un VLM pequeno (2B) ajustado con un dataset modesto (1192 imagenes, 2636 instancias) puede alcanzar un F1 de 0,978 en su dominio, con 0 falsos positivos sobre 250 imagenes negativas, y desplegarse en una GPU de consumo. La licencia Apache-2.0 heredada del base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration, 24 capas) |
| Parametros totales | 2.213.241.664 (2,21B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (vLLM se configura con max_model_len=4096) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras) |
| Idiomas soportados | zh, en (prompt de inferencia en chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un solo archivo `model.safetensors`, bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.5-2B: un transformer multimodal de 24 capas con un codificador visual (procesador Qwen3VL) y un decodificador de lenguaje, empaquetado como `Qwen3_5ForConditionalGeneration`. Sobre esta base se aplico un ajuste fino supervisado con LoRA de rango 16 sobre todas las capas lineales (all-linear), que despues se fusiono en los pesos completos. No se documenta el uso de RLHF ni DPO; el entrenamiento es de tipo instruccion/grounding supervisado.

El dataset de entrenamiento consta de 1192 fotografias industriales originales con 2636 instancias anotadas. Tras deduplicar por hash perceptual (para evitar fugas entre train y validacion) quedaron 1002 imagenes positivas, de las que 802 se usaron para entrenamiento junto con 250 negativas. Las negativas se generaron mediante recortes geometricos con IoU < 0,02 respecto a cualquier caja anotada, con el objetivo de suprimir falsos positivos. La validacion emplea 200 imagenes positivas con 464 cajas. Los escenarios cubiertos incluyen inspeccion endoscopica de fosas, patrullaje robotizado y fotografias de planos; las imagenes son mayoritariamente de 2560×1440 con un tamano mediano de objeto de unos 252 px. No se especifica el numero de tokens de entrenamiento ni la composicion textual del dataset.

## Capacidades

- Grounding visual de una sola clase: localiza tornillos en imagenes RGB y devuelve cajas delimitadoras en coordenadas normalizadas 0-1000.
- Salida en formato de texto estructurado parseable (pares de puntos separados por punto y coma), facil de postprocesar.
- Manejo de imagenes sin objetivo: devuelve cadena vacia o `none`, con 0 falsos positivos documentados sobre 250 imagenes negativas.
- Procesamiento de imagenes de alta resolucion mediante reescalado interno a aproximadamente 1,6 megapixeles.
- Inferencia determinista recomendada (temperature=0) para resultados reproducibles.
- Compatibilidad con transformers (>=5.22) y vLLM (>=0.34).
- Soporte de plantilla de chat con `enable_thinking=False` (etiquetas think desactivadas en inferencia).
- Capacidades multilingues limitadas a chino e ingles; el prompt de referencia esta en chino.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni thinking mode activo.

## Casos de uso

- Inspeccion industrial automatizada de uniones atornilladas: el modelo recibe la foto de una fosa o maquina y devuelve las cajas de todos los tornillos visibles, que un sistema posterior puede contar o comparar contra el plano esperado para detectar faltantes.
- Control de calidad en linea de montaje: integrado en una camara fija, verifica que cada pieza tenga el numero correcto de tornillos antes de pasar a la siguiente estacion, aprovechando la inferencia determinista y el bajo coste de un modelo de 2B.
- Patrullaje robotizado: un robot de inspeccion captura imagenes periodicas y el modelo localiza tornillos para detectar aflojamientos o ausencias entre pasadas, gracias a su tolerancia a escenarios de endoscopia y fotografia industrial.
- Digitalizacion de planos y documentacion tecnica: sobre fotografias de planos o esquemas, extrae la posicion de los simbolos de tornillo para reconstruir inventarios o comparar versiones.
- Preetiquetado para anotacion humana: el modelo genera cajas candidatas que un anotador revisa, reduciendo el coste de construir nuevos datasets en escenarios adyacentes (siempre que se valide la deriva de dominio).
- Procesamiento por lotes de archivos historicos: con vLLM y `max_model_len=4096`, se pueden procesar lotes de imagenes en una sola GPU de consumo para auditar grandes volumenes de fotos de mantenimiento.
- Filtrado previo en pipelines de vision clasica: usar las cajas del modelo para recortar regiones de interes y alimentar un clasificador o medidor de desgaste especifico del tornillo.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de validacion (200 imagenes positivas, 464 cajas, IoU 0,5, emparejamiento greedy estilo COCO):

| Metrica | Valor |
|---|---|
| Precision | 0,983 |
| Recall | 0,974 |
| F1 | 0,978 |
| Cajas predichas / cajas GT | 460 / 464 |
| Falsos positivos en 250 imagenes sin objetivo | 0 |

Validacion cruzada de entornos reportada por el autor: 200 imagenes, TP 453 / FP 6 / FN 11 (P 0,9869 / R 0,9763 / F1 0,9816), con salidas identicas entre CUDA 12.8 (torch 2.11.0+cu128) y CUDA 13 (torch 2.14.0+cu130).

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos (MMLU, HumanEval, etc. no aplican a esta tarea especializada).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,5-5 GB para los pesos, mas overhead del procesador visual y cache KV; en la practica cabe en GPUs con 8 GB o mas.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090. Tambien en GPUs profesionales A100, H100, L40S, aunque sobredimensionadas para 2B.
- Despliegue con transformers (`AutoModelForImageTextToText`, `device_map="cuda"`, `trust_remote_code=True`) o con vLLM (`vllm>=0.34`, recomendado por mayor throughput).
- Entorno: `transformers>=5.22`, `torch>=2.6`, `torchvision` (necesario para el procesador Qwen3VL). vLLM requiere CUDA 13 por su pin de torch cu130.
- Latencia y throughput: no se proporcionan cifras concretas; el autor solo indica que vLLM ofrece mayor throughput que transformers.
- No se documentan opciones de cuantizacion (GGUF, AWQ, GPTQ) ni despliegue con llama.cpp u Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-bolt-detect | 2,21B | no disponible | Grounding de una clase (tornillos) | Apache-2.0 | Hugging Face, abierto |
| Qwen3.5-2B (base) | 2B aprox. | no disponible | VLM general | Apache-2.0 (segun base) | Hugging Face |
| Detectores tipo YOLO especializados | variable (tipicamente <100M) | no aplica | Deteccion de objetos | variable | amplia |

Frente al base Qwen3.5-2B, este modelo gana precision en la tarea concreta de localizar tornillos pero pierde generalidad: no es un VLM conversacional. Frente a detectores clasicos tipo YOLO, ofrece salida en lenguaje natural parseable y no requiere entrenamiento desde cero, pero es mas pesado y menos eficiente en latencia por imagen. No se dispone de comparaciones cuantitativas con otros modelos de grounding en la informacion proporcionada.

## Limitaciones y advertencias

- Monocategoria: solo detecta "tornillo"; no distingue tipo, rosca, material ni tamano, y trata cabeza y tuerca como la misma clase.
- Criterio de caja: las anotaciones incluyen la cabeza/tuerca pero no la varilla roscada sobresaliente; para detectar la varilla hay que reanotar y reentrenar.
- Objetos pequenos: la imagen se reescala a unos 1,6 megapixeles (una imagen de 4096×3072 llega como aproximadamente 1458×1093); por debajo de unos 20 px de lado la recall cae de forma notable. En escenas densas conviene inferir por teselas y fusionar.
- Cajas duplicadas: en objetivos muy solapados puede emitir dos cajas proximas; se recomienda deduplicar por IoU en postproceso.
- Deriva de dominio: el entrenamiento cubre un conjunto fijo de escenarios industriales; ante nueva iluminacion, angulo o tipo de pieza hay que validar con 30-50 imagenes y, si procede, reanotar.
- Idiomas: solo chino e ingles; el prompt de referencia esta en chino, lo que puede limitar su uso directo en castellano sin adaptacion.
- Sin datos de cuantizacion ni de despliegue en CPU/edge; el uso en produccion exige GPU con CUDA 13 si se emplea vLLM.
- Riesgo de alucinacion: aunque el modelo es determinista y devuelve `none` en imagenes sin objetivo, no se documenta su comportamiento ante imagenes fuera de distribucion (no industriales).
- Licencia Apache-2.0 permite uso comercial, pero se hereda del base Qwen3.5-2B y conviene revisar los terminos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShikangWang/Qwen3.5-2B-bolt-detect
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Descarga via CLI: `hf download ShikangWang/Qwen3.5-2B-bolt-detect --local-dir Qwen3.5-2B-bolt-merged`
- Mirror para redes con restricciones: `export HF_ENDPOINT=https://hf-mirror.com`
- Checksum SHA256 de `model.safetensors`: `da6f0a5f53b730e3058c0e3df7970a28d29b02f8487423a747d86fb8c477cb82`
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
