# tensorwire/Inkling-2-Mini-nvfp4

## Resumen

Inkling-2-Mini-nvfp4 es una redistribucion del modelo multimodal thinkingmachines/Inkling-2-Mini empaquetada por tensorwire en el formato de ficheros del motor de inferencia Tensorwire. El modelo original, creado por Thinking Machines, procesa imagen y texto de entrada para generar texto (pipeline image-text-to-text) e incorpora una torre de vision, 24 capas y codigos de expertos cuantizados en NVFP4 y MXFP8, lo que sugiere una arquitectura de mezcla de expertos (MoE).

El paquete mantiene intactos los codigos y escalas de cuantizacion del autor original (4 bits NVFP4 en 20 capas y 8 bits MXFP8 en 4 capas), copiados byte a byte, y reorganiza el resto de tensores en un fichero por capa mas ficheros de esqueleto y de vision. El conjunto completo ocupa 20,41 GB en safetensors.

Su relevancia es acotada: no es una version nueva del modelo sino un contenedor especifico para el motor Tensorwire. No puede cargarse con transformers ni vLLM, y el modelo borrador del autor (mtp.safetensors) no se incluye, por lo que no hay decodificacion especulativa en este paquete. Los resultados de benchmarks publicados por el autor corresponden a los pesos originales, no a esta redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con expertos cuantizados (MoE segun la tag inkling2_loop y las menciones a expertos; detalle de atencion no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, 20 capas de expertos), MXFP8 (8 bits, 4 capas de expertos), BF16 y FP32 en el resto de tensores |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con politica de uso aceptable adicional del autor original) |
| Formato de pesos | safetensors con layout propio del motor Tensorwire (24 ficheros L00000.safetensors a L00023.safetensors, skeleton.safetensors, vision.safetensors); no es GGUF |

## Arquitectura y entrenamiento

El modelo base declarado es thinkingmachines/Inkling-2-Mini en la revision ed40e7da625f594fc9c4990f5f66be24873c22d7. De la estructura se conoce que tiene 24 capas, una torre de vision (fichero vision.safetensors), una matriz de embedding y una cabeza de salida (lm_head.weight, renombrada desde model.llm.unembed.weight por tensorwire), ademas de codigos y escalas de expertos en 20 capas con NVFP4 y 4 capas con MXFP8. Los tensores no pertenecientes a expertos se conservan en BF16 almacenado como bytes crudos (U8), mientras que embedding, normas y torre de vision estan en F32 o BF16.

El reparto de almacenamiento del paquete es: 96 tensores de codigos y escalas de expertos (15,67 GB), 201 tensores BF16 en bytes crudos (2,23 GB), 802 tensores F32 (1,28 GB) y 145 tensores BF16 (0,98 GB). Tensorwire no reentreno ni recuantizo: copio los codigos de expertos byte a byte y amplio de BF16 a F32 algunos tensores. No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO.

## Capacidades

- Generacion de texto a partir de entrada de imagen y texto (pipeline image-text-to-text).
- Razonamiento conversacional multi-turno, segun las tags conversational e inkling-2.
- Procesamiento de imagenes mediante torre de vision dedicada.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo de razonamiento con etiquetas think, audio, decodificacion especulativa): no disponibles; el modelo borrador mtp.safetensors del autor no esta incluido en este paquete.

## Casos de uso

- Analisis de documentos con imagenes (facturas, formularios, capturas): el modelo acepta pares imagen-texto, por lo que puede extraer campos estructurados de capturas en un flujo conversacional.
- Preguntas y respuestas sobre capturas de pantalla en soporte tecnico: la torre de vision permite interpretar la pantalla del usuario junto con la descripcion textual del problema.
- Clasificacion y descripcion automatica de imagenes en pipelines internos: la tarea image-text-to-text cubre etiquetado y descripciones en castellano y otros idiomas si el modelo base los soporta (no confirmado).
- Asistencia multimodal en entornos aislados: al ser un paquete de 20,41 GB en safetensors con cuantizacion de 4 y 8 bits en expertos, puede desplegarse en infraestructura propia con el motor Tensorwire sin depender de servicios externos.
- Prototipado de agentes visuales conversacionales: la combinacion de vision y dialogo permite construir asistentes que alternan turnos de texto e imagenes.
- Integracion en plataformas que ya operen el motor Tensorwire: el layout de un fichero por capa simplifica la carga selectiva de capas y la gestion de memoria en inferencia.

La viabilidad real de cada caso depende de disponer del motor Tensorwire, ya que transformers y vLLM no cargan este layout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones del autor original corresponden a los pesos originales con el software del autor, no a esta redistribucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de almacenamiento, el paquete completo ocupa 20,41 GB; a partir de ese dato, la carga en memoria requiere al menos esa cifra mas las activaciones, pero no se confirma el consumo real.
- GPU recomendadas: no disponible. Las cuantizaciones NVFP4 y MXFP8 implican hardware con soporte nativo para dichos formatos, pero esta informacion no consta en la ficha.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: unicamente el motor Tensorwire. No es compatible con llama.cpp (formato GGUF), transformers ni vLLM; para esos programas debe usarse el repositorio original thinkingmachines/Inkling-2-Mini.
- Latencia y throughput estimados: no disponibles. El paquete no incluye el modelo borrador del autor, por lo que no dispone de decodificacion especulativa y la latencia puede ser mayor que en el original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensorwire/Inkling-2-Mini-nvfp4 | no disponible | no disponible | Benchmarks no disponibles para esta redistribucion | Apache-2.0 | Hugging Face, requiere motor Tensorwire |
| thinkingmachines/Inkling-2-Mini (original) | no disponible | no disponible | Puntuaciones del autor publicadas en la model card original | Apache-2.0 | Hugging Face, compatible con transformers y vLLM |
| Otras alternativas multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

Unico modelo comparable identificable en la informacion proporcionada: el original, del que este paquete difiere por el layout de ficheros, la ausencia del modelo borrador mtp y la ausencia de processor_config.json, hf_quant_config.json y tiktoken/tokenizer.model.

## Limitaciones y advertencias

- Compatibilidad: los ficheros solo funcionan con el motor Tensorwire; transformers y vLLM no pueden cargarlos como modelo.
- Ficheros ausentes respecto al original: mtp.safetensors (modelo borrador para decodificacion especulativa), processor_config.json, hf_quant_config.json y tiktoken/tokenizer.model.
- Resultados: los benchmarks de la model card original no son validos para estos pesos.
- Diferencias de respuesta: si el motor Tensorwire usa una cache en un formato numerico menor, las respuestas pueden diferir del modelo original.
- Licencia y politica de uso: Apache-2.0, pero se aplica tambien la Model Acceptable Use Policy de Thinking Machines, incluida como USE_POLICY.txt en el paquete.
- Verificacion: el paquete incluye MANIFEST.md5 para comprobar la integridad de los ficheros; conviene ejecutarlo tras la descarga.
- Sesgos, riesgo de alucinacion y limitaciones de idioma o contexto: no disponibles en la informacion proporcionada; la model card original contiene los avisos aplicables.
- Trazabilidad: la redistribucion es trabajo de Tensorwire y no ha sido revisada por Thinking Machines.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tensorwire/Inkling-2-Mini-nvfp4
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Politica de uso aceptable del autor: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
