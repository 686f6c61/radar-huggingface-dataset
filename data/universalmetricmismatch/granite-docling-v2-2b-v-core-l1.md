# UniversalMetricMismatch/granite-docling-v2-2b-V-CORE-L1

## Resumen

granite-docling-v2-2b-V-CORE-L1 es una cuantizacion comunitaria del modelo vision-lenguaje ibm-granite/granite-docling-v2-2b de IBM, orientado a conversion de documentos (OCR, layout, tablas y estructura) a formato Docling. El autor, UniversalMetricMismatch, aplica su pipeline propietario V-CORE L1-Certified v6.0, que combina una codificacion sub-1-bit del encoder visual sobre esferas hiperbolicas E8 y una cuantizacion INT4 del decodificador de lenguaje, con el objetivo declarado de reducir el peso del modelo de 5.118,50 MB en BF16 a 1.264,67 MB (4,05x de compresion) manteniendo la funcionalidad de conversion de documentos.

El modelo base es un VLM de tipo transformer con encoder visual y decodificador de lenguaje; el autor declara 2,68B de parametros para el modelo original, mientras que el repositorio safetensors contiene 1.141.456.458 parametros efectivos tras la compresion. La relevancia de esta publicacion es doble: por un lado, demuestra una via agresiva de compresion para desplegar VLMs de documentos en hardware modesto (CPU con AVX2/NEON, GPUs CUDA de baja VRAM o Apple Silicon); por otro, introduce un componente de certificacion formal en Lean 4 que el autor presenta como garantia de cota de error de la cuantizacion (deriva maxima declarada de 0,0765).

