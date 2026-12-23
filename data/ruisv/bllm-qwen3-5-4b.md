# ruisv/bllm-qwen3.5-4b

## Resumen
`ruisv/bllm-qwen3.5-4b` es una compilación cuantizada en int8 del modelo multimodal Qwen/Qwen3.5-4B, preparada por el desarrollador ruisv para ejecutarse de forma nativa sobre la NPU (BPU) Nash de las placas D-Robotics RDK S100P y RDK S600, sin GPU, CUDA ni conexión a la nube. No es un checkpoint cargable con `transformers`, sino un binario compilado (archivos `.hbm`) que se ejecuta a través del runtime propio BLLM, más cercano a una cuantización GGUF que a un `AutoModel` de Hugging Face.

El modelo base combina una arquitectura híbrida de 24 capas Gated-DeltaNet (SSM de atención lineal con 16 cabezas de clave y 32 de valor desacopladas) y 8 capas de atención completa, con torre de visión incluida, y soporta entrada de imagen y texto en inglés y chino. La compilación se distribuye en carpetas separadas para cada placa (`s100p/` y `s600/`), con variantes de contexto de 4096 y 512 tokens.

Es relevante porque demuestra que una arquitectura híbrida SSM + atención con `head_dim=256` y cabezas GDN desacopladas puede compilarse de forma nativa a BPU, algo que la cadena de herramientas oficial OE-LLM (`libxlm`) de D-Robotics no cubre. El repo ocupa 47,4 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas Gated-DeltaNet (SSM de atención lineal, 16 cabezas clave / 32 valor desacopladas) + 8 capas de atención completa; torre de visión incluida |
| Parametros totales | 4B (según el nombre del modelo base Qwen3.5-4B) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens (`ctx4k`, recomendado) o 512 tokens (`ctx512`) |
| Tipos de cuantizacion | Pesos int8 por canal / activaciones int16, calibración por capa lineal (per-linear calibrated) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binario BPU compilado (`.hbm`, `embed_tokens.bin`, `model.json`, `tokenizer.json`, `visual.hbm`); no cargable con `transformers` |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-4B emplea una arquitectura híbrida que mezcla 24 capas de Gated-DeltaNet, un mecanismo de atención lineal tipo SSM, con 8 capas de atención completa. Las capas GDN usan cabezas de clave y valor desacopladas (16 y 32 respectivamente) y `head_dim=256`. Esta combinación no está soportada por la cadena de herramientas oficial OE-LLM (`libxlm`) de D-Robotics, por lo que la compilación se realizó con el runtime nativo BLLM, que compila el grafo directamente a la BPU mediante `hbDNN`/`hbUCP`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La contribución de esta ficha es la compilación y cuantización: pesos int8 por canal con activaciones int16 calibradas por capa lineal, con el objetivo declarado de evitar el recorte de rangos que produce la calibración plana en este tamaño. En la versión de diciembre de 2026 se fusionaron los grafos de decode y prefill en un único `model.hbm` para compartir pesos, reduciendo el uso de memoria BPU y el tiempo de carga sin requantizar (las salidas son idénticas bit a bit). La utilización de la BPU es del 100 % en el decodificador de texto (`CPU_inference_time_cost == 0`).

## Capacidades
- Generación de texto en inglés y chino.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con torre de visión que procesa imágenes en un bucket de 320 px y genera 100 tokens por imagen.
- Conversación multiturno con contexto de hasta 4096 tokens en la variante `ctx4k`.
- Ejecución completamente en dispositivo (on-device) sobre la BPU, sin GPU ni llamadas a la nube.
- Modo solo texto sin cargar la torre de visión en memoria (`vision=False`).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.

## Casos de uso
- Robótica embebida en placa RDK S100P o S600: el modelo se ejecuta íntegramente en la BPU junto a otros componentes del stack de robot; la variante `ctx4k` ocupa 6,75 GiB con imagen y deja 0,56 GiB libres en modo `balanced`, lo que permite integrarlo en un robot que ya consume memoria BPU.
- Descripción y análisis de imágenes en el borde: la torre de visión incluida permite consultas como "¿qué hay en esta foto?" sin salida a la nube, adecuado para entornos con requisitos de privacidad o conectividad limitada.
- Asistente conversacional local de contexto corto: con `ctx512` se obtiene un decodificado más rápido para prompts y respuestas que quepan en unos 512 tokens, útil en interfaces de voz o chat en dispositivo.
- Procesamiento de prompts largos en el borde: la variante `ctx4k` con bllm 0.11.0 alcanza el primer token en 9,03 s para prompts de 400–800 tokens (frente a 14,94 s antes), adecuada para tareas de resumen o extracción sobre documentos moderados.
- Evaluación de arquitecturas híbridas SSM en hardware NPU: el repositorio sirve como referencia reproducible para compilar modelos Gated-DeltaNet a BPU con BLLM, útil para investigadores que quieran validar este tipo de arquitecturas fuera de GPU.
- Despliegue en placas RDK S600 con cuatro núcleos BPU: la carpeta `s600/ctx4k` distribuye todos los grafos en los 4 núcleos BPU, pensada para aplicaciones que requieren mayor paralelismo en el borde.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

