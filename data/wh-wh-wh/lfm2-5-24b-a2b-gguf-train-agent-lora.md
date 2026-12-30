# wh-wh-wh/LFM2.5-24B-A2B-gguf-train-agent-lora

## Resumen

LFM2.5-24B-A2B-gguf-train-agent-lora es un adaptador LoRA de terceros (usuario wh-wh-wh) sobre el modelo LiquidAI/LFM2.5-24B-A2B, una arquitectura MoE de 24.000 millones de parametros totales y 2.000 millones activos. El adaptador se ha entrenado directamente sobre una version cuantizada en GGUF del modelo base (UD-Q2_K_XL de unsloth/LFM2.5-24B-A2B-GGUF), sin fusionar la base, empleando el metodo GGUF packed LoRA de Unsloth. El objetivo declarado del experimento es comprobar si es viable entrenar LoRA sobre una base extremadamente cuantizada y si ello produce mejoras medibles en tareas de agente con llamadas a herramientas multirronda.

El repositorio no contiene pesos de la base: solo publica el adaptador PEFT en safetensors, un LoRA GGUF en f16 para llama.cpp, el script de entrenamiento, dos scripts de exportacion y parches para las dependencias de entrenamiento. Se trata de un artefacto experimental, con 0 descargas y 0 likes en el momento de la consulta, cuyo interes principal es metodologico: demuestra que un LoRA r=16 sobre una base de ~2 bits puede mejorar el comportamiento agentico y que el adaptador resultante se puede cargar con llama-server junto al GGUF cuantizado mediante el flag `--lora`.

El entrenamiento se realizo en una NVIDIA GeForce RTX 2080 Ti de 22 GB (sm75), con ventana de secuencia de 8192 tokens y loss solo sobre turnos del asistente, lo que define el regimen de uso practico del adaptador: contextos de 8K en la epoca de entrenamiento, aunque la model card muestra un arranque con `-c 131072` sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE; el repo no describe la arquitectura del base |
| Parametros totales | 80.658.432 parametros entrenables en el adaptador; el base, segun su nombre, 24B (dato del nombre, no verificado en esta ficha) |
| Parametros activos | A2B segun el nombre del base (dato del nombre, no verificado en esta ficha) |
| Longitud de contexto | 8192 tokens en entrenamiento; la model card muestra inferencia con `-c 131072` sobre el base |
| Tipos de cuantizacion | Base entrenada sobre GGUF UD-Q2_K_XL; adaptador exportado como LoRA GGUF f16 y PEFT safetensors |
| Idiomas soportados | no disponible |
| Licencia | Adaptador y scripts: MITNC-1.0 (MIT + No Claude); base: LFM 1.0 (other) |
| Formato de pesos | safetensors (adapter_model.safetensors), GGUF (lingyue-flash-lora-f16.gguf) |

## Arquitectura y entrenamiento

El adaptador se entrena sin tocar los pesos de la base: Unsloth GGUF packed LoRA con `gguf_packed=True`, de modo que el modelo cuantizado permanece congelado y solo se actualizan las matrices LoRA. Los modulos objetivo son `self_attn.{q,k,v,out}_proj`, `conv.{in,out}_proj` y las proyecciones `w1/w2/w3` de los MLP densos, ademas de los modulos de expertos `experts.{gate_up_proj,down_proj}` unicamente en las capas 32 a 39. La configuracion es r=16, alpha=32, dropout 0. El hiperparametrizado de secuencia es 8192 tokens con `assistant_only_loss`, sin empaquetado (`packing=False`), optimizador `adamw_torch_fused`, lr 5e-5 con scheduler coseno y 10 pasos de warmup, batch de 1 por dispositivo con acumulacion de 4, y gradient checkpointing activado. El script de ejemplo sugiere 550 pasos maximos.

La innovacion practica es el propio flujo de trabajo: entrenar contra un GGUF de ~2 bits mediante parches especificos (`patch_gguf_embedding.py` para decodificar con memmap la tabla de embeddings grande y `patch_peft_gguf.py` para adaptar PEFT a GGUF packed), y exportar el resultado como LoRA GGUF f16 con `save_pretrained_gguf(..., save_method="lora", quantization_method="f16")`. La model card informa de una mejora cualitativa en la tasa de exito en tareas agenticas de llamada a herramientas multirronda frente al base, pero no publica cifras ni el conjunto de evaluacion.

## Capacidades

- Generacion de texto y razonamiento en el rol de asistente, con loss restringida a turnos del asistente durante el ajuste.
- Llamada a herramientas y razonamiento multipaso orientado a agentes: la mejora documentada se concentra en tareas de tool calling multirronda.
- Integracion directa en llama.cpp/llama-server: el LoRA GGUF se carga con `--lora` sobre el base cuantizado, con `--reasoning-format none` en el ejemplo de arranque.
- Soporte para decodificacion con 4 slots paralelos (`-np 4`) segun el comando publicado.
- Adaptacion al chat template propio incluido (`chat_template.jinja`).
- Capacidades multilingues: no disponible; el repo no declara idiomas.
- Capacidades de vision o audio: no disponibles en la informacion.

## Casos de uso

