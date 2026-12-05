# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix es una versión cuantizada del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, adaptada específicamente para su ejecución sobre las NPU Tensix de Tenstorrent. La publica Xylolabs, que aplica su propia técnica de cuantización en coma flotante por bloques (block floating point, BFP) para reducir el peso del modelo y hacerlo compatible con el hardware de aceleración de Tenstorrent mediante las pilas tt-metal, ttnn y tt-forge.

El modelo resuelve un problema muy concreto: ejecutar un LLM de 7.000 millones de parámetros en aceleradores Tensix con un coste de memoria notablemente menor que el del modelo en bf16, manteniendo una divergencia controlada respecto al original. Se ofrece en dos variantes, BFP4 (MLP en bfloat4_b, atención en bfloat8_b) y BFP8 (atención y MLP en bfloat8_b), con tamaños empaquetados de 6,262 GB y 9,114 GB respectivamente.

Es relevante ahora porque el ecosistema de Tenstorrent está madurando (tt-metal v0.81.1, plugin PJRT, tt-forge) y este repositorio proporciona pesos listos para usar, scripts de empaquetado y verificación, y métricas de divergencia KL frente a bf16, lo que facilita evaluar la viabilidad de desplegar Qwen2.5 en hardware no convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado en block floating point (BFP) para Tensix |
| Parametros totales | 7.000 millones (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | en (segun la model card; el modelo base Qwen2.5 es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con indexado (model.safetensors.index.json), carpetas bfp4/ y bfp8/ |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del transformer decoder-only Qwen2.5-7B-Instruct, que conserva la arquitectura original (atención con RoPE, capas MLP, normalización) pero sustituye determinadas matrices por representaciones en coma flotante por bloques. En la variante BFP4, las capas MLP usan bfloat4_b y la atención bfloat8_b, dejando el resto en bf16; en BFP8, tanto atención como MLP usan bfloat8_b. La cuantizacion se realiza con la herramienta tensix-bfp-gptq de Xylolabs, que empaqueta los pesos para las NPU Tensix.

No se detalla en la informacion disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), aunque la model card cita el informe técnico de Qwen2 y el blog de Qwen2.5. La innovación técnica destacable es el uso de block floating point (bfloat4_b y bfloat8_b) junto con scripts de empaquetado (pack_tensix.py) y verificación (verify_grid.py) que permiten comprobar la equivalencia numérica tras el empaquetado. La model card reporta divergencia KL media frente a bf16 de 0,0470 para BFP4 y 0,00158 para BFP8, calculada sobre 16.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano).

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones (modelo Instruct).
- Generación de código y matemáticas (capacidades del modelo base, no verificadas en esta cuantización).
- Soporte de plantilla de chat mediante apply_chat_template del tokenizer.
- Ejecución en NPU Tensix mediante ttnn (as_tensor con bfloat4_b/bfloat8_b) y tt-forge con torch.compile backend "tt".
- Compatibilidad con transformers para inferencia en bf16 sobre GPU/CPU (carga con dtype bfloat16).
- Capacidades multilingües del modelo base no garantizadas: la model card declara únicamente en.
- No se documenta tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar Qwen2.5-7B-Instruct en NPU Tensix con la variante BFP4 (6,262 GB) para liberar memoria DRAM y permitir mayor paralelismo o lotes más grandes en el acelerador.
- Evaluación de cuantización BFP: usar las métricas KL y los scripts verify_grid.py para validar que el empaquetado round-trip reproduce los valores esperados antes de llevar el modelo a producción.
- Inferencia de bajo consumo en entornos con aceleradores Tenstorrent: sustituir GPUs convencionales por NPU Tensix en servidores de generación de texto donde el consumo energético o la disponibilidad de GPU sea limitante.
- Prototipado de asistentes conversacionales: aprovechar la plantilla de chat y el formato Instruct para construir chatbots multi-turno en inglés sobre tt-forge con torch.compile.
- Investigación en cuantización: comparar BFP4 frente a BFP8 en términos de divergencia KL (0,0470 vs 0,00158) y tamaño (6,262 GB vs 9,114 GB) para estudiar el compromiso precisión/memoria.
- Integración en pipelines de CI con transformers: cargar la carpeta bfp4/ o bfp8/ con AutoModelForCausalLM en bf16 para pruebas de regresión del modelo base antes de desplegarlo en Tensix.
- Docencia y experimentación con hardware alternativo: usar el repositorio como ejemplo práctico de empaquetado de pesos y ejecución de LLM en aceleradores no GPU.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 6,262 | 9,114 |
| Divergencia KL media vs BF16 | 0,0470 | 0,00158 |
| Posiciones evaluadas (KL) | 16.104 (WikiText-2 test + Wikipedia coreano) | 16.104 (WikiText-2 test + Wikipedia coreano) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparación completa con rivales, pero su contenido no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM/DRAM estimada: 6,262 GB para BFP4 y 9,114 GB para BFP8 (tamaños empaquetados); en inferencia en bf16 con transformers se requiere espacio adicional para activaciones y caché KV.
- Hardware objetivo: NPU Tensix de Tenstorrent, con tt-metal v0.81.1 y la opción --use_hf_rope para tt-transformers.
- GPUs: no se especifican GPU recomendadas en la informacion disponible; el modelo puede cargarse en bf16 con device_map="auto" en cualquier GPU con memoria suficiente para 7B en bf16 (aproximadamente 14 GB o más).
- Consumer GPU: la variante BFP4 (6,262 GB) es compatible en términos de peso con GPUs de 8 GB o más si se carga empaquetada, aunque la ejecución nativa BFP requiere Tensix; en bf16 cabría en GPUs de 16 GB o más.
- Opciones de despliegue: ttnn (as_tensor con bfloat4_b/bfloat8_b), tt-forge con torch.compile backend "tt" y plugin pjrt-plugin-tt==1.4.0, y transformers con AutoModelForCausalLM en bf16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix | 7B | no disponible | BFP4 / BFP8 | Apache 2.0 | Hugging Face, 190 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7B | no disponible en esta ficha | bf16 original | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-7B (GPTQ/AWQ/GGUF) | 7B | no disponible | 4/8 bits | segun autor | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks de tareas) en la informacion proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,0470 frente a bf16, notablemente superior a la de BFP8 (0,00158); puede degradar la calidad en tareas sensibles a la precisión.
- La model card declara únicamente el idioma inglés; el multilingüismo del modelo base no está garantizado en esta versión.
- Riesgo de alucinación inherente al modelo base Qwen2.5-7B-Instruct, no evaluado en esta cuantización.
- Requiere hardware Tenstorrent Tensix y versiones específicas de software (tt-metal v0.81.1, pjrt-plugin-tt 1.4.0, --use_hf_rope); no es un reemplazo directo en GPUs convencionales sin cargar en bf16.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base y los avisos de NOTICE.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la informacion disponible.
- El repositorio es reciente (creado en noviembre de 2026) y con pocas descargas (190), por lo que la validación comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
