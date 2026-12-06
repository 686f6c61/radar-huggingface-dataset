# zkwr1081/Moss-image-psychedelic-lora-GGUF

## Resumen

MOSS-Image Psychedelic LoRA GGUF es un adaptador LoRA de bajo rango convertido al formato GGUF (F16) que aplica un estilo visual psicodelico-pop a un modelo de difusion de texto a imagen de la familia MOSS-Image. Lo publica el usuario zkwr1081 como conversion independiente del adaptador original de axiomofmind, y esta pensado para aplicarse en tiempo de inferencia sobre el modelo base axiomofmind/Moss-Image-SFT-GGUF sin necesidad de fusionar pesos ni generar un modelo combinado por cada cuantizacion.

El repositorio contiene unicamente el adaptador: no incluye el transformer de difusion base, ni el codificador de texto Qwen3.5-9B, ni el tokenizer, ni el VAE. El adaptador tiene rango 16 y alpha 16, 504 tensores LoRA en F16 y un total de 37.158.912 parametros, con un peso de fichero de 70,9 MiB. Se activa mediante la frase disparadora `moss_psychpop_style` al inicio del prompt.

Es relevante para quien quiera experimentar con estilizacion controlable de imagenes en entornos con recursos limitados y toolchains de tipo GGUF, ya que permite ajustar la intensidad del estilo en tiempo de ejecucion (escala 1.0 recomendada, 1.0-1.2 con los mejores resultados segun la evaluacion local del autor) manteniendo intacto el modelo base. La licencia es Apache 2.0, igual que la del modelo base y la del adaptador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16, alpha 16) sobre transformer de difusion MOSS-Image |
| Parametros totales | 37.158.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto a imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | F16 (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16, 504 tensores LoRA) |
| Tamano del fichero | 70,9 MiB |
| Modelo base | axiomofmind/Moss-Image-SFT-GGUF (relacion: adapter) |
| Frase disparadora | `moss_psychpop_style` |
| Escala recomendada | 1.0 (rango 1.0-1.2) |
| SHA-256 | C39F0479256D31B1B9F2F577705ADAABB60A69EE480BBE38F62609641022E74C |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre los modulos de atencion del transformer de difusion MOSS-Image. No introduce una arquitectura nueva: modifica el comportamiento del modelo base mediante 504 tensores de bajo rango almacenados en F16. El adaptador original fue entrenado durante 1.250 pasos con rank/alpha 16/16; esta version es una conversion independiente desde `pytorch_lora_weights.safetensors` realizada con stable-diffusion.cpp (commit `b13a482`), usando el comando `sd-cli.exe -M convert` con tipo F16 y 16 hilos.

El estilo aprendido se activa con la frase `moss_psychpop_style`, que se envia al codificador de texto Qwen3.5-9B. El adaptador se aplica en tiempo de inferencia (`--lora-apply-mode at_runtime`), lo que permite variar la escala sin re-fusionar pesos. En la validacion controlada, stable-diffusion.cpp confirmo la aplicacion de los 504 tensores LoRA (504/504). El autor no documenta la composicion del dataset de entrenamiento ni si hubo tecnicas de alineacion adicionales.

## Capacidades

- Generacion de imagenes con estilo psicodelico-pop mediante texto a imagen, aplicando el adaptador sobre el modelo base MOSS-Image.
- Estilizacion controlable: la intensidad del estilo se ajusta con la escala del LoRA en tiempo de inferencia, sin necesidad de reentrenar ni fusionar.
- Composicion con el modelo base: funciona junto a cuantizaciones del transformer base (Q8_0 validada; Q4_K_S usa la misma arquitectura y objetivos LoRA).
- Integracion en pipelines GGUF mediante stable-diffusion.cpp con builds habilitados para MOSS.
- Control fino de generacion: CFG, pasos, sampler, scheduler, flow shift, semilla y resolucion configurables por linea de comandos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues propias: es un adaptador visual, no un modelo de lenguaje.

## Casos de uso

