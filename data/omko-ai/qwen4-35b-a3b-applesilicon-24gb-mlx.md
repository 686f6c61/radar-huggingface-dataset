# omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta ficha describe la build cuantizada que el usuario omko-ai publica en Hugging Face para ejecutarse en Macs con Apple silicon a traves de oMLX, un runtime MLX orientado a este hardware. El repositorio empaqueta los pesos en formato MLX safetensors con cuantizacion de 3 bits y un tamano en disco de 23,7 GB, pensado para equipos con 24 GB de memoria unificada o mas.

La relevancia de esta build radica en que hace viable un modelo MoE de 35B en un Mac de gama media mediante tecnicas de compresion agresivas y offload de n-gramas a SSD. El autor publica metricas de fidelidad frente al modelo original BF16 (KLD medio de 0,241 y 86,1 % de coincidencia en el token superior) y una velocidad de 75 tokens por segundo en un Mac mini con M5 Pro. Se ofrece como alternativa a otras builds del mismo modelo base con mayor huella de memoria y mejor fidelidad.

La model card indica que esta variante concreta de 24 GB acepta solo entrada de texto, a diferencia de las builds de 36 GB y 48 GB del mismo autor, que admiten texto e imagen. El modelo base es Qwen/Qwen4-35B-A3B, y la licencia aplicada a esta build es OOML (ooml), distinta de la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.827 (segun safetensors); la model card indica 35B |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (build MLX); existe build GGUF desde 12,95 GB en otro repo del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | OOML (ooml), licencia "other" en Hugging Face |
| Formato de pesos | Safetensors en formato MLX (libreria mlx) |
| Tamano en disco | 23,7 GB |
| Runtime | oMLX 0.8.5 o superior, macOS 15 o superior, Apple silicon |
| Entrada | Solo texto en esta build |
| Memoria recomendada | 24 GB o mas de memoria unificada |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La model card de esta build no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la documentacion del modelo original de Qwen, que no se incluye en la informacion disponible.

La innovacion principal de esta publicacion no esta en el entrenamiento sino en la compresion y el despliegue: se trata de una cuantizacion a 3 bits en formato MLX, con soporte de SSD N-gram Offload en oMLX, que mantiene en memoria unos 15 GB del modelo y descarga el resto a disco. El autor reporta metricas de fidelidad frente al BF16 original medidas sobre 854.335 tokens generados a partir de 600 prompts de chat, codigo, uso de herramientas, matematicas y multilingue. La build de 24 GB obtiene un KLD medio de 0,241 y un 86,1 % de coincidencia en el token superior, frente a 0,277 y 84,6 % de una build alternativa de 3 bits y 32 GB, y 0,498 y 78,5 % de una build de 2 bits y 24 GB.

## Capacidades

- Generacion de texto en modo conversacional, con muestreo recomendado de temperatura 1,0, top-p 0,95, top-k 20 y min-p 0.
- Razonamiento y resolucion de problemas, segun la naturaleza del modelo base Qwen4-35B-A3B.
- Generacion de codigo, dado que el conjunto de evaluacion del autor incluye prompts de programacion.
- Uso de herramientas (tool use), tambien presente en el conjunto de evaluacion del autor.
- Capacidades matematicas, incluidas en los prompts de evaluacion.
- Capacidades multilingues, presentes en el conjunto de evaluacion del autor, aunque la lista concreta de idiomas no esta disponible.
- Servicio mediante API compatible con OpenAI en `http://localhost:8000/v1`.
- Entrada de imagen: no disponible en esta build de 24 GB (solo texto); las builds de 36 GB y 48 GB del mismo autor si admiten texto e imagen.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y explicar codigo desde un Mac con 24 GB de memoria unificada, sin depender de servicios en la nube, usando la API compatible con OpenAI que expone oMLX.
- Automatizacion de agentes con tool calling: al soportar uso de herramientas, puede integrarse en flujos de agente que consulten APIs o ejecuten funciones, apuntando el cliente a `http://localhost:8000/v1` con el identificador `Qwen4-35B-A3B-MLX-24GB`.
- Prototipado de aplicaciones de chat en escritorio: desarrolladores que trabajan en macOS pueden levantar un servidor local con oMLX y probar interfaces conversacionales multi-turno sin coste de inferencia remota.
- Procesamiento por lotes de texto en equipos de desarrollo: con 75 tokens por segundo en un M5 Pro, resulta adecuado para tareas de resumen, clasificacion o reescritura de volumen moderado ejecutadas en local.
- Evaluacion de modelos MoE en hardware de consumo: investigadores pueden comparar el comportamiento de un MoE de 35B cuantizado a 3 bits frente al BF16 original usando las metricas de KLD y coincidencia de token superior que publica el autor.
- Educacion y experimentacion sin conexion: al ejecutarse integramente en local, permite practicar con un modelo de gran tamano en entornos sin acceso a internet o con requisitos de privacidad estrictos.
- Desarrollo de asistentes tecnicos especializados: la ventana de contexto no esta documentada en esta ficha, por lo que conviene verificar la del modelo base antes de disenar flujos con documentos largos.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estandar como MMLU, HumanEval o GSM8K. En su lugar, ofrece metricas de fidelidad de la cuantizacion frente al modelo original BF16, medidas sobre 854.335 tokens:

