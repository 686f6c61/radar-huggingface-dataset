# wesjos/MOSS-Image-Base-SexyFeet-LoKr

## Resumen

MOSS-Image-Base-SexyFeet-LoKr es un adaptador LoKr (Kronecker product) publicado por el usuario wesjos sobre el modelo de difusion de imagenes MOSS-Image-Base, desarrollado por OpenMOSS. El adaptador especializa el modelo base en un concepto ilustrado concreto, activado mediante la palabra clave `sexyfeet_nsfw`, y esta pensado para flujos de generacion texto-a-imagen en ComfyUI.

El modelo base es un DiT denso de 5.100 millones de parametros acompanado de un codificador de texto Qwen3.5-9B. El adaptador es de rango completo (full-rank, factor 8), con 504 tensores en fp16 repartidos en 42 bloques del DiT, y ocupa 149 MB por checkpoint. Se ha entrenado sobre un conjunto de 30 ilustraciones anotadas con descripciones en lenguaje natural, con 3000 pasos totales y checkpoints intermedios cada 250 pasos.

Su relevancia es acotada: no es un modelo generalista, sino un ejemplo tecnico de adaptacion de bajo rango sin rango bajo (LoKr) sobre un DiT moderno, con pesos publicados y metricas de deriva respecto al modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el contenido es de caracter adulto (NSFW), lo que condiciona fuertemente su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoKr full-rank (factor 8) sobre DiT denso de 5.1B con codificador de texto Qwen3.5-9B |
| Parametros totales | 149 MB por archivo de adaptador en fp16 (504 tensores); modelo base: 5.1B en DiT + 9B en text encoder |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagenes; la ventana depende del codificador de texto Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base se distribuye en bf16 |
| Idiomas soportados | No disponible (las etiquetas del modelo no declaran idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tensores `lokr_w1`, `lokr_w2`, `alpha`); no es PEFT LoRA (`lora_A`/`lora_B`) |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente a las proyecciones del DiT: 42 bloques con las proyecciones `proj.qkv` (fusionada), `proj.o`, `proj.ffn_up_gate` y `proj.ffn_down`, cada una con su terna `lokr_w1`, `lokr_w2` y `alpha`. El total son 504 tensores en fp16. La descomposicion LoKr usa factor 8 y rango completo (`lokr_full_rank: true`), por lo que funciona como una alternativa sin cuantizacion de rango a LoRA. El codificador de texto permanece congelado durante el entrenamiento.

El entrenamiento se realizo con `flowmatch`, resolucion 1024, batch size 1, tasa de aprendizaje 1e-4, optimizador AdamW8bit y precision bf16. Se ejecutaron 3000 pasos (aproximadamente 100 epocas) sobre 30 ilustraciones con captions en lenguaje natural prefijados por la palabra clave y un dropout de caption de 0.05. El coste fue de 1 h 51 m 48 s en una unica RTX 4090, con unos 2,24 s por iteracion y unos 14 GiB de VRAM. La perdida final es 0.252 y la media de los ultimos 300 pasos es 0.312.

Se publican cinco checkpoints: los pasos 2000, 2250, 2500, 2750 y el final (3000), todos de 149 MB. La deriva frente a la linea base sin adaptador, medida como diferencia absoluta media de pixeles RGB sobre 3 prompts de entrenamiento con la misma semilla (1024² reducido a 512²), crece con el entrenamiento: 27.6 en el paso 500, 30.6 en el 1000, 38.0 en el 1500, 31.3 en el 2000, 34.6 en el 2500 y 40.9 en el 3000 (2250 y 2750 no se muestrearon). Los archivos publicados incluyen una limpieza: se elimino un `alpha` saturado a `inf` en fp16 y las claves duplicadas `proj.{q,k,v}.alpha`, y se restauro `proj.qkv.alpha` con valor finito 1.0. Los tensores `lokr_w1`/`lokr_w2` son identicos bit a bit a la salida del entrenamiento.

## Capacidades

- Generacion de imagenes texto-a-imagen con el modelo base MOSS-Image-Base, condicionada por la palabra clave `sexyfeet_nsfw` al inicio del prompt.
- Especializacion de un concepto ilustrado concreto (el conjunto de entrenamiento `super_feet` de 30 imagenes), no capacidades generales nuevas.
- Compatible con el cargador nativo de LoRA de ComfyUI (`LoraLoaderModelOnly`), que interpreta los tensores `lokr_w1`/`lokr_w2`/`alpha`.
- Ajuste de intensidad del adaptador entre 0.6 y 1.0 (valor recomendado inicial: 0.9) para graduar el efecto del concepto.
- Control de la deriva respecto al modelo base mediante la eleccion del checkpoint (pasos 2000 a 3000).
- No contempla tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada; es un adaptador de generacion de imagen.
- El promotor indica que no representa ninguna marca ni franquicia de terceros.

## Casos de uso

