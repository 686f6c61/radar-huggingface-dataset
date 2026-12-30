# onevfall/CineLong

## Resumen

CineLong es un adaptador LoRA para el modelo de generacion de video con audio MiniMax-H3 (variante FL2VA), publicado por el usuario onevfall como artefacto derivado del trabajo de investigacion "CineLong: Consistent Long-Horizon Multi-Shot Audio-Visual Generation" (ICLR 2027). Su proposito es habilitar narracion audiovisual de multiples planos y de varios minutos de duracion, manteniendo consistencia entre planos mediante memoria a largo plazo (LTM) guiada por keyframes y una cola de frontera audio-visual de corto plazo (STM).

Tecnicamente es un LoRA de rango 128 en precision bfloat16 que adapta 200 capas lineales distribuidas en los 50 bloques DiT del backbone MiniMax-H3 (qkv_proj, out_proj, fc1 y fc2 de atencion y MLP). El checkpoint contiene 400 tensores y 596.377.600 parametros, con un total de 1,2 GB en el repositorio de Hugging Face.

Su relevancia radica en que ataca un problema abierto en generacion de video: la deriva de identidad, estilo y coherencia sonora al encadenar planos durante minutos. El LoRA se distribuye en formato estandar DiffSynth-Studio, listo para inferencia, y se apoya en el repositorio oficial para el enrutado de historia GDMA y el rollout multi-chunk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128) sobre backbone DiT de MiniMax-H3 FL2VA; 50 bloques DiT adaptados |
| Parametros totales | 596.377.600 parametros en el adaptador (400 tensores) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; el modelo objetivo permite generacion multi-minuto y multi-plano mediante chunks |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License Agreement (license: other) |
| Formato de pesos | safetensors (estandar DiffSynth-Studio, sin metadatos privados) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MiniMax-H3 en su variante FL2VA, cuyo backbone es un Diffusion Transformer (DiT) de 50 bloques. CineLong introduce dos mecanismos descritos en la publicacion: memoria a largo plazo (LTM) guiada por keyframes para conservar identidad y coherencia entre planos, y una cola de frontera audio-visual de corto plazo (STM) que preserva la continuidad de audio y video en las transiciones entre chunks. El LoRA adapta las proyecciones qkv_proj y out_proj de la atencion, asi como fc1 y fc2 del MLP, en los 50 bloques, con rango 128 y alpha 1.0 en `pipe.load_lora`.

No se han publicado en la informacion disponible el numero de tokens o frames de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El repositorio oficial menciona un enrutado de historia GDMA para el rollout multi-chunk y scripts de evaluacion, pero los detalles de entrenamiento no estan incluidos en la model card.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio sincronizado, sobre el backbone MiniMax-H3 FL2VA.
- Generacion de video multi-plano y multi-minuto mediante encadenado de chunks con memoria a largo plazo (LTM) por keyframes.
- Coherencia temporal y de identidad entre planos consecutivos gracias a la cola de frontera audio-visual (STM).
- Rollout multi-chunk con enrutado de historia GDMA (requiere el repositorio oficial y, para la demo completa, API de VLM).
- Demo rapida de 3 chunks (Recent + Midpoint) sin necesidad de API de VLM externa.
- Integracion con el ecosistema DiffSynth-Studio como adaptador LoRA estandar.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y modo de razonamiento: no disponibles; es un modelo generativo audiovisual, no un LLM conversacional.

## Casos de uso

