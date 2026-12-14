# OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-Merge

## Resumen

Minimax-H3-Sulphur3-10Erosmax-Merge es un checkpoint de difusion para generacion de video derivado de MiniMax-H3, publicado por el usuario OliviaRossi en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un merge de pesos que combina dos variantes afinadas de MiniMax-H3 (Sulphur-3 y 10Eros-Max) y les incorpora dos LoRAs de destilacion (DMAD y PDMD) para reducir el numero de pasos de inferencia necesarios. Se distribuye en dos formatos: BF16 completo y una cuantizacion INT8 ConvRot nativa de ComfyUI.

El modelo hereda la arquitectura del MiniMax-H3 original, orientada a text-to-video e image-to-video, y esta empaquetado especificamente para el ecosistema ComfyUI (`library_name: comfyui`), lo que lo hace directamente cargable mediante el nodo estandar Load Diffusion Model. Su relevancia radica en que ofrece un pipeline de generacion de video con destilacion integrada (inferencia en pocos pasos) y una version INT8 optimizada para hardware de consumo, algo poco habitual en modelos de video de gran tamano.

El repositorio ocupa 61,4 GB y acumula 52 likes con 0 descargas en el momento de la consulta, lo que sugiere una publicacion reciente y de nicho. La licencia es la MiniMax H3 Community License, que impone restricciones adicionales respecto a licencias puramente abiertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (derivada de MiniMax-H3); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | BF16 completo; INT8 ConvRot (`int8_tensorwise`, Hadamard group size 256) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License (hereda tambien licencias de modelos base y LoRAs) |
| Formato de pesos | safetensors (BF16 e INT8 ConvRot) |
| Tamano del repositorio | 61,4 GB |
| Pipeline | image-to-video (tambien etiquetado text-to-video) |
| Compatibilidad | ComfyUI >= v0.27.0 |

## Arquitectura y entrenamiento

El modelo es un merge de difusion construido en dos fases. Primero se realiza una mezcla lineal con `alpha = 0.5` entre `SulphurAI/Sulphur-3` (peso 0.50) y `TenStrip/10Eros-Max` (`10Eros_Max_8stepTurbo_v1.0_hybrid`, peso 0.50), ambos derivados de MiniMax-H3. Sobre esa base se aplican secuencialmente dos LoRAs de destilacion: DMAD (`dmad_minimax_h3_8step_full_critic_comfyui`) con intensidad 0.85 y PDMD (`minimax_h3_pdmd_4nfe_comfyui_v6`) con intensidad 0.333. El resultado es un checkpoint con destilacion "horneada" que permite generar video en regimen de pocos pasos (los nombres de los LoRAs apuntan a 8 pasos y 4 NFE respectivamente).

