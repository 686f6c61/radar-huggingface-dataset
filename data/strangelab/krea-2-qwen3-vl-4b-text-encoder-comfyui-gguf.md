# strangelab/Krea-2-Qwen3-VL-4B-Text-Encoder-ComfyUI-GGUF

## Resumen

Krea-2-Qwen3-VL-4B-Text-Encoder-ComfyUI-GGUF es una cuantización en formato GGUF del codificador de texto y visión Qwen3-VL-4B-Instruct de Alibaba, empaquetada por el usuario strangelab para su uso como codificador de prompts en flujos de trabajo de generación de imágenes Krea 2 dentro de ComfyUI. El archivo único de 3,75 GB sustituye al codificador FP8 estándar de ComfyUI (5,24 GB), con un ahorro de 1,49 GB, e incluye los pesos de visión en el mismo fichero, por lo que no requiere un `mmproj` independiente.

El modelo resuelve un problema operativo concreto: la dispersión de archivos que requiere Krea 2 (difusión, codificador de texto/visión, VAE y adaptador de estilo) y la incompatibilidad de los ficheros GGUF separados de Qwen cuando el cargador detecta un modelo solo de texto (2.560 características en lugar de 30.720). Esta cuantización Q4_K_M, con la matriz de embeddings de la primera y última capa en Q8, conserva las doce capas y produce una similitud coseno media de 0,995 frente al BF16 en cinco prompts de texto.

Es relevante porque permite ejecutar el codificador de Krea 2 en GPUs con menos VRAM y, según las pruebas del autor, incluso en CPU Apple Silicon (M4) con una mediana de 3,06 segundos por imagen de referencia, manteniendo el plugin ComfyUI-GGUF original sin modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3-VL (variante multimodal texto+visión), 12 capas; cuantizado con Q4_K_M y embeddings Q8 |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (Q8 en early layers / embeddings); comparado con FP8 e INT8 de ComfyUI |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único fichero CLIPLoaderGGUF, sin mmproj separado) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de `Qwen/Qwen3-VL-4B-Instruct`, la variante instruct de 4B de la familia Qwen3-VL de Alibaba. La arquitectura corresponde a un transformer multimodal con torre de visión integrada en el mismo tensor: en Krea 2 actúa como codificador de prompts que recibe tanto texto como imágenes de referencia (los pesos de visión están dentro del GGUF y se suplen todas las doce capas). La cuantización emplea Q4_K_M como formato principal y mantiene en Q8 las capas iniciales y los embeddings.

No se han publicado detalles sobre el entrenamiento del modelo base en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO). El trabajo de cuantización de strangelab se valida mediante comparación de similitud coseno por tensor completa contra la referencia BF16 y contra la variante INT8 de ComfyUI, no contra el modelo original en su entrenamiento.

## Capacidades

- Codificación de prompts de texto para Krea 2: convierte instrucciones textuales en condicionamientos para el modelo de difusión.
- Codificación de imágenes de referencia: los pesos de visión integrados permiten usar fotos como entrada del codificador (por ejemplo, importación de estilo en el flujo de Krea 2 Turbo).
- Generación de condicionamientos equivalentes al BF16: similitud coseno media de 0,9953 en prompts de texto y 0,9909 en tensores completos con ocho fotos reservadas.
- Compatibilidad con ComfyUI-GGUF original: se carga con el nodo `CLIPLoaderGGUF` sin parches ni mmproj adicional.
- Soporte del plugin de Krea 2 (`krea2`) con doble entrada de prompt mediante el flujo de trabajo incluido.
- Capacidad de conversación genérica heredada de Qwen3-VL-4B-Instruct (etiquetado `conversational`), aunque su uso previsto es como codificador.
- Capacidades multilingües limitadas a inglés y chino.
- Modo de razonamiento *thinking*: no disponible en esta ficha (no se documenta en la información proporcionada).

## Casos de uso

- Despliegue de Krea 2 en equipos con VRAM limitada: sustituir el codificador FP8 de 5,24 GB por este GGUF de 3,75 GB reduce la huella del codificador 1,49 GB, manteniendo la salida de condicionamiento (coseno 0,995 vs BF16).
- Ejecución en estaciones Apple Silicon: las pruebas en M4 CPU muestran 3,06 s por imagen de referencia, lo que permite generar con el codificador sin GPU NVIDIA.
- Flujos de estilo de Krea 2 Turbo: usar el workflow `Krea-2-Turbo-GGUF-Style.json` para cargar una foto de referencia, ejecutar el codificador Q4 y encadenar con un modelo de difusión Q3_K_M (3,91 bits/parámetro) y el VAE de Qwen Image.
- Producción con ComfyUI 0.50.0 y plugin 1.1.10: integración directa en el nodo `CLIPLoaderGGUF` configurado como `krea2`, sin modificar nodos del grafo.
- Importación reproducible de estilos: el flujo de importación Q4 generó imágenes idénticas píxel a píxel a la ruta manual Q4 en dos fotos Kodak de prueba (512 × 512, 8 pasos, un prompt y una semilla).
- Evaluación de calidad frente a FP8: el ajuste permite comparar salidas Q4 e FP8 con el mismo modelo de difusión Q3 para dimensionar pérdidas de fidelidad antes de migrar.
- Escenarios con presupuesto de descarga reducido: un único fichero de 3,75 GB evita descargar codificadores separados de texto y visión (el repositorio completo mide 3,8 GB).

