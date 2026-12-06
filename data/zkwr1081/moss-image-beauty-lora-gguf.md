# zkwr1081/Moss-image-beauty-lora-GGUF

## Resumen

MOSS-Image Beauty LoRA GGUF es un adaptador LoRA de bajo rango (rank 16, alpha 16) para el modelo de difusion texto-a-imagen MOSS-Image-SFT, empaquetado en formato GGUF F16 para su uso con stable-diffusion.cpp. Lo publica el usuario zkwr1081 como conversion de los checkpoints originales de axiomofmind/Moss-image-beauty-lora, y su funcion es especializar el modelo base en retratos cerrados de belleza editorial: iluminacion suave y dirigida, piel y cabello detallados, fondos contenidos y estetica de fotografia de moda.

El adaptador no contiene el transformer de difusion, ni el text encoder Qwen3.5-9B, ni el tokenizer, ni el VAE: es exclusivamente el conjunto de pesos LoRA (504 tensores F16, unos 70,9 MiB por checkpoint). Se aplica en tiempo de inferencia sobre una cuantizacion GGUF del modelo base, lo que permite ajustar la intensidad del adaptador sin generar un modelo fusionado por cada cuantizacion o escala.

Es relevante porque demuestra el flujo de trabajo de LoRA en formato GGUF para modelos de difusion en el ecosistema stable-diffusion.cpp, una alternativa ligera a los pipelines de PyTorch. El repositorio incluye dos variantes (principal, step 2000, entrenada con 176 imagenes; alternativa, step 1750, con 149 imagenes) y una validacion controlada con semilla fija frente al modelo base sin adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 16) sobre transformer de difusion MOSS-Image; adaptador, no modelo completo |
| Parametros totales | 37.158.912 (tensores del adaptador; el modelo base no se incluye) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen); el text encoder Qwen3.5-9B tiene su propia ventana, no especificada en la informacion disponible |
| Tipos de cuantizacion | F16 (ambos checkpoints); el base admite Q8_0 y Q4_K_S |
| Idiomas soportados | no disponible (el prompt se procesa con el text encoder Qwen3.5-9B) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (504 tensores LoRA F16 por archivo) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 que se inyecta en las capas objetivo del transformer de difusion MOSS-Image. Los pesos se distribuyen en 504 tensores F16 y se aplican en tiempo de ejecucion (`--lora-apply-mode at_runtime`) sobre el modelo base cuantizado, de modo que la fuerza del adaptador es ajustable mediante la etiqueta `<lora:...:escala>` sin re-fusionar pesos. El checkpoint principal se entreno con 176 imagenes y se selecciono en el step 2000; el alternativo uso un conjunto mas focalizado de 149 imagenes y se selecciono en el step 1750. No se detalla en la informacion disponible la composicion del dataset, el numero de tokens ni si hubo tecnicas de alineacion como RLHF o DPO, algo esperable en un adaptador de estilo.

La innovacion practica es el empaquetado GGUF del adaptador para stable-diffusion.cpp, que permite combinarlo con distintas cuantizaciones del base (Q8_0 validado, Q4_K_S compatible por compartir arquitectura y objetivos LoRA) sin duplicar el modelo. La validacion reportada confirma que se aplican los 504 de 504 tensores en ambos adaptadores y que el comportamiento visual reproduce el de las imagenes de referencia en safetensors del repositorio original.

## Capacidades

- Generacion de imagenes texto-a-imagen especializada en retratos cerrados y fotografia de belleza editorial.
- Control de estilo mediante la frase disparadora `moss_beauty_style`, que debe colocarse al inicio del prompt.
- Ajuste de intensidad del efecto mediante la escala del tag LoRA (1.0 es el valor preferido para el checkpoint alternativo; escalas menores dan condicionamiento mas sutil).
- Iluminacion suave y dirigida, piel y cabello detallados, fondos restringidos y expresiones neutras.
- Compatibilidad con prompts descriptivos detallados (etnia, pecas, color de ojos, prendas, tipo de luz).
- Aplicacion en tiempo de ejecucion sobre el base cuantizado, sin modelo fusionado.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o video.

## Casos de uso

