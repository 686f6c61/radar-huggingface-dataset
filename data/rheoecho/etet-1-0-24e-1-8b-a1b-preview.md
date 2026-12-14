# RheoEcho/ETET-1.0-24E-1.8B-A1B-Preview

## Resumen

ETET-1.0-24E-1.8B-A1B-Preview es un modelo multimodal de tipo vision-language desarrollado por RheoEcho, construido sobre la arquitectura propietaria ETETMoE_LLAMA. Parte del modelo de lenguaje MiniCPM5-1B-SFT y aplica una tecnica de *dense-to-MoE sparse upcycling* para convertir las capas densas finales en capas de mezcla de expertos. El resultado se combina con un codificador visual SigLIP-HD y un conector multimodal propio para dar lugar a un modelo de aproximadamente 1.800 millones de parametros totales, de los cuales solo unos 1.000 millones se activan por token gracias al enrutamiento Top-1.

El modelo esta disenado para ejecutarse en dispositivos de borde y con recursos limitados, y el proyecto ETET persigue ademas que todo el pipeline de entrenamiento pueda completarse en hardware de baja potencia. Su ventana de contexto alcanza los 131.072 tokens, acepta imagenes de 512x512 que se proyectan en 1024 tokens visuales fijos y soporta bloques de razonamiento mediante etiquetas think.

