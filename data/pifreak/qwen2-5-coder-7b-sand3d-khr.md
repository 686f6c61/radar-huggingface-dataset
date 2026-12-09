# pifreak/Qwen2.5-Coder-7B-Sand3D-KHR

## Resumen

Qwen2.5-Coder-7B-Sand3D-KHR es un ajuste fino por LoRA del modelo Qwen/Qwen2.5-Coder-7B-Instruct, desarrollado por el usuario pifreak. Su objetivo es generar programas Python deterministas en el DSL procedural `sand3d` 1.7.0, que se compilan directamente en activos `.glb` interactivos y con fisica para el ecosistema Khronos glTF. El modelo hereda la arquitectura transformer decoder-only de Qwen2.5 con 7.615.616.512 parametros y una ventana de contexto de 32.768 tokens (la nativa de Qwen2.5-Coder-7B).

La propuesta diferencial es el cumplimiento de un contrato fisico estricto ("No Fake Doors"): los programas generados se validan con un bucle de seis puertas que comprueba suelo a `z=0`, grosor minimo, conectividad AABB, cascaras huecas, exportacion de articulaciones `s3d.joint` y validacion oficial con Khronos glTF-Validator sin errores. Esto lo orienta a autoría CAD procedural y generacion de activos 3D listos para motores de fisica, no a generacion de codigo generalista.

