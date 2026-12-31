# wesjos/MOSS-Image-Base-RocoStyle-LoRA

## Resumen
`wesjos/MOSS-Image-Base-RocoStyle-LoRA` es un adaptador LoRA de estilo para el modelo de generacion de imagen MOSS-Image-Base de OpenMOSS, que combina un DiT denso de 5,1B de parametros con un codificador de texto Qwen3.5-9B. El LoRA reproduce una estetica concreta de "pueblo fantastico de cuento": plazas empedradas, casas con entramado de madera y tejados inclinados, interiores calidos, personajes estilizados de orejas puntiagudas y un render plano limpio con aguas de color suaves.

El adaptador se entrena solo sobre el DiT (el codificador de texto permanece congelado), con rango 32 y alfa 32, y se publica en cinco checkpoints de la misma ejecucion (pasos 2000, 2250, 2500, 2750 y 3000). Es relevante para quien quiera fijar un estilo ilustrativo coherente sin reentrenar el modelo base, y para flujos de trabajo en ComfyUI con `diffusers`. El peso del adaptador es de 149 MB por fichero y la licencia declarada es Apache-2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre DiT denso de MOSS-Image-Base; rango r32, alfa 32, 504 tensores en fp16, solo DiT |
| Parametros totales | No disponible (adaptador de 149 MB por checkpoint); modelo base: DiT denso de 5,1B + codificador de texto Qwen3.5-9B |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible (generacion text-to-image; el entrenamiento uso prompts en lenguaje natural) |
| Tipos de cuantizacion | No disponible; ficheros publicados en safetensors (fp16) y base en bf16 segun la model card |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`roco_style_mossbase_r32.safetensors`, 149 MB, y variantes por paso) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 32 y alfa 32 aplicado exclusivamente a las capas del DiT de MOSS-Image-Base, con el codificador de texto Qwen3.5-9B congelado. La ejecucion consta de 3000 pasos con un batch de una imagen y una sola cubeta de resolucion durante el entrenamiento (1360×768), learning rate de 1e-4 con AdamW8bit, precision bf16 y formulacion flowmatch. El entrenamiento se realizo sobre 111 imagenes curadas del estilo, con leyendas en lenguaje natural prefijadas por la palabra de activacion, con un dropout de 0,05.

Con 3000 pasos se completaron aproximadamente 27 epocas en 1 hora y 56 minutos sobre una unica RTX 4090, con un ritmo de unas 2,20 s por iteracion. La perdida reportada es de 0,545 de media en los ultimos 300 pasos y 0,605 en el paso final. El autor documenta la divergencia respecto a la base (sin adaptador, misma semilla, tres prompts de entrenamiento, 1024×576 reescalado a 512², diferencia absoluta media en RGB): paso 500: 20,4; paso 1000: 29,1; paso 1500: 29,5; paso 2000: 33,1; paso 2500: 30,2; paso 3000: 31,4. Los pasos 2250 y 2750 no se muestrearon, pero estan comprendidos entre los adyacentes.

## Capacidades
- Generacion text-to-image con un estilo fijado mediante la palabra de activacion `roco_style`, que debe anteponerse al prompt.
- Reproduccion de un motivo visual concreto: arquitectura de pueblo fantastico con tejados de teja, entramados de madera y arcos, interiores coloridos, personajes estilizados de orejas puntiagudas y render plano con aguas de color.
- Control parcial de la intensidad del estilo mediante la fuerza del LoRA (recomendado empezar en 1,0 y bajar a 0,8 si el efecto resulta excesivo).
- Seleccion de checkpoint intermedio (pasos 2000 a 2750) para modular cuanto se aleja el resultado de la base.
- Soporte de prompts en ingles y chino.
- Integracion en ComfyUI mediante los ficheros del modelo base (DiT, text encoder y VAE) y en pipelines de `diffusers`.
- No dispone de tool calling, modo de razonamiento, agentes, vision ni audio: es estrictamente un adaptador de generacion de imagen.

## Casos de uso
- Direccion de arte para videojuegos o demos con estetica de cuento: el adaptador fija la paleta, el trazo y la arquitectura de un "pueblo fantastico" coherente entre ilustraciones, reduciendo la deriva de estilo entre imagenes generadas.
- Generacion de fondos y escenarios 16:9 para narrativa visual: la resolucion de 1024×576 coincide con la distribucion de entrenamiento (cubeta de 1360×768), por lo que se obtienen composiciones mas fiables que a resoluciones exoticas.
- Produccion de assets de estilo uniforme en ComfyUI: con 50 pasos, guidance 3,0 y shift 5 (valores por defecto de MOSS-Image) y fuerza de LoRA 1,0, sirve como nodo de estilo dentro de un flujo mayor de composicion de escena.
- Ilustracion para libros infantiles o material de marca personal: el render plano con aguas suaves tolera bien la estilizacion y los personajes con rasgos no realistas.
- Exploracion de variantes por checkpoint: los ficheros de los pasos 2000 a 2750 permiten comparar un estilo mas contenido frente a un ajuste mas fuerte del paso 3000 (divergencia media respecto a la base de 33,1 en el paso 2000 frente a 31,4 en el paso 3000).
- Generacion de interiores y mobiliario de fantasia: el adaptador cubre explicitamente "interiores calidos y coloridos", util para fichas de localizaciones y conceptos de ambientacion.
- Prototipado rapido en una unica GPU de consumo: el adaptador cabe en 149 MB y se anade a un flujo ya soportado por una RTX 4090, de modo que el coste de probar el estilo es minimo frente a reentrenar el modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos proporcionados son las metricas de entrenamiento y divergencia frente a la base:

