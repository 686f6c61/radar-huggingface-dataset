# Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix-Components

## Resumen

Z-Image-Turbo para Tenstorrent Tensix es una distribucion cuantizada del modelo de difusion texto-a-imagen Z-Image-Turbo de Tongyi-MAI, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent (arquitectura Tensix, en particular Blackhole). El paquete incluye la pipeline completa empaquetada: tokenizer, scheduler, codificador de texto Qwen3, transformer de difusion y decodificador VAE, con las proyecciones de atencion y MLP del codificador y del transformer (490 matrices) redondeadas a bfloat8_b y almacenadas como tiles nativos de Tenstorrent.

El modelo resuelve el problema de desplegar generacion de imagenes de alta calidad en hardware no-GPU (aceleradores Tenstorrent) sin reentrenar, mediante cuantizacion post-entrenamiento a formato bfloat8_b. La relevancia actual radica en que abre la inferencia de difusion en silicio alternativo con una fidelidad medida: PCC de latentes de 0,9750 y PSNR RGB de 23,25 dB frente a la pipeline BF16 de Diffusers.

El repositorio ocupa 23,7 GB e incluye dos variantes: un bundle BFP8 completo (11,425 GB, 8,92 bits por peso) para el runner de Tensix, y componentes BF16 del denoiser (12,31 GB) con un cargador en streaming. La licencia es Apache 2.0, heredada del release original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer de un solo flujo (single-stream DiT) con codificador de texto Qwen3 y decodificador VAE |
| Parametros totales | 10.226.922.307 (codificador de caption + transformer + VAE) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (BFP8) en 490 matrices de atencion y MLP; BF16 en embeddings, norms, proyecciones de caption, patch, timestep, modulacion, proyeccion final y VAE |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tiles nativos de Tenstorrent) |

## Arquitectura y entrenamiento

El modelo base Z-Image-Turbo es un diffusion transformer de un solo flujo (single-stream DiT) para generacion texto-a-imagen, descrito en el informe tecnico arXiv:2511.22699. La pipeline integra un codificador de texto Qwen3 para los caption embeddings, un scheduler de difusion, el transformer de difusion y un decodificador VAE. La adaptacion de Xylolabs no reentrena: aplica cuantizacion post-entrenamiento de las 490 matrices de proyeccion de atencion y MLP del codificador y del transformer a bfloat8_b, redondeando al valor bfloat8_b mas cercano y almacenando los pesos como tiles nativos de Tensix. El resto de tensores permanece en BF16 para preservar la fidelidad numerica.

El proceso de exportacion se realizo con la herramienta tensix-bfp-gptq (commit 84bdeaf, config `configs/z-image-turbo.toml`). La validacion compara la salida BFP8 con la pipeline BF16 de Diffusers partiendo del mismo latente inicial FP32: 64 prompts reservados en ingles y chino, semillas 0, 42 y 4294967295, resoluciones 256x256 y 1024x1024, 9 pasos, total 384 imagenes. La reproducibilidad se verifico re-renderizando dos casos reservados desde los ficheros publicados, con coincidencia exacta.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en ingles y chino.
- Pipeline completa empaquetada: tokenizer, scheduler, codificador Qwen3, transformer de difusion y VAE en un solo bundle.
- Ejecucion sobre aceleradores Tenstorrent Tensix (Blackhole) mediante tensix-runner y oTensix.
- Servicio HTTP de generacion de imagenes via `POST /v1/images/generations` en oTensix.
- Resoluciones soportadas: 256x256 y 1024x1024 (esta ultima con limitaciones en silicio Blackhole, ver limitaciones).
- Control de semilla y numero de pasos (por ejemplo, 9 pasos con semilla 42).
- Variante de componentes BF16 del denoiser con cargador en streaming para integracion personalizada.
- No soporta tool calling, agentes, vision ni audio: es un modelo de difusion texto-a-imagen.

## Casos de uso

- Generacion de imagenes en hardware Tenstorrent: el bundle BFP8 permite ejecutar la pipeline completa en aceleradores Blackhole sin GPU, util para entornos con silicio Tenstorrent ya desplegado.
- Prototipado de pipelines de difusion en silicio alternativo: los componentes BF16 del denoiser con cargador en streaming permiten integrar el transformer en flujos propios preservando los layouts de concatenacion, transposicion y reshape registrados en component.json.
- Servicio de generacion de imagenes por API: oTensix expone `POST /v1/images/generations`, adecuado para montar un endpoint interno de generacion a partir de prompts en ingles o chino.
- Evaluacion de cuantizacion bfloat8_b: el paquete incluye metricas de fidelidad (PCC de latentes, PSNR RGB, CLIP gap) que sirven para estudiar el impacto de BFP8 frente a BF16 en modelos de difusion.
- Generacion bilingue de imagenes para mercados en y zh: el codificador Qwen3 y los prompts de validacion cubren ambos idiomas, util para contenido localizado.
- Investigacion en eficiencia de inferencia: con 8,92 bits por peso y 11,425 GB de bundle, sirve para comparar throughput y fidelidad frente a alternativas GGUF Q4_K_M en el mismo hardware.
- Reproduccion de experimentos: las semillas y prompts reservados permiten replicar exactamente las imagenes puntuadas, util para auditoria de resultados.

