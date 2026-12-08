# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4-Experts

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4-Experts es una cuantizacion del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs y orientada especificamente a la inferencia sobre aceleradores NPU de Tenstorrent (arquitectura Tensix). No se trata de un modelo nuevo, sino de una distribucion de pesos reempaquetados en formatos de coma flotante por bloques (block floating point) propios del hardware Tensix, concretamente bfloat4_b para los expertos enrutados y bfloat8_b para atencion, Mamba-2 y el experto compartido.

El modelo base es un Mixture of Experts (MoE) de 31.577.940.288 parametros totales con aproximadamente 3.000 millones de parametros activos por token (la nomenclatura A3B), lo que lo situa en la categoria de modelos "lightning" de NVIDIA: alta capacidad total con coste de computo por token reducido. La cuantizacion resultante ocupa 19,533 GB empaquetada frente a los 63,2 GB del repositorio completo, con una divergencia media de KL de 0,0328 respecto al BF16 original medida sobre 8.188 posiciones de texto en ingles y coreano.

La relevancia de esta ficha es doble: por un lado documenta una via concreta para ejecutar un MoE de 30B en hardware no-GPU (Tenstorrent); por otro, sirve de referencia sobre el estado del ecosistema de cuantizacion especifica por acelerador, que empieza a fragmentarse en formatos propietarios (ttnn, tt-metal) mas alla de GGUF y AWQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion y capas Mamba-2 (implementacion NemotronHForCausalLM), Mixture of Experts |
| Parametros totales | 31.577.940.288 (31,58 B) |
| Parametros activos | ~3 B por token (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en expertos enrutados; BFP8 (bfloat8_b) en atencion, Mamba-2 in/out y experto compartido; resto bf16/float32 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors con metadatos de cuantizacion (quant4.json, model.safetensors.index.json); empaquetado adicional a ttnn para Tensix |
| Tamano empaquetado | 19,533 GB (carpeta bfp4/) |
| Divergencia KL vs BF16 | 0,0328 (media, 8.188 posiciones en ingles y coreano) |
| Libreria | transformers 5.23.0 |
| Hardware objetivo | Tenstorrent Tensix NPU (tt-metal, ttnn, tt-forge) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas de atencion con capas de espacio de estados Mamba-2, bajo la implementacion NemotronHForCausalLM de Transformers. Sobre ese backbone se superpone un esquema Mixture of Experts con expertos enrutados y un experto compartido, de modo que solo una fraccion de los 31,58 B de parametros se activa por token (aproximadamente 3 B). Esta combinacion busca reducir el coste de atencion en contextos largos manteniendo la capacidad expresiva de un modelo denso de mayor tamano.

No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. La aportacion tecnica de esta publicacion concreta es la cuantizacion: Xylolabs aplica su herramienta tensix-bfp-gptq (v0.1.0) para convertir los pesos a formatos block floating point nativos de Tensix, con verificacion de round-trip mediante verify_grid.py y pack_tensix.py. Se excluyen los tensores MTP opcionales y se fija num_nextn_predict_layers a cero, lo que elimina la decodificacion especulativa multi-token que pudiera traer el modelo original.

## Capacidades

- Generacion de texto en seis idiomas (ingles, espanol, frances, aleman, italiano y japones).
- Razonamiento y respuesta conversacional multi-turno mediante plantilla de chat (apply_chat_template).
- Capacidad de codigo y matematicas heredada del modelo base Nemotron, si bien no se documentan resultados especificos en esta ficha.
- Ejecucion eficiente en NPU Tenstorrent gracias a los formatos bfloat4_b y bfloat8_b.
- Compatibilidad con el ecosistema Transformers 5.23.0 para prototipado en CPU/GPU antes del despliegue en Tensix.
- No se documenta soporte explicito de tool calling, function calling, agentes o vision en la informacion disponible.
- No se documenta modo thinking ni etiquetas think en esta publicacion.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el formato BFP4/BFP8 permite servir el modelo en NPUs Tensix sin GPU, reduciendo el consumo energetico en centros de datos con esta plataforma.
- Prototipado y validacion en Transformers: cargar la carpeta bfp4/ con AutoModelForCausalLM permite evaluar la calidad de la cuantizacion antes de empaquetar a ttnn.
- Generacion de texto multilingue en produccion: cobertura de seis idiomas europeos y japones para asistentes y resumenes.
- Chatbot de atencion al cliente: el esquema MoE con ~3 B activos reduce el coste por token frente a un denso de 30 B, adecuado para volumen alto de conversaciones.
- Investigacion en cuantizacion: la metrica de KL (0,0328) y los scripts de verificacion sirven como referencia reproducible para estudiar el impacto de BFP4 en expertos.
- Pipelines de generacion por lotes en entornos con restricciones de memoria: los 19,5 GB empaquetados caben en aceleradores con DRAM limitada frente a los 63,2 GB del BF16.
- Evaluacion comparativa de hardware: util para benchmarks de throughput y latencia entre Tensix y GPU sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato cuantitativo publicado es la divergencia KL respecto al BF16:

| Metrica | Valor |
|---|---|
| KL media vs BF16 | 0,0328 |
| Posiciones evaluadas | 8.188 |
| Corpus de evaluacion | WikiText-2 test (ingles) y Wikipedia en coreano |
| Tamano empaquetado | 19,533 GB |

## Requisitos de hardware

- VRAM/DRAM estimada: 19,5 GB para los pesos empaquetados en bfp4/; en carga BF16 completa, el modelo base ronda los 63 GB.
- Hardware objetivo principal: NPU Tenstorrent Tensix (tt-metal, ttnn, tt-forge).
- GPU: no se especifican modelos recomendados; la carga en Transformers con dtype bfloat16 y device_map="auto" requiere al menos ~63 GB de memoria agregada, por lo que encaja en A100 80GB, H100 o configuraciones multi-GPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; la version cuantizada empaquetada (19,5 GB) podria caber en 24 GB solo tras conversion a un formato compatible con GPU, no documentada aqui.
- Opciones de despliegue: transformers 5.23.0 (NemotronHForCausalLM) para validacion; ttnn/tt-metal para ejecucion en Tensix mediante pack_tensix.py y verify_grid.py.
- vLLM, llama.cpp, Ollama y TGI: no documentados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato/hardware |
|---|---|---|---|---|---|
| Este modelo (Xylolabs BFP4) | 31,58 B | ~3 B | no disponible | OpenMDW-1.1 | safetensors BFP4/BFP8, Tensix |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,58 B | ~3 B | no disponible | OpenMDW-1.1 | BF16, GPU/CPU |
| Alternativas MoE de ~30B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada; la referencia natural es el propio modelo base en BF16, del que esta publicacion es una cuantizacion con KL de 0,0328.

## Limitaciones y advertencias

- La cuantizacion BFP4 en expertos introduce perdida de calidad medible (KL 0,0328); no es equivalente al BF16 para tareas sensibles a precision.
- La evaluacion de la divergencia KL se limita a ingles y coreano, pese a que el modelo declara seis idiomas; el comportamiento en espanol, frances, aleman, italiano y japones no esta verificado en esta publicacion.
- Se excluyen los tensores MTP y se fija num_nextn_predict_layers a cero: no hay decodificacion especulativa multi-token disponible.
- El formato esta pensado para Tensix; fuera de ese hardware requiere conversion y no se garantiza paridad de rendimiento.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Licencia OpenMDW-1.1: es necesario revisar sus terminos para uso comercial y redistribucion; los scripts pack_tensix.py y verify_grid.py tienen licencia Apache 2.0 independiente.
- Contexto maximo no documentado: planificar despliegues con margen y validar la longitud real soportada.
- Modelo con pocas descargas (149) y sin likes en el momento de la ficha: ecosistema de validacion limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4-Experts/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
