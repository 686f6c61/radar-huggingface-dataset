# wesjos/MOSS-Image-Base-SexyFeet-LoKr

## Resumen

MOSS-Image-Base-SexyFeet-LoKr es un adaptador de tipo LoKr (Kronecker product, rango completo, factor 8) publicado por el usuario wesjos sobre el modelo base de generacion de imagenes OpenMOSS-Team/MOSS-Image-Base. No es un modelo independiente, sino un conjunto de pesos adicionales que modifican el comportamiento del modelo base para especializarlo en un concepto visual concreto, activado mediante la palabra clave `sexyfeet_nsfw`. El repositorio ocupa 0,8 GB e incluye cinco checkpoints de safetensors de 149 MB cada uno, correspondientes a distintos puntos de entrenamiento entre los pasos 2000 y 3000.

El modelo base sobre el que se aplica es MOSS-Image-Base, un modelo texto-a-imagen de arquitectura DiT densa de 5,1B parametros, con encoder de texto Qwen3.5-9B. El adaptador fue entrenado sobre un conjunto de 30 ilustraciones etiquetadas con descripciones en lenguaje natural, con un total de 3000 pasos. Su relevancia es limitada: se trata de un adaptador experimental de bajo uso (0 descargas y 0 likes en el momento de la consulta), orientado a investigacion y creacion personal, sin datos publicados de benchmarks ni idiomas declarados.

La integracion tecnica se hace en ComfyUI mediante LoraLoaderModelOnly, que reconoce de forma nativa tensores LoKr (`.lokr_w1`, `.lokr_w2`, `.alpha`). Otras herramientas que esperan tensores PEFT clasicos (`lora_A`, `lora_B`) no podran cargarlo. La licencia declarada es Apache-2.0, y se aplica tanto al adaptador como, por extension de su base, al modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoKr (Kronecker product, rango completo, factor 8) sobre DiT densa de 5,1B; encoder de texto Qwen3.5-9B congelado |
| Parametros totales | 504 tensores fp16 (42 bloques × 4 proyecciones × `lokr_w1`/`lokr_w2`/`alpha`); tamano del repo 0,8 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoKr, tensores `.lokr_w1` / `.lokr_w2` / `.alpha`) |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente sobre el bloque DiT del modelo base; el encoder de texto permanece congelado. Se trata de un LoKr de rango completo con factor 8 (`type: lokr`, `lokr_full_rank: true`, `lokr_factor: 8`), que se comporta como una alternativa de rango completo a LoRA y opera sobre cuatro proyecciones por bloque: `proj.qkv` (fusionada), `proj.o`, `proj.ffn_up_gate` y `proj.ffn_down`. En total, 42 bloques × 4 proyecciones × 3 tensores (`lokr_w1`, `lokr_w2`, `alpha`) suman 504 tensores en fp16. El repositorio publicado limpia los ficheros: sustituye `alpha` saturados a `inf` en fp16 por un `alpha` finito de 1.0, elimina claves duplicadas `proj.{q,k,v}.alpha` y restaura `proj.qkv.alpha`. Los tensores `lokr_w1` y `lokr_w2` son identicos bit a bit a los generados en el entrenamiento.

El entrenamiento se realizo sobre 30 ilustraciones etiquetadas con descripciones en lenguaje natural y prefijadas con la palabra activadora, con un dropout de caption de 0,05. Los hiperparametros documentados son: resolucion 1024, batch size 1, learning rate 1e-4, optimizador AdamW8bit en bf16 y flujo de tipo flowmatch. Se ejecutaron 3000 pasos (aproximadamente 100 epocas), con autogeneracion de muestras cada 500 pasos usando 3 prompts y semilla 42. El coste de entrenamiento fue de 1 h 51 m 48 s sobre una sola RTX 4090, con unos 2,24 s por iteracion y unos 14 GiB de VRAM. La perdida final fue de 0,252 (media en los ultimos 300 pasos: 0,312). Como referencia de convergencia, la diferencia media absoluta en pixeles RGB frente a la linea base sin adaptador sobre los tres prompts de entrenamiento (semilla identica, muestras de 1024² reescaladas a 512²) fue: paso 500 = 27,6; paso 1000 = 30,6; paso 1500 = 38,0; paso 2000 = 31,3; paso 2500 = 34,6; paso 3000 = 40,9. Los pasos 2250 y 2750 no se muestrearon durante el entrenamiento.

## Capacidades

- Generacion de imagenes texto-a-imagen sobre MOSS-Image-Base, con especializacion en un concepto visual activado mediante la palabra clave `sexyfeet_nsfw`.
- Aplicacion de adaptador LoKr intercambiable por fuerza: permite modular la intensidad del concepto mediante el parametro de fuerza del cargador (recomendado 0,9; rango 0,6 a 1,0).
- Compatibilidad con ComfyUI a traves de LoraLoaderModelOnly, sin nodos adicionales.
- Muestra imagenes a resolucion 1024×1024, que coincide con la distribucion de entrenamiento, con los ajustes oficiales del modelo base: 50 pasos, guidance 3.0 y shift 5.
- El modelo base soporta generacion de ilustracion; el adaptador concreto solo ha sido entrenado en el dominio de ilustracion del concepto indicado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de vision, audio o thinking mode, ya que es un adaptador de generacion de imagen.
- Soporte multilingue: no disponible; no se documentan idiomas ni el comportamiento del encoder de texto en idiomas distintos del ingles.

## Casos de uso

