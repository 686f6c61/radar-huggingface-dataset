# NoizAI/AuraWorld

## Resumen
AuraWorld es un conjunto de adaptadores LoRA de rango 128 desarrollados por NoizAI junto con la Hong Kong University of Science and Technology y la Shanghai Film Academy, orientados a generación de vídeo como modelo del mundo (*world model*). No es un modelo de lenguaje: se trata de cuatro checkpoints que adaptan el transformer MiniMax-H3 Ref2VA en precisión BF16 (publicado en Comfy-Org/MiniMax-H3) para convertir una única imagen de referencia en un mundo 3D ejecutable mediante vídeo renderizado.

El sistema propone un bucle agente-mundo: agentes planifican movimientos de cámara e interacciones, generan animaciones proxy que ilustran la tarea, comparan el vídeo resultante con esas animaciones y revisan prompts y referencias cuando una acción falla. Los pares aceptados entrenan el LoRA de ese mundo concreto, y el renderizador adaptado produce nuevos ejemplos para tareas difíciles, de ahí el subtítulo "self-evolving code to world".

Su relevancia radica en que cada checkpoint cubre un escenario específico (open plan living area, cloud café, rust landing site y glacial harbor) con clips de ocho segundos, y en que el repo completo ocupa 4,8 GB, lo que permite integrar los adaptadores sobre los pesos base de H3 sin redistribuir el modelo completo. El pipeline de inferencia es de vídeo, no de texto, por lo que gran parte de las especificaciones típicas de LLM (contexto, parámetros, benchmarks) no aplican y se marcan como no disponibles.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128) sobre transformer MiniMax-H3 Ref2VA en BF16 |
| Parametros totales | no disponible (adaptadores LoRA rango 128; parámetros base de MiniMax-H3 no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de generación de vídeo, no de texto) |
| Tipos de cuantizacion | no disponible (los checkpoints se publican en BF16; se mencionan VAE en FP16 y FP32) |
| Idiomas soportados | no disponible (salida de vídeo, no texto) |
| Licencia | MiniMax H3 Community License Agreement (con restricciones territoriales y política de uso aceptable en el Exhibit A); código fuente bajo MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Cada archivo del repo es un adaptador LoRA de rango 128 entrenado sobre el transformer MiniMax-H3 Ref2VA en BF16. El pipeline completo combina cuatro componentes descargados de Comfy-Org/MiniMax-H3: el transformer de difusión `minimax_h3_ref2va_bf16.safetensors`, el codificador de texto `qwen3vl_32b_minimax_h3_bf16.safetensors` (basado en Qwen3-VL-32B-Instruct), un VAE de vídeo en FP16 y un VAE de audio en FP32, lo que indica una arquitectura multimodal con generación conjunta de vídeo y audio condicionada por una imagen de referencia. Los LoRA se aplican sobre el transformer, no sobre el codificador de texto.

El entrenamiento de los LoRA sigue el procedimiento descrito en el abstract: un agente propone tareas y trayectorias de cámara, se renderizan animaciones proxy como guía, el modelo genera clips de ocho segundos y se comparan con las animaciones para filtrar los pares que cumplen la acción; con esos pares se ajusta el LoRA del mundo y el renderizador adaptado produce nuevos ejemplos para las tareas que fallan. No se indican en la información disponible el número de tokens o pares de entrenamiento, la composición del dataset ni si hubo RLHF, DPO o preferencia humana.

## Capacidades
- Generación de vídeo condicionada por una única imagen de referencia, con clips de ocho segundos por inferencia.
- Rendering de un mundo 3D ejecutable a partir de la imagen, con movimiento de cámara e interacciones planificadas por un agente.
- Generación de audio acoplada al vídeo (el pipeline incluye un VAE de audio).
- Codificación de texto y visión mediante Qwen3-VL-32B-Instruct, lo que permite condicionar el renderizado con prompts descriptivos y referencias visuales.
- Bucle de auto-mejora: comparación de clips contra animaciones proxy y revisión de prompts y referencias cuando la acción no se cumple.
- Cuatro escenarios entrenados: open plan living area, cloud café, rust landing site y glacial harbor.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso en texto, matemáticas, código ni pensamiento extendido (etiquetas think).