Conviene tratar las afirmaciones de la model card con cautela: la certificacion Lean 4, el pasaporte criptografico embebido y las etiquetas "sub-1-bit" y "E8 lattice" proceden del propio autor y no estan avalados por IBM ni por una evaluacion independiente. El modelo solo declara soporte de ingles y no se han publicado resultados de benchmarks estandar en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (encoder visual + decodificador de lenguaje); cuantizacion hibrida E8 esferica + INT4 |
| Parametros totales | 1.141.456.458 (safetensors publicados); el autor declara 2,68B para el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Vision: ~1,0 bit/peso sobre esferas E8 hiperbolicas; lenguaje: INT4 con EM-Tomography y filtrado Optimus |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1,33 GB) y bundle nativo .vcore (1,34 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del VLM granite-docling-v2-2b de IBM, que combina un encoder visual con un decodificador de lenguaje para tareas de comprension y conversion de documentos. El pipeline V-CORE del autor divide el tratamiento: las 171 capas del encoder visual (vision_model.*) se empaquetan sobre esferas hiperbolicas de Poincare con reticulado E8 a aproximadamente 1,0 bit por peso, mientras que las 192 capas del decodificador de lenguaje (text_model.*) se cuantizan a INT4 aplicando tecnicas de EM-Tomography y filtrado Optimus. El autor declara una deriva maxima de bloque certificada de 0,0765 mediante su modulo Lean4-MarkovL1-v8.0.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni sobre si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable es la propia compresion: el autor afirma que el encoder visual mantiene una similitud coseno de 0,8551 frente al original BF16 tras una compresion de 16x en tasa de bits, y que el modelo resultante puede ejecutarse en CPU (AVX2/NEON), GPU CUDA y Python, ademas de ofrecer un runtime nativo C++17 con verificacion Freivalds. Estas cifras no han sido verificadas de forma independiente.

## Capacidades

- Conversion de documentos a formato Docling: OCR, extraccion de layout, tablas y estructura de paginas.
- Comprension de imagen y texto conjunta (pipeline image-text-to-text).
- Generacion de texto descriptivo y estructurado sobre contenido visual.
- Conversacion multi-turno con plantilla de chat incluida (chat_template.jinja).
- Inferencia en CPU y GPU mediante el wrapper VCoreModelForVision2Seq.
- Servidor compatible con la API de OpenAI mediante la CLI vcore-serve.
- Inspeccion de integridad del bundle .vcore con vcore-inspect.
- No se documenta soporte de tool calling, function calling, agentes, audio ni modo thinking.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo convierte paginas escaneadas a estructura Docling, adecuado para pipelines de contabilidad por su bajo consumo de memoria (2,59 GB declarados) frente al VLM original.
- Extraccion de tablas en informes financieros: la tarea nativa de Docling permite recuperar tablas y jerarquias de seccion, y el formato INT4 reduce el coste por pagina en procesamiento por lotes.
- Procesamiento de documentacion tecnica en entornos sin GPU: al ejecutarse en CPU con AVX2/NEON, permite montar un servicio de OCR estructurado en servidores convencionales sin acelerador.
- Indexacion de archivos historicos para busqueda interna: la conversion a Docling facilita trocear y vectorizar documentos escaneados para un RAG corporativo, con la ventaja de que el modelo cabe en un portatil.
- Validacion de calidad de digitalizacion: comparando la salida estructurada con el original se pueden detectar paginas mal escaneadas o layouts no reconocidos, usando el modelo como primer filtro en un pipeline de QA documental.
- Despliegue local en Apple Silicon o estaciones de trabajo modestas: el bundle .vcore y el runtime nativo permiten servir el modelo en un equipo de sobremesa, util para prototipos y demos de conversion de documentos sin infraestructura cloud.
- Servicio compatible con OpenAI para integracion rapida: vcore-serve expone un endpoint local que se puede conectar a clientes existentes sin reescribir la capa de integracion.

## Benchmarks y rendimiento

La model card solo publica metricas de compresion y fidelidad interna, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | IBM oficial (BF16) | Comunidad MLX 8-bit | V-CORE L1 (E8 + INT4) |
|---|---|---|---|
| Tamano en disco | 5.118,5 MB | 5.370,0 MB | 1.264,7 MB (4,05x menor) |
| Huella de memoria pico | ~6,0 GB VRAM | ~4,0 GB RAM unificada | 2,59 GB RAM/VRAM |
| Precision del encoder visual | 16-bit (BF16) | 8-bit | ~1,0 bit/peso (E8, 171 capas) |
| Similitud coseno E8 del vision | 1,0000 (base) | ~0,9990 | 0,8551 |
| Precision del decodificador | 16-bit (BF16) | 8-bit | INT4 (192 capas) |
| Cota de error formal | Solo empirica | Solo empirica | 0,0765 de deriva maxima (Lean 4) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 2,59 GB declarados por el autor para inferencia con el bundle comprimido.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM; el autor no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: si, segun las cifras del autor, en tarjetas con 4 GB o mas de VRAM; tambien en Apple Silicon con memoria unificada.
- CPU: soporte declarado para AVX2 (x86) y NEON (ARM), lo que permite inferencia sin GPU.
- Opciones de despliegue: transformers con el wrapper VCoreModelForVision2Seq, runtime nativo vcore-run/vcore-serve (C++17, CUDA) y servidor compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-docling-v2-2b-V-CORE-L1 | 1,14B efectivos (2,68B base) | No disponible | VLM documental cuantizado (E8 + INT4) | Apache 2.0 | Hugging Face, 114 descargas |
| ibm-granite/granite-docling-v2-2b | 2,68B | No disponible | VLM documental original en BF16 | Apache 2.0 | Hugging Face (oficial IBM) |
| Variante comunitaria MLX 8-bit del mismo modelo | 2,68B | No disponible | Cuantizacion 8-bit para Apple Silicon | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye otros VLMs documentales con los que contrastar parametros y rendimiento. No se dispone de datos de benchmarks comparativos entre estas variantes.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara cobertura multilingue.
- La certificacion Lean 4, el pasaporte criptografico y las etiquetas "sub-1-bit" y "E8 lattice" son afirmaciones del autor sin verificacion independiente.
- La similitud coseno del encoder visual cae a 0,8551 respecto al original, lo que puede degradar la precision en documentos complejos (tablas densas, formulas, layouts poco habituales).
- No se han publicado benchmarks estandar, por lo que no hay evidencia objetiva de la calidad de la conversion Docling frente al modelo de IBM.
- Riesgo de alucinacion inherente a los VLMs en OCR: puede inventar texto o estructura en paginas de baja calidad o con ruido.
- El codigo de ejemplo de la model card contiene un error de sintaxis (`images=`) y la ruta de snapshot_download apunta a un autor distinto (MarkovEfim), lo que sugiere poca madurez del paquete.
- Requiere confiar en codigo remoto (trust_remote_code=True) y en un paquete propio (vcore_l1) para cargar el modelo.
- Licencia Apache 2.0 permite uso comercial, pero la cadena de responsabilidad sobre la cuantizacion recae en el autor comunitario, no en IBM.
- El repositorio ocupa 18,7 GB pese a que los pesos publicados suman ~1,3 GB, lo que puede complicar la descarga y el almacenamiento.
- No se documenta la longitud de contexto, dato critico para decidir su uso en documentos de muchas paginas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UniversalMetricMismatch/granite-docling-v2-2b-V-CORE-L1
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Repositorio del pipeline V-CORE: https://github.com/fomamarkov-creator/vcore-l1-certified
- Pruebas formales en Lean 4: https://github.com/fomamarkov-creator/l1-projection-complexity-lean4