- Generacion de cortometrajes y piezas narrativas multi-plano: el modelo permite encadenar chunks durante varios minutos manteniendo la identidad de personajes y la continuidad del audio, adecuado para prototipado rapido de guiones audiovisuales.
- Creacion de videos musicales o secuencias con audio sincronizado: la cola STM preserva la continuidad sonora entre chunks, lo que resulta util cuando el audio debe fluir sin cortes perceptibles en transiciones de plano.
- Storyboarding animatico en preproduccion: los keyframes de la LTM permiten fijar composiciones clave y generar transiciones coherentes entre ellos para validar decisiones de direccion antes del rodaje.
- Publicidad y contenido de marca de formato largo: la consistencia de identidad entre planos reduce el retrabajo cuando un mismo producto o personaje debe aparecer en multiples escenas.
- Investigacion en generacion de video de largo horizonte: el checkpoint sirve como base reproducible para experimentar con enrutado GDMA, keyframes y estrategias de memoria, con scripts de evaluacion publicados en el repositorio.
- Generacion de material educativo o documental con narracion: el modelo produce video y audio conjuntamente, lo que simplifica la creacion de piezas explicativas con multiples planos sin pipeline de postproduccion de audio.
- Experimentacion con LoRA sobre MiniMax-H3: al ser un adaptador estandar DiffSynth-Studio de rango 128, puede servir de plantilla para fine-tuning de otras tareas audiovisuales sobre el mismo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los benchmarks y scripts de evaluacion del repositorio oficial onevfall/CineLong, pero no incluye cifras en el artefacto de Hugging Face.

## Requisitos de hardware

- VRAM estimada para el adaptador: el LoRA ocupa 1,2 GB en bfloat16 (596,4 M de parametros); la VRAM efectiva depende del backbone MiniMax-H3 FL2VA, que no se detalla en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada; al tratarse de un DiT de 50 bloques para video de largo horizonte, se espera un requisito de VRAM elevado, pero no hay cifras publicadas.
- Cabe en GPU de consumo: no disponible; no se especifica en la model card.
- Opciones de despliegue: DiffSynth-Studio con `pipe.load_lora` y el script `scripts/run_infer_demo.sh`; el rollout completo se ejecuta con `python -m cinelong.rollout` desde el repositorio oficial. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de video).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros del adaptador | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CineLong (onevfall/CineLong) | LoRA sobre DiT (MiniMax-H3 FL2VA) | 596,4 M (rango 128) | Multi-minuto, multi-plano via chunks | MiniMax H3 Community License (con restricciones territoriales) | Hugging Face + GitHub + project page |
| MiniMax-H3 (MiniMaxAI/MiniMax-H3) | DiT base FL2VA | No disponible | No disponible | MiniMax H3 Community License | Hugging Face |
| Otros adaptadores LoRA para video | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada; la unica comparacion posible es frente al backbone MiniMax-H3, del que no se detallan parametros totales ni contexto en esta ficha.

## Limitaciones y advertencias

- Restricciones territoriales de licencia: la MiniMax H3 Community License excluye expresamente la Union Europea, el Reino Unido, la Republica de Corea y los Estados Unidos de America salvo licencia separada de MiniMax. Esto afecta directamente a uso comercial en esos territorios.
- El adaptador es un "Model Derivative" de MiniMax-H3 y hereda todas las condiciones de la licencia base, incluida la Acceptable Use Policy (Exhibit A).
- Riesgo de alucinacion y deriva visual: aunque la LTM por keyframes mitiga la incoherencia, no se publican metricas de consistencia en la model card; en generaciones largas puede persistir deriva de identidad o estilo.
- Dependencia de API de VLM: la demo de 3 chunks no la requiere, pero el rollout completo con enrutado GDMA puede necesitarla, lo que anade coste y latencia externos.
- Idiomas soportados: no disponibles; se desconoce el rendimiento en prompts en castellano.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 30 de diciembre de 2026; se trata de un artefacto muy reciente sin validacion comunitaria.
- No se publican cifras de VRAM, latencia ni benchmarks, lo que dificulta la planificacion de despliegues en produccion.
- La calidad del audio generado y su sincronizacion con el video no estan cuantificadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/onevfall/CineLong
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio GitHub: https://github.com/onevfall/CineLong
- Project page: https://cinelong.github.io/project