| Checkpoint | Pasos | Divergencia RGB media frente a la base | Tamano |
|---|---|---|---|
| roco_style_mossbase_r32_step2000 | 2000 | 33,1 | 149 MB |
| roco_style_mossbase_r32_step2250 | 2250 | no muestreado | 149 MB |
| roco_style_mossbase_r32_step2500 | 2500 | 30,2 | 149 MB |
| roco_style_mossbase_r32_step2750 | 2750 | no muestreado | 149 MB |
| roco_style_mossbase_r32 | 3000 (final) | 31,4 | 149 MB |

Marcas intermedias reportadas: paso 500: 20,4; paso 1000: 29,1; paso 1500: 29,5. La perdida media de los ultimos 300 pasos fue de 0,545.

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada. El adaptador pesa 149 MB, pero el coste de inferencia lo determina MOSS-Image-Base (DiT denso de 5,1B mas codificador de texto Qwen3.5-9B en bf16).
- GPU recomendadas: no disponibles; el propio entrenamiento se ejecuto en una unica RTX 4090 durante 1 h 56 min (aproximadamente 2,20 s por iteracion, batch 1), lo que indica que el entrenamiento del LoRA cabe en una GPU de consumo.
- Cabe en GPU de consumo: el entrenamiento del LoRA si (RTX 4090); la inferencia del modelo base completo no esta documentada en la informacion disponible.
- Opciones de despliegue: ComfyUI (ruta de uso documentada) y `diffusers`; se requiere el DiT (`moss-image-base-bf16.safetensors`), el text encoder (`moss-image-qwen3.5-9b-bf16.safetensors`) y el VAE (`moss-image-vae.safetensors`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput de inferencia: no disponibles. Ajustes oficiales de muestreo: 50 pasos, guidance 3,0, shift 5.

## Comparativa con modelos similares
| Modelo | Base / tamano | Contexto o resolucion de entrenamiento | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesjos/MOSS-Image-Base-RocoStyle-LoRA | LoRA r32 sobre DiT denso 5,1B + Qwen3.5-9B | Cubeta unica 1360×768; muestreo a 1024×576 | Sin benchmarks de calidad publicados; divergencia RGB 31,4 frente a la base en el paso 3000 | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Anima-RocoStyle-Lora (wesjos) | LoRA de estilo sobre base Anima | No disponible | No disponible | No disponible | ModelScope (`wesjos/Anima-RocoStyle-Lora`) |
| Qwen-Image-RocoStyle-Lora (wesjos) | LoRA de estilo sobre Qwen-Image | No disponible | No disponible | No disponible | ModelScope (`wesjos/Qwen-Image-RocoStyle-Lora`) |

Los dos adaptadores hermanos usan el mismo estilo entrenado por el autor sobre modelos base distintos; no hay datos publicados que permitan una comparacion cuantitativa de calidad entre ellos.

## Limitaciones y advertencias
- Sesgo de dataset reducido: el LoRA se entrena con solo 111 imagenes, lo que limita la diversidad de composiciones y puede empujar los resultados hacia los mismos motivos (pueblos, plazas, interiores).
- Riesgo de alucinacion visual: como cualquier modelo de difusion, puede generar arquitecturas o textos incoherentes; un adaptador de estilo no corrige esa tendencia.
- Alcance del estilo: el efecto solo aparece o se refuerza si el prompt empieza por la palabra de activacion `roco_style`; sin ella el adaptador puede degradar la generacion.
- Resolucion: el entrenamiento se hizo en una unica cubeta (1360×768) y se recomienda muestrear a 1024×576; composiciones muy distintas, como formatos verticales, quedan fuera de la distribucion de entrenamiento.
- Ajuste excesivo del estilo: el autor recomienda empezar con fuerza 1,0 y bajar a 0,8 si el resultado es "demasiado pesado", lo que indica riesgo de sobreestilizacion.
- Idioma: solo ingles y chino; no hay evidencia de comportamiento con prompts en castellano.
- Derechos de propiedad intelectual: el propio autor advierte que el LoRA se entreno con obras y capturas de dominio publico con fines de investigacion y creacion personal, y que no existe afiliacion oficial con el juego o marca subyacente; insta a verificar los limites legales antes de un uso comercial, pese a que la licencia del fichero es Apache-2.0.
- Cualquier uso comercial debe respetar tambien la licencia de MOSS-Image-Base y de Qwen3.5-9B, cuyo detalle no figura en esta informacion.
- Modelo sin traccion publica: 0 descargas y 0 likes en el momento de redactar la ficha, lo que implica ausencia de validacion comunitaria independiente.

## Enlaces
- Hugging Face: https://huggingface.co/wesjos/MOSS-Image-Base-RocoStyle-LoRA
- Modelo base en Hugging Face: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Adaptador hermano en ModelScope: https://www.modelscope.cn/models/wesjos/Anima-RocoStyle-Lora
- Adaptador hermano en ModelScope: https://www.modelscope.cn/models/wesjos/Qwen-Image-RocoStyle-Lora
- Licencia: https://huggingface.co/wesjos/MOSS-Image-Base-RocoStyle-LoRA/blob/main/LICENSE