Se trata de una version Preview: los pesos solo se han ajustado durante un numero limitado de pasos y el autor la destina explicitamente a investigacion y experimentacion comunitaria, no a produccion. La licencia es Apache-2.0 y los idiomas declarados son ingles, chino simplificado y chino tradicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ETETMoE_LLAMA (SigLIP-HD + ETETVisionConnector + ETETMoE + LlamaForCausalLM) |
| Parametros totales | ~1,8B multimodales (~1,42B en el modelo de lenguaje) |
| Parametros activos | ~1B por token (Top-1 sobre 3 expertos por capa MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF (version publicada en repo separado); no se detallan niveles concretos |
| Idiomas soportados | Ingles, chino simplificado, chino tradicional |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo de lenguaje consta de 24 capas: las capas 0 a 15 mantienen un FFN denso con la estructura estandar de LlamaForCausalLM, mientras que las capas 16 a 23 sustituyen el FFN por capas ETETMoE personalizadas. Cada capa MoE contiene 3 expertos y un router lineal sin sesgo que aplica softmax y selecciona unicamente el experto de mayor probabilidad (Top-1), de modo que cada token activa un solo experto. En total hay 24 instancias de experto en el modelo. La rama multimodal anade un codificador SigLIP-HD con procesador de imagen propio y un conector ETETVisionConnector que proyecta las caracteristicas visuales al espacio del lenguaje en el marcador de imagen, con 1024 tokens visuales fijos por imagen de 512x512.

El proceso de construccion se basa en *dense-to-MoE sparse upcycling*: se parte de los pesos de MiniCPM5-1B-SFT y se replica el FFN denso para inicializar los expertos, anadiendo el router correspondiente. La model card no especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que los pesos solo han recibido un ajuste limitado de pasos, lo que condiciona la madurez del modelo. La distribucion de pesos emplea un layout propio de ETETMoE que impide cargarlos correctamente con `LlamaForCausalLM.from_pretrained` estandar, ya que los pesos de los expertos se ignorarian; es necesario reconstruir los modulos MoE o usar el repositorio ETETMoE.

## Capacidades

- Comprension conjunta de imagen y texto (image-text-to-text) con resolucion de entrada de 512x512 y 1024 tokens visuales por imagen.
- Generacion de texto conversacional multi-turno en ingles y chino (simplificado y tradicional).
- Razonamiento explicito mediante bloques de etiquetas think, utiles para tareas que requieren trazas intermedias.
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Capacidad de ejecucion en dispositivos de borde gracias a su reducido numero de parametros activos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso mas alla de los bloques think: no disponible en la informacion proporcionada.
- Capacidades de audio o video: no disponibles.

## Casos de uso

- Asistente conversacional multimodal en dispositivos de borde: con ~1B parametros activos y pesos BF16 de unos 3,7 GB, el modelo puede desplegarse en equipos con recursos limitados para responder preguntas sobre imagenes capturadas por la camara del dispositivo.
- Descripcion y analisis de imagenes en aplicaciones de accesibilidad: el modelo recibe una imagen de 512x512 proyectada en 1024 tokens y genera descripciones en ingles o chino, lo que permite construir lectores de pantalla asistidos.
- Procesamiento de documentos largos con soporte visual: la ventana de 131.072 tokens permite ingerir contratos o informes extensos junto con sus figuras y responder preguntas concretas sobre el contenido combinado.
- Prototipado de investigacion en arquitecturas MoE: al ser una version Preview con licencia Apache-2.0 y codigo de inferencia publicado, sirve para experimentar con enrutamiento Top-1 y upcycling denso a MoE sin depender de modelos cerrados.
- Educacion y experimentacion en hardware modesto: el proyecto ETET prioriza que el pipeline completo, incluido el entrenamiento, funcione en equipos de baja potencia, lo que lo hace util en laboratorios docentes.
- Traduccion y asistencia bilingue ingles-chino en contextos visuales: menus, carteles o capturas de pantalla pueden interpretarse y explicarse en el otro idioma soportado.
- Integracion en demos comunitarias y evaluaciones comparativas de modelos pequenos multimodales, dado su caracter experimental y su publicacion en formato safetensors y GGUF.

## Benchmarks y rendimiento

La model card menciona una seccion de evaluacion con MMLU en configuracion 5-shot y 57 asignaturas sobre la ruta solo texto, medida con las herramientas de ETETMoE, pero el contenido citado se interrumpe antes de mostrar los resultados numericos. No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,6 GB solo para pesos (1,8B parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica conviene reservar entre 5 y 8 GB.
- VRAM estimada en cuantizacion GGUF de 4 bits: en torno a 1,2-1,5 GB de pesos, con margen adicional para el codificador visual y el contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores para inferencia comoda en BF16; A100 o H100 no son necesarias por el reducido tamano del modelo.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas en BF16 y en GPUs de 4-6 GB con cuantizacion GGUF.
- Opciones de despliegue: repositorio ETETMoE con `infer_tui.py` para chat por terminal; carga manual mediante Transformers reconstruyendo los modulos MoE; llama.cpp a traves de los GGUF publicados, aunque el autor advierte que el codigo de adaptacion aun no se ha fusionado en el repositorio upstream de llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Estado |
|---|---|---|---|---|---|
| ETET-1.0-24E-1.8B-A1B-Preview | ~1,8B totales / ~1B activos | 131.072 | Imagen + texto | Apache-2.0 | Preview, sin benchmarks publicados |
| MiniCPM5-1B-SFT (modelo base) | ~1B densos | no disponible | Texto | no disponible en la informacion | Publicado por OpenBMB |
| Alternativas multimodales de ~2B | no disponible | no disponible | Imagen + texto | no disponible | no disponible |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base MiniCPM5-1B-SFT, del que ETET hereda la torre de lenguaje antes del upcycling a MoE.

## Limitaciones y advertencias

- Version Preview: los pesos solo se han ajustado durante un numero limitado de pasos y el autor desaconseja explicitamente su uso en produccion.
- Riesgo elevado de alucinacion y de respuestas incompletas por el escaso ajuste recibido.
- Cobertura linguistica limitada a ingles y chino; no se declara soporte de castellano ni de otras lenguas.
- El layout de pesos ETETMoE no es compatible con la carga estandar de Transformers; una carga incorrecta descarta silenciosamente los pesos de los expertos y degrada la calidad sin aviso.
- El soporte en llama.cpp requiere codigo no fusionado en upstream, lo que complica el despliegue con herramientas estandar.
- No se han publicado datos de sesgos, evaluaciones de seguridad ni resultados de benchmarks verificables.
- La licencia Apache-2.0 permite uso comercial, pero el estado experimental del modelo hace arriesgada cualquier aplicacion en produccion sin una evaluacion propia exhaustiva.
- El contexto de 131.072 tokens es una especificacion declarada; no se documenta la degradacion del rendimiento en longitudes proximas al maximo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RheoEcho/ETET-1.0-24E-1.8B-A1B-Preview
- Version GGUF: https://huggingface.co/RheoEcho/ETET-1.0-24E-1.8B-A1B-Preview-GGUF
- Repositorio ETETMoE: https://github.com/RheoEcho-Studio/ETETMoE
- Modelo base MiniCPM5-1B-SFT: https://huggingface.co/openbmb/MiniCPM5-1B