- Generacion de retratos editoriales para publicaciones de moda y belleza: el adaptador impone una estetica coherente de luz suave y piel detallada, util para maquetas de revista o moodboards.
- Pruebas de concepto de campanas publicitarias: permite iterar sobre descripciones de modelos, prendas e iluminacion con semilla fija para comparar variantes de forma reproducible.
- Creacion de avatares y retratos de perfil estilizados: la escala LoRA ajustable permite desde un acabado sutil hasta uno marcadamente editorial segun el uso.
- Generacion de imagenes de referencia para equipos de caracterizacion (maquillaje, peluqueria): el enfasis en piel, cabello y luz dirigida sirve como guia visual de produccion.
- Evaluacion de pipelines de difusion en CPU/entorno ligero: al ser un adaptador GGUF de 70,9 MiB sobre stable-diffusion.cpp, es adecuado para probar flujos sin infraestructura PyTorch pesada.
- Investigacion sobre LoRA en formato GGUF: sirve como caso de estudio reproducible de aplicacion en tiempo de ejecucion con cuantizaciones Q8_0 y Q4_K_S del mismo base.
- Prototipado de ilustraciones de personajes con estetica fotografica de estudio, manteniendo fondos neutros que facilitan el retoque posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, etc.) en la informacion disponible. La validacion del autor es cualitativa y controlada: comparaciones con semilla 42, resolucion 1024x1024, 30 pasos, CFG 3, muestreo Euler/discrete y flow shift 5, sobre MOSS-Image-SFT-Q8_0, con y sin cada adaptador, en tres prompts (cabello oscuro y pecas, cuello alto negro y pecas, cuello alto de terciopelo negro). Se reporta la aplicacion de 504/504 tensores LoRA en ambos casos.

## Requisitos de hardware

- El adaptador en si ocupa unos 70,9 MiB por archivo; el requisito real lo marca el modelo base MOSS-Image-SFT en su cuantizacion elegida.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende de la cuantizacion del base (Q8_0 validado, Q4_K_S compatible) y de la resolucion (1024x1024 en la validacion).
- GPU recomendadas: no especificadas; el flujo validado usa stable-diffusion.cpp, que soporta ejecucion en CPU y GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; la existencia de builds GGUF y de una ruta CPU sugiere viabilidad en equipos de consumo, pero no se aportan cifras.
- Opciones de despliegue: stable-diffusion.cpp con soporte MOSS (build habilitado para MOSS), usando `sd-cli` y los wrappers de PowerShell y Bash incluidos en `examples/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image Beauty LoRA GGUF (este) | LoRA GGUF sobre MOSS-Image | 37,2 M (adaptador) | no aplica | apache-2.0 | Hugging Face, 105 descargas |
| axiomofmind/Moss-image-beauty-lora | LoRA en safetensors (original) | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| MOSS-Image-SFT-GGUF (base sin adaptador) | Modelo de difusion completo en GGUF | no disponible | no aplica | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la validacion cualitativa del autor.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el transformer base MOSS-Image-SFT en GGUF, el text encoder Qwen3.5-9B, el tokenizer oficial y el VAE MOSS/FLUX.2.
- Requiere una build de stable-diffusion.cpp con soporte MOSS; otras herramientas (vLLM, llama.cpp, Ollama, TGI) no estan indicadas para este flujo.
- El adaptador esta sesgado hacia un unico estilo (retratos de belleza editorial); fuera de ese dominio puede degradar la fidelidad al prompt.
- Entrenado con conjuntos pequenos (176 y 149 imagenes), lo que aumenta el riesgo de sobreajuste a composiciones y rasgos concretos.
- Riesgo de alucinacion visual: detalles de piel, cabello o prendas pueden no corresponder al prompt, especialmente con escalas LoRA altas.
- Solo se valido con Q8_0; Q4_K_S se declara compatible por arquitectura pero no se reporta validacion especifica.
- La frase disparadora `moss_beauty_style` es obligatoria para activar el estilo; omitirla reduce el efecto al del base.
- Licencia apache-2.0 para el adaptador, pero el uso comercial del conjunto depende tambien de las condiciones del modelo base y del text encoder, no detalladas aqui.
- No hay datos de sesgos demograficos ni de rendimiento multilingue del pipeline.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zkwr1081/Moss-image-beauty-lora-GGUF
- Modelo base: https://huggingface.co/axiomofmind/Moss-Image-SFT-GGUF
- LoRA original en safetensors: https://huggingface.co/axiomofmind/Moss-image-beauty-lora
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
