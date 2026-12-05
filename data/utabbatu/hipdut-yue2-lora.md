# utabbatu/hipdut-yue2-lora

## Resumen
Hipdut YuE2 LoRA es un par de adaptadores LoRA (NAR + AR) para el modelo base YuE2, orientados a la generación de música texto-a-música en el subgénero indonesio "hipdut", una fusión de dangdut koplo y hip-hop. Lo desarrolla el usuario utabbatu y se publica bajo licencia "other". El repositorio contiene únicamente los pesos de los LoRA (unos 0,3 GB en total) y un ejemplo de canción generada, no el modelo base completo.

El problema que resuelve es de especialización estilística: convertir un modelo genérico de generación musical (YuE2, de 3B parámetros en fp16) en un intérprete de hipdut con voz femenina, ritmo de kendang koplo, gancho de dangdut y cadencia de hip-hop. Es relevante para quien quiera generar música en ese nicho concreto sin entrenar desde cero, aunque el alcance es muy acotado y la documentación es escasa.

La información disponible se limita a la model card del autor: no hay pipeline declarado, no hay resultados de benchmarks y no se detallan los datos de entrenamiento más allá de la mención a Kaggle y al paso 600. El idioma declarado es indonesio (id), con etiquetas que también incluyen yue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre YuE2 (modelo base texto-a-música); par NAR + AR |
| Parametros totales | no disponible (los LoRA suman ~341 MB en safetensors; el base YuE2 es de 3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16/fp16; el base se distribuye como `yue2_3b_fp16.safetensors`) |
| Idiomas soportados | indonesio (id); etiqueta adicional yue |
| Licencia | other |
| Formato de pesos | safetensors (NAR: 106.474.864 B; AR: 234.941.760 B) |

## Arquitectura y entrenamiento
El modelo es un par de adaptadores LoRA que se aplican sobre YuE2, un modelo de generación musical texto-a-música. La arquitectura concreta del base no se detalla en la información disponible; lo que sí se especifica es la composición del par: un LoRA NAR (no autorregresivo) de 106 MB y un LoRA AR (autorregresivo) de 234 MB, ambos en formato safetensors. El LoRA AR contiene 448 tensores y debe cargarse con un `LoraLoader` estándar (MODEL+CLIP), no con `LoraLoaderModelOnly`; el NAR sí se carga con `LoraLoaderModelOnly`. Ambos con fuerza 2.0.

El entrenamiento se realizó en Kaggle y finalizó el 2026-12-03, en el paso 600 tanto para NAR como para AR (el autor insiste en que el AR debe ser step600, no step200 ni step400). No se especifican el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La referencia estilística citada es "MMG" de Naykilla, dentro de la escena hipdut koplo. No se documentan innovaciones técnicas más allá del propio ajuste LoRA.

## Capacidades
- Generación de música texto-a-música: produce canciones completas a partir de un prompt de estilo y una letra con etiquetas de sección (`[intro]`, `[verse]`, `[chorus]`, etc.).
- Especialización en hipdut: voz femenina, ritmo de kendang koplo, gancho de dangdut y cadencia de hip-hop.
- Control de estilo mediante prompt textual (por ejemplo, "Indonesian dangdut koplo hipdut, female vocal, flirty and modern, kendang koplo beat...").
- Generación con letra estructurada por secciones y duración configurable (el ejemplo dura 150 s; el máximo configurado es 360 s).
- Salida de audio estéreo a 48 kHz en MP3 320 kbps.
- Reproducibilidad mediante semilla (el ejemplo usa la semilla 67446).
- No se documentan tool calling, agentes, razonamiento multi-paso ni capacidades de visión o audio de entrada.

