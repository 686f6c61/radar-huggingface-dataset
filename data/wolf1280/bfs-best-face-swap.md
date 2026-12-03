# wolf1280/BFS-Best-Face-Swap

## Resumen

BFS (Best Face Swap) es una colección de LoRAs de edición de imagen orientados al reemplazo de cara, cabeza y cuerpo sobre modelos de difusión de distinta familia. Lo publica el usuario wolf1280 en Hugging Face bajo licencia MIT, con un repositorio de 13,3 GB que agrupa pesos en formato safetensors y flujos de trabajo para ComfyUI. No se trata de un modelo base autónomo, sino de adaptadores que se cargan sobre modelos como Qwen Image 2.1, Qwen Image Edit 2509/2511, Flux 2 Klein (4B y 9B), Krea 2 y, de forma experimental, LTX-2.

El problema que resuelve es la sustitución selectiva de identidad en imágenes: intercambiar una cara o una cabeza por otra de referencia, o reemplazar el cuerpo completo de una persona, manteniendo coherencia con la escena original. Incluye una variante de "body swap selectivo" que solo sustituye a la persona marcada en magenta, pensada para fotos de grupo y escenas con varias figuras.

La relevancia actual viene de que cada familia de pesos tiene su propio contrato de modelo base, orden de entradas, prompt y flujo de trabajo, algo que el autor documenta en guías separadas por versión. El modelo está etiquetado para inglés, con pipeline image-to-image y librería diffusers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelos de difusión de imagen |
| Parámetros totales | no disponible (depende del LoRA y del modelo base; el repo ocupa 13,3 GB en total) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible como tal; hay variantes fp16 y fp32 en algunos pesos (por ejemplo, `bfs_head_v5_2511_merged_version_rank_16_fp16` y `rank_32_fp32`) y modelos base fp8 referenciados |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (LoRA); flujos de trabajo en JSON para ComfyUI |

## Arquitectura y entrenamiento

BFS no define una arquitectura propia: son adaptadores LoRA de bajo rango que se inyectan en los bloques de atención de modelos de difusión de imagen preentrenados. La colección cubre varias familias de modelo base, entre ellas Qwen Image 2.1 (cabezas V1, V1.1 y alternativa, además de body swap V1.0 y body swap selectivo magenta V1.0), Qwen Image Edit 2509 (face V1 y head V1 a V4) y 2511 (head V5 en versión original y fusionada con rank 16 fp16 y rank 32 fp32), Flux 2 Klein (4B y 9B, con variantes en step 3500 rank 128 y step 3750 rank 64), Krea 2 (head swap V1.1 y body swap V1) y LTX-2 en modo experimental (checkpoints en paso 5000, 6000 y 12000).

Los detalles de entrenamiento no están disponibles en la información proporcionada: no se indica el número de tokens, la composición del dataset, ni si hubo etapas de RLHF o DPO (poco habituales en LoRAs de edición de imagen). La innovación destacable es la especialización por contrato de uso: cada release exige un orden de entradas concreto (varias versiones de cabeza usan primero el cuerpo y después la cara de referencia), una fuerza de LoRA recomendada de 1.0 como punto de partida y un flujo de ComfyUI específico.

## Capacidades

- Reemplazo de cara y cabeza sobre imágenes de entrada, con la cara de referencia como segunda imagen en varias versiones.
- Reemplazo de cuerpo completo (body swap) sobre Qwen Image 2.1 y Krea 2.
- Body swap selectivo: sustituye únicamente a la persona marcada en magenta, útil en fotos de grupo y escenas concurridas.
- Edición de imagen image-to-image guiada por prompt y por imagen de referencia.
- Integración con ComfyUI mediante flujos de trabajo JSON incluidos en el repositorio.
- Compatibilidad con varias familias de modelo base (Qwen Image 2.1, Qwen Image Edit 2509/2511, Flux 2 Klein 4B/9B, Krea 2, LTX-2 experimental).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidad especial: variantes fusionadas con distinto rank para equilibrar fidelidad y coste.

## Casos de uso

