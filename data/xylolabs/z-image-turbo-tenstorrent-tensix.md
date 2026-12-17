# Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix

## Resumen

Z-Image-Turbo-Tenstorrent-Tensix es un paquete de cuantizacion en formato BFP8 del modelo de generacion de imagenes Z-Image-Turbo, desarrollado originalmente por el equipo Tongyi-MAI y adaptado por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El modelo base es un diffusion transformer de flujo unico (single-stream) disenado para generacion texto-a-imagen eficiente, con codificador de texto Qwen3, denoiser DiT y decodificador VAE.

La relevancia de esta ficha radica en que es un ejemplo de portabilidad de modelos generativos a hardware no-GPU: 490 matrices de atencion y MLP se almacenan en tiles nativos `bfloat8_b`, mientras que embeddings, normalizaciones, proyecciones de condicionamiento y el VAE permanecen en BF16. El bundle completo ocupa 11,425 GB con una media de 8,92 bits por peso.

El paquete incluye tokenizer, scheduler, codificador de texto Qwen3, transformer de difusion y VAE, y se ejecuta mediante la herramienta `tensix-runner` o el servidor `oTensix`. La licencia es Apache 2.0, heredada del release original de Z-Image-Turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer de flujo unico (single-stream DiT) con codificador de texto Qwen3 y VAE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`) para 490 matrices de atencion/MLP; BF16 para embeddings, normas, proyecciones y VAE |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bundle `bfp8/`) |

## Arquitectura y entrenamiento

El modelo base Z-Image-Turbo emplea un diffusion transformer de flujo unico, una variante de DiT que procesa las representaciones de texto e imagen en un unico flujo en lugar de mantener ramas separadas. El pipeline completo incluye un codificador de texto Qwen3 para las indicaciones, un denoiser DiT que opera sobre latentes y un decodificador VAE que reconstruye la imagen final. El informe tecnico del modelo original se publica en arXiv:2511.22699.

La adaptacion de Xylolabs aplica cuantizacion BFP8 selectiva: 490 matrices de atencion y MLP usan tiles nativos `bfloat8_b` de Tenstorrent, mientras que el resto de componentes (embeddings, normalizaciones, proyecciones de condicionamiento y VAE) se mantienen en BF16 para preservar la fidelidad numerica. El bundle fue exportado con `tensix-bfp-gptq` (commit 84bdeaf) usando la configuracion `configs/z-image-turbo.toml`. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen en resoluciones de 256x256 y 1024x1024.
- Soporte de indicaciones en ingles y chino.
- Pipeline completo: tokenizer, scheduler, codificador de texto Qwen3, denoiser DiT y VAE.
- Generacion rapida: 9 pasos por defecto, con referencia de 2 pasos en CPU para validacion.
- Ejecucion sobre hardware Tenstorrent (Blackhole p300c, Wormhole) mediante `tensix-runner` u `oTensix`.
- Servicio HTTP mediante `POST /v1/images/generations` en `oTensix`.
- No se mencionan capacidades de tool calling, agentes, vision ni audio (el modelo es exclusivamente texto-a-imagen).

## Casos de uso

- Generacion de imagenes en entornos con aceleradores Tenstorrent: el bundle permite desplegar Z-Image-Turbo en chips Blackhole o Wormhole sin depender de GPUs NVIDIA, usando `tensix-runner image` con resolucion 256x256 o 1024x1024.
- Prototipado de pipelines texto-a-imagen en local: el paquete incluye todos los componentes (tokenizer, scheduler, Qwen3, DiT, VAE) en un unico directorio `bfp8/`, lo que simplifica la puesta en marcha con un solo comando de descarga.
- Servicio de generacion de imagenes via API: `oTensix` expone `POST /v1/images/generations`, lo que permite integrar el modelo en aplicaciones web o backends que consuman una API REST de imagenes.
- Validacion de cuantizacion BFP8 en produccion: el bundle incluye metricas de fidelidad (PCC de latentes 0,9750, PSNR RGB 23,25 dB, brecha CLIP -0,0009) que permiten evaluar la perdida de calidad frente a BF16 antes de desplegar.
- Generacion de imagenes bilingues en ingles y chino: el codificador Qwen3 soporta indicaciones en ambos idiomas, adecuado para productos con audiencia angloparlante y sinohablante.
- Investigacion en hardware alternativo: el proyecto sirve como referencia para portar modelos de difusion a arquitecturas Tensix y medir el impacto de la cuantizacion BFP8 en la calidad de salida.

## Benchmarks y rendimiento

Metricas publicadas por el autor comparando BFP8 frente al pipeline Diffusers BF16 (64 indicaciones en ingles y chino, semillas 0, 42 y 4294967295; 256x256 y 1024x1024; 9 pasos; 384 imagenes):

| Metrica | Valor |
|---|---|
| Bits por peso | 8,92 |
| PCC mediano de latentes | 0,9750 |
| PSNR RGB mediano | 23,25 dB |
| Brecha CLIP media | -0,0009 (negativo favorece a BFP8) |
| Verificacion de precision | PASS |

Benchmarks en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, `tensix-runner image`, 9 pasos, semilla 42, `ttnn 0.83.0`):

| Resolucion | Resultado frente a referencia |
|---|---|
| 256 x 256 | PSNR RGB 23,80 dB vs BF16 (referencia CPU de 2 pasos: PCC de latentes 0,9997, PSNR RGB 43,4 dB) |
| 1024 x 1024 | Todas las 136 etapas del VAE con PCC >= 0,9999 (tiras de 8 filas); PSNR de pipeline completo 24,84 dB vs BF16 |

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Blackhole p300c y Wormhole; no se menciona soporte para GPUs NVIDIA o AMD.
- Tamano del bundle: 11,425 GB en disco para el directorio `bfp8/`.
- Resolucion recomendada en silicio Blackhole: 256x256 (la resolucion 1024x1024 produce imagenes incorrectas en silicio, con correccion pendiente segun la model card).
- Simulador `ttsim`: pipeline completo a 256x256 con 2 pasos, PCC de latentes 0,9997 y PSNR RGB 43,4 dB frente a la referencia CPU.
- Entorno de ejecucion: Linux x86_64 con Python 3.12, `tensix-runner` (commit fbb2d5a o posterior) u `oTensix` (commit 683e1a4).
- Despliegue: `tensix-runner image` para linea de comandos; `oTensix` para servicio HTTP con `POST /v1/images/generations`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-Tenstorrent-Tensix (este) | Diffusion transformer | BFP8 + BF16 | Tenstorrent Tensix | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Tongyi-MAI/Z-Image-Turbo | Diffusion transformer | BF16 (original) | GPU (Diffusers) | Apache 2.0 | Hugging Face |
| Otros modelos texto-a-imagen de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos de difusion cuantizados para hardware no-GPU no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- En silicio Blackhole, la resolucion 1024x1024 genera imagenes incorrectas; la correccion esta pendiente segun la model card. Usar 256x256 en produccion sobre silicio.
- El bundle esta orientado exclusivamente a hardware Tenstorrent Tensix; no es ejecutable en GPUs convencionales sin reconversion.
- La cuantizacion BFP8 introduce perdida de fidelidad frente a BF16 (PSNR RGB mediano de 23,25 dB), aunque la brecha CLIP es practicamente nula (-0,0009).
- Solo se soportan indicaciones en ingles y chino; no hay soporte declarado para otros idiomas.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes, lo que indica un proyecto muy reciente y sin validacion comunitaria amplia.
- No se dispone de datos sobre sesgos, riesgo de alucinacion visual ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- Requiere `tensix-runner` (commit fbb2d5a o posterior) y Python 3.12 en Linux x86_64; no se mencionan otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `oTensix`: https://github.com/XylolabsInc/otensix
- Repositorio Z-Image: https://github.com/Tongyi-MAI/Z-Image
- Blog oficial: https://tongyi-mai.github.io/Z-Image-blog/
- Demo online: https://huggingface.co/spaces/Tongyi-MAI/Z-Image-Turbo
- Informe tecnico: arXiv:2511.22699
- Referencias adicionales citadas en los tags: arXiv:2511.22677, arXiv:2511.13649
