# porridgec/Draconia

## Resumen

Draconia es un archivo de LoRA de personaje para el modelo de generacion de imagen a texto Qwen-Image-2.1, desarrollado por el usuario porridgec y publicado en Hugging Face bajo el identificador porridgec/Draconia. Se trata de un adaptador (adapter) que no funciona de forma autonoma: requiere cargar el modelo base Qwen/Qwen-Image-2.1 junto con su codificador de texto y su VAE.

El archivo recopila seis generaciones de entrenamiento (de v1 a v6) centradas en la consistencia facial de un personaje ficticio llamado Draconia, con enfasis en formato panoramico cinematografico 16:9 (1536x864) y en el llamado zero-gender-word trigger binding, es decir, la capacidad de activar el personaje con la sola palabra clave Draconia sin necesidad de pronombres de genero en el prompt. La version recomendada es draconia_v6_step1200.safetensors, con fuerza de LoRA 0.85.

Su relevancia actual reside en que documenta de forma poco habitual un caso de deriva de identidad en LoRA de personaje (en v5 el mismo seed generaba un hombre barbudo) y propone una mitigacion verificada con evaluacion ciega de cuatro puertas sobre 64 frames nuevos. El modelo esta limitado a investigacion y uso no comercial por la licencia Qwen Research del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de difusion Qwen/Qwen-Image-2.1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen); el codificador de texto asociado es qwen3vl_8b_int8_convrot |
| Tipos de cuantizacion | El LoRA se distribuye en safetensors; el modelo base admite bf16 e int8_convrot segun la documentacion de Comfy-Org |
| Idiomas soportados | en, zh (prompts en ingles y chino) |
| Licencia | qwen-research (etiquetada como other); uso no comercial |
| Formato de pesos | safetensors (compatible con ComfyUI / LoraLoaderModelOnly) |
| Tamano del repositorio | 4.0 GB |
| Libreria | comfyui |
| Pipeline | text-to-image |
| Modelo base | Qwen/Qwen-Image-2.1 |
| Checkpoint recomendado | draconia_v6_step1200.safetensors |
| Palabra de activacion | Draconia (sin pronombres de genero obligatorios en v6) |
| Fuerza de LoRA recomendada | 0.85 |
| Resolucion recomendada | 1536x864 (16:9) |
| Sampler / Scheduler | euler / simple |
| Steps / CFG | 25 / 1.0 |
| Descargas / Likes | 0 / 0 |
| Fecha de creacion | 2026-12-22 |
| Ultima actualizacion | 2027-01-01 |

## Arquitectura y entrenamiento

Draconia no es un modelo completo, sino un adaptador LoRA de personaje entrenado sobre Qwen/Qwen-Image-2.1. En ComfyUI se carga mediante el nodo LoraLoaderModelOnly con strength_model 0.85, junto con el UNet qwen_image_2.1_bf16.safetensors (o su variante int8_convrot para VRAM reducida), el codificador de texto qwen3vl_8b_int8_convrot.safetensors de tipo qwen_image, el VAE qwen_image_2.1_vae_bf16.safetensors y el nodo de cache QwenImage21Cache con dtype default.

El detalle de entrenamiento mas destacable de la version v6 es el cambio en la estrategia de captions: se reutilizaron exactamente las mismas 24 imagenes que en v5, pero se eliminaron todos los tokens de genero (0 de 24 filas) y se aplico un muestreo neutral determinista en tres niveles (20 % solo con la palabra clave, 25 % neutral corto y 55 % neutral completo, con seed 42). El objetivo era corregir la fuga de pronombres observada en v5, donde el prompt Draconia a secas derivaba en un hombre adulto barbudo con los mismos pendientes ovales en el seed 951021. Las cifras de la evaluacion indican que el ajuste funciona: la similitud facial SFace sube de 0.2485 en v5 a 0.5491 en v6 con el mismo seed y prompt. No se dispone de informacion sobre el numero de pasos de entrenamiento, la tasa de aprendizaje ni el dataset completo mas alla de esas 24 imagenes por generacion.

## Capacidades