## Casos de uso
- Previsualización rápida de escenarios 3D: un artista parte de una imagen de concepto y obtiene un clip de ocho segundos del mundo con recorridos de cámara planificados, apto para pitching antes de modelar en un motor 3D.
- Prototipado de videojuegos y simuladores: usar uno de los LoRA (por ejemplo, `rust-landing-site.safetensors`) para validar composición y atmósfera de un nivel antes de invertir en assets definitivos.
- Generación de fondos y cortinillas para vídeo corto: el VAE de audio permite obtener clips con sonido sincronizado, útil para contenidos de redes sociales donde la coherencia estilística con una referencia fija importa.
- Investigación en world models: el bucle agente-proxy-LoRA permite estudiar cómo el ajuste de adaptadores mejora la ejecución de acciones concretas y medir la brecha entre proxy y render final.
- Creación de variantes de un mismo mundo: reentrenar el LoRA con nuevos pares aceptados para ampliar la cobertura de tareas sin rehacer el modelo base.
- Narrativa interactiva y formatos editoriales: renders cortos y reproducibles de un escenario fijo para ilustrar artículos o reportajes, con cámara controlada por el agente.
- Demostraciones de agentes visuales: integrar el pipeline en un agente mayor que decida tomas y verifique cumplimiento de acciones comparando el vídeo con el proxy.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El repo de adaptadores ocupa 4,8 GB, pero el pipeline completo requiere además el transformer MiniMax-H3 Ref2VA en BF16, el codificador Qwen3-VL-32B en BF16 y dos VAE (FP16 y FP32); las instrucciones oficiales indican ejecutar el render en una GPU NVIDIA, sin especificar VRAM mínima.
- Con un codificador de 32 000 millones de parámetros en BF16, cabe esperar decenas de gigabytes de VRAM solo para el codificador; no es viable en GPUs de consumo de gama media.
- GPU recomendadas: no disponibles en la información proporcionada; el README solo indica "NVIDIA GPU" y no cita modelos concretos como A100, H100 o RTX 4090.
- Despliegue: repositorio oficial `NoizAI/AuraWorld` con `scripts/render_example.py`; descarga de pesos mediante `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuraWorld (LoRA sobre MiniMax-H3) | LoRA rango 128; base no disponible | no disponible | sin benchmarks | MiniMax H3 Community License | Hugging Face (NoizAI/AuraWorld) |
| MiniMax-H3 base (Comfy-Org/MiniMax-H3) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas comparables de world models o vídeo condicionado | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada otros modelos equivalentes de "código a mundo" con adaptadores LoRA por escenario, por lo que la comparativa con alternativas queda como no disponible.

## Limitaciones y advertencias
- Licencia restrictiva: MiniMax H3 Community License Agreement incluye restricciones territoriales y una política de uso aceptable (Exhibit A); no es una licencia permisiva y debe revisarse antes de uso comercial o redistribución. El código del repositorio, distinto de los pesos, es MIT.
- Solo se publican cuatro adaptadores para cuatro escenarios concretos; no hay garantía de generalización a otros mundos sin reentrenar el LoRA.
- El material distribuido son adaptadores, no un modelo autónomo: el usuario debe descargar los pesos base de MiniMax-H3 y el procesador Qwen3-VL, con los requisitos de hardware que ello implica.
- Riesgo de alucinación visual y de deriva de cámara: el clip generado puede no corresponder con la trayectoria planificada; el propio pipeline lo compensa con comparación contra proxies, pero en producción conviene mantener esa verificación.
- Clips limitados a ocho segundos; no se documenta cómo extender la duración ni是什么样的... (no disponible información sobre extensión de duración).
- Sesgos e idiomas: no hay información sobre sesgos ni sobre cobertura lingüística de los prompts; el codificador Qwen3-VL soporta texto multiidioma, pero la model card no detalla los idiomas admitidos.
- Advertencia de fecha y disponibilidad: el checkpoint se publicó el 16 de diciembre de 2026 con 0 descargas y 4 likes, por lo que el ecosistema de soporte y las integraciones de terceros son mínimos.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/NoizAI/AuraWorld
- Paper (arXiv 2612.26709): https://arxiv.org/abs/2612.26709 y PDF https://arxiv.org/pdf/2612.26709
- Página del proyecto: https://auraworld-project.github.io/
- Repositorio de código: https://github.com/NoizAI/AuraWorld
- Modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- NOTICE del repo: https://huggingface.co/NoizAI/AuraWorld/blob/main/NOTICE
- Codificador de texto base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
