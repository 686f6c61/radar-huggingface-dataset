# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen2.5-7B de Alibaba Qwen, adaptada especificamente para su ejecucion sobre las NPU Tensix de Tenstorrent. El trabajo lo firma Xylolabs, que publica los pesos empaquetados en formato block floating point (BFP) junto con las herramientas de empaquetado y verificacion necesarias para cargarlos en hardware Tenstorrent mediante tt-metal y ttnn. No se trata de un modelo nuevo ni de un fine-tuning: es el mismo checkpoint base de 7.615.616.512 parametros, con parte de sus pesos cuantizados a bfloat4_b y bfloat8_b.

El problema que resuelve es la brecha entre los formatos de cuantizacion habituales (GPTQ, AWQ, GGUF) y el formato nativo de las NPU Tensix, que trabajan con tiles y block floating point. El repositorio ofrece dos variantes: BFP4, que cuantiza las capas MLP a bfloat4_b y la atencion a bfloat8_b manteniendo el resto en bf16, con un tamano empaquetado de 6,262 GB y una divergencia media KL respecto a BF16 de 0,05152; y BFP8, que cuantiza atencion y MLP a bfloat8_b, ocupa 9,114 GB y reduce la KL media a 0,00133.

La relevancia es acotada pero clara: para equipos que despliegan sobre aceleradores Tenstorrent (Wormhole, Grayskull o Blackhole) este repositorio evita tener que reconvertir el modelo desde cero. La licencia Apache 2.0 heredada del modelo base facilita el uso comercial. Eso si, el modelo es el checkpoint preentrenado, no la variante instruct, por lo que solo continua texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos cuantizados a block floating point para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B soporta 131.072 tokens, pero la model card no lo confirma para esta cuantizacion) |
| Tipos de cuantizacion | BFP4: MLP en bfloat4_b, atencion en bfloat8_b, resto bf16; BFP8: atencion y MLP en bfloat8_b, resto bf16 |
| Idiomas soportados | en (segun la model card); la evaluacion KL incluye texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para tt-metal/ttnn), con ficheros auxiliares quant4.json, model.safetensors.index.json, pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B: un transformer decoder-only denso con atencion causal, RMSNorm, RoPE y sesgos en las proyecciones QKV, tal como se describe en el informe tecnico Qwen2 (arXiv:2407.10671). No hay entrenamiento adicional ni RLHF/DPO en este repositorio: los pesos son una cuantizacion post-entrenamiento del checkpoint base, y la model card lo indica explicitamente al senalar que el tokenizer conserva la plantilla de chat pero el modelo no esta ajustado a instrucciones.

La innovacion tecnica esta en el empaquetado. Los pesos de las capas seleccionadas se almacenan en block floating point, el formato nativo de los tiles de las NPU Tensix, con un bloque de exponente compartido y mantisa reducida (4 u 8 bits). El repositorio incluye el script pack_tensix.py para empaquetar matrices y verify_grid.py para comprobar la integridad del empaquetado, con la opcion --device para hacer un round-trip contra el hardware. La ejecucion sobre Tensix requiere tt-metal v0.81.1 y el flag --use_hf_rope en tt-transformers. La calibracion de la cuantizacion se evalua con la divergencia KL sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Capacidades

- Generacion de texto por continuacion (modelo preentrenado, no instruct): completa prompts, no sigue instrucciones de forma fiable.
- Razonamiento y conocimiento general heredados de Qwen2.5-7B en su version base.
- Generacion de codigo y matematicas a nivel del checkpoint base, sin garantia de formato conversacional.
- Capacidades multilingues del modelo base, aunque la model card declara solo ingles y la evaluacion KL cubre ingles y coreano.
- No soporta tool calling ni function calling de forma nativa, al no ser una variante instruct.
- No soporta agentes ni razonamiento multi-paso guiado, por la misma razon.
- No dispone de modo thinking, vision ni audio.
- Capacidad operativa clave: carga y ejecucion sobre NPU Tenstorrent Tensix mediante ttnn, con verificacion de empaquetado incluida.

## Casos de uso