## Benchmarks y rendimiento

Datos declarados por el autor (métricas `verified: false`).

| Prueba | Métrica | Valor |
|---|---|---|
| ComfyUI 0.49.0, M4 CPU, codificador solo, 5 prompts de texto | Coseno medio frente a BF16 | 0,995341 |
| ComfyUI 0.49.0, M4 CPU, 8 fotos Kodak reservadas | Coseno medio de tensor completo frente a BF16 | 0,99088 |
| ComfyUI 0.49.0, M4 CPU, 8 fotos Kodak reservadas | Coseno mínimo de tensor completo frente a BF16 | 0,945327 |
| ComfyUI 0.49.0, M4 CPU, 8 llamadas | Mediana de tiempo por imagen (s) | 3,0658 |
| ComfyUI 0.49.0, M4 CPU | INT8 coseno medio frente a BF16 (mismas 8 entradas) | 0,999876 |
| Tamaño de fichero | GGUF único (bytes) | 3.752.356.224 |
| Tamaño de fichero | FP8 de ComfyUI (bytes) | 5.242.467.968 |
| Tamaño de fichero | INT8 de ComfyUI (bytes) | 4.858.559.240 |
| Linux L40S, ComfyUI 0.50.0, 2 fotos Kodak, 1 prompt, 1 semilla | Imágenes idénticas al Q4 manual (de 2) | 2 |
| Linux L40S, ComfyUI 0.50.0 | Bytes totales de cuatro ficheros con Q4 (bytes) | 10.724.793.622 |
| Linux L40S, ComfyUI 0.50.0 | Bytes totales de cuatro ficheros con FP8 (bytes) | 12.214.905.366 |
| Linux L40S, ComfyUI 0.50.0 | Primera imagen con Q4 importado (s) | 29,488 |
| Linux L40S, ComfyUI 0.50.0 | Primera imagen con FP8 (s) | 19,923 |

Tabla de rendimiento del workflow Krea 2 Turbo GGUF (pruebas del autor, L40S, misma difusión Q3):

| Configuración | Codificador | Cuatro ficheros | Primera imagen | Segunda imagen |
|---|---:|---:|---:|---:|
| Plantilla FP8 con difusión Q3 | 5,24 GB | 12,21 GB | 19,9 s | 14,2 s |
| Q4 manual con difusión Q3 | 3,75 GB | 10,72 GB | 26,2 s | 14,5 s |
| Flujo Q4 importado con difusión Q3 | 3,75 GB | 10,72 GB | 29,5 s | 14,5 s |

Las dos rutas Q4 produjeron píxeles idénticos en ambas referencias; las imágenes FP8 difirieron. El autor indica que este test (un prompt, dos fotos, una semilla, ocho pasos, 512 × 512) solo valida instalación y render, no la calidad general ni los requisitos de memoria.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) del codificador en la información disponible.

## Requisitos de hardware

