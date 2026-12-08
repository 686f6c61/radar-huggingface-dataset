# Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tensix-BFP4 es una cuantizacion del modelo de lenguaje nvidia/Cosmos3-Nano, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent. El repositorio contiene unicamente la torre de texto del modelo base: se excluyen el generador, el codificador de vision, el VAE de video y el tokenizador de audio. Con 8.190.735.360 parametros, se distribuye en dos variantes de precision, BFP4 y BFP8, que emplean formatos de coma flotante por bloques (block floating point) propios del hardware Tensix.

El interes de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue: su valor esta en permitir ejecutar un modelo de ~8B en aceleradores Tenstorrent con perdida de calidad medida y documentada (KL media de 0,03028 frente a BF16 en la variante BFP4 y 0,00078 en BFP8). Esto lo hace relevante para equipos que evaluan alternativas a GPU en inferencia de texto en produccion.

La licencia es OpenMDW-1.1, heredada del modelo base. El repositorio ocupa 30,3 GB e incluye scripts de empaquetado y verificacion para tt-metal y tt-forge, con dependencia declarada de tt-metal v0.81.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (torre de texto del modelo base Cosmos3-Nano); no disponible el detalle de capas y dimensiones |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible en la model card; la evaluacion KL cubre texto en ingles y coreano |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors, con metadatos de cuantizacion en quant4.json y model.safetensors.index.json; empaquetado para ttnn (TILE_LAYOUT, DRAM_MEMORY_CONFIG) |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo desde cero: parte de nvidia/Cosmos3-Nano y aplica cuantizacion post-entrenamiento con el pipeline tensix-bfp-gptq de Xylolabs. La cuantizacion afecta a las matrices de atencion y MLP, que se almacenan en bfloat4_b o bfloat8_b, mientras el resto de pesos permanece en bf16. Los formatos bfloat4_b y bfloat8_b son bloques de coma flotante con exponente compartido por bloque, nativos de la arquitectura Tensix, lo que permite mapear directamente las matrices a ttnn sin conversion en tiempo de ejecucion.

La validacion de calidad se hace por divergencia KL sobre 16.272 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat. La variante BFP4 presenta una KL media de 0,03028 y ocupa 6,397 GB empaquetada; la BFP8 baja a 0,00078 de KL y 9,870 GB. El repositorio incluye pack_tensix.py y verify_grid.py para empaquetar y verificar la ida y vuelta de los valores cuantizados, con opcion de round-trip contra dispositivo. No se documentan en la informacion disponible los datos de entrenamiento originales del modelo base (numero de tokens, composicion, RLHF/DPO).

## Capacidades

- Generacion de texto autoregresiva con plantilla de chat (apply_chat_template) y decodificacion estandar.
- Razonamiento y respuesta a preguntas en formato conversacional, segun el ejemplo de la model card.
- Ejecucion en NPU Tenstorrent Tensix mediante ttnn, con configuraciones de precision por capa (precision_cfg y fidelity_cfg) para equilibrar velocidad y fidelidad.
- Compatibilidad con tt-transformers y tt-forge (backend "tt" de torch.compile sobre torch_xla).
- Capacidades multimodales del modelo base (vision, video, audio) no estan incluidas en este repositorio: solo se distribuye la torre de texto.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no documentadas; la evaluacion de calidad solo cubre ingles y coreano.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: despliegue de un modelo de ~8B en NPU Tensix usando la variante BFP4 (6,4 GB) cuando la VRAM o el presupuesto de memoria del acelerador son limitados, aceptando la KL de 0,03 frente a BF16.
- Sustitucion de GPU en entornos con restricciones de suministro: equipos que ya operan tarjetas Tenstorrent pueden servir generacion de texto sin depender de CUDA, usando tt-metal v0.81.1 y el demo simple_text_demo.
- Evaluacion comparativa de precisiones: el par BFP4/BFP8 del mismo repositorio permite medir el impacto real de la cuantizacion en una carga concreta antes de fijar la variante de produccion.
- Prototipado con transformers: la carga via AutoModelForCausalLM con dtype bfloat16 y device_map="auto" permite validar prompts y plantillas de chat en CPU/GPU antes de portar a Tensix.
- Generacion de texto en ingles y coreano: la validacion KL cubre ambos idiomas, por lo que es una opcion razonable para aplicaciones en esos mercados, con verificacion propia del resto de idiomas.
- Canal de chat interno o asistentes de bajo volumen: con 210 descargas y un unico mantenedor, encaja mejor en pilotos y entornos controlados que en servicios publicos de alta disponibilidad.
- Integracion en pipelines con torch.compile: el backend "tt" de tt-forge permite compilar el grafo completo y ejecutarlo sobre device TT, util para experimentos de compilacion y despliegue en XLA.