- Agentes de llamadas a herramientas: el adaptador se entrena con `assistant_only_loss` sobre trayectorias de agente, por lo que es adecuado para asistentes que encadenan varias invocaciones de funcion en una misma conversacion de hasta 8192 tokens.
- Asistente en bucle con estado controlado: al cargarse sobre un base servido con `llama-server`, encaja en arquitecturas donde el orquestador mantiene el historial y el modelo decide la siguiente accion.
- Prototipado de LoRA en entornos con poca VRAM: el flujo de entrenamiento cabe en una RTX 2080 Ti de 22 GB, lo que permite iterar sobre un modelo MoE grande sin infraestructura de datacenter.
- Evaluacion del impacto de la cuantizacion extrema en el ajuste fino: el repositorio esta disenado para medir si el entrenamiento LoRA sobre una base de ~2 bits sigue siendo efectivo.
- Despliegue ligero con llama.cpp: la exportacion a LoRA GGUF f16 evita mantener un checkpoint PEFT en un stack de PyTorch y permite servir el modelo con un binario C++ sobre hardware modesto.
- Investigacion de licencias y reproducibilidad: el repo incluye scripts de entrenamiento y exportacion sin comentarios, utiles para replicar el procedimiento y auditar el papeleo de licencia MITNC-1.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma una mejora en tasa de exito en evaluaciones de agente multirronda respecto al base, sin cifras, sin nombrar el banco de pruebas y sin identificacion del modelo de comparacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El entrenamiento se ejecuto en una RTX 2080 Ti de 22 GB con gradient checkpointing y batch de 1 x acumulacion de 4. Para inferencia, la masa del modelo la aporta el base cuantizado UD-Q2_K_XL, no el adaptador (0,5 GB el repo completo); la ficha no infiere un valor concreto de VRAM a partir del nombre del modelo.
- GPU recomendadas: la propia model card documenta entrenamiento en RTX 2080 Ti 22 GB (Turing, sm75); la inferencia puede ejecutarse en GPU consumer porque el base se sirve cuantizado con llama.cpp.
- Cabe en GPU consumer: yes segun el entorno reportado por el autor (RTX 2080 Ti 22 GB); no se documentan pruebas en GPU de menor VRAM.
- Opciones de despliegue: llama.cpp / llama-server (comando publicado); el adaptador PEFT en safetensors puede cargarse con un backend que soporte PEFT sobre el base, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B + este LoRA | 24B totales / A2B segun nombre; LoRA de 80,6M entrenables | 8192 en entrenamiento; 131072 en el ejemplo de servidor | Mejora cualitativa en agente multirronda, sin cifras | MITNC-1.0 en el adaptador; LFM 1.0 en el base | Hugging Face: wh-wh-wh/LFM2.5-24B-A2B-gguf-train-agent-lora |
| LiquidAI/LFM2.5-24B-A2B (base) | 24B totales / A2B segun nombre | no disponible en esta ficha | Referencia comparativa sin publicar por el autor | LFM 1.0 | Hugging Face: LiquidAI/LFM2.5-24B-A2B |
| unsloth/LFM2.5-24B-A2B-GGUF (base cuantizado) | Mismo base en GGUF | Depende de la configuracion de llama.cpp | Sin adaptador | LFM 1.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio experimental: 0 descargas y 0 likes en el momento de la consulta; el propio autor lo describe como una prueba de viabilidad del entrenamiento sobre cuantizacion extrema, no como un modelo listo para produccion.
- Sin benchmarks: la unica evidencia de mejora es una afirmacion cualitativa en la model card; no hay nombre del banco de pruebas, ni metrica, ni intervalo de confianza.
- El adaptador no incluye la base: hay que descargar `unsloth/LFM2.5-24B-A2B-GGUF` en la variante UD-Q2_K_XL y respetar la version exacta, o el LoRA puede degradarse.
- Requiere usar la plantilla de chat incluida (`chat_template.jinja`) y atenerse al modo de loss solo asistente para el que fue entrenado.
- Ventana de entrenamiento de 8192 tokens: aunque el ejemplo de servidor abre 131072 tokens, no hay evidencia de que el LoRA se comporte bien en contextos tan largos.
- Licencia del adaptador MITNC-1.0: uso libre, incluido comercial, pero excluye explicitamente a Anthropic, PBC, sus asociados, empleados, subcontratistas y a Claude / Claude Bot y cualquier tuberia de entrenamiento, evaluacion o generacion de datos sinteticos operada en su beneficio; las obras derivadas deben mantener la clausula. La base sigue bajo LFM 1.0, con sus propios terminos.
- Riesgo de alucinacion no evaluado; los modelos MoE cuantizados a ~2 bits son sensibles a perdida de calidad numerica.
- Idiomas soportados: no disponibles. No se puede garantizar un rendimiento de calidad en castellano.
- Los parches `patch_gguf_embedding.py` y `patch_peft_gguf.py` modifican dependencias de entrenamiento: versionar los entornos en produccion.
- Fecha de creacion y actualizacion del repositorio: 30 de diciembre de 2026; el ecosistema circundante (Unsloth 2026.12.9, Transformers 5.27.1, PyTorch 2.14.1+cu132, CUDA 13.2) corresponde a versiones muy recientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wh-wh-wh/LFM2.5-24B-A2B-gguf-train-agent-lora
- Modelo base: LiquidAI/LFM2.5-24B-A2B (referenciado como `base_model` en el repo)
- Base cuantizada de entrenamiento: unsloth/LFM2.5-24B-A2B-GGUF (variante UD-Q2_K_XL, referenciada en la model card)
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, demos o repositorios.