- VRAM del codificador: 3,75 GB en disco para el GGUF Q4_K_M, frente a 5,24 GB del FP8 y 4,86 GB del INT8 de ComfyUI.
- Cuatro ficheros del pipeline completo (difusión Q3 + codificador Q4 + VAE + adaptador de estilo): 10,72 GB con Q4, frente a 12,21 GB con FP8.
- CPU: el autor reporta 3,06 s medianos por imagen de referencia en Apple M4, lo que confirma su viabilidad en CPU, aunque las pruebas en Mac no completaron una imagen FP8 dentro de los límites del autor.
- GPU: la validación de calidad de render se hizo en NVIDIA L40S (Linux), con primera imagen de 29,5 s (Q4 importado) y 19,9 s (FP8). No se publican resultados en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; no se publicaron mediciones en tarjetas RTX.
- Opciones de despliegue: ComfyUI 0.50.0 con frontend 1.62.3 y plugin ComfyUI-GGUF 1.1.10 (rama `6ea2651e7df66d7585f6ffee804b20e92fb38b8a`), nodo `CLIPLoaderGGUF`. No se documenta despliegue con vLLM, llama.cpp u Ollama en la información disponible.
- Notas de instalación: copiar el GGUF a `models/text_encoders/`, la difusión Q3 a `models/diffusion_models/`, el VAE a `models/vae/` y el adaptador de estilo a `models/loras/`. En este frontend, "Download all" omite ambos ficheros GGUF.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este GGUF (Krea-2-Qwen3-VL-4B-Text-Encoder-ComfyUI) | 4.437.815.808 | no disponible | GGUF Q4_K_M + Q8 | Apache 2.0 | Incluye visión; 3,75 GB; coseno 0,9953 vs BF16 |
| Qwen3-VL-4B-Instruct (base) | 4B | no disponible | safetensors | Apache 2.0 | Modelo base sin cuantizar; el autor indica que su GGUF separado del cargador detecta 2.560 features |
| Codificador FP8 de ComfyUI (misma familia) | no disponible | no disponible | no disponible | no disponible | 5,24 GB; primera imagen 19,9 s en L40S; imágenes distintas frente al Q4 |
| Codificador INT8 de ComfyUI | no disponible | no disponible | no disponible | no disponible | 4,86 GB; coseno 0,999876 vs BF16; sin datos de tiempo |

## Limitaciones y advertencias

- Solo cubre el codificador de prompts; no sustituye al modelo de difusión, su cargador ni el VAE de Krea 2.
- La métrica de fidelidad es similitud coseno por tensor, no evaluación perceptual; solo se publican pruebas sobre cinco prompts de texto y ocho fotos Kodak, con un prompt, una semilla y 512 × 512 por configuración. No hay evidencia de calidad general.
- La cuantización Q4 introduce deriva máxima de coseno de 0,9453 en el peor caso entre las fotos reservadas, frente a la FP8; nombres de objetos y colores pueden variar en la imagen generada.
- El autor reporta que las imágenes generadas pueden omitir objetos presentes en la foto de referencia.
- El flujo de trabajo descarta la previsualización de texto porque podía finalizar sin guardar imagen; requiere seleccionar una foto antes de encolar a través de la comprobación del nodo.
- Los modelos GGUF separados de Qwen para el cargador pueden detectarse como texto solo (2.560 features en lugar de 30.720); usar este fichero evita ese fallo.
- Advertencia operativa: `Download all` no descarga ficheros GGUF en el frontend indicado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones de atribución y aviso de cambios; el propósito del repositorio (`text-to-image`) no restringe el uso del códec per se.
- Idiomas: solo inglés y chino; los prompts en castellano pueden degradar el condicionamiento aunque no se aportan datos al respecto.
- Sesgos y alucinaciones: no se documentan análisis de sesgo del modelo base en la información disponible; al tratarse de un codificador, el riesgo se manifiesta como condicionamientos imprecisos más que como texto inventado.
- No hay datos de requisitos de VRAM en GPU NVIDIA de consumo para el pipeline completo, ni de latencia de extremo a extremo en hardware distinto del L40S y el M4.
- El autor indica que ni el modelo de difusión ni el VAE son suyos y proporciona enlaces a versiones específicas de terceros; fijar revisiones concretas al reproducir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Krea-2-Qwen3-VL-4B-Text-Encoder-ComfyUI-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- GGUF separado de Qwen (citado como caso de detección incorrecta): https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- Plugin ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF/tree/6ea2651e7df66d7585f6ffee804b20e92fb38b8a
- Registro del nodo comfyui-gguf: https://registry.comfy.org/nodes/comfyui-gguf
- Modelo de difusión Krea-2-Turbo-GGUF (byteshape): https://huggingface.co/byteshape/Krea-2-Turbo-GGUF
- Difusión Q3_K_M (revisión 086f4b9): https://huggingface.co/byteshape/Krea-2-Turbo-GGUF/resolve/086f4b961740a430c8799cdf8441dc3bea57a47a/Krea-2-Turbo-Q3_K_M-3.91bpw.gguf
- VAE de Qwen Image (Comfy-Org/Krea-2): https://huggingface.co/Comfy-Org/Krea-2/resolve/588feaf955b08b9ac4723eeb751752ab045dba71/vae/qwen_image_vae.safetensors
- Adaptador de estilo Krea 2 (Comfy-Org/Krea-2): https://huggingface.co/Comfy-Org/Krea-2/resolve/588feaf955b08b9ac4723eeb751752ab045dba71/loras/krea2_style_reference.safetensors
- Workflow de estilo Krea 2 Turbo GGUF: ./workflows/Krea-2-Turbo-GGUF-Style.json
- Ajustes y resultados del test de estilo: ./workflows/style-check.json