- Investigacion creativa controlada: aplicar el adaptador con distintas fuerzas (0,6 a 1,0) y comparar la divergencia respecto al modelo base usando la metrica de diferencia RGB media documentada (31,3 en el paso 2000, 40,9 en el paso 3000) para estudiar como evoluciona un concepto durante el entrenamiento.
- Flujos de trabajo en ComfyUI: integrar el archivo `super_feet_mossbase_lokr.safetensors` con MOSS-Image-Base en pipelines de generacion visual personal, cargando los tensores LoKr nativos con LoraLoaderModelOnly.
- Comparacion de checkpoints intermedios: los archivos de los pasos 2000, 2250, 2500, 2750 y 3000 permiten seleccionar el grado de refuerzo del concepto; los checkpoints tempranos son mas suaves y los tardios empujan el concepto con mayor fuerza.
- Estudio de adaptadores LoKr frente a LoRA: el adaptador documenta explicitamente la estructura de tensores y la incompatibilidad con cargadores PEFT, por lo que sirve como caso practico para validar cargadores LyCORIS/ComfyUI.
- Prototipos de generacion de ilustracion con resolucion 1024×1024 usando los ajustes por defecto del modelo base (50 pasos, guidance 3.0, shift 5), que reproducen la configuracion de entrenamiento.
- Experimentacion en un solo equipo: entrenar y aplicar este tipo de adaptadores es viable en una unica RTX 4090 con unos 14 GiB de VRAM, lo que permite reproducir el proceso completo en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor si documenta una metrica de divergencia frente a la linea base sin adaptador sobre los tres prompts de entrenamiento (diferencia media absoluta en pixeles RGB, semilla identica, 1024² reescalado a 512²):

| Checkpoint | Pasos | Divergencia media RGB |
|---|---|---|
| `super_feet_mossbase_lokr_step2000.safetensors` | 2000 | 31,3 |
| `super_feet_mossbase_lokr_step2250.safetensors` | 2250 | no muestreado en entrenamiento (entre 31,3 y 34,6) |
| `super_feet_mossbase_lokr_step2500.safetensors` | 2500 | 34,6 |
| `super_feet_mossbase_lokr_step2750.safetensors` | 2750 | no muestreado en entrenamiento (entre 34,6 y 40,9) |
| `super_feet_mossbase_lokr.safetensors` | 3000 (final) | 40,9 |

No hay datos de MMLU, HumanEval, GSM8K ni de metricas de calidad de imagen como FID o CLIP score.

## Requisitos de hardware

- El adaptador pesa 149 MB por archivo; el requisito de VRAM real lo determina el modelo base MOSS-Image-Base (DiT de 5,1B + encoder de texto Qwen3.5-9B). No se han publicado cifras de VRAM de inferencia del modelo base en la informacion disponible.
- Entrenamiento: documentado en una unica RTX 4090 con unos 14 GiB de VRAM y 2,24 s por iteracion, 3000 pasos en 1 h 51 m 48 s.
- GPU recomendadas: no disponibles para inferencia; el entrenamiento del adaptador se verifico en RTX 4090.
- Cabe en GPU de consumo: si, el ajuste fino del adaptador cabe en una RTX 4090 (14 GiB); para inferencia del modelo base completo no hay datos publicados.
- Opciones de despliegue: ComfyUI con LoraLoaderModelOnly y los ficheros del modelo base `moss-image-base-bf16.safetensors`, `moss-image-qwen3.5-9b-bf16.safetensors` y `moss-image-vae.safetensors` (por ejemplo desde ModelScope). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de inferencia: no disponibles. La configuracion sugerida por el autor es de 50 pasos, guidance 3.0 y shift 5 a 1024×1024.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar con otros adaptadores LoKr o LoRA de la misma categoria. Se indican los datos disponibles del modelo base indicado:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesjos/MOSS-Image-Base-SexyFeet-LoKr | Adaptador LoKr sobre MOSS-Image-Base | 504 tensores fp16 (149 MB por checkpoint) | no disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| OpenMOSS-Team/MOSS-Image-Base | DiT densa + encoder Qwen3.5-9B | 5,1B en DiT | no disponible | no disponible en la informacion proporcionada | Hugging Face y ModelScope |
| Alternativas de adaptadores de concepto | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contenido adulto: el adaptador esta entrenado sobre un concepto para adultos y se publica para investigacion y uso creativo personal; no esta destinado a redistribucion de las imagenes de entrenamiento.
- Sesgo de dominio: el ajuste se hizo con 30 ilustraciones; el resultado estara sesgado hacia ese estilo y esa distribucion y puede degradar la coherencia fuera del dominio de entrenamiento.
- Sobreajuste: 3000 pasos equivalen a unas 100 epocas sobre 30 imagenes, con el riesgo de memorizacion y de perdida de diversidad que ello implica; los checkpoints tardios empujan el concepto con mayor fuerza (divergencia 40,9 frente a la linea base).
- Incompatibilidad de formato: es un archivo LoKr, no un LoRA PEFT; las herramientas que esperan tensores `lora_A`/`lora_B` no lo cargaran. Solo funcionan ComfyUI y cargadores tipo LyCORIS que entiendan `lokr_w1`/`lokr_w2`.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados; no se han publicado metricas de calidad, FID, CLIP score ni evaluaciones de sesgo.
- Restricciones de licencia: el adaptador se publica bajo Apache-2.0, pero para uso comercial el autor pide verificar los derechos y politicas aplicables, en particular por el origen de las imagenes de entrenamiento y el caracter adulto del concepto.
- Sin datos de benchmarks, idiomas ni contexto; no hay garantias de rendimiento en produccion.
- El repositorio no tiene descargas ni likes en el momento de la publicacion, por lo que no existe evidencia externa de robustez o calidad.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/wesjos/MOSS-Image-Base-SexyFeet-LoKr
- Modelo base en Hugging Face: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base en ModelScope (incluye ficheros de ComfyUI): https://modelscope.cn/models/openmoss/MOSS-Image-Base
