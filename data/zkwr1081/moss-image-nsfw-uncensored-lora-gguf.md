# zkwr1081/Moss-image-nsfw-uncensored-lora-GGUF

## Resumen

Moss-image-nsfw-uncensored-lora-GGUF es un adaptador LoRA en formato GGUF para el modelo de difusion de texto a imagen Moss-Image-SFT, desarrollado por el usuario zkwr1081 a partir de los adaptadores originales de axiomofmind. No se trata de un modelo completo, sino de un adaptador que se aplica en tiempo de inferencia sobre el transformer de difusion base, lo que permite ajustar la intensidad del adaptador sin necesidad de generar un modelo fusionado para cada cuantizacion o escala.

El adaptador esta especializado en fotografia de adultos y puede producir imagenes sexualmente explicitas. Se distribuye como dos ficheros GGUF en F16 (70,9 MiB cada uno, 504 tensores LoRA, rango 16 y alpha 16) pensados para usarse con stable-diffusion.cpp. Cada fichero corresponde a un checkpoint distinto del entrenamiento original: uno de 2.000 pasos sobre 221 imagenes y otro de 1.750 pasos sobre 130 imagenes.

La relevancia de esta ficha es acotada: se trata de un adaptador comunitario de nicho (441 descargas, 1 like), con licencia Apache 2.0, que depende de un ecosistema concreto (Moss-Image-SFT-GGUF, text encoder Qwen3.5-9B, VAE oficial) y que no aporta arquitectura propia. Su interes tecnico reside en el patron de aplicacion LoRA en runtime sobre transformers cuantizados en GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer de difusion Moss-Image |
| Parametros totales | 37.158.912 (suma de tensores del adaptador; el modelo base no esta incluido) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (aplica el contexto del text encoder Qwen3.5-9B) |
| Tipos de cuantizacion | F16 (dos ficheros GGUF); el base admite Q8_0 y Q4_K_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA tensors F16) |
| Rango / alpha LoRA | 16 / 16 |
| Tensores LoRA | 504 |
| Trigger phrase | `moss_xvstyle` |
| Modelo base | axiomofmind/Moss-Image-SFT-GGUF |
| Text encoder requerido | Qwen3.5-9B |
| VAE requerido | MOSS / FLUX.2 |
| Runtime | stable-diffusion.cpp (build con soporte MOSS) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 con 504 tensores en F16 que se inyecta sobre las capas del transformer de difusion Moss-Image. No modifica la arquitectura del modelo base: se aplica en tiempo de inferencia mediante el selector `<lora:...>` de stable-diffusion.cpp, con modo `at_runtime` validado sobre el base cuantizado Q8_0. El modelo base es un transformer de difusion de texto a imagen con text encoder Qwen3.5-9B y VAE MOSS/FLUX.2, del que esta ficha no documenta detalles de arquitectura interna por falta de informacion.

El entrenamiento se realizo sobre dos conjuntos de imagenes de fotografia de adultos: un primer run de 2.000 pasos sobre 221 imagenes (checkpoint archivado como `original-checkpoint-2000/`) y un run enfocado posterior de 1.750 pasos sobre 130 imagenes (checkpoint por defecto actual). No se dispone de informacion sobre composicion exacta del dataset, uso de RLHF/DPO ni detalles de hiperparametros mas alla del rango, alpha y pasos citados.

## Capacidades