La cuantizacion INT8 ConvRot aplica `int8_tensorwise` con grupos Hadamard de tamano 256 sobre las capas lineales de atencion y MLP de los bloques `blocks.0..49`. Las capas sensibles se mantienen en BF16: `adaln_*`, proyecciones de patch y condicionamiento, `final_layer`, normalizaciones, `rope` y `token_refiner`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que el autor no la documenta en la model card.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) y, segun las etiquetas, tambien text-to-video.
- Inferencia en pocos pasos gracias a la destilacion integrada (DMAD a 8 pasos, PDMD a 4 NFE), lo que reduce el coste computacional por muestra.
- Carga nativa en ComfyUI mediante el nodo UNETLoader, con soporte de INT8 ConvRot a partir de la version v0.27.0.
- Dos variantes de precision (BF16 e INT8) para adaptarse a distintos presupuestos de VRAM.
- Capacidades multilingues: no disponible.
- Tool calling, function calling, agentes y razonamiento multi-paso: no aplicable (modelo de generacion de video, no de lenguaje).
- Capacidades especiales adicionales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Prototipado rapido de video generativo en ComfyUI: al estar empaquetado para el nodo estandar y con destilacion integrada, permite obtener clips en pocos pasos sin configurar pipelines externos.
- Animacion de imagenes fijas (image-to-video): convertir ilustraciones, fotogramas o fotografias en clips cortos para pruebas de concepto o storyboards.
- Iteracion creativa en estudio: la variante INT8 reduce requisitos de VRAM, lo que facilita probar prompts y semillas en una estacion de trabajo con GPU de consumo.
- Previsualizacion de secuencias en produccion audiovisual: generar borradores de baja latencia antes de renderizar versiones de mayor calidad en BF16.
- Experimentacion con merges y destilacion: sirve como caso de estudio de como combinar LoRAs de destilacion (DMAD, PDMD) sobre un modelo base de video y medir el impacto en calidad y pasos.
- Investigacion sobre cuantizacion INT8 ConvRot: permite evaluar la perdida de calidad de la cuantizacion tensorwise con grupos Hadamard de 256 frente al BF16 en una tarea generativa de video.
- Generacion de contenido para redes o demos: clips cortos a partir de una imagen de referencia en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio pesa 61,4 GB; la variante BF16 requiere presumiblemente del orden de esa cifra en VRAM para carga completa, mientras que la INT8 ConvRot reduce aproximadamente a la mitad el peso de las capas cuantizadas (bloques 0..49), aunque las capas sensibles permanecen en BF16.
- GPU recomendadas: no disponibles. Por el tamano del checkpoint, se intuye necesidad de GPU de datacenter (A100, H100) para BF16; la variante INT8 podria acercarse a GPUs de consumo de gama alta, pero no hay confirmacion.
- Cabe en GPU de consumo: no confirmado; la version INT8 es la candidata, sin datos oficiales.
- Opciones de despliegue: ComfyUI (>= v0.27.0) mediante UNETLoader. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de video en este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minimax-H3-Sulphur3-10Erosmax-Merge | Difusion video (merge + destilacion) | no disponible | no aplica | MiniMax H3 Community License | Hugging Face, ComfyUI |
| MiniMaxAI/MiniMax-H3 (base) | Difusion video | no disponible | no aplica | MiniMax H3 Community License | Hugging Face |
| SulphurAI/Sulphur-3 | Difusion video (finetune) | no disponible | no aplica | no disponible | Hugging Face |
| TenStrip/10Eros-Max | Difusion video (finetune turbo) | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia MiniMax H3 Community License: no es una licencia de codigo abierto estandar; conviene revisar sus terminos antes de cualquier uso comercial, y ademas hereda las licencias de los modelos base y de los LoRAs empleados.
- Al ser un merge de pesos, puede acumular sesgos y artefactos de los modelos originales (Sulphur-3, 10Eros-Max) y de los LoRAs de destilacion; no hay documentacion sobre evaluacion de sesgos.
- Riesgo de artefactos propios de la destilacion agresiva: la combinacion de DMAD a 0.85 y PDMD a 0.333 puede degradar la calidad en prompts o condiciones alejadas de la distribucion de entrenamiento.
- La cuantizacion INT8 ConvRot puede introducir perdida de fidelidad frente al BF16; no hay metricas publicadas que cuantifiquen esa diferencia.
- Requiere ComfyUI >= v0.27.0 para el formato INT8 nativo; versiones anteriores no podran cargarlo.
- No hay informacion sobre idiomas soportados ni sobre el comportamiento con prompts en castellano.
- Modelo de generacion de video: no es adecuado para tareas de texto, codigo, razonamiento o tool calling.
- Sin descargas registradas y con documentacion escasa: la reproducibilidad y el soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-Merge
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Sulphur-3: https://huggingface.co/SulphurAI/Sulphur-3
- Modelo base 10Eros-Max: https://huggingface.co/TenStrip/10Eros-Max
- LoRA DMAD: https://huggingface.co/ZhengmingYu/DMAD
- LoRA PDMD: https://huggingface.co/Iwannapose/minimax_h3_pdmd_4nfe_comfyui
- Muestra de video: https://huggingface.co/OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-Merge/resolve/main/sample-9_steps.mp4