- Producción audiovisual y previsualización de reparto: sustituir la cara de un actor por la de un doble o una referencia para validar encuadres antes del rodaje, usando el LoRA de cabeza sobre Qwen Image 2.1 con el flujo de ComfyUI incluido.
- Pruebas de vestuario y maquillaje: aplicar un body swap sobre una foto de estudio para ver cómo queda una prenda o un estilismo en otra persona, aprovechando la coherencia de escena del modelo base.
- Fotos de grupo con sustitución controlada: la variante selectiva magenta permite reemplazar solo a una persona marcada, sin alterar al resto de figuras de la escena.
- Creación de contenido para redes con identidades ficticias: generar variaciones de un personaje consistente a partir de una cara de referencia, manteniendo el cuerpo y la pose originales.
- Postproducción fotográfica: corregir cabezas giradas o expresiones en tomas donde el sujeto no mira a cámara, usando los pesos de Qwen Image Edit 2509/2511 entrenados para edición.
- Prototipado rápido en estudio pequeño: con Flux 2 Klein 4B y sus LoRAs de 4B se puede iterar en una GPU de consumo antes de pasar a los pesos de 9B o a Qwen para la versión final.
- Investigación en edición de imagen: servir de base para experimentos de sustitución de identidad y evaluación de sesgos, dado que los pesos y flujos son abiertos y la licencia es MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base. Los LoRA de Flux 2 Klein 4B son los más ligeros de la colección; Qwen Image 2.1 y los pesos de 9B exigen más memoria.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de los modelos base referenciados (Qwen Image 2.1, Flux 2 Klein 9B), se presume necesidad de GPU de gama alta, pero no hay cifras publicadas.
- ¿Cabe en GPU de consumo? Las variantes de Flux 2 Klein 4B son las candidatas más plausibles para GPU de consumo, aunque el autor no confirma requisitos concretos.
- Opciones de despliegue: ComfyUI es el entorno documentado (flujos JSON incluidos); la librería declarada es diffusers, por lo que también es desplegable vía pipelines de diffusers. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusión de imagen).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Modelos base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BFS (Best Face Swap) | Colección de LoRA de face/head/body swap | Qwen Image 2.1, Qwen Image Edit 2509/2511, Flux 2 Klein 4B/9B, Krea 2, LTX-2 | no aplica | MIT | Hugging Face, 143 descargas |
| Alternativas de face swap | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar el modelo base correcto para cada LoRA; mezclar familias (base, text encoder, VAE, workflow y LoRA de distinta familia) provoca fallos, según advierte el autor.
- El orden de entradas varía entre versiones: varias releases de cabeza usan primero el cuerpo y después la cara de referencia; ignorarlo degrada el resultado.
- Los ejemplos y flujos del repositorio son demostraciones, no una garantía de resultados idénticos en cada imagen.
- Riesgo de alucinación y artefactos en la generación: la sustitución de identidad puede producir inconsistencias faciales, mezclas de rasgos o pérdida de detalle en resoluciones altas.
- Sesgos conocidos: no documentados en la información disponible; al operar sobre modelos base de difusión, hereda los sesgos de estos.
- Idioma: etiquetado únicamente para inglés; los prompts en otros idiomas pueden funcionar peor.
- Restricciones de uso: licencia MIT para el código y los pesos, pero el autor pide explícitamente no usar ni compartir resultados con figuras públicas o personas sin consentimiento. El uso comercial debe además respetar las licencias de los modelos base (Qwen, FLUX, Krea, LTX), que no se detallan aquí.
- Caveat para producción: la colección está en evolución (múltiples versiones V1 a V5, variantes fusionadas y experimentales), por lo que conviene fijar una versión concreta de pesos y flujo antes de desplegar.

## Enlaces

- [Hugging Face: wolf1280/BFS-Best-Face-Swap](https://huggingface.co/wolf1280/BFS-Best-Face-Swap)
- [Guía Qwen Image 2.1 (head)](docs/qwen-image-2.1.md)
- [Guía Qwen Image 2.1 (body)](docs/qwen-image-2.1-body.md)
- [Guía Qwen Image 2.1 (body selectivo magenta)](docs/qwen-image-2.1-body-selective.md)
- [Guía Qwen Image Edit 2509/2511](docs/qwen-image-edit.md)
- [Guía Flux 2 Klein](docs/flux-2-klein.md)
- [Guía Krea 2](docs/krea-2.md)
- [Guía LTX-2 (experimental)](docs/ltx-2.md)
- [Modelo base Qwen/Qwen-Image-2.1](https://huggingface.co/Qwen/Qwen-Image-2.1)
- [Modelo base Qwen/Qwen-Image-Edit-2511](https://huggingface.co/Qwen/Qwen-Image-Edit-2511)
- [Modelo base black-forest-labs/FLUX.2-klein-9B](https://huggingface.co/black-forest-labs/FLUX.2-klein-9B)
- [Modelo base black-forest-labs/FLUX.2-klein-4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- [Modelo base krea/Krea-2-Raw](https://huggingface.co/krea/Krea-2-Raw)