Sí se documentan métricas de despliegue en RDK S100P:

| Metrica | `s100p/ctx4k` | `s100p/ctx512` |
|---|---|---|
| Grafos de texto en disco | 8,82 → 4,58 GB | 8,80 → 4,56 GB |
| Memoria BPU, solo texto | 9,5 → 5,5 GiB | 8,5 → 4,6 GiB |
| Memoria BPU, texto + imagen | 10,7 → 6,7 GiB | 9,7 → 5,8 GiB |
| Tiempo de carga, solo texto | 13,1 → 7,9 s | 13,0 → 7,5 s |

En RDK S600, `s600/ctx4k` consume 18,3 GiB de memoria BPU tras ejecutarse. El tiempo hasta el primer token para prompts de 400–800 tokens en `s100p/ctx4k` con bllm 0.11.0 es de 9,03 s.

## Requisitos de hardware
- Hardware objetivo: D-Robotics RDK S100P (Journey-6 J6M, `march nash-m`, carpeta `s100p/`) o RDK S600 (J6P, `march nash-p`, 4 núcleos BPU, carpeta `s600/`). Cada carpeta solo carga en su placa correspondiente.
- No compatible con la RDK S100 de 80 TOPS (J6E, `nash-e`); para esa placa no hay build publicado a este tamaño (existe un build de 0.8B en `ruisv/bllm-qwen3.5-0.8b`).
- Memoria BPU: 5,5 GiB (texto) o 6,7 GiB (texto + imagen) en `s100p/ctx4k`; 4,6 GiB / 5,8 GiB en `s100p/ctx512`; 18,3 GiB en `s600/ctx4k`.
- Requiere `sw >= 4.0.5`, un carveout ION ampliado (`hb_switch_ion.sh balanced` + reinicio basta para S100P desde la actualización de 2026-12; `s600/ctx4k` necesita `bpu_first`) y bllm >= 0.10.3 para S600, recomendado >= 0.11 para kernels de prefill más rápidos.
- Despliegue mediante el runtime BLLM: `conda install -c https://mirrors.ruis.ai/conda -c conda-forge bllm`, y carga con `bllm.load("s100p/ctx4k")`.
- No cabe en GPU de consumo ni en GPU de servidor: no hay ruta CUDA.
- Latencia: primer token en 9,03 s para prompts de 400–800 tokens en S100P con bllm 0.11.0; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ruisv/bllm-qwen3.5-4b` | 4B | 512 o 4096 tokens | Binario BPU (`.hbm`) | Apache-2.0 | HF; solo RDK S100P / S600 |
| `Qwen/Qwen3.5-4B` (base) | 4B | No disponible en esta ficha | Safetensors / `transformers` | Apache-2.0 | HF |
| `ruisv/bllm-qwen3.5-0.8b` | 0,8B | No disponible | Binario BPU (`.hbm`) | No disponible | HF; incluye build para RDK S100 |

El modelo base Qwen3.5-4B ofrece la misma arquitectura y licencia pero requiere `transformers` y GPU, mientras que esta compilación sacrifica portabilidad a cambio de ejecución nativa en BPU. El build de 0.8B es la alternativa para la placa RDK S100 (J6E), que no puede cargar los archivos de este repositorio.

## Limitaciones y advertencias
- No es un checkpoint estándar: no se puede cargar con `transformers` ni usar con la Inference API de Hugging Face; requiere el runtime BLLM y una placa D-Robotics compatible.
- Solo funciona en RDK S100P y RDK S600; no en la RDK S100 de 80 TOPS.
- Idiomas limitados a inglés y chino; no hay soporte documentado de español.
- Contexto máximo de 4096 tokens (o 512 en la variante corta); prompts más largos no están soportados.
- La cuantización int8/int16 puede degradar ligeramente la calidad frente al modelo base, aunque el autor documenta salidas idénticas bit a bit entre versiones de la compilación, no frente al original.
- Riesgo de alucinación inherente a un modelo de 4B; no se documentan evaluaciones de calidad.
- El uso de memoria BPU es alto: en `s100p/ctx4k` en modo `balanced` solo quedan 0,56 GiB libres con imagen, por lo que no cabe otro modelo encima sin cambiar a `bpu_first`.
- Licencia Apache-2.0 permite uso comercial, pero el despliegue depende de software propietario de D-Robotics (ION, `hbDNN`/`hbUCP`) y del runtime BLLM, cuyos términos no se detallan en la ficha.
- El repositorio ocupa 47,4 GB y contiene varias carpetas; es necesario descargar solo la carpeta correspondiente a la placa.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ruisv/bllm-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Runtime BLLM: https://github.com/ruisv/bllm
- Model zoo y metodología de compilación: https://github.com/ruisv/bllm-model-zoo
- Build de 0.8B para RDK S100: https://huggingface.co/ruisv/bllm-qwen3.5-0.8b
