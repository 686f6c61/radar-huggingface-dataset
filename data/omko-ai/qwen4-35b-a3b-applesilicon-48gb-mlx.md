# omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen, con 35.000 millones de parámetros totales y 3.000 millones activos por token. Esta ficha documenta la build cuantizada en MLX publicada por omko-ai, pensada específicamente para ejecutar el modelo en Macs con Apple silicon y 48 GB de memoria unificada o más, mediante el runtime oMLX.

La build ocupa 34,9 GB en disco y emplea cuantización de 3 bits (etiqueta `3-bit` en el repositorio) junto con offload SSD de n-gramas: según el autor, 26,6 GB de pesos permanecen en memoria y 8,3 GB se leen desde la unidad SSD. El modelo acepta entrada de texto e imagen y activa de forma automática el borrador MTP (multi-token prediction) para decodificación especulativa.

Es relevante porque demuestra que un MoE de 35B con visión y 32.768 tokens de contexto puede ejecutarse de forma local en hardware de consumo de Apple, con una degradación medida de 0,060 de KLD medio respecto al modelo original y un 93,0 % de coincidencia en el token de mayor probabilidad. El autor lo compara con otras cinco builds públicas de tamaño similar, siendo la suya la de menor KLD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE); arquitectura concreta del transformer base no disponible |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) por token |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 3 bits (build MLX cuantizada; se desconoce si hay variantes adicionales en el repo) |
| Idiomas soportados | no disponible |
| Licencia | OOML (licencia personalizada, licencia declarada como "other") |
| Formato de pesos | safetensors (formato MLX), etiqueta `mlx` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una mezcla de expertos (MoE) de 35.000 millones de parámetros con 3.000 millones activos por token, lo que permite ratios de cómputo por token propios de un modelo de 3B manteniendo la capacidad de un modelo de 35B. La model card no detalla el número de expertos, el mecanismo de enrutamiento ni si se trata de un transformer estándar o híbrido.

La build de omko-ai aplica cuantización en 3 bits con una receta propia denominada "Omko Fit v1" (documentada en un changelog del autor) y soporta tres innovaciones de inferencia: offload SSD de n-gramas (`qwen4_ple_ssd_offload`, junto con ajustes heredados `deepseek_v41_engram_ssd_offload` y `hy4_engram_ssd_offload`), MTP (multi-token prediction) para decodificación especulativa, y entrada de texto e imagen. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en modo multi-turno.
- Entrada multimodal: texto e imagen (`image-text-to-text`), con soporte de visión activado en la build de 48 GB.
- Decodificación especulativa mediante MTP activada automáticamente.
- Contexto de 32.768 tokens para conversaciones y documentos largos.
- Offload SSD de n-gramas para reducir la memoria residente requerida.
- API compatible con OpenAI en oMLX (`http://localhost:8000/v1`), apta para agentes y aplicaciones externas.
- No se han documentado de forma explícita capacidades de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Asistentes locales con privacidad estricta: la build se ejecuta íntegramente en un Mac con Apple silicon y 48 GB, sin enviar datos a servicios en la nube, adecuada para documentos sensibles de empresa o investigación.
- Análisis de documentos e imágenes en escritorio: el soporte de texto e imagen permite consultar capturas, diagramas o PDFs escaneados con 32.768 tokens de contexto en un flujo offline.
- Desarrollo con agentes sobre API local: oMLX expone un endpoint compatible con OpenAI, por lo que herramientas que hablan con OpenAI pueden apuntarse a `localhost:8000` sin cambios de código.
- Prototipado y experimentación en investigación: la comparativa de KLD entre builds permite elegir el equilibrio entre memoria (24, 36 o 48 GB), calidad (KLD de 0,241 a 0,060) y velocidad (75 a 89 tok/s).
- Generación de texto y tareas dechat en producción de bajo volumen: con 84 tok/s en un Mac mini M5 Pro de 48 GB, es viable para tiradas interactivas y pipelines de contenido modestos.
- Evaluación de cuantizaciones alternativas: el modelo sirve como referencia para comparar recetas de cuantización en Apple silicon usando como métricas KLD medio y coincidencia del token top.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K y similares) en la información disponible. La model card publica métricas de fidelidad de la cuantización frente al modelo original:

| Build | Tamano (GB) | KLD medio | Coincidencia token top |
|---|---|---|---|
| Shiftedx Quality | 33,33 | 0,184 | 87,7 % |
| Xylolabs MLX-4bit | 34,81 | 0,075 | 92,1 % |
| Omko MLX 48GB (esta build) | 34,90 | 0,060 | 93,0 % |
| Unsloth MLX-4bit | 34,90 | 0,067 | 92,8 % |
| mlx-community oQ4e-mtp | 35,20 | 0,080 | 92,0 % |
| VisualInference 4bit-36GB | 36,45 | 0,085 | 91,7 % |

Además, la model card reporta 84 tokens por segundo en un Mac mini con Apple M5 Pro (48 GB) bajo oMLX. La propia build de 36 GB alcanza 89 tok/s y la de 24 GB, 75 tok/s.

## Requisitos de hardware

- Memoria unificada mínima: 48 GB en Mac con Apple silicon; 26,6 GB de pesos residentes en memoria y 8,3 GB leídos desde SSD con el offload SSD de n-gramas activado.
- Disco: 34,9 GB de pesos.
- GPU: Apple silicon exclusivamente; no es compatible con GPU NVIDIA ni AMD.
- Consumer GPU: cabe en Macs de 48 GB o más. Existen builds alternativas para Macs de 36 GB y 24 GB (esta última solo texto), publicadas en repos separados por omko-ai.
- Despliegue: oMLX 0.8.5 o superior sobre macOS 15 o posterior; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y rendimiento: 84 tok/s en Mac mini M5 Pro (48 GB); hay que activar "Trust Remote Code" y "SSD N-gram Offload", ya que el tokenizador es código Python y la memoria asumida depende del offload.
- Servidor: oMLX ofrece API compatible con OpenAI en `http://localhost:8000/v1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD medio | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B MoE (3B activos) | 32.768 | 0 (referencia) | no disponible | no disponible |
| Omko MLX 48GB | 35B MoE (3B activos) | 32.768 | 0,060 | OOML | Apple silicon 48 GB |
| Omko MLX 36GB | 35B MoE (3B activos) | 32.768 | 0,080 | OOML | Apple silicon 36 GB |
| Unsloth MLX-4bit | 35B MoE (3B activos) | 32.768 | 0,067 | no disponible | Apple silicon |
| mlx-community oQ4e-mtp | 35B MoE (3B activos) | 32.768 | 0,080 | no disponible | Apple silicon |

Las alternativas de tamaño comparable son builds cuantizadas del mismo modelo base; la de omko-ai logra el menor KLD (0,060) y la mayor coincidencia de token top (93,0 %) de la comparativa. No se proporcionan datos de modelos comparables de la misma tarea y rango de parámetros fuera del ecosistema Qwen4.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible; el modelo no incluye datos de calibración de errores en la model card.
- Idiomas: no se declaran idiomas soportados, por lo que el soporte multilingüe no está verificado.
- Licencia: la licencia OOML (personalizada) puede restringir el uso comercial; hay que leer el archivo LICENSE antes de desplegar en producción. Además, el modelo base Qwen4-35B-A3B tiene su propia licencia que debe respetarse en cadena.
- Dependencia de oMLX: el despliegue requiere oMLX 0.8.5 o posterior, "Trust Remote Code" activado (ejecuta tokenizador en Python) y offload SSD activo para cumplir la memoria declarada.
- Cuantización agresiva: 3 bits con KLD de 0,060 implica cierta deriva frente al original; en tareas sensibles a exactitud conviene validar.
- Plataforma: solo Apple silicon; no hay binarios ni soporte documentado para Linux o GPUs dedicadas.
- Modelo reciente y con pocas descargas (612) y 0 likes: comunidad y validación externa limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 24 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX
- Build de 36 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX
- Runtime oMLX: https://github.com/jundot/omlx
- Descarga oMLX 0.8.5 para macOS 26/27: https://github.com/jundot/omlx/releases/download/v0.8.5/oMLX-0.8.5-macos26-27.dmg
- Descarga oMLX 0.8.5 para macOS 15: https://github.com/jundot/omlx/releases/download/v0.8.5/oMLX-0.8.5-macos15-sequoia.dmg
- Utilidad uv: https://docs.astral.sh/uv/
