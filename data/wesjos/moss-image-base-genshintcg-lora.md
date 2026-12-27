# wesjos/MOSS-Image-Base-GenshinTCG-LoRA

## Resumen

MOSS-Image-Base-GenshinTCG-LoRA es un adaptador LoRA de estilo publicado por el usuario wesjos sobre el modelo de generacion de imagenes OpenMOSS-Team/MOSS-Image-Base (OpenMOSS, 5.1B parametros en un transformer DiT denso con un codificador de texto Qwen3.5-9B). El adaptador reproduce el estilo artistico de las ilustraciones de cartas del modo Genius Invokation TCG de Genshin Impact: personajes con colores muy saturados, vestimenta y armas de fantasia ornamentadas, motivos de estrella de cuatro puntas, composicion decorativa de marco de carta y fondos fantasticos estilizados.

El repositorio contiene seis checkpoints de una misma ejecucion de entrenamiento (pasos 1750, 2000, 2250, 2500, 2750 y el final en 3000) de un LoRA de rango 32 (alpha 32) con 149 MB por fichero en formato safetensors. El modelo se activa anteponiendo la palabra disparadora `genshintcg_style` al prompt y esta pensado para su uso en ComfyUI junto con los ficheros del modelo base (DiT en bf16, encoder de texto Qwen3.5-9B y VAE).

Es relevante porque es un ejemplo de adaptacion de estilo ligera y reproducible sobre un modelo de difusion DiT moderno: permite transferir un estilo visual concreto sin reentrenar el modelo base, con checkpoints intermedios que permiten graduar la intensidad del estilo (de 1750 a 3000 pasos) y con compatibilidad directa con flujos de trabajo de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre MOSS-Image-Base (transformer DiT denso de 5.1B parametros con encoder de texto Qwen3.5-9B) |
| Parametros totales | 149 MB por checkpoint LoRA (rango 32, alpha 32); modelo base: 5.1B parametros DiT |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los ficheros del adaptador son safetensors; el base se distribuye en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`genshintcg_mossbase_r32.safetensors`, plus checkpoints step1750 a step2750) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 entrenado sobre MOSS-Image-Base, un modelo de difusion con arquitectura DiT (Diffusion Transformer) densa de 5.1B parametros que usa un encoder de texto Qwen3.5-9B para condicionamiento textual. El LoRA se aplica como adaptador sobre el modelo base (`base_model_relation: adapter`) y se distribuye en seis checkpoints de la misma ejecucion: pasos 1750, 2000, 2250, 2500, 2750 y el final en 3000.

El entrenamiento se hizo con buckets de resolucion `[768, 1024]`. La model card reporta una metrica de desviacion respecto al modelo base (diferencia media absoluta de pixeles RGB a 512² sobre tres prompts de muestra con la misma semilla): paso 500 = 34.1, paso 1000 = 38.3, paso 1500 = 37.4, paso 2000 = 41.8, paso 2500 = 43.7, paso 3000 = 44.3. La desviacion crece de forma sostenida, de modo que los checkpoints iniciales producen un efecto de estilo mas suave y los finales lo empujan con mas fuerza.

## Capacidades

- Generacion de imagenes de ilustracion de estilo anime, con enfasis en personajes de fantasia, vestimenta y armas ornamentadas, motivos de estrella de cuatro puntas y composiciones tipo marco de carta.
- Transferencia de estilo activada mediante la palabra disparadora `genshintcg_style` antepuesta al prompt.
- Ajuste de intensidad del estilo mediante la fuerza del LoRA (valor recomendado inicial 1.0, bajar a 0.8 si el efecto es demasiado marcado) y mediante la eleccion entre checkpoints intermedios.
- Integracion con ComfyUI y con el pipeline diffusers del modelo base.
- Soporte de resoluciones 768×1024 y 1024×1024, alineadas con la distribucion de entrenamiento.
- Generacion guiada con los valores por defecto oficiales de MOSS-Image: 50 pasos, guidance 3.0, shift 5.
- Capacidades de texto, razonamiento, tool calling o agentes: no aplican, ya que es un adaptador de imagen.

## Casos de uso

