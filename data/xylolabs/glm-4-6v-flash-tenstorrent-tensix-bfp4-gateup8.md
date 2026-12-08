# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8 es una cuantizacion del modelo multimodal zai-org/GLM-4.6V-Flash, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent mediante el stack tt-metal y TT-NN. No es un modelo nuevo: es un artefacto de despliegue que empaqueta los pesos originales en formatos de coma flotante por bloques (block floating point, BFP) propios del hardware Tensix, de modo que el modelo pueda ejecutarse en aceleradores Tenstorrent con un coste de memoria reducido.

El modelo base GLM-4.6V-Flash pertenece a la familia GLM-4.5V / GLM-4.1V-Thinking de Zhipu AI (V Team), orientada al razonamiento multimodal con aprendizaje por refuerzo escalable. Es un transformer de vision-lenguaje con aproximadamente 10.290 millones de parametros totales (segun los safetensors publicados), capaz de procesar imagenes y texto para tareas de image-text-to-text.

La relevancia de este artefacto es de infraestructura: demuestra un pipeline de cuantizacion (tensix-bfp-gptq) que reduce el modelo a unos 9,3 GB empaquetados en BFP4/BFP8 manteniendo una divergencia KL media de 0,023789 frente a BF16, lo que lo hace viable en hardware Tenstorrent con DRAM limitada. Es un caso practico de portabilidad de modelos abiertos a aceleradores no-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (familia GLM-4.5V/GLM-4.1V-Thinking) |
| Parametros totales | 10.292.777.472 (10,29 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP down; BFP8 (bfloat8_b) en MLP gate y up; resto en bf16 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (layouts BFP para TT-NN), empaquetado en carpeta `bfp4/` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia GLM-4.5V, disenado para razonamiento multimodal con aprendizaje por refuerzo escalable (segun el paper arXiv:2507.01006 citado en la model card). La arquitectura combina un codificador visual con un modelo de lenguaje; la model card no detalla el numero de capas, dimensiones ocultas ni la composicion exacta del dataset de entrenamiento.

La contribucion tecnica de este artefacto es la cuantizacion por bloques para Tensix. Se aplica un esquema mixto: las matrices de atencion (`self_attn`) y la proyeccion `mlp.down_proj` se cuantizan a bfloat4_b, mientras que `mlp.gate_proj` y `mlp.up_proj` se mantienen en bfloat8_b (de ahi el sufijo GateUp8), y el resto de tensores permanece en bf16. La model card reporta una divergencia KL media de 0,023789 frente a BF16, calculada sobre 16.248 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat. El pipeline incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar matrices y verificar el round-trip en dispositivo, ademas de una permutacion especifica de las cabezas q/k (128 filas por cabeza) requerida por el layout de TT-NN.

## Capacidades

- Generacion de texto e inferencia image-text-to-text (pipeline declarado: image-text-to-text).
- Procesamiento de imagenes combinadas con instrucciones textuales.
- Razonamiento multimodal heredado del modelo base GLM-4.6V-Flash.
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos.
- Ejecucion en hardware Tenstorrent Tensix mediante TT-NN (bfloat4_b/bfloat8_b).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni modo thinking explicito para esta variante.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: usar la carpeta `bfp4/` con TT-NN para ejecutar el modelo en NPU Tensix con DRAM reducida, aprovechando el empaquetado BFP para minimizar el footprint (9,3 GB empaquetados frente a los ~20,6 GB del repo completo).
- Inferencia multimodal en entornos con restricciones de memoria: el esquema mixto BFP4/BFP8 reduce el coste de las matrices de atencion y MLP sin degradar gravemente la calidad (KL 0,0238), adecuado para servidores con presupuesto de VRAM/DRAM ajustado.
- Prototipado de pipelines vision-lenguaje: cargar el modelo con `AutoModelForImageTextToText` de transformers para experimentar con descripcion de imagenes y respuesta a preguntas visuales en chino e ingles.
- Validacion de cuantizacion: usar `pack_tensix.py` y `verify_grid.py` para verificar que los pesos empaquetados coinciden con los originales en el dispositivo, util en flujos de CI de compilacion de modelos.
- Investigacion en hardware abierto: comparar el rendimiento de BFP4/BFP8 en Tensix frente a GPU, sirviendo como referencia para estudiar el impacto de la cuantizacion por bloques en modelos multimodales.
- Integracion en pipelines de transformers existentes: al mantener compatibilidad con `transformers` y safetensors, permite evaluar el modelo en CPU/GPU antes de portarlo a Tensix.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede emplearse para extraer informacion de capturas, diagramas o documentos escaneados en ingles y chino.

## Benchmarks y rendimiento

La model card unicamente reporta la divergencia KL frente a BF16 para el formato BFP4:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | 9,317 | 0,023789 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: ~9,3 GB para los pesos empaquetados en BFP4; el repo completo ocupa 20,6 GB (incluye otras variantes/formato bf16).
- Hardware objetivo: NPU Tenstorrent Tensix (stack tt-metal, TT-NN, tt-forge). No es un artefacto pensado para GPU convencional.
- GPU consumer: no aplica como destino principal; el modelo puede cargarse en GPU via transformers en bf16 (requiere aproximadamente 20 GB de VRAM, por lo que cabria en RTX 4090 de 24 GB, pero sin las ventajas del empaquetado BFP).
- Opciones de despliegue: TT-NN / tt-metal para Tensix; transformers (`AutoModelForImageTextToText`) para carga y validacion en host.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Destino de hardware |
|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 (este) | 10,29 mil M | no disponible | MIT | Tenstorrent Tensix (BFP4/BFP8) |
| zai-org/GLM-4.6V-Flash (base) | 10,29 mil M | no disponible | MIT | GPU/CPU (bf16) |
| Otros modelos de la familia GLM-4.5V/GLM-4.1V-Thinking | no disponible | no disponible | no disponible | GPU/CPU |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de cuantizacion: no es un modelo nuevo; hereda sesgos y limitaciones del modelo base GLM-4.6V-Flash.
- Divergencia de cuantizacion: la KL media de 0,023789 implica una degradacion medible frente a BF16, que puede acumularse en generaciones largas o tareas de razonamiento complejo.
- Idiomas: solo se declaran chino e ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Hardware especifico: el empaquetado BFP esta pensado para Tensix; fuera de ese hardware se pierden las ventajas y hay que recurrir a los pesos originales.
- Permutacion de cabezas q/k: el layout de TT-NN requiere una reordenacion especifica de las 80 matrices q_proj/k_proj; una implementacion incorrecta produce resultados erroneos sin aviso.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplicable el riesgo habitual de los modelos generativos multimodales.
- Licencia MIT: permite uso comercial, pero conviene revisar el NOTICE y los terminos del modelo base (zai-org/GLM-4.6V-Flash).
- Documentacion escasa: la model card no detalla contexto maximo, composicion del dataset ni resultados de benchmarks estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia (arXiv): https://arxiv.org/abs/2507.01006
