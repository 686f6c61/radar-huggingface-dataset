# nokkela-ai/Muse-Glimmer-1.5-30B-NVFP4-assistant

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-assistant es un drafter DFlash-2 cuantizado en NVFP4, publicado por nokkela-ai como copia independiente (fork) del repositorio original meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant. No es un modelo generativo autonomo: es un componente auxiliar de aproximadamente 2,8B de parametros, 5 capas y cuantizacion QAT W4A16, disenado para acelerar la decodificacion especulativa del LLM Muse Glimmer 1.5 de 30B.

El modelo base, desarrollado por Meta Superintelligence Labs y liberado en diciembre de 2026 bajo licencia Apache 2.0, es un transformer causal denso de unos 29,6B de parametros con un encoder de percepcion ViT-G/14 de 1,8B para entradas de imagen y video, contexto de 1M+ tokens y soporte de decodificacion especulativa acelerada en hardware NVIDIA Blackwell. El repositorio ocupa 1,9 GB en formato safetensors y no registra descargas ni likes en el momento de redactar esta ficha.

Su relevancia radica en que permite desplegar el LLM principal en hardware de consumo o GPUs Blackwell con pesos NVFP4, manteniendo fidelidad de comportamiento respecto al modelo en BF16 gracias a la destilacion consciente de cuantizacion (QAD) y a un drafter entrenado con QAT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash-2 para decodificacion especulativa (5 capas, QAT W4A16); modelo base: transformer causal denso con encoder de percepcion ViT-G/14 |
| Parametros totales | ~2,8B (drafter); ~29,6B (LLM base, incluyendo encoder visual) |
| Parametros activos | No aplica (denso, no MoE) |
| Longitud de contexto | 1M+ tokens (LLM base; heredado del modelo principal) |
| Tipos de cuantizacion | NVFP4 (bloques 1x16) en atencion, MLP y proyeccion de caracteristicas del drafter; W4A16 sin cuantizar activaciones ni KV-cache |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,9 GB) |

## Arquitectura y entrenamiento

El drafter DFlash-2 contiene 5 capas con cuantizacion W4A16 en modo NVFP4 (bloques 1x16) aplicada a atencion, MLP y proyeccion de caracteristicas, sin cuantizacion de activaciones ni de KV-cache. Fue entrenado mediante QAT (quantization-aware training), tecnica que permite al drafter compensar la perdida de precision durante el propio entrenamiento y mantener una tasa de aceptacion de tokens especulados alta frente al LLM objetivo.

El modelo base Muse Glimmer 1.5 emplea un transformer causal denso de 52 capas con dimension oculta 6656, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048 tokens, atencion con compuerta (gated attention), 32 cabezas Q y 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 solo en capas locales y vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales). Su encoder visual ViT-G/14 tiene 50 capas, ancho 1536 y tamanio de parche 14, con hasta 4096 tokens visuales por imagen.

El entrenamiento es multimodal y la model card indica contenido de fuentes publicas, terceros y productos de Meta, curado por proveedores externos y personal de Meta; el conocimiento tiene corte a 2026-02-28. El LLM se destila con QAD desde BF16 a NVFP4 e INT4, mientras que el encoder de percepcion se cuantiza post-entrenamiento con un esquema mixto (W4A16 NVFP4 en MLP up-proj y MXFP8 en atencion y MLP down-proj).

## Capacidades

- Decodificacion especulativa: el drafter genera borradores de tokens que el LLM principal verifica en paralelo, acelerando la inferencia sin cambiar la distribucion de salida.
- Integracion con Muse Glimmer 1.5 en configuraciones NVFP4 y W4A16 (BF16/FP16 si el runtime no tiene aceleracion nativa NVFP4 o INT8).
- El LLM base que acompana al drafter soporta generacion de texto, razonamiento, codigo, matematicas, agentes y tool calling (capacidades descritas para el modelo principal).
- Multimodalidad en el modelo base: entrada de texto, imagen y video; salida solo de texto.
- Razonamiento mas eficiente y trazas de tool-call mas concisas que Glimmer 1.0, segun la model card.
- Ventana de contexto larga (1M+) para tareas de codigo y flujos agente de larga duracion.
- Vocabulario de 202.048 tokens, orientado a cobertura multilingue amplia (idiomas concretos no disponibles).

## Casos de uso