- Generacion de imagenes a texto con identidad de personaje consistente (consistencia facial y de accesorios entre escenas).
- Encuadre cinematografico panoramico 16:9 a 1536x864 como resolucion objetivo del autor.
- Activacion mediante palabra clave unica (Draconia) sin requerir pronombres de genero en el prompt.
- Edicion de atributos como el peinado: la puerta 4 de la evaluacion mide la capacidad de cambiar el pelo por defecto (resultado parcial, 2 de 4).
- Prompts en ingles y chino, heredando el soporte multilingue del codificador qwen3vl_8b.
- Renderizado de texto en imagen: la antologia de Ano Nuevo 2027 evalua la frase "Happy New Year 2027", aunque solo se renderizo con nitidez en 1 de 20 prompts de texto.
- Compatibilidad nativa con ComfyUI v0.49.0, con flujos JSON para WebUI y API disponibles en el sitio del autor.
- No se mencionan capacidades de tool calling, agentes, vision ni audio, dado que es un adaptador de generacion de imagen.

## Casos de uso

- Investigacion de consistencia de personaje en LoRA: el repositorio incluye protocolo de evaluacion ciega de cuatro puertas y una comparativa interactiva de cuatro generaciones, util para estudiar deriva de identidad con prompts sin adjetivos de genero.
- Ilustracion narrativa de formato panoramico: generar fotogramas 1536x864 a partir de prompts de escena, empleando la palabra clave Draconia y la fuerza 0.85 recomendada para mantener la fisonomia entre planos.
- Trabajo de fanwork personal sin animo de lucro: la licencia Qwen Research restringe el uso comercial, por lo que el caso legitimo es la produccion de arte propio o comisionado sin explotacion comercial.
- Estudio del efecto de los captions en el sesgo de genero: v5 y v6 comparten las mismas 24 imagenes y difieren solo en la eliminacion de pronombres, lo que constituye un caso controlado para replicar en otros LoRA de personaje.
- Evaluacion de la fidelidad de texto renderizado en imagen: con la antologia de 50 imagenes y su recuento de aciertos de texto (1 de 20), sirve como referencia minima para calibrar expectativas en prompts con rotulos.
- Flujos de ComfyUI reutilizables: los grafos WebUI y API publicados permiten integrar el adaptador en pipelines de generacion por lotes mediante la API de ComfyUI.
- Comparativa de generaciones en un mismo seed: la tabla de duelo CLIP entre v2, v4.1, v5 y v6 (192 frames) permite seleccionar la version adecuada segun la prioridad (parecido facial frente a luminosidad y estabilidad).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas propias del autor que si constan son las siguientes:

| Prueba | Metrica | Resultado |
|---|---|---|
| Evaluacion ciega v6 de 4 puertas (64 frames) | Veredicto global | V6_PARTIAL_NEEDS_REVIEW (pasa 3 de 4) |
| Puerta 1: deriva con palabra clave (22 frames) | wrong_person / male_drift / hard_fail | 0 / 0 / 0 (PASS) |
| Puerta 2: identidad y exposicion frente a v5 | Delta SF / Delta gris | +0.0110 / -2.14 (PASS) |
| Puerta 3: continuidad entre escenas (Bloque B) | Similitud | 0.5994 frente a 0.6165 de v5 (PASS) |
| Puerta 3: continuidad en escena no vista (Bloque C) | Similitud | 0.5603 frente a 0.5174 de v5 (+0.0429) |
| Puerta 4: editabilidad del pelo (Bloque D) | Aciertos | 2 de 4 frente a umbral de 3 (FAIL) |
| Deriva de identidad v5 frente a v6 (seed 951021) | SFace | 0.2485 (v5) frente a 0.5491 (v6) |
| Benchmark de imitacion de 4 generaciones (192 frames) | Du一所 CLIP v6 frente a v4.1 | 16 de 24 (14 de 24 para v5) |
| Coste de eliminar pronombres en v6 | Delta CLIP | -0.0024 |
| Antologia Ano Nuevo 2027 (50 imagenes) | Cerradura de identidad | 50 de 50 sin deriva de genero ni de persona |
| Antologia Ano Nuevo 2027 | Revision manual | 23 aprobadas / 27 marcadas |
| Antologia Ano Nuevo 2027 | Texto "Happy New Year 2027" nitido | 1 de 20 prompts de texto |

## Requisitos de hardware