- Investigacion en cuantizacion sobre aceleradores: el repositorio permite comparar BFP4 y BFP8 contra BF16 midiendo la KL publicada (0,05152 frente a 0,00133) y validar el impacto en tareas propias.
- Despliegue en hardware Tenstorrent: equipos con Wormhole o Blackhole pueden cargar los pesos empaquetados en DRAM de la NPU y ejecutar inferencia sin reconvertir el modelo, usando tt-metal v0.81.1.
- Generacion de texto por continuacion en ingles: completar parrafos, documentacion tecnica o articulos a partir de un prefijo, que es el uso para el que esta preparado el checkpoint preentrenado.
- Benchmarking de infraestructura: sirve como carga de trabajo de referencia para medir throughput y latencia de las NPU Tensix frente a GPU, con dos niveles de precision para aislar el coste de la cuantizacion.
- Prototipado de pipelines de bajo consumo: al reducir el peso empaquetado a 6,262 GB en BFP4, encaja en entornos con memoria limitada por acelerador.
- Base para fine-tuning posterior: al ser Apache 2.0 y mantener la estructura Qwen2.5, puede servir de punto de partida para ajuste supervisado una vez desplegado en Tensix o reconvertido a otros formatos.
- Validacion de tooling de empaquetado: los scripts pack_tensix.py y verify_grid.py permiten a otros equipos replicar el flujo con modelos propios de la familia Qwen2.5.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). El unico dato de calidad es la divergencia KL respecto a BF16 sobre 8.184 posiciones de texto en ingles y coreano:

| Variante | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| BFP4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 6,262 | 0,05152 |
| BFP8 | Atencion y MLP bfloat8_b; resto bf16 | 9,114 | 0,00133 |

No se han publicado resultados de benchmarks en la informacion disponible. El resto de comparaciones se remite a BENCHMARKS.md del repositorio, cuyo contenido no se incluye en la informacion proporcionada.

## Requisitos de hardware

- VRAM equivalente: el peso empaquetado ocupa 6,262 GB en BFP4 y 9,114 GB en BFP8, mas el estado de activaciones y cache KV en bf16, por lo que la memoria total necesaria supera esas cifras.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole o Grayskull segun el soporte de tt-metal v0.81.1). No esta pensado para GPU convencional.
- GPU consumer: no es el destino del repositorio; cargarlo en GPU requeriria reconvertir los pesos BFP a un formato estandar, lo que anula la ventaja del empaquetado.
- Despliegue: ttnn y tt-metal v0.81.1 con tt-transformers y el flag --use_hf_rope; para inspeccion en CPU/GPU, transformers con dtype="bfloat16" y device_map="auto".
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Tenstorrent-Tensix-BFP4 | 7,6 B | no disponible | BFP4 / BFP8 (block floating point) | Apache 2.0 | NPU Tenstorrent Tensix |
| Qwen/Qwen2.5-7B (base) | 7,6 B | 131.072 tokens | bf16 / fp16 original | Apache 2.0 | GPU / CPU |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 131.072 tokens | bf16 / fp16 original | Apache 2.0 | GPU / CPU |
| Cuantizaciones GPTQ o AWQ de Qwen2.5-7B | 7,6 B | 131.072 tokens | 4 u 8 bits por grupo | Apache 2.0 (heredada) | GPU |

La diferencia frente a las alternativas no esta en capacidad sino en formato: este repositorio es el unico de la comparativa orientado a block floating point sobre Tensix, mientras que GPTQ y AWQ apuntan a GPU y el checkpoint original sirve de referencia de calidad.

## Limitaciones y advertencias

- Modelo preentrenado, no instruct: no sigue instrucciones ni mantiene conversaciones de forma fiable; la plantilla de chat del tokenizer no implica capacidad conversacional.
- La cuantizacion BFP4 introduce una divergencia KL de 0,05152 frente a BF16, notablemente superior a la de BFP8 (0,00133); para tareas sensibles a la precision conviene usar BFP8.
- La evaluacion de calidad se limita a 8.184 posiciones de ingles y coreano; no hay datos sobre otros idiomas ni sobre tareas de razonamiento o codigo.
- La model card declara solo ingles como idioma soportado, aunque el modelo base es multilingue.
- Riesgo de alucinacion inherente al checkpoint base, sin mitigaciones adicionales.
- Dependencia fuerte del ecosistema Tenstorrent: requiere tt-metal v0.81.1 y --use_hf_rope; cambios de version pueden romper la compatibilidad.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene revisar el fichero NOTICE por los cambios introducidos por Xylolabs.
- El repositorio tiene 189 descargas y 0 likes, por lo que la validacion comunitaria es practicamente nula.
- No hay informacion publica sobre latencia, throughput ni comportamiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Codigo de empaquetado (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Qwen2: https://arxiv.org/abs/2407.10671
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
