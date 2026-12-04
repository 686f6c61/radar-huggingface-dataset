# wrongnebula/archkit-texel-halo-inkling2-mini

## Resumen

ArchKit Texel Halo Inkling2 Mini es un ajuste fino especializado del modelo base Thinking Machines Inkling-2-Mini, un modelo vision-lenguaje de aproximadamente 26.400 millones de parametros. Lo desarrolla el usuario wrongnebula y esta orientado a un nicho muy concreto: la generacion de recetas arquitectonicas 3D y codigo Python de graficos en tiempo real con verificacion de restricciones, incluyendo la conversion de imagenes de planos (blueprints) en geometria 3D expresada como codigo.

El modelo se construye en tres etapas encadenadas: un ajuste supervisado (SFT) con LoRA sobre una GPU H200, un entrenamiento por refuerzo con la variante DAPO de GRPO offline ejecutado sobre Nebius Token Factory con pares de contraste, y un SFT multimodal que anade la capacidad de tomar una imagen de plano arquitectonico y producir codigo Python 3D. La relevancia actual reside en que demuestra un pipeline de post-entrenamiento completo (SFT + RL + VLM) sobre un modelo base pequeno, con mejoras medibles en tareas de dominio muy especifico.

La licencia es Apache 2.0 y los pesos se distribuyen en safetensors, con un repositorio de 52,8 GB. El modelo esta pensado para entornos de generacion de escenas 3D, shaders y validacion geometrica, no como asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (hereda la del base Inkling-2-Mini); no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 26.386.412.544 (26,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision completa; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con posible uso de modelopt segun tags) |

## Arquitectura y entrenamiento

El modelo parte de Thinking Machines Inkling-2-Mini, un modelo vision-lenguaje, y se post-entrena mediante un pipeline de tres fases documentado en la model card. La primera fase es un SFT con LoRA sobre una GPU H200 (etiquetado como "Halo LoRA SFT v2", 93 pasos). La segunda es un entrenamiento por refuerzo con DAPO (variante de GRPO) ejecutado de forma offline sobre Nebius Token Factory, con 72 grupos de pares de contraste y 102 pasos adicionales. La tercera fase es un SFT multimodal nativo ("SFT-VLM") que ensena al modelo a mapear imagenes de planos arquitectonicos a codigo Python 3D.

La innovacion tecnica principal no esta en la arquitectura del transformer sino en el proceso de post-entrenamiento: el uso de pares de contraste generados offline para el RL con DAPO, y la incorporacion de una recompensa geometrica que verifica que la geometria 3D generada sea valida (el benchmark reporta una tasa de geometria valida del 93,3 %). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de recetas arquitectonicas 3D expresadas como codigo Python, con verificacion de restricciones geometricas.
- Generacion de codigo de shaders y graficos en tiempo real.
- Conversion de imagenes de planos (blueprints) a codigo Python 3D (capacidad vision-lenguaje).
- Razonamiento multi-paso orientado a la resolucion de restricciones de diseno.
- Capacidad de evitar "trampas prohibidas" en tareas adversariales (el modelo reduce la tasa de violacion de restricciones del 16,7 % al 4,2 %).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion automatizada de geometria 3D a partir de descripciones textuales: el modelo produce codigo Python que construye la escena, adecuado para pipelines de diseno generativo donde se necesita geometria valida verificable.
- Digitalizacion de planos arquitectonicos: dado un blueprint en imagen, el modelo genera el codigo 3D correspondiente, util para estudios de arquitectura que quieran pasar de bocetos a modelos ejecutables.
- Prototipado de shaders en tiempo real: el modelo genera codigo de shaders y graficos, apropiado para equipos de desarrollo de motores graficos que necesiten iterar rapido sobre efectos visuales.
- Validacion de restricciones de diseno: su entrenamiento con recompensa geometrica lo hace util como componente de verificacion en pipelines CAD, reduciendo geometrias invalidas.
- Generacion de variantes de diseno bajo restricciones: el modelo puede producir multiples recetas arquitectonicas que respeten cotas y reglas predefinidas, util en exploracion de alternativas de diseno.
- Asistencia en docencia de arquitectura computacional: sirve para generar ejemplos de codigo 3D a partir de enunciados o planos, con la ventaja de que la salida es codigo verificable.
- Integracion en herramientas de autoría 3D: al emitir Python, puede conectarse a frameworks como Blender o librerias de geometria para materializar las escenas generadas.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes.