El modelo se distribuye en safetensors bfloat16 (15,2 GB) y en un GGUF Q8_0 (8,10 GB) pensado para GPU de consumo de 12 GB, con un Modelfile de Ollama incluido. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino LoRA fusionado en bfloat16 |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (nativa del modelo base; no se especifica ampliacion en el fine-tune) |
| Tipos de cuantizacion | bfloat16 (safetensors) y Q8_0 (GGUF) |
| Idiomas soportados | Ingles (`en` declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, bfloat16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso con atencion causal estandar, RoPE y capas MLP tipo SwiGLU. El ajuste se realiza con LoRA de rango `r=32`, `alpha=64`, `dropout=0.05` y `target_modules="all-linear"` en bfloat16, fusionado limpiamente antes de la cuantizacion a Q8_0. No se modifica la arquitectura base ni se amplia el contexto.

El entrenamiento sigue un curriculo de dos etapas. La etapa 1 cubre sintaxis amplia de `sand3d` y gramatica CSG, usando programas de alta fidelidad de `Sandflow/sand3d-{articraft,cad,simready}` con `f_score >= 0.92` y punto de entrada `def build():`, durante 1,0 epoca. La etapa 2 se centra en la red modular CubicWave C12 y articulaciones KHR verificadas (props urbanos, vehiculos, mobiliario y prompts escuetos de orden de trabajo) durante 2,5 epocas, con seleccion del mejor checkpoint por split de program-ID retenido: `eval_loss = 0.5860` y `85,29 %` de precision por token. No se documenta en la informacion disponible el volumen total de tokens ni el uso de RLHF o DPO.

La innovacion tecnica es el acoplamiento con un compilador externo de codigo abierto (`pinkAphant/no-fake-doors`) que aplica seis comprobaciones fisicas: suelo apoyado (`|Y_min| <= 1 mm`), anti-oblea (ningun grosor inferior a 8 mm), conectividad AABB anti-levitacion (`<= 0,5 mm` de grafo de contacto desde `z=0`), verificacion de cascara hueca, presencia obligatoria de `s3d.joint(...)` y validacion con Khronos glTF-Validator (0 errores). Las articulaciones se compilan a maquinas de estado `event/onSelect -> flow/branch -> animation/start` con poses exactas en cuartos de vuelta y milimetros, y los cuerpos fisicos usan masa por teorema de divergencia (volumen x densidad en kg/m3) con colisionadores de minimo 40 mm.

## Capacidades

- Generacion de codigo Python en el DSL `sand3d` 1.7.0 a partir de briefs de pieza, con punto de entrada `def build():`.
- Modelado CAD procedural: primitivas, operaciones CSG (`s3d.cut`, `s3d.shell`), ensamblajes (`s3d.assembly`, `s3d.group`) y grupos con nombres descriptivos.
- Generacion de articulaciones interactivas: puertas con bisagra, cajones, tapas, compuertas y palancas exportadas como `s3d.joint`.
- Emision de metadatos Khronos: `KHR_interactivity`, `KHR_node_hoverability`, `KHR_node_selectability`, `KHR_physics_rigid_bodies` y `KHR_implicit_shapes`.
- Autoría en unidades SI exactas: metros reales, milimetros enteros, eje `+Y` arriba y plano de suelo en `Y = 0.000 m`.
- Generacion de colisionadores implicitos y masas fisicas coherentes con la densidad del material.
- Soporte de conversacion multi-turno mediante plantilla ChatML (rol system/user/assistant).
- Capacidad general de generacion de codigo y razonamiento heredada del modelo base Qwen2.5-Coder-7B-Instruct, aunque el fine-tune la especializa en el dominio 3D.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de activos 3D interactivos para videojuegos: el modelo produce modulos `sand3d` que compilan a `.glb` con puertas y cajones funcionales, integrables directamente en pipelines de Unity, Unreal o Godot con el compilador `no-fake-doors`.
- Prototipado rapido de mobiliario y props urbanos: un brief de dimensiones y materiales (por ejemplo, una taquilla de 900x550x620 mm) se convierte en geometria hueca con bisagras y colisionadores, reduciendo el trabajo manual de modelado.
- Simulacion fisica y robótica: los `.glb` generados incluyen masas calculadas por densidad y colisionadores anti-tunneling de 40 mm, adecuados para entornos de simulacion que consumen `KHR_physics_rigid_bodies`.
- Autoría CAD asistida en taller o arquitectura: el modelo trabaja en milimetros enteros y suelo a `z=0`, lo que permite generar piezas con dimensiones de obra y validarlas antes de exportar.
- Generacion de escenarios interactivos para formacion y demostraciones: las maquinas de estado `KHR_interactivity` permiten crear puertas y compuertas seleccionables sin escribir logica de animacion a mano.
- Despliegue local en estaciones de trabajo con GPU de consumo: el GGUF Q8_0 de 8,10 GB corre en una RTX 4070 Super de 12 GB a unos 55 tok/s, lo que permite iterar sobre briefs sin conexion ni coste de API.
- Validacion automatizada en CI: el bucle de seis puertas y glTF-Validator puede integrarse como test de regresion para rechazar geometria flotante, oblea o no conectada antes de publicar un activo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de entrenamiento documentada es `eval_loss = 0.5860` y `85,29 %` de precision por token en el split retenido de program-ID, junto con el rendimiento de inferencia de aproximadamente 55 tok/s en una RTX 4070 Super de 12 GB con el GGUF Q8_0.

## Requisitos de hardware

- VRAM para bfloat16: aproximadamente 15,2 GB de pesos mas overhead de activaciones y cache KV; se recomienda una GPU de 24 GB o superior (RTX 3090, RTX 4090, A100 40 GB, H100).
- VRAM para GGUF Q8_0: 8,10 GB de pesos; encaja en GPU de 12 GB (RTX 4070 Super, RTX 3060 12 GB, RTX 4070) con margen para contexto moderado.
- Cabe en GPU de consumo: si, en modelos de 12 GB o mas con la cuantizacion Q8_0; en 8 GB no se garantiza con contexto largo.
- Despliegue: `transformers` con `device_map="auto"`, vLLM para bfloat16, llama.cpp y Ollama para el GGUF (Modelfile incluido), y Text Generation Inference (tag `text-generation-inference`).
- Latencia y throughput: aproximadamente 55 tok/s en RTX 4070 Super 12 GB con Q8_0 segun la model card; no se documenta throughput para bfloat16 ni para A100/H100.
- Para el pipeline completo se necesita ademas el compilador externo `pinkAphant/no-fake-doors` y Khronos glTF-Validator para la validacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Sand3D-KHR | 7,6 B | 32.768 | CAD procedural `sand3d` y glTF con fisica | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | 32.768 | Codigo generalista y chat | Apache-2.0 | Hugging Face, Ollama, vLLM |
| Qwen2.5-Coder-14B-Instruct | 14,7 B | 32.768 | Codigo generalista de mayor capacidad | Apache-2.0 | Hugging Face, Ollama, vLLM |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7 B (2,4 B activos, MoE) | 128.000 | Codigo generalista y matematicas | DeepSeek License | Hugging Face |

No se dispone de benchmarks comparativos publicados para este fine-tune frente a las alternativas; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El modelo esta especializado en un unico DSL (`sand3d` 1.7.0); fuera de ese dominio su utilidad es la del modelo base y puede degradarse respecto a Qwen2.5-Coder-7B-Instruct original.
- Idioma declarado: solo ingles. Los prompts en castellano no estan garantizados y pueden producir resultados inconsistentes.
- Riesgo de alucinacion de APIs: puede inventar funciones `s3d.*` inexistentes o dimensiones incoherentes; el bucle de seis puertas y glTF-Validator son obligatorios para filtrar salidas.
- Dependencia de un compilador externo (`pinkAphant/no-fake-doors`) no empaquetado en el repositorio del modelo; sin el, los `.glb` no se generan ni se validan.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la correccion fisica de los activos generados; la validacion corre por cuenta del usuario.
- Sesgos conocidos: no documentados en la model card; al derivar de Qwen2.5-Coder hereda los sesgos del corpus del modelo base.
- El checkpoint se selecciono con `eval_loss = 0.5860` en un split de program-ID, una metrica de ajuste al DSL que no mide calidad geometrica real.
- El repositorio ocupa 23,3 GB y contiene duplicados de pesos (safetensors y GGUF); conviene descargar solo el formato necesario.
- Fecha de creacion futura en los metadatos (2026-12-06); verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pifreak/Qwen2.5-Coder-7B-Sand3D-KHR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Space de demostracion (ZeroGPU): https://huggingface.co/spaces/pifreak/No-Fake-Doors
- Compilador y banco de trabajo de codigo abierto: https://github.com/pinkAphant/no-fake-doors
