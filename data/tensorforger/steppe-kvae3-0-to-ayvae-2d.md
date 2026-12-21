# TensorForger/Steppe-KVAE3.0-to-AyVAE-2D

## Resumen

Steppe KVAE-2D-3.0 → AyVAE-2D es un traductor de latentes publicado por TensorForger que convierte las medias posteriores del codificador KVAE-2D-3.0 (Kandinsky Lab) en códigos compatibles con el decodificador AyVAE-2D. Aunque AyVAE se inicializó a partir de KVAE, ambos codificadores y sus convenciones de latentes difieren, de modo que este modelo resuelve el problema de puentear dos espacios latentes distintos sin necesidad de recodificar la imagen original en RGB.

El modelo es un pequeño traductor (aproximadamente 100 M de parámetros según el nombre de los ficheros) que opera sobre tensores de forma `[B, 32, H/8, W/8]` y produce códigos `[B, 48, H/8, W/8]`, manteniendo fija la resolución espacial. Se distribuye en dos variantes: una destilada de un paso y una base de cuatro pasos corregidos de Euler con shift 1.25. Su relevancia práctica radica en que permite reutilizar latentes ya generados por KVAE-2D-3.0 en el ecosistema AyVAE/Steppe, incluido el upscaler Steppe-AyVAE-2D, sin pasar por una recodificación completa.