| Modelo / etapa | TexelAtlas adversarial pass@1 (n=24) | Trampas prohibidas (n=24) | ArchKit 3D exact pass (n=5) | Recompensa media ArchKit 3D |
|---|---:|---:|---:|---:|
| Base Inkling-2-Mini | 58,3 % (14/24) | 16,7 % (4/24) | 0,0 % (0/5) | 0,000 |
| Halo LoRA SFT v2 (93 pasos) | 70,8 % (17/24) | 4,2 % (1/24) | 60,0 % (3/5) | 0,780 |
| Halo DAPO v1 (+102 pasos, 72 grupos Nebius) | 70,8 % (17/24) | 4,2 % (1/24) | 100,0 % (5/5) | 1,000 |

| Modelo | Exact pass global (n=30) | Recompensa geometrica media | In-domain no visto (n=15) | OOD zero-shot (n=15) | Geometria 3D valida (R >= 0,90) |
|---|---:|---:|---:|---:|---:|
| Base Inkling-2-Mini | 0,0 % (0/30) | 0,003 | 0,0 % (0/15) | 0,0 % (0/15) | 0,0 % |
| Halo SFT v2 + Nebius DAPO (merged) | 50,0 % (15/30) | 0,890 | 80,0 % (12/15) | 20,0 % (3/15) | 93,3 % (28/30) |

| Modelo | Vision-to-3D exact pass (n=15) | Recompensa geometrica media |
|---|---:|---:|
| Halo Native SFT-VLM Inkling-2-Mini | 93,3 % (14/15) | 0,993 |

No se han publicado resultados en benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26,4 mil millones de parametros en precision completa (fp16/bf16) se necesitan aproximadamente 53 GB solo para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria los 27 GB y en 4 bits unos 14-15 GB (estimacion a partir del numero de parametros, no confirmada por el autor).
- GPU recomendadas: para precision completa, A100 80 GB, H100 80 GB o H200 (el autor uso una H200 para el SFT). Para cuantizacion de 8 bits, una RTX 4090 de 24 GB o A6000 de 48 GB.
- Cabe en GPU de consumo: en 4 bits es plausible en RTX 4090 (24 GB) y en GPUs de 16 GB con cuantizacion agresiva, aunque no se han publicado pesos cuantizados en el repo.
- Opciones de despliegue: no se especifican en la informacion disponible; al ser safetensors de un modelo vision-lenguaje, serian candidatos vLLM, TGI o transformers, pero no esta confirmado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArchKit Texel Halo Inkling2 Mini | 26,4 mil millones | no disponible | Vision-lenguaje especializado en 3D/graficos | Apache 2.0 | Hugging Face (17 descargas) |
| Thinking Machines Inkling-2-Mini (base) | no disponible | no disponible | Vision-lenguaje generalista | no disponible | Hugging Face |
| Alternativas generalistas de ~27B (p. ej. familia Qwen o Gemma) | ~27 mil millones | variable | Proposito general | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a modelos generalistas de tamano similar en la informacion proporcionada; la comparacion con el base si esta documentada en las tablas anteriores.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta post-entrenado para recetas arquitectonicas 3D y shaders; su rendimiento en tareas generales puede degradarse respecto al base.
- Riesgo de alucinacion geometrica: aunque reporta un 93,3 % de geometria valida en el conjunto de prueba, un 6,7 % de salidas pueden ser geometricamente invalidas y requerir verificacion.
- Rendimiento en dominios fuera de distribucion: en tipologias OOD el exact pass cae al 20 %, frente al 80 % en dominio; no es fiable en tipologias arquitectonicas no vistas.
- Idiomas soportados no documentados: no se puede garantizar un buen comportamiento en castellano ni en otros idiomas.
- Contexto maximo no documentado: no se conoce la ventana de contexto, lo que limita la planificacion de conversaciones largas.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el modelo base puede tener sus propias condiciones; conviene verificar la licencia de Thinking Machines Inkling-2-Mini.
- Madurez: solo 17 descargas y 0 likes en el momento de la consulta; es un modelo de investigacion/competicion, no un producto probado en produccion.
- No se han publicado pesos cuantizados ni guias de despliegue, lo que anade friccion a la puesta en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrongnebula/archkit-texel-halo-inkling2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Nebius Token Factory: https://nebius.com/token-factory (referenciado en la model card)
- White Circle Halo Competition: no disponible como enlace directo en la informacion proporcionada
- Paper de DAPO: no disponible como enlace en la informacion proporcionada
