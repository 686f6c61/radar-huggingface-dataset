# SketchyAI/tintin-flux3-klein-LoRA

## Resumen

Tintin Comic · FLUX 3 Klein · LoRA es un adaptador LoRA de rango 64 entrenado por SketchyAI sobre el modelo base black-forest-labs/flux-3-image-klein-base, un modelo de difusion texto-a-imagen de la familia FLUX 3 de Black Forest Labs. El adaptador esta disenado para reproducir un estilo de ilustracion de comic europeo de linea clara: contornos negros precisos, colores planos y caras expresivas y simplificadas, inspirado en el universo de Tintin. No es un modelo completo, sino un adaptador que debe cargarse junto al modelo base y sus componentes auxiliares (text encoder y VAE).

El adaptador se entreno con 3.000 actualizaciones del optimizador usando el trainer ostris/ai-toolkit, con una prompt de activacion concreta (`tintin_comic`) que debe preceder a la descripcion de la escena. El repositorio incluye unicamente el fichero de pesos del adaptador (unos 321,3 MB, 160.628.736 parametros entrenables), no los pesos del modelo base. El autor publica tambien una version fusionada en BF16 y exportaciones GGUF en Q8_0, Q6_K y Q4_K.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador de estilo de nicho con instrucciones de prompting y parametros de generacion reproducibles; por otro, sirve como ejemplo de como se estructura hoy la distribucion de adaptadores sobre modelos de difusion de gran tamano, con licencia comunitaria y separacion entre adaptador, transformer, text encoder y VAE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el diffusion transformer de FLUX 3 Image Klein Base |
| Parametros totales | 160.628.736 parametros entrenables en el adaptador (el modelo base no se incluye) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | Adaptador en BF16; el autor publica exportaciones GGUF del transformer en Q8_0, Q6_K y Q4_K |
| Idiomas soportados | en, fr (segun metadatos de la model card) |
| Licencia | flux-kommunity-license (licencia comunitaria de FLUX) |
| Formato de pesos | safetensors (`tintin-flux3-klein-lora.safetensors`), exportacion nativa de AI Toolkit para FLUX 3; GGUF en el repo hermano |
| Rango / alpha LoRA | 64 / 64 |
| Precisión de entrenamiento | BF16 |
| Actualizaciones de entrenamiento | 3.000 |
| Prompt de activacion | `tintin_comic` |
| SHA-256 del adaptador | 57b133b79123dde1171141e040edd2cf1acfa63ea2c4344beb6c5f71cd00185c |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre FLUX 3 Image Klein Base, un modelo de difusion con transformer (diffusion transformer) para generacion de imagenes a partir de texto. La LoRA tiene rango 64 y alpha 64, con 160.628.736 parametros entrenables en BF16. Se entreno con el trainer ostris/ai-toolkit (commit 73ebae13a468942ded8b47991b5d56eeeea25c36) durante 3.000 actualizaciones del optimizador; el checkpoint publicado corresponde a esas 3.000 actualizaciones. La model card no detalla la composicion del dataset de entrenamiento, el numero de imagenes ni si hubo tecnicas de regularizacion o aumento de datos.

El adaptador no incluye el text encoder ni el VAE, que son componentes separados y deben cargarse desde el modelo base. El autor indica que el fichero no es un directorio PEFT generico, sino una exportacion nativa de AI Toolkit para FLUX 3, por lo que requiere un loader compatible. La fuerza recomendada de partida es 0,85, coincidente con la version fusionada publicada por separado. El autor advierte explicitamente que este es el checkpoint Klein Base, no el checkpoint destilado por pasos, lo que condiciona los parametros de muestreo.

## Capacidades

- Generacion de imagenes texto-a-imagen con estilo de comic de linea clara: contornos negros precisos, colores planos y rostros expresivos simplificados.
- Generalizacion de personajes: la model card muestra una hoja de personajes con distintas edades, tonos de piel, peinados, vestimentas y profesiones, manteniendo el estilo aprendido.
- Prompting basado en escenas: funciona mejor con descripciones completas de sujeto, accion, ropa, entorno, composicion e iluminacion.
- Composicion de retrato y escena: el autor recomienda 768x768 para formato cuadrado y 768x1024 para retrato.
- Soporte de multiples semillas: el autor sugiere comparar semillas y fuerzas del adaptador para cada prompt.
- Idiomas de prompting: ingles y frances segun los metadatos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking; es un modelo generativo de imagen, no un LLM.

## Casos de uso