## Benchmarks y rendimiento

| Variante | Formato | Tamano empaquetado (GB) | KL media vs BF16 | Cobertura KL |
|---|---|---|---|---|
| text-bfp4 | Atencion y MLP bfloat4_b; resto bf16 | 6,397 | 0,03028 | 16.272 posiciones (WikiText-2 test, Wikipedia coreano), plano y chat |
| text-bfp8 | Atencion y MLP bfloat8_b; resto bf16 | 9,870 | 0,00078 | 16.272 posiciones (WikiText-2 test, Wikipedia coreano), plano y chat |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparacion completa, pero su contenido no se incluye en los datos proporcionados. Tampoco se documentan latencia ni throughput medidos.

## Requisitos de hardware

- VRAM/memoria: la variante BFP4 ocupa 6,397 GB empaquetada y la BFP8 9,870 GB; el repositorio completo son 30,3 GB, por lo que conviene descargar solo la carpeta necesaria con hf download --include.
- Hardware objetivo: NPU Tenstorrent Tensix, con ttnn y memoria DRAM del dispositivo; no se documentan requisitos de GPU para la ruta Tensix.
- Ruta alternativa: carga con transformers en bfloat16 y device_map="auto", lo que requiere memoria suficiente para el modelo en bf16 (no se especifica la cifra exacta; el repo empaquetado en BFP8 da una referencia del orden de magnitud).
- Cabe en GPU de consumo: no confirmado en la informacion disponible; la variante BFP4 de 6,4 GB es del orden de magnitud de una GPU de 8-12 GB, pero la ruta de ejecucion documentada es Tensix, no CUDA.
- Despliegue: tt-metal v0.81.1 con tt-transformers y la flag --use_hf_rope; tt-forge con pjrt-plugin-tt==1.4.0 y backend "tt" de torch.compile; transformers para la ruta estandar.
- Latencia y throughput: no disponibles. La model card invoca el demo de performance con batch-1, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-Tensix-BFP4 (este) | 8,19B | no disponible | BFP4/BFP8 para Tensix | OpenMDW-1.1 | Hugging Face, 210 descargas |
| nvidia/Cosmos3-Nano (base) | no disponible en la informacion | no disponible | bf16 original | OpenMDW-1.1 | Hugging Face |
| Cosmos3-Nano-Text-Tensix-BFP8 (mismo autor) | 8,19B | no disponible | BFP8 | OpenMDW-1.1 | Hugging Face (integrado en este repo) |

No se dispone de datos de benchmarks de tareas para comparar con alternativas de la misma categoria; la unica metrica publicada es la KL frente a BF16. Para comparaciones con otros modelos de ~8B (por ejemplo, familias Llama o Qwen) no hay informacion en los datos proporcionados.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos y el conocimiento del modelo base, y anade la perdida de calidad medida (KL 0,03028 en BFP4).
- Solo incluye la torre de texto; no hay vision, video ni audio, pese a que el modelo base sea multimodal.
- La evaluacion de calidad cubre unicamente ingles y coreano; el comportamiento en castellano u otros idiomas no esta verificado.
- No se documentan la longitud de contexto ni el soporte de tool calling o agentes; no conviene asumirlos en produccion sin pruebas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplican las cautelas habituales de un modelo de ~8B.
- Dependencia fuerte del ecosistema Tenstorrent: requiere tt-metal v0.81.1 y --use_hf_rope; la ruta tt-forge exige pjrt-plugin-tt==1.4.0 y un indice de paquetes especifico.
- Mantenimiento: 0 likes y 210 descargas, con un unico autor; el repositorio se reorganizo el 2026-11-27 y la tarjeta se recorto el 2026-11-28, lo que indica cambios recientes en la estructura.
- Licencia OpenMDW-1.1: conviene revisar el texto completo y el NOTICE antes de uso comercial, ya que las condiciones no se detallan en la model card.
- El ejemplo de codigo de la model card usa el identificador Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix, distinto del ID de esta ficha; verificar la ruta de descarga antes de automatizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal (rama v0.81.1): https://github.com/tenstorrent/tt-metal
- Licencia: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/LICENSE
- Benchmarks del autor (referenciado, no incluido en los datos): BENCHMARKS.md dentro del repositorio del modelo