- Generacion de imagenes de texto a imagen mediante el modelo base Moss-Image, con el adaptador ajustando el estilo hacia fotografia de adultos.
- Control de intensidad del adaptador en tiempo de inferencia (escalas recomendadas 0,7 para el checkpoint original y 0,7-0,9, con 0,8 como punto de partida, para el checkpoint alternativo).
- Activacion por trigger phrase `moss_xvstyle` al inicio del prompt.
- Compatibilidad con el pipeline de stable-diffusion.cpp: CFG 3, 30 pasos, muestreo Euler/discrete, flow shift 5.
- Aplicacion automatica en runtime sobre transformers cuantizados (Q8_0 validado; Q4_K_S usa la misma arquitectura y objetivos LoRA).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un adaptador de generacion de imagen, no un modelo de lenguaje.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de fotografia editorial para adultos: el adaptador empuja el estilo hacia composiciones de fotografia de adultos (boudoir, retrato, cuerpo completo) sobre el base Moss-Image, manteniendo coherencia con la descripcion textual del prompt.
- Experimentacion con escalas LoRA: al aplicarse en runtime, permite barrer escalas (0,7, 0,8, 0,9) sin regenerar modelos fusionados, util para comparar intensidades de estilo sobre una misma semilla.
- Comparacion de checkpoints: los dos ficheros permiten evaluar el efecto del checkpoint de 1.750 pasos frente al de 2.000 pasos con el mismo prompt, semilla y ajustes, facilitando estudios controlados de entrenamiento.
- Integracion en pipelines locales de stable-diffusion.cpp: al ser GGUF, encaja en flujos de inferencia en CPU/GPU con cuantizacion Q8_0 o Q4_K_S, sin dependencia de frameworks de difusion de mayor peso.
- Prototipado de estilos personalizados: sirve como plantilla para entender como se empaqueta un LoRA en GGUF y como se selecciona con el tag `<lora:...>` en stable-diffusion.cpp.
- Reproduccion de evaluaciones: los wrappers de PowerShell y Bash incluidos en `examples/` permiten reproducir las siete validaciones controladas con semilla 42, CFG 3 y 1024x1024.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una validacion cualitativa con siete prompts explicitos para adultos comparando el base SFT Q8_0 sin adaptador frente a los dos adaptadores, con los mismos ajustes (1024x1024, 30 pasos, CFG 3, Euler/discrete, flow shift 5, semilla 42) y confirmando que se aplican 504/504 tensores LoRA en cada ejecucion. No se aportan metricas cuantitativas (FID, CLIP score, etc.).

## Requisitos de hardware

- El adaptador en si ocupa 70,9 MiB por fichero; el coste real de VRAM lo determina el modelo base Moss-Image-SFT, el text encoder Qwen3.5-9B y el VAE.
- El text encoder Qwen3.5-9B es el componente mas pesado y condiciona el requisito de VRAM; no se dispone de cifras exactas en la informacion proporcionada.
- GPU recomendadas: no disponibles de forma explicita; el base se valido en Q8_0 y Q4_K_S, lo que sugiere que las cuantizaciones bajas buscan reducir requisitos, pero no se confirman modelos de GPU concretos.
- Viabilidad en GPU de consumo: no confirmada en la informacion disponible.
- Despliegue: stable-diffusion.cpp con build que soporte MOSS (no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este pipeline).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zkwr1081/Moss-image-nsfw-uncensored-lora-GGUF | LoRA GGUF sobre Moss-Image | 37,2 M (adaptador) | no disponible | Apache 2.0 | Hugging Face, 441 descargas |
| axiomofmind/Moss-image-nsfw-uncensored-lora | LoRA original (formato fuente) | no disponible | no disponible | no disponible | Hugging Face |
| axiomofmind/Moss-Image-SFT-GGUF | Modelo base de difusion | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes; la unica comparacion documentada es cualitativa (base sin LoRA frente a los dos checkpoints del adaptador).

## Limitaciones y advertencias

- Contenido para adultos: el adaptador puede generar imagenes sexualmente explicitas y esta restringido a adultos en jurisdicciones donde ese contenido sea legal.
- Prohibiciones explicitas: no debe usarse con menores ni sujetos de edad ambigua, abuso, explotacion, coercion, imagenes no consentidas ni representaciones sexualizadas de personas reales identificables sin consentimiento explicito.
- No es un modelo autonomo: requiere el transformer base Moss-Image-SFT-GGUF, el text encoder Qwen3.5-9B, el tokenizer oficial y el VAE MOSS/FLUX.2; sin ellos no funciona.
- Dependencia de runtime: solo se ha validado con stable-diffusion.cpp en modo `at_runtime` sobre Q8_0; Q4_K_S se asume compatible por arquitectura pero no se confirma su validacion.
- Ajustes no probados: la model card indica que no se probaron configuraciones de guidance distintas de CFG 3 para esta conversion GGUF.
- Riesgo de sesgos y alucinacion visual: no documentado en la informacion disponible; al ser un adaptador de estilo sobre un base, hereda los sesgos y limitaciones del modelo base.
- Idiomas: no disponibles; el comportamiento multilingue del prompt depende del text encoder Qwen3.5-9B.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial queda condicionado por la licencia y las restricciones del modelo base y del contenido generado.
- Repositorio de nicho con muy poca traccion (1 like, 441 descargas) y sin garantias de mantenimiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/zkwr1081/Moss-image-nsfw-uncensored-lora-GGUF
- LoRA original de axiomofmind: https://huggingface.co/axiomofmind/Moss-image-nsfw-uncensored-lora
- Modelo base GGUF: https://huggingface.co/axiomofmind/Moss-Image-SFT-GGUF
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