- Investigacion sobre adaptacion LoKr en DiTs: el repositorio sirve como referencia reproducible de un entrenamiento LoKr full-rank sobre un DiT de 5.1B, con hiperparametros, coste de computo (1 h 51 m en RTX 4090) y curvas de deriva frente al modelo base.
- Estudio comparativo LoKr frente a LoRA: al incluir los tensores `lokr_w1`/`lokr_w2` en lugar de `lora_A`/`lora_B`, permite validar el soporte de cargadores LyCORIS/ComfyUI y medir diferencias de fidelidad y tamano de adaptador (149 MB).
- Flujos creativos personales de ilustracion en ComfyUI: se descargan `moss-image-base-bf16.safetensors`, `moss-image-qwen3.5-9b-bf16.safetensors` y `moss-image-vae.safetensors`, se carga el LoKr con `LoraLoaderModelOnly` a fuerza 0.9 y se genera a 1024×1024 con 50 pasos, guidance 3.0 y shift 5.
- Experimentacion con intensidad del adaptador: ajustar la fuerza entre 0.6 y 1.0, o seleccionar checkpoints tempranos (paso 2000) frente a tardios (paso 3000), para obtener variaciones mas suaves o mas marcadas del concepto.
- Pruebas de integracion de adaptadores no PEFT: el archivo es un caso de prueba real para verificar si un pipeline de difusion (diffusers, ComfyUI) reconoce correctamente `lokr_w1`/`lokr_w2`/`alpha` frente a los tensores PEFT habituales.
- Auditoria de contenido y politicas: el caracter NSFW del adaptador permite construir casos de prueba para filtros de moderacion y clasificadores de contenido en plataformas de generacion de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta una medida de deriva respecto al modelo base (diferencia absoluta media de pixeles RGB sobre 3 prompts de entrenamiento con la misma semilla): paso 500 = 27.6, paso 1000 = 30.6, paso 1500 = 38.0, paso 2000 = 31.3, paso 2500 = 34.6, paso 3000 = 40.9.

## Requisitos de hardware

- VRAM del adaptador: 149 MB en fp16, despreciable; el coste real lo determina el modelo base (DiT de 5.1B mas text encoder Qwen3.5-9B).
- Entrenamiento: 14 GiB de VRAM y unos 2,24 s por iteracion en una unica RTX 4090, segun el autor.
- Inferencia: no hay datos publicados de VRAM para el modelo base con este adaptador; con bf16 y el codificador de 9B cabe en GPU de 24 GB o superiores, aunque el autor no reporta cifras.
- GPU recomendadas: RTX 4090 (usada para el entrenamiento); para inferencia se espera RTX 4090, A100 u H100 por el tamano del DiT y del text encoder, aunque no hay mediciones publicadas.
- Despliegue: ComfyUI con `LoraLoaderModelOnly` (soporte nativo de `.lokr_w1`/`.lokr_w2`/`alpha`), o cargadores al estilo LyCORIS. Las herramientas que esperan tensores PEFT (`lora_A`/`lora_B`) no cargaran el archivo.
- Parametros de generacion recomendados: 50 pasos, guidance 3.0, shift 5 (valores por defecto oficiales de MOSS-Image), resolucion 1024×1024.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del adaptador | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesjos/MOSS-Image-Base-SexyFeet-LoKr | LoKr full-rank (factor 8) sobre MOSS-Image-Base | 149 MB (504 tensores fp16) | 1024×1024 en entrenamiento | Apache-2.0 | Hugging Face, diffusers/ComfyUI |
| Adaptador LoRA PEFT equivalente (hipotetico) | LoRA (PEFT) | No disponible | No disponible | No disponible | Requiere conversor de tensores |
| OpenMOSS-Team/MOSS-Image-Base (modelo base) | DiT denso 5.1B + Qwen3.5-9B | No aplica | Sin adaptador | No disponible en esta ficha | ComfyUI (bf16) y ModelScope |

No se dispone de datos publicados de rendimiento comparado con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Contenido adulto (NSFW): el adaptador genera imagenes de caracter adulto y solo debe usarse con fines de investigacion y creacion personal segun el propio autor.
- Conjunto de entrenamiento minimo: 30 imagenes con captions en lenguaje natural; el concepto puede sobreajustarse y degradar la diversidad de la generacion del modelo base.
- Compatibilidad de formato: es un LoKr (`lokr_w1`/`lokr_w2`/`alpha`), no un LoRA PEFT; las herramientas que esperan `lora_A`/`lora_B` fallaran al cargarlo.
- Proyecciones afectadas: el adaptador solo modifica `proj.qkv`, `proj.o`, `proj.ffn_up_gate` y `proj.ffn_down` del DiT; el codificador de texto permanece congelado y no responde al concepto.
- Deriva acumulada: la diferencia frente al modelo base crece con los pasos (hasta 40.9 en la metrica del autor en el paso 3000), por lo que los checkpoints finales alteran notablemente el estilo del base.
- Licencia: Apache-2.0 en el adaptador, pero el autor exige verificar derechos y politicas para uso comercial y prohibe redistribuir las imagenes de entrenamiento.
- Sin datos de benchmarks, idiomas ni cuantizacion; el repositorio no declara el comportamiento multilingue del prompt.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin comunidad de validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/MOSS-Image-Base-SexyFeet-LoKr
- Modelo base (Hugging Face): https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base (ModelScope): https://modelscope.cn/models/openmoss/MOSS-Image-Base