- Produccion de ilustraciones de personajes con estetica de carta de TCG: el LoRA aplica composicion de marco decorativo, paleta saturada y motivos de estrella de cuatro puntas adecuados para prototipar diseños de cartas coleccionables.
- Generacion de arte conceptual para proyectos de fantasia: permite obtener ilustraciones de personajes con atuendo ornamentado y armas estilizadas que sirven como referencia visual para equipo de arte.
- Flujos de trabajo en ComfyUI para artistas e ilustradores: el adaptador se carga junto con el DiT en bf16, el encoder Qwen3.5-9B y el VAE, y se ajusta la fuerza del LoRA sin reentrenar nada.
- Exploracion de variantes de estilo mediante checkpoints intermedios: al disponer de checkpoints de 1750 a 3000 pasos, se puede elegir un efecto mas sutil (pasos iniciales) o mas intenso (paso 3000) segun el proyecto.
- Fanzines, mods y contenido de comunidad de fans de Genshin Impact: el uso previsto por el autor es investigacion y creacion personal sobre arte de juego publicamente disponible.
- Generacion de fondos fantasticos estilizados: la componente de composicion y paleta del LoRA sirve para crear backdrops de fantasia coherentes con ilustraciones de personajes.
- Pruebas de investigacion sobre adaptadores de estilo en DiT: el repositorio publica metricas de desviacion frente al base por paso, lo que permite estudiar la evolucion del efecto de estilo con el numero de pasos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la desviacion media absoluta de pixeles RGB a 512² frente al modelo base en tres prompts de muestra con la misma semilla: paso 500 = 34.1, paso 1000 = 38.3, paso 1500 = 37.4, paso 2000 = 41.8, paso 2500 = 43.7, paso 3000 = 44.3.

## Requisitos de hardware

- El adaptador LoRA ocupa 149 MB en safetensors, pero la inferencia requiere cargar el modelo base completo: DiT MOSS-Image-Base de 5.1B en bf16, encoder de texto Qwen3.5-9B en bf16 y VAE.
- VRAM estimada: no disponible en la informacion proporcionada. El autor no publica requisitos de memoria; con el DiT de 5.1B y el encoder de 9B en bf16 cabe esperar una demanda significativa, aunque no se especifica cifra.
- GPU recomendadas: no disponible. El autor indica archivos bf16 (`moss-image-base-bf16.safetensors`, `moss-image-qwen3.5-9b-bf16.safetensors`, `moss-image-vae.safetensors`) y uso en ComfyUI.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI como flujo documentado; la model card menciona tambien los ficheros de diffusers y la descarga del modelo base desde ModelScope. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un adaptador de difusion).
- Latencia y throughput: no disponibles. Los parametros de muestreo por defecto son 50 pasos con guidance 3.0 y shift 5.

## Comparativa con modelos similares

No disponible. El autor no referencia otros LoRA de estilo comparables ni se ofrecen datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Riesgo de sobreajuste o efecto excesivo: la desviacion frente al base crece hasta 44.3 en el paso 3000; el autor recomienda bajar la fuerza del LoRA a 0.8 si el resultado es demasiado marcado.
- El LoRA esta entrenado solo en buckets de resolucion `[768, 1024]`; resoluciones fuera de 768×1024 o 1024×1024 pueden degradar la calidad.
- Entrenado con arte de juego publicamente disponible; el propio autor advierte que el uso previsto es investigacion y creatividad personal.
- Genshin Impact y sus activos son marcas de miHoYo/HoYoverse; no hay afiliacion ni respaldo oficial. Para uso comercial debe verificarse por cuenta propia los derechos aplicables.
- La licencia del repositorio es Apache-2.0, pero el uso comercial del estilo derivado de arte de terceros plantea incertidumbre juridica.
- No se reportan idiomas, sesgos ni evaluaciones de calidad subjetiva; no hay datos sobre fidelidad a personajes concretos ni sobre estabilidad con prompts largos.
- El repositorio tiene 0 descargas y 0 likes, y la model card no documenta validacion externa ni revision por pares del procedimiento de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/MOSS-Image-Base-GenshinTCG-LoRA
- Modelo base en Hugging Face: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base en ModelScope: https://modelscope.cn/models/openmoss/MOSS-Image-Base
