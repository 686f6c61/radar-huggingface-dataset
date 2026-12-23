# stdlogits/drowse-web-pythia-70m-base

## Resumen

`stdlogits/drowse-web-pythia-70m-base` es un checkpoint base de tipo raw-completion derivado de `EleutherAI/pythia-70m-deduped`, publicado por stdlogits para alimentar drowse.ai, una aplicación que ejecuta el modelo en el dispositivo del usuario mediante WebGPU y lo inspecciona y dirige durante la generación. El repositorio contiene los pesos en float16, el tokenizador y un "core geometry pack" con estadísticas neutras y variedades de conceptos por contexto, pensado para leer el modelo en el residual stream.

El modelo no es un asistente conversacional ni un modelo instruction-tuned: es un modelo base de 70,4 millones de parámetros con arquitectura GPT-NeoX, ventana de contexto de 2048 tokens y salida de texto por continuación directa. Su interés actual reside en el nicho de interpretabilidad ejecutable en navegador: permite estudiar y manipular representaciones internas de un transformer pequeño sin servidor, con verificación por SHA-256 de cada archivo descargado.

La licencia es mixta por componente (`mixed-artifact-licenses`), con un archivo `LICENSES.md` que detalla las condiciones aplicables a pesos, tokenizador y artefactos de geometría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | 70.426.624 (70,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float16, computo en float32) |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-artifact-licenses (ver LICENSES.md) |
| Formato de pesos | safetensors (checkpoint de Transformers en float16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GPT-NeoX de `EleutherAI/pythia-70m-deduped`, un transformer decoder-only con atención causal estándar. Los pesos se derivan del checkpoint fuente de EleutherAI en la revisión `e93a9faa9c77e5d09219f6c868bfc7a1bd65593c` y se convierten a float16 mediante el script `browser-runtime/convert_f16_artifacts.py` del repositorio `stdlogits/drowse.ai`. El cómputo se realiza en float32 durante la inferencia.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; al tratarse de un derivado de Pythia-70M deduped, esas características corresponden al modelo original de EleutherAI, no al checkpoint publicado aquí. La innovación técnica del repositorio no está en el entrenamiento sino en el empaquetado: incluye un "core geometry pack" con estadísticas neutras y variedades de conceptos por contexto, ajustadas con el motor `melatonin` mediante `webui/scripts/build-hosted-whitener.mjs`, y un manifiesto `hosted-pack-artifacts.json` con los digests de cada archivo. drowse lee este modelo en el residual stream; no incluye lens ni units packs.

## Capacidades

- Generación de texto por continuación directa (raw completion), sin formato de chat ni plantilla de instrucciones.
- Razonamiento básico limitado por el tamaño del modelo (70 M de parámetros).
- Generación de código y matemáticas muy limitada, propia de un modelo base de este tamaño.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidad especial: inspección y dirección del modelo en el residual stream mediante el ecosistema drowse, con ejecución en navegador vía WebGPU.
- Ejecución en dispositivo con verificación de integridad: cada descarga se fija a una revisión inmutable y se comprueba el SHA-256 de cada archivo.

## Casos de uso

- Interpretabilidad en navegador: cargar el checkpoint en drowse.ai y leer el residual stream durante la generación para estudiar cómo se forman representaciones internas en un transformer de 70 M, sin necesidad de infraestructura de servidor.
- Educación y demostraciones: mostrar en una web el funcionamiento interno de un modelo de lenguaje en tiempo real, con pesos de 0,5 GB que caben en la caché del navegador y se ejecutan por WebGPU.
- Investigación reproducible sobre direcciones de conceptos: usar el core geometry pack (estadísticas neutras y variedades por contexto) como punto de partida para experimentos de steering y comparar resultados entre revisiones fijadas por digest.
- Prototipado de interfaces de completion: integrar el modelo como motor de autocompletado de texto en aplicaciones cliente donde no se quiere enviar datos a un servidor, aceptando la calidad propia de un modelo de 70 M.
- Test de pipelines de inferencia WebGPU: emplear el checkpoint y el motor melatonin como banco de pruebas para medir latencia y throughput de kernels WebGPU en distintos navegadores y GPUs.
- Generación de texto corto y de baja exigencia: completar plantillas, frases o listas en herramientas locales donde el requisito principal es el despliegue sin backend y no la calidad del texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,14 GB en float16 para los pesos (70,4 M de parámetros), más overhead de activaciones y KV cache para 2048 tokens; el cómputo se realiza en float32.
- GPU recomendadas: no se especifican; el destino principal es WebGPU en el navegador, por lo que cualquier GPU con soporte WebGPU es candidata.
- Cabe en GPU de consumo: sí, con amplio margen; también en GPUs integradas y en CPU.
- Opciones de despliegue: motor melatonin (WebGPU) a través de drowse.ai; al ser un checkpoint de Transformers en safetensors, es compatible con la librería `transformers` y con text-generation-inference según los tags del Hub; no se documentan recetas para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-pythia-70m-base | 70,4 M | 2048 | no disponible | mixed-artifact-licenses | Hugging Face, drowse.ai |
| EleutherAI/pythia-70m-deduped | 70 M | 2048 | benchmarks publicados por EleutherAI (no incluidos aquí) | Apache 2.0 (modelo base) | Hugging Face |
| Modelos base de ~70-160 M (p. ej. GPT-2 small, 124 M) | 124 M | 1024 | no disponible en esta ficha | MIT (GPT-2) | Hugging Face |

La diferencia principal frente a `EleutherAI/pythia-70m-deduped` no es de capacidad sino de empaquetado: este repositorio añade pesos float16, tokenizador y core geometry pack para ejecución WebGPU con drowse. Frente a GPT-2 small, el contexto es el doble (2048 frente a 1024 tokens) y el número de parámetros es menor.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue órdenes ni mantiene formato de chat; produce continuaciones del prompt.
- Con 70 M de parámetros, la calidad del texto, el razonamiento y el conocimiento factual son muy limitados; el riesgo de alucinación es alto en cualquier tarea que requiera hechos.
- Idiomas soportados no documentados; no hay garantía de comportamiento multilingüe.
- La licencia es mixta por componente (`mixed-artifact-licenses`); es obligatorio revisar `LICENSES.md` antes de cualquier uso comercial o redistribución, ya que las condiciones pueden diferir entre pesos, tokenizador y artefactos de geometría.
- No incluye lens ni units packs; las capacidades de inspección dependen del core geometry pack y del motor melatonin.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El contexto máximo es de 2048 tokens; prompts más largos requieren truncado o ventanas deslizantes.
- La ejecución en navegador depende de soporte WebGPU y de la verificación SHA-256 de los archivos descargados.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/drowse-web-pythia-70m-base
- Licencias: https://huggingface.co/stdlogits/drowse-web-pythia-70m-base/blob/main/LICENSES.md
- Modelo base: https://huggingface.co/EleutherAI/pythia-70m-deduped/tree/e93a9faa9c77e5d09219f6c868bfc7a1bd65593c
- Aplicación drowse.ai: https://drowse.ai
- Repositorio drowse: https://github.com/stdlogits/drowse
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Motor melatonin: https://github.com/stdlogits/melatonin