| Build | Tamano (GB) | KLD medio | Coincidencia token superior | Velocidad (tok/s) |
|---|---|---|---|---|
| VisualInference 3bit-32GB | 22,40 | 0,277 | 84,6 % | No disponible |
| Omko MLX 24GB (esta build) | 23,68 | 0,241 | 86,1 % | 75 |
| VisualInference 2bit-24GB | 24,82 | 0,498 | 78,5 % | No disponible |
| Omko MLX 36GB | 30,9 | 0,080 | 91,9 % | 89 |
| Omko MLX 48GB | 34,9 | 0,060 | 93,0 % | 84 |

Las velocidades se midieron en un Mac mini con Apple M5 Pro de 48 GB ejecutando oMLX. El autor advierte que el KLD depende del texto evaluado y que las comparaciones deben hacerse dentro de la misma columna.

## Requisitos de hardware

- Memoria unificada: 24 GB o mas para esta build; con SSD N-gram Offload activado, oMLX mantiene unos 15 GB en memoria.
- Hardware: Macs con Apple silicon (probado en Mac mini con M5 Pro de 48 GB) y macOS 15 o superior.
- GPU dedicadas: no aplica a esta build MLX; el autor publica una build GGUF para llama.cpp en GPUs, CPUs y Macs desde 12,95 GB.
- Cabe en equipos de consumo Apple: si, en Macs con 24 GB de memoria unificada o mas.
- Despliegue: oMLX 0.8.5 o superior, con interfaz de linea de comandos `omlx-cli serve` o la aplicacion de barra de menu; API compatible con OpenAI en el puerto 8000.
- Requisitos de configuracion: activar Trust Remote Code (el tokenizador es codigo Python) y SSD N-gram Offload.
- Rendimiento: 75 tokens por segundo en un M5 Pro de 48 GB; no se dispone de datos de latencia para otros equipos.
- Descarga: mediante `hf download` de huggingface_hub, con un total de 23,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Omko MLX 24GB (esta build) | 35B totales, 3B activos | No disponible | MLX safetensors 3 bits | OOML | Solo texto; 75 tok/s en M5 Pro |
| Omko MLX 36GB | 35B totales, 3B activos | No disponible | MLX safetensors | OOML | Texto e imagen; KLD 0,080; 89 tok/s |
| Omko MLX 48GB | 35B totales, 3B activos | No disponible | MLX safetensors | OOML | Texto e imagen; KLD 0,060; 84 tok/s |
| Omko GGUF (llama.cpp) | 35B totales, 3B activos | No disponible | GGUF desde 12,95 GB | OOML | Compatible con llama.cpp en GPUs, CPUs y Macs |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, 3B activos | No disponible | BF16 | La del modelo original | Texto e imagen; referencia de fidelidad |

No se dispone de datos de benchmarks estandar para comparar con modelos de otras familias del mismo tamano.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce deriva respecto al modelo original: KLD medio de 0,241 y 13,9 % de tokens superiores distintos al BF16.
- Esta build concreta solo acepta entrada de texto; las capacidades multimodales del modelo base no estan disponibles aqui.
- La longitud de contexto y los idiomas soportados no se documentan en la informacion disponible; conviene consultar la model card del modelo base antes de usarla en produccion.
- La licencia OOML es distinta de la del modelo original y debe revisarse para uso comercial; el repositorio la marca como "other".
- Requiere activar Trust Remote Code, lo que implica ejecutar codigo Python del tokenizador; debe evaluarse el riesgo en entornos sensibles.
- El rendimiento depende del SSD N-gram Offload; sin el, la huella en memoria aumenta y puede superar los 24 GB.
- No se han publicado evaluaciones en benchmarks estandar, por lo que no hay evidencia publica de calidad en tareas como MMLU o HumanEval para esta build.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- El modelo solo se ha probado en oMLX sobre macOS; no hay garantias de funcionamiento en otros runtimes MLX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build MLX de 36 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX
- Build MLX de 48 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Runtime oMLX (repositorio): https://github.com/jundot/omlx
- Descargas de oMLX: https://github.com/jundot/omlx/releases
- Instalador de uv: https://docs.astral.sh/uv/