- El LoRA en si ocupa parte de un repositorio de 4.0 GB; la mayor parte del peso corresponde a las variantes del adaptador y los activos del archivo.
- El requisito real de VRAM lo impone el modelo base Qwen/Qwen-Image-2.1 junto con el codificador de texto qwen3vl_8b y el VAE, ya que el LoRA se carga sobre el UNet.
- El autor ofrece dos rutas: UNet en bf16 (qwen_image_2.1_bf16.safetensors) o UNet cuantizado a int8 (qwen_image_2.1_int8_convrot.safetensors) para equipos con menos VRAM. No se especifican cifras de VRAM concretas en la informacion disponible.
- No se indican GPU recomendadas (A100, H100, RTX 4090, etc.) ni se confirma si cabe en GPU de consumo; solo se menciona la variante int8 como opcion para VRAM reducida.
- Opciones de despliegue: ComfyUI v0.49.0 con el grafo y los nodos indicados (UNETLoader, LoraLoaderModelOnly, QwenImage21Cache). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de adaptador.
- Notas de ejecucion criticas: mantener weight_dtype en default en UNETLoader y dtype en default en QwenImage21Cache; no pasar --normalvram (el flag fue eliminado en ComfyUI v0.49.0 y provoca un cierre inesperado); no activar fp8_e4m3fn_fast ni --fast fp8_matrix_mult fp16_accumulation, que segun el autor causan recorte de activaciones y ruido puro.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|---|
| Draconia v6 | LoRA de personaje | Qwen/Qwen-Image-2.1 | no disponible | no aplica | qwen-research (no comercial) | Hugging Face, 0 descargas, 0 likes | SFace 0.5491 con prompt sin genero; 3 de 4 puertas superadas |
| Draconia v5 | LoRA de personaje | Qwen/Qwen-Image-2.1 | no disponible | no aplica | qwen-research | Incluido en el mismo archivo | SFace 0.2485 en el mismo seed; deriva a hombre barbudo |
| Draconia v4.1 | LoRA de personaje | Qwen/Qwen-Image-2.1 | no disponible | no aplica | qwen-research | Incluido en el mismo archivo | Buen parecido facial pero imagenes mas oscuras (gray_mae aprox. 33.5) |
| Draconia v2 | LoRA de personaje | Qwen/Qwen-Image-2.1 | no disponible | no aplica | qwen-research | Incluido en el mismo archivo | Mayor numero de marcas de deriva visual con prompts sin genero |

No se dispone de datos de otros LoRA de personaje comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso comercial prohibido: el modelo base Qwen/Qwen-Image-2.1 esta bajo Qwen Research License y el autor declara explicitamente que solo admite fanwork personal y no comercial.
- Uso de investigacion: el repositorio esta etiquetado como research y non-commercial, por lo que no debe desplegarse en productos.
- Deriva de identidad sin la palabra clave o con fuerza incorrecta: la deriva documentada en v5 (hombre barbudo con el mismo seed) muestra la sensibilidad del adaptador; el autor fija strength 0.85 y trigger Draconia.
- La puerta 4 de evaluacion falla: la editabilidad del peinado solo se logra en 2 de 4 casos, con una ligera preferencia por el pelo suelto por defecto al omitir palabras de pelo en 11 filas.
- Renderizado de texto pobre: en 19 de 20 prompts con rotulo, la frase "Happy New Year 2027" no se genero con nitidez.
- Revision manual: 27 de 50 imagenes de la antologia de Ano Nuevo fueron marcadas, aunque la identidad se mantuvo en el 100 %.
- Restricciones de contextos y errores de ejecucion: no usar --normalvram en ComfyUI v0.49.0, ni fp8_e4m3fn_fast ni los flags de multiplicacion matriz FP8; y no cambiar weight_dtype ni dtype del nodo de cache respecto al valor default.
- Sesgos: no hay informacion publicada sobre sesgos demograficos; el propio caso v5 sugiere una fuerte dependencia de los tokens de genero en los captions.
- Riesgo de alucinacion: siendo un modelo de generacion de imagen, el riesgo equivale a deriva de identidad y a atributos no solicitados; el autor documenta metricas de deriva (wrong_person, male_drift) pero no de otras categorias.
- Descargas y likes nulos a fecha de actualizacion: no existe validacion de la comunidad ni soporte de terceros.
- Idioma: los prompts estan soportados en ingles y chino; no se confirma el rendimiento en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/porridgec/Draconia
- Monografia interactiva y laboratorio de evaluacion: https://draconia.life
- Espejo de la monografia: https://draconia-life.pages.dev
- Flujos de ComfyUI: https://draconia.life/?act=vault&tab=workflows
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelos base de ComfyUI: Comfy-Org/Qwen-Image-2.1 (repositorio en Hugging Face, sin URL directa en la informacion disponible)