El repositorio ocupa 0,5 GB y se publica bajo licencia MIT, con integración mediante un paquete Python independiente y un nodo de ComfyUI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Traductor de latentes (proyección aprendida de la fuente + generación del residuo en espacio AyVAE); arquitectura interna no detallada |
| Parámetros totales | ~100 M (según el nombre de los ficheros `100M`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantización | No disponible; los pesos se distribuyen en safetensors y se ejecutan en BF16 |
| Idiomas soportados | No disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Entrada | `[B, 32, H/8, W/8]` (media posterior cruda de KVAE-2D-3.0) |
| Salida | `[B, 48, H/8, W/8]` (códigos AyVAE; los últimos 16 canales son cero, imagen opaca) |
| Pasos de inferencia | 1 (variante destilada) o 4 (variante base, Euler corregido, shift 1.25) |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El traductor no es un modelo generativo de imagen en sentido estricto, sino un módulo de traducción entre espacios latentes. Toma la media posterior cruda del codificador 2D de KVAE-2D-3.0 (antes de la normalización del dataset) y aprende una proyección de esa fuente sobre la que genera un residuo en el espacio de AyVAE. El resultado conserva la rejilla espacial original: una imagen de 1024 × 1024 produce una rejilla latente de 128 × 128 tanto en la entrada como en la salida.

La variante base ejecuta cuatro pasos corregidos de Euler con shift 1.25, y la variante de un paso fue destilada a partir de la de cuatro pasos. No se detalla en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de ajuste por preferencias; el autor indica que el codificador de referencia de KVAE-2D-3.0 se usó para preparar los latentes fuente a partir de imágenes RGB generadas con FLUX.2 Klein 4B y Z-Image Turbo, y que el benchmark se realizó sobre 1.000 fotografías de Axis-V1.

## Capacidades

- Traducción de latentes de KVAE-2D-3.0 a códigos AyVAE-2D a resolución original (sin reescalado).
- Funciona como etapa intermedia antes de decodificar con AyVAE-2D en modo Medium o High.
- Compatible con el upscaler Steppe-AyVAE-2D para duplicar ambos lados de la imagen antes de la decodificación.
- Dos modos de inferencia: un paso (destilado, menor latencia) y cuatro pasos (mayor fidelidad).
- Integración con ComfyUI mediante el nodo ComfyUI-Steppe y con Python mediante el paquete `steppe`.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reutilización de latentes existentes: si un pipeline ya ha generado latentes con KVAE-2D-3.0, este traductor permite pasarlos a AyVAE sin volver a codificar la imagen en RGB, ahorrando una pasada completa del codificador.
- Integración en flujos de ComfyUI: el nodo ComfyUI-Steppe permite insertar la traducción entre un nodo que produce latentes KVAE y un decodificador AyVAE, manteniendo el grafo de trabajo existente.
- Tuberías de upscaling 2× y 4×: encadenando el traductor con Steppe-AyVAE-2D se obtienen ampliaciones de mayor calidad que un reescalado bicúbico, como muestran los ejemplos de la abeja y la ballena del repositorio.
- Evaluación comparativa de codecs: investigadores que comparan KVAE-2D-3.0 y AyVAE-2D pueden decodificar los mismos latentes por ambas rutas y medir diferencias de FID, Patch FID y PSNR.
- Procesado por lotes de imágenes generadas: al ser un modelo de ~100 M de parámetros con 32,7 ms por traducción a 1024² en una RTX 5090, es viable traducir lotes grandes en pipelines de producción.
- Restauración de detalle en imágenes impresas o grabados: el ejemplo de la estampa marina a tamaño original muestra que la traducción a AyVAE High preserva el grano del papel y las líneas finas del grabado.
- Prototipado rápido en Python: el paquete `steppe` expone `load_translator`, `translate` y `load_ayvae`, lo que facilita scripts de experimentación sin depender de la interfaz de ComfyUI.

## Benchmarks y rendimiento

El autor evaluó 1.000 fotografías de Axis-V1 codificadas a 1024 × 1024 con el VAE fuente, decodificando a la misma resolución sin upscaling. Patch FID se calcula con recortes nativos de 256 × 256.

| Ruta de decodificación | Patch FID ↓ | FID ↓ | PSNR (dB) ↑ |
|---|---:|---:|---:|
| Nativa | 1,698 | **0,929** | **37,33** |
| 1 paso → High | 0,524 | 1,229 | 36,41 |
| 4 pasos → High | **0,517** | 1,196 | 36,43 |
| 1 paso → Medium | 0,727 | 1,451 | 35,57 |
| 4 pasos (resto de filas) | No disponible en la información proporcionada | | |

Tiempos de inferencia medidos por el autor (mediana de 60 traducciones en caliente, RTX 5090, batch 1, BF16 eager, incluyendo transferencias CPU-GPU de un latente sintético con semilla para 1024 × 1024):

| Fichero | Pasos | Tiempo a 1024² |
|---|---:|---:|
| `steppe_kvae_3_0_to_ayvae_2d_100M_1step.safetensors` | 1 | 32,7 ms |
| `steppe_kvae_3_0_to_ayvae_2d_100M_base.safetensors` | 4 | 125,4 ms |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~100 M de parámetros en BF16 el peso ocupa del orden de 200 MB, más el estado de activaciones de los latentes de 128 × 128 × 32/48 canales, por lo que cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: el autor reporta mediciones en una RTX 5090; por tamaño del modelo, tarjetas como RTX 3060, RTX 4070, RTX 4090 o superiores son suficientes. GPU de datacenter (A100, H100) no son necesarias.
- Cabe en GPU consumer: sí, con amplio margen; el cuello de botella será el decodificador AyVAE-2D y el upscaler Steppe-AyVAE-2D, no el traductor.
- Opciones de despliegue: paquete Python `steppe` (con `load_translator`, `TranslateSettings` y `load_ayvae`), nodo de ComfyUI (ComfyUI-Steppe), y carga directa de los safetensors. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 32,7 ms por traducción de un paso y 125,4 ms de cuatro pasos a 1024² en RTX 5090, batch 1. La generación, el upscaling y la decodificación del VAE se miden por separado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Resolución latente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Steppe KVAE-2D-3.0 → AyVAE-2D | Traductor de latentes | ~100 M | `[B, 32, H/8, W/8]` → `[B, 48, H/8, W/8]` | MIT | Hugging Face, ComfyUI-Steppe |
| Steppe-AyVAE-2D | Upscaler de latentes AyVAE | 500 M (variante one-step citada) | Duplica ambos lados | No disponible | Hugging Face |
| AyVAE-2D | Decodificador VAE | No disponible | `[B, 48, H/8, W/8]` | No disponible | Hugging Face |
| KVAE-2D-3.0 | Codificador/decodificador VAE | No disponible | `[B, 32, H/8, W/8]` | No disponible | Hugging Face (Kandinsky Lab) |

No se dispone de otros traductores de latentes comparables en la información proporcionada. La comparativa se limita a los componentes del mismo ecosistema Steppe/AyVAE con los que este modelo se encadena.

## Limitaciones y advertencias

- Solo acepta entradas de KVAE-2D-3.0: la media posterior cruda del codificador 2D antes de la normalización del dataset. Un fichero que se cargue como un VAE no relacionado puede producir un stride distinto y resultados incorrectos.
- Verificación obligatoria de forma: una imagen de 1024 × 1024 debe dar una rejilla latente de 128 × 128; si no es así, la entrada no es compatible.
- El cargador de VAE estándar de ComfyUI no tiene codificador nativo para este formato, por lo que es necesario usar el paquete independiente o el nodo ComfyUI-Steppe.
- La decodificación nativa de KVAE obtiene mejor FID (0,929 frente a 1,196-1,229) y mejor PSNR (37,33 dB frente a 36,41-36,43 dB) que la ruta traducida; la ventaja de la traducción aparece en Patch FID, donde baja de 1,698 a 0,517-0,524.
- El modo Medium degrada la calidad respecto a High (Patch FID 0,727 frente a 0,524 en un paso).
- En ampliaciones, las venas más finas pueden reconectarse de forma distinta tras el reescalado, según advierte el propio autor en el ejemplo de la hoja a contraluz.
- Los últimos 16 canales de la salida se fijan a cero, lo que representa una imagen opaca; no hay soporte para canal alfa.
- No hay información sobre sesgos, alucinación ni comportamiento multilingüe porque el modelo no procesa texto.
- La licencia MIT permite uso comercial, pero las licencias de los modelos y datasets del ecosistema (KVAE-2D-3.0, AyVAE-2D, Axis-V1) deben verificarse por separado; el ejemplo de la hoja cita Axis-V1 bajo CC BY 4.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día, por lo que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorForger/Steppe-KVAE3.0-to-AyVAE-2D
- Galería interactiva: https://huggingface.co/spaces/TensorForger/Steppe-2-Gallery
- Demo de upscaling: https://huggingface.co/spaces/TensorForger/Steppe
- Colección Steppe 2: https://huggingface.co/collections/TensorForger/steppe-2-6b28d25d42795f912a66bdd2
- Repositorio ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- KVAE-2D-3.0 (Kandinsky Lab): https://huggingface.co/kandinskylab/KVAE-2D-3.0
- AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D
- Pesos de AyVAE-2D: https://huggingface.co/TensorForger/AyVAE-2D/blob/main/ayvae_2d.safetensors
- Upscaler Steppe-AyVAE-2D: https://huggingface.co/TensorForger/Steppe-AyVAE-2D
- Dataset Axis-V1: https://huggingface.co/datasets/refine-axis/axis-v1_1k
- Imagen de ejemplo (hoja a contraluz): https://huggingface.co/datasets/refine-axis/axis-v1_1k/blob/main/Nature_%26_Macro%20Texture/nature%26macro_121.jpg