- Ilustracion editorial de estilo comic: usar `tintin_comic` al inicio del prompt para generar viñetas o ilustraciones con linea clara y color plano destinadas a articulos, fanzines o material divulgativo, ajustando la fuerza del adaptador entre 0,7 y 0,9 para controlar la intensidad del estilo.
- Creacion de hojas de personajes: describir directamente la apariencia de cada personaje (edad, tono de piel, peinado, vestuario, profesion) sin mencionar a Tintin como sujeto, para obtener un elenco coherente estilisticamente en una misma sesion.
- Prototipado de storyboards: generar escenas completas con composicion e iluminacion descritas, utiles para previsualizar secuencias antes de produccion, con 50 pasos y CFG 3,5 como punto de partida.
- Pruebas de generalizacion de estilo: evaluar como un estilo aprendido se transfiere a sujetos diversos, comparando semillas y fuerzas del adaptador para estudiar sesgos de representacion.
- Material educativo sobre modelos de difusion: usar el adaptador como ejemplo practico de LoRA de rango 64 sobre un diffusion transformer, con configuracion de entrenamiento documentada y SHA-256 verificable.
- Integracion en pipelines de generacion por lotes: cargar el adaptador junto al modelo base en un runtime compatible con FLUX 3 y automatizar la generacion de variaciones con semillas registradas para reproducibilidad.
- Experimentacion con cuantizacion: usar las exportaciones GGUF (Q8_0, Q6_K, Q4_K) del repo hermano para comparar calidad y consumo de memoria en distintos runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, comparativas humanas) ni comparaciones numericas con otros adaptadores o modelos. Los parametros de generacion indicados (768x768, 50 pasos, CFG 3,5) son puntos de partida, no un optimo establecido por benchmark, segun el propio autor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador pesa unos 321,3 MB, pero requiere cargar el diffusion transformer de FLUX 3 Image Klein Base, el text encoder y el VAE, cuyo consumo conjunto no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible. El autor no especifica GPU objetivo ni minimos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; depende del modelo base y de la cuantizacion elegida (las exportaciones GGUF Q4_K reducen el peso del transformer frente a BF16).
- Opciones de despliegue: loader compatible con la exportacion nativa de AI Toolkit para FLUX 3; el repo hermano GGUF esta pensado para runtimes compatibles con FLUX 3 image. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de difusion.
- Latencia y throughput: no disponibles. Dependen del runtime, scheduler, text encoder, cuantizacion y hardware; el autor advierte que cambiar cualquiera de estos factores altera el resultado incluso con la misma semilla.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SketchyAI/tintin-flux3-klein-LoRA | LoRA de estilo sobre FLUX 3 Klein Base | 160,6 M entrenables (adaptador) | no aplica | flux-kommunity-license | Hugging Face; repo de 0,3 GB; versiones merged BF16 y GGUF |
| SketchyAI/tintin-flux3-klein-merged | Transformer con adaptador fusionado a 0,85 | no disponible | no aplica | flux-kommunity-license | Hugging Face (repo hermano) |
| SketchyAI/tintin-flux3-klein-GGUF | Exportaciones GGUF del transformer (Q8_0, Q6_K, Q4_K) | no disponible | no aplica | flux-kommunity-license | Hugging Face (repo hermano) |
| black-forest-labs/flux-3-image-klein-base | Modelo base de difusion texto-a-imagen | no disponible | no aplica | licencia de FLUX (segun repo base) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con adaptadores de estilo alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere el modelo base FLUX 3 Image Klein Base, su text encoder y su VAE, y un loader compatible con la exportacion nativa de AI Toolkit.
- La licencia flux-kommunity-license impone restricciones que deben revisarse antes de cualquier uso comercial; el autor no concede derechos sobre el universo Tintin ni representa un producto oficial de los titulares de derechos.
- Riesgo de alucinacion visual y de artefactos: como todo modelo de difusion, puede generar detalles incoherentes, texto ilegible o anatomias incorrectas; el autor recomienda evitar lettering y bocadillos en el prompt.
- Sesgos de representacion: aunque la model card muestra diversidad de personajes, no se documenta la composicion del dataset ni se han publicado evaluaciones de sesgo.
- El estilo aprendido puede dominar en exceso con fuerzas altas; el autor sugiere 0,85 como punto de partida y comparar fuerzas y semillas.
- Sensibilidad al runtime: cambiar scheduler, text encoder o cuantizacion altera el resultado incluso con la misma semilla, lo que complica la reproducibilidad entre entornos.
- No es el checkpoint destilado por pasos: los parametros de muestreo recomendados (50 pasos) corresponden al checkpoint Klein Base.
- Idiomas de prompting limitados a ingles y frances segun los metadatos; el rendimiento en otros idiomas no esta documentado.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/SketchyAI/tintin-flux3-klein-LoRA
- Version fusionada BF16: https://huggingface.co/SketchyAI/tintin-flux3-klein-merged
- Exportaciones GGUF: https://huggingface.co/SketchyAI/tintin-flux3-klein-GGUF
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Trainer AI Toolkit (commit usado): https://github.com/ostris/ai-toolkit/tree/73ebae13a468942ded8b47991b5d56eeeea25c36
- Descarga directa del adaptador: `hf download SketchyAI/tintin-flux3-klein-LoRA tintin-flux3-klein-lora.safetensors --local-dir ./tintin-lora`