## Casos de uso
- Producción de demos musicales en hipdut: usar el prompt de estilo y una letra propia para obtener una maqueta cantada en minutos, útil para compositores que quieran explorar el género sin sesiones de estudio.
- Contenido para redes sociales: generar canciones cortas y pegadizas con gancho de dangdut para vídeos verticales, ajustando la duración y la semilla hasta dar con una versión satisfactoria.
- Prototipado de letras: iterar sobre letras con etiquetas de sección para comprobar cómo suenan las estructuras verso-estribillo antes de grabar con músicos reales.
- Investigación sobre adaptación estilística: estudiar cómo un par de LoRA NAR+AR modifica el comportamiento de un modelo texto-a-música base, comparando con el modelo sin adaptar.
- Docencia y divulgación: ilustrar el flujo completo de un pipeline texto-a-música en ComfyUI con un caso concreto y reproducible (notebook de Colab incluido).
- Experimentación local en GPU de consumo: el ejemplo se genera en una T4 en 8-10 minutos, lo que permite probar variaciones sin infraestructura dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el ejemplo se ejecuta en una GPU T4 de Google Colab, lo que sugiere que cabe en GPUs con 16 GB de VRAM.
- GPU recomendadas: T4 (probada por el autor); previsiblemente también válidas otras GPUs con al menos 16 GB, aunque no se confirma.
- Cabe en GPU de consumo: sí, según la referencia a la T4 de Colab; no se detallan modelos consumer concretos.
- Opciones de despliegue: ComfyUI con el nodo YuE2 (`YuE2GenerateMusic`), más los cargadores `LoraLoaderModelOnly` (NAR) y `LoraLoader` (AR); se incluye un notebook de Colab que instala ComfyUI y el nodo.
- Latencia y throughput: generación de una canción de 150 s en ~8-10 minutos sobre T4; sin más datos de rendimiento.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia contextual, el propio YuE2 base (3B, fp16) sería el punto de comparación natural, pero no se aportan datos de rendimiento ni de licencia del base más allá del enlace a `Jokality/YuE2-fp16`.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hipdut YuE2 LoRA | no disponible (LoRA sobre base 3B) | no disponible | no disponible | other | Hugging Face |
| YuE2 base (referencia) | 3B (fp16) | no disponible | no disponible | no disponible | Hugging Face (Jokality/YuE2-fp16) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al estar entrenado en un nicho estilístico concreto, la diversidad de voces y estilos es previsiblemente muy limitada.
- Riesgo de alucinación: en generación musical se traduce en letras mal pronunciadas, secciones incoherentes o artefactos de audio; no hay evaluación publicada.
- Limitaciones de contexto o idioma: el idioma declarado es indonesio; no se garantiza un comportamiento correcto en castellano ni en otras lenguas.
- Restricciones de licencia: la licencia es "other", sin texto disponible en la información proporcionada; es imprescindible revisar los términos antes de cualquier uso comercial. Además, el modelo base YuE2 tiene su propia licencia, que hay que respetar por separado.
- Caveat de producción: el repositorio solo contiene los LoRA y un ejemplo; requiere descargar el modelo base y montar ComfyUI con el nodo YuE2. La configuración de carga es frágil (fuerza 2.0, AR con `LoraLoader` y no `LoraLoaderModelOnly`, AR en step600), y un error de cableado produce resultados incorrectos.
- El nombre del archivo AR en el repositorio (`hipdut_lora_bf16_000000600.safetensors`) difiere del indicado en la tabla de archivos; el autor aclara que es el mismo fichero por tamaño y SHA-256.
- Sin métricas, sin pipeline declarado y con cero descargas y likes: madurez y soporte comunitario muy limitados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/utabbatu/hipdut-yue2-lora
- Modelo base YuE2 fp16: https://huggingface.co/Jokality/YuE2-fp16
- Canción de ejemplo: https://huggingface.co/utabbatu/hipdut-yue2-lora/resolve/main/YuE2_Hipdut_CintaDM_00001.mp3
- Notebook de Colab: `CintaDM_Hipdut_YuE2_Colab.ipynb` (incluido en el repositorio)