- Ilustracion editorial psicodelica: aplicar el adaptador sobre MOSS-Image-SFT-Q8_0 con la frase `moss_psychpop_style` para generar portadas y carteles con paletas saturadas y motivos organicos, ajustando la escala entre 1.0 y 1.2 segun la intensidad deseada.
- Prototipado de direccion de arte: comparar la misma descripcion con y sin el adaptador (misma semilla, CFG 3, 30 pasos) para evaluar el efecto del estilo antes de comprometer un pipeline de produccion.
- Generacion por lotes en local: usar los wrappers PowerShell y Bash incluidos en `examples/` para automatizar series de imagenes a 1024x1024 con semillas fijas y reproducibilidad garantizada.
- Exploracion creativa con recursos limitados: al pesar solo 70,9 MiB, el adaptador se descarga y almacena sin coste apreciable, y se combina con cuantizaciones Q4_K_S del modelo base para reducir requisitos de VRAM.
- Integracion en herramientas GGUF existentes: desplegar en builds de stable-diffusion.cpp con soporte MOSS para incorporar el estilo a flujos de trabajo ya basados en GGUF.
- Investigacion sobre LoRA en difusion: usar el adaptador como caso de estudio de aplicacion en tiempo de ejecucion frente a fusion de pesos, comparando latencia y fidelidad del estilo con los datos de validacion del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo proporciona mediciones de latencia de una validacion controlada en una NVIDIA RTX PRO 6000 Blackwell Max-Q, que describe como comprobaciones de correccion y no como benchmarks generales:

| Ejecucion | Muestreo | Extremo a extremo |
|---|---:|---:|
| SFT Q8_0 sin adaptador | 25,93 s | 30,31 s |
| SFT Q8_0 + LoRA GGUF F16 | 34,06 s | 38,49 s |

Ambas ejecuciones usaron 1024x1024, 30 pasos, CFG 3, muestreo Euler/discrete, flow shift 5 y semilla 42.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del transformer base (Q8_0 o Q4_K_S) y del codificador de texto Qwen3.5-9B, no del adaptador, que solo anade 70,9 MiB.
- GPU recomendadas: el autor valido en NVIDIA RTX PRO 6000 Blackwell Max-Q; no documenta otras GPU. Para el modelo base completo se requiere una GPU con VRAM suficiente para el transformer de difusion, el text encoder de 9B y el VAE.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el adaptador en si es minimo, pero el conjunto base + text encoder Qwen3.5-9B es exigente.
- Opciones de despliegue: stable-diffusion.cpp con build habilitado para MOSS (validado); el autor no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 30,31 s sin adaptador y 38,49 s con adaptador en la configuracion validada (1024x1024, 30 pasos, RTX PRO 6000 Blackwell Max-Q); el adaptador anade aproximadamente 8 s en ese entorno.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| MOSS-Image Psychedelic LoRA GGUF (este) | LoRA GGUF sobre MOSS-Image | 37.158.912 | no aplica | Apache 2.0 | Hugging Face, 91 descargas |
| axiomofmind/Moss-image-psychedelic-lora | LoRA original en safetensors | no disponible | no aplica | Apache 2.0 (segun model card) | Hugging Face |
| axiomofmind/Moss-Image-SFT-GGUF | Modelo base de difusion en GGUF | no disponible | no aplica | Apache 2.0 (segun model card) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de las latencias de la validacion controlada del autor. No se conocen otros adaptadores LoRA GGUF publicos para MOSS-Image en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador: sin el transformer base, el text encoder Qwen3.5-9B, el tokenizer y el VAE no es funcional.
- Requiere un build de stable-diffusion.cpp con soporte MOSS; otras toolchains no estan validadas.
- Solo se ha validado con el transformer base Q8_0; Q4_K_S se menciona como compatible por arquitectura, pero no se documenta una validacion completa.
- La frase disparadora `moss_psychpop_style` debe colocarse al inicio del prompt; omitirla desactiva el efecto del estilo.
- Las escalas por encima de 1.2 no estan evaluadas y pueden degradar la coherencia de la imagen.
- No hay informacion sobre sesgos del estilo ni sobre el dataset de entrenamiento del adaptador original.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles anatomicos o compositivos incoherentes, especialmente con prompts ambiguos.
- Idiomas soportados no documentados; el comportamiento multilingue depende del text encoder Qwen3.5-9B y no esta verificado para este adaptador.
- Licencia Apache 2.0 permite uso comercial, pero es una conversion comunitaria no afiliada ni respaldada por OpenMOSS; conviene revisar las condiciones del modelo base y del adaptador original.
- Las cifras de latencia proceden de una unica GPU de gama alta y no son representativas de otros entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zkwr1081/Moss-image-psychedelic-lora-GGUF
- Modelo base: https://huggingface.co/axiomofmind/Moss-Image-SFT-GGUF
- Adaptador original: https://huggingface.co/axiomofmind/Moss-image-psychedelic-lora
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