## Benchmarks y rendimiento

| Metrica | BFP8 (bundle completo) | BF16 componentes | Referencia |
|---|---|---|---|
| Tamano | 11,425 GB | 12,31 GB | no disponible |
| Bits por peso | 8,92 | 16 | no disponible |
| PCC mediano de latentes | 0,9750 | no medido | Diffusers BF16 |
| PSNR RGB mediano (dB) | 23,25 | no medido | Diffusers BF16 |
| CLIP gap medio | -0,0009 | no medido | Diffusers BF16 |
| Comprobacion de precision | PASS | no medido | GGUF Q4_K_M |

En simulacion (ttsim) sobre Blackhole, la pipeline completa a 256x256 con 2 pasos alcanza PCC de latentes de 0,9997 y PSNR RGB de 43,4 dB frente a la referencia en CPU. En silicio, 256x256 esta verificado; 1024x1024 produce imagenes incorrectas (correccion pendiente). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no aplica directamente; el modelo se ejecuta sobre aceleradores Tenstorrent Tensix, no sobre GPU. El bundle BFP8 ocupa 11,425 GB en disco y los componentes BF16 12,31 GB.
- Hardware recomendado: aceleradores Tenstorrent Blackhole. En silicio Blackhole solo esta verificado 256x256; 1024x1024 da imagenes incorrectas.
- GPU consumer: no disponible; el paquete esta orientado a Tensix y no se documenta ejecucion en RTX 4090 u otras GPU consumer.
- Despliegue: tensix-runner (commit fbb2d5a o posterior) sobre Linux x86_64 con Python 3.12, y oTensix (commit 683e1a4) para servicio HTTP.
- Latencia y throughput: no disponible.
- Instalacion: `scripts/install.sh`, entorno virtual, `tensix-runner download Z-Image-Turbo-Tenstorrent-Tensix --variant bfp8` y `tensix-runner image ... --size 256x256 --steps 9 --seed 42`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Z-Image-Turbo Tenstorrent Tensix (este) | 10.226.922.307 | no disponible | safetensors BFP8/BF16 | Apache 2.0 | Tenstorrent Tensix |
| Tongyi-MAI/Z-Image-Turbo (base) | no disponible | no disponible | safetensors BF16 | Apache 2.0 | GPU |
| GGUF Q4_K_M del transformer (referencia de validacion) | no disponible | no disponible | GGUF | no disponible | no disponible |

La comparativa se limita al modelo base y a la referencia GGUF usada en la validacion; no se dispone de datos de otros modelos de difusion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- En silicio Blackhole, la resolucion 1024x1024 genera imagenes incorrectas; solo 256x256 esta verificado. La correccion esta pendiente.
- La cuantizacion BFP8 introduce perdida de fidelidad: PCC de latentes de 0,9750 y PSNR RGB de 23,25 dB frente a BF16, aceptable pero no identico.
- Solo soporta prompts en ingles y chino; otros idiomas no estan cubiertos.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Requiere hardware Tenstorrent Tensix y las herramientas tensix-runner u oTensix en versiones concretas (commits fbb2d5a y 683e1a4); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- La integracion de los componentes BF16 debe preservar los layouts registrados en component.json (concatenacion, transposicion, reshape); no hacerlo rompe la inferencia.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el NOTICE con la revision de origen y los cambios; cada carpeta (bfp8/ y denoiser-bf16/) lleva su propia LICENSE y NOTICE.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar contenido incoherente o no fiel al prompt, especialmente en composiciones complejas.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al heredar el modelo base, pueden persistir sesgos de sus datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, lo que indica adopcion temprana y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix-Components
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Revision fijada del modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo/tree/f332072aa78be7aecdf3ee76d5c247082da564a6
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/fbb2d5a0a6f25361b568f4331ea818fa70212015
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/84bdeaf9f1fa0cfee2de8c6890c3a330445d38e8
- oTensix: https://github.com/XylolabsInc/otensix/tree/683e1a4
- Informe tecnico Z-Image: arXiv:2511.22699
- Referencias adicionales citadas en los tags: arXiv:2511.22677, arXiv:2511.13649
- Benchmarks del repositorio: ./BENCHMARKS.md (relativo a la model card)