- Aceleracion de inferencia local con Muse Glimmer 1.5: desplegar el LLM de 30B en una estacion de trabajo con GPU Blackwell y cargar este drafter para reducir la latencia por token en generacion autoregresiva, usando decodificacion especulativa con verificacion en paralelo.
- Asistentes de codigo en editor: alimentar un asistente que complete codigo de forma interactiva; el drafter reduce el tiempo de espera percibido en cada prediccion, critico para completado en tiempo real.
- Pipelines de agentes multi-paso: flujos con multiples llamadas a herramientas donde cada turno genera pocos tokens pero la latencia acumulada importa; el drafter acelera turnos cortos sin degradar la calidad del modelo de 30B.
- Evaluacion de arquitecturas DFlash-2: investigadores que quieran medir tasas de aceptacion y speedup del esquema especulativo en NVFP4 frente a W4A16 o frente al drafter INT4.
- Integracion en runtimes sin soporte nativo de NVFP4: servir el drafter en W4A16 (BF16/FP16) en GPUs pre-Blackwell o Apple Silicon M5+ con aceleradores neurales INT8 para validar el flujo de speculative decoding en entornos mixtos.
- Prototipado de aplicaciones multimodales: combinado con el LLM base, procesar imagenes o video (hasta 4096 tokens visuales por imagen) y generar descripciones, resumenes o codigo asociado con latencia reducida en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del drafter: ~2,8B de parametros en W4A16 implican aproximadamente 1,5-2 GB de pesos (a 4 bits por parametro mas escalas); con KV-cache y overhead de runtime, se recomienda reservar 3-4 GB adicionales.
- Requisito global: la VRAM total la determina el LLM objetivo Muse Glimmer 1.5 de 30B cuantizado en NVFP4 (pesos teoricos ~15 GB a 4 bits) mas el drafter y el encoder visual cuantizado; una sola GPU de 24 GB es un objetivo de despliegue plausible pero no confirmado por el autor.
- GPU recomendadas: NVIDIA Blackwell (B100, B200, RTX 50 series) para NVFP4 nativo; configuraciones W4A16 pueden ejecutarse en GPUs pre-Blackwell, Apple Silicon M5+ y GPUs AMD/Intel segun la model card.
- Cabe en GPU de consumo: si, segun la model card el esquema esta pensado para hardware de consumo, aunque dependediendo del LLM base; el drafter aislado cabe en cualquier GPU con 4 GB o mas.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI u otros motores que implementen decodificacion especulativa con drafters; la model card advierte que el soporte nativo de Muse Glimmer 1.5 aun no esta en los motores upstream y remite a una guia de inicio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| nokkela-ai/Muse-Glimmer-1.5-30B-NVFP4-assistant (este repo) | ~2,8B (drafter) | 1M+ (heredado) | safetensors, NVFP4 W4A16 | Apache 2.0 | Fork independiente, 1,9 GB |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant | ~2,8B (drafter) | 1M+ | safetensors, NVFP4 W4A16 | Apache 2.0 | Original |
| nokkela-ai / meta-models Muse-Glimmer-1.5-30B-NVFP4 | ~29,6B | 1M+ | safetensors, NVFP4 | Apache 2.0 | LLM objetivo |
| Variante INT4 (INT4w / INT8a) del drafter y LLM | ~2,8B / ~29,6B | 1M+ | safetensors / GGUF (Q4_1, Q8_0 en encoder) | Apache 2.0 | Misma familia |

Los datos de rendimiento y comparativas cuantitativas entre variantes no estan disponibles.

## Limitaciones y advertencias

- No es un modelo usable por si solo: rendimiento depende de cargarlo junto a Muse Glimmer 1.5 y de un runtime con soporte de speculative decoding; el soporte upstream aun era temporal segun la model card.
- El soporte nativo de NVFP4 requiere GPUs Blackwell; en hardware sin aceleracion nativa se cae a W4A16 con menor velocidad.
- Al ser un fork, no se asocia a un proceso de versionado ni a un canal de soporte del autor original; conviene verificar integridad frente al repositorio meta-models.
- No se publican idiomas soportados, benchmarks ni tamanio de contexto propio del drafter (solo heredado del LLM), lo que limita la evaluacion previa al despliegue.
- Riesgo de alucinacion: aplica al LLM base, no al drafter; con cuantizacion NVFP4 se espera un comportamiento ligeramente distinto al modelo en BF16, aunque la model card lo califica de "fuertemente consistente".
- El conocimiento del modelo base tiene corte a 2026-02-28; informacion posterior no estara cubierta.
- Licencia Apache 2.0 permite uso comercial sin regalias, pero se recomienda revisar avisos de terceros de los datos de entrenamiento, que no se detallan exhaustivamente.
- El recuento de parametros no esta verificado por Hugging Face ("Alcance del recuento de parametros sin verificar"), no debe inferirse VRAM ni tamanio de pesos a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokkela-ai/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- LLM objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Blog DFlash-2: https://inco.ai/blog/dflash2/
- Paper sobre quantizacion de KV-cache: https://arxiv.org/abs/2609.19969
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Articulo de NVIDIA sobre QAD: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Banner del fork: https://raw.githubusercontent.com/NokkelaAI/nokkela-huggingface-fork-banner/main/nokkela-fork-banner.svg
