# OpenLatentLab/LATENT-Fable

## Resumen

LATENT-Fable es un perfil de configuración local publicado por OpenLatentLab (LATENT LABS) para convertir una regla física imposible en una escena narrativa breve y en un prompt de imagen coherente con ella. No es un modelo entrenado desde cero: el repositorio contiene una plantilla de chat, un "worksheet" determinista en Python, un constructor de GGUF y un Stack de configuración que se apoya en una copia local del GGUF cuantizado Q4_K_M (4,92 GB) de Grok OSS Apollyon 8B, derivado de Llama 3.1 8B.

El modelo resuelve un problema de generación multimodal encadenada: mantener la coherencia de detalles literales (objeto central, paleta de color, punto de vista) entre dos salidas distintas, una descripción textual y un prompt para modelos de imagen. Para ello añade una comprobación de continuidad que verifica que esos detalles aparezcan literalmente en ambas secciones.

Es relevante porque demuestra un patrón de distribución "perfil de rol" sobre pesos de terceros sin redistribuir el GGUF: el autor solo publica metadatos modificados (plantilla de chat, receta de muestreo) y herramientas de inferencia local vía llama.cpp. La对整个 ficha se limita a lo documentado en la model card; no hay datos de entrenamiento, benchmarks ni evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.1 8B vía Grok OSS Apollyon 8B) |
| Parametros totales | Aproximadamente 8 000 millones (modelo base Llama 3.1 8B invocado, no alojado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3 072 tokens usados en las pruebas; no se documenta el máximo del modelo base |
| Tipos de cuantizacion | GGUF Q4_K_M (4,92 GB) es la única variante referenciada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (perfil); el GGUF de origen tiene sus propios terminos |
| Formato de pesos | No se distribuyen pesos; el repo incluye GGUF builder, JSON Stack, plantilla Jinja y scripts Python |

## Arquitectura y entrenamiento

El repositorio no entrena ni fine-tunea pesos. LATENT-Fable se describe como un "local profile" compuesto por: `model.jinja` (plantilla de chat), `desk.py` (worksheet determinista con biblioteca estándar de Python), `example.json` (caso de ejemplo), `build.py` (constructor de GGUF?la card se interrumpe) y `LATENT-Fable.json` (Stack importable en la app). Según el autor, el build local modifica los metadatos del GGUF y la plantilla de chat, pero deja intactos el vocabulario del tokenizador, el layout de tensores y los pesos aprendidos.

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, porque no hay entrenamiento propio. La innovación principal es el pipeline de dos salidas (SCENE + IMAGE) con una comprobación de continuidad que verifica la presencia literal de cada detalle (objeto y colores) en ambas secciones, con la limitación explícita de que puede marcar un sinónimo como ausente. La receta de muestreo documentada es: temperature 0,7, top_p 0,92, límite de respuesta 512 tokens.

## Capacidades

- Generación de texto narrativo corto (escena de apertura) condicionada a una regla física imposible.
- Generación de prompts de imagen en texto, separados en sección SCENE e IMAGE, consumibles por otros modelos (Glass, Dusk).
- Conservación de objetos y paletas literales entre las dos secciones mediante comprobación de continuidad.
- Escritura de acción y dirección de cámara en modo comando guiado.
- Inferencia completamente local mediante llama.cpp, sin envío de datos a servidores.
- Funcionamiento solo con el worksheet (sin modelo) para generar la plantilla de prompt.
- Idiomas: inglés únicamente.
- No se documenta soporte de tool calling, agentes, visión ni modo de razonamiento explícito.

## Casos de uso

- Producción de prompts consistentes para modelado de imagen: la combinación SCENE/IMAGE con comprobación de continuidad evita que un objeto clave (p. ej. una canoa roja) aparezca en el texto y se pierda en el prompt de imagen.
- Storyboarding rápido de proyectos creativos: a partir de una única regla (un lago que refleja ocho minutos atrás) se obtiene una escena utilizable y una dirección de cámara.
- Ilustración de conceptos financieros como analogía visual: la card propone usar Fable para una analogía visual de pools de liquidez, manteniendo la ilustración separada de los datos binarios reales de Meteora DLMM.
- Automatización de lotes de variaciones: modificando `example.json` (regla, objeto, paleta, punto de vista) se generan múltiples escenas y prompts con el mismo esquema, ejecutables en el portátil sin API.
- Flujos de trabajo con privacidad de datos: al ejecutar `desk.py` y el GGUF localmente, no se envían prompts ni contexto a ningún servicio externo; el Stack declara no incluir historial de chat, datos de cuenta ni concesiones de acceso.
- Revisión de borradores propios: el modo `--review draft.txt` verifica que un texto guardado contenga los mismos objetos y colores que el prompt de imagen asociado.
- Enseñanza de prompting estructurado: el worksheet sin modelo permite demostrar cómo se compone una plantilla de prompt y una comprobación de consistencia sin depender de la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El GGUF de referencia ocupa 4,92 GB (Q4_K_M, Llama 3.1 8B), lo que permite inferencia en GPU de consumo con 8 GB de VRAM o más, y con mayor holgura en GPUs de 12-16 GB.
- GPU recomendadas: no documentadas específicamente por el autor. Por tamaño de modelo, caben con holgura en RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y A100/H100; en RTX 3060 12 GB también, con margen limitado.
- Cabe en GPU de consumo: sí, es el objetivo declarado ("on-device", "local-inference").
- Opciones de despliegue: llama.cpp (vía `llama-cli`, ruta principal documentada); no se mencionan vLLM, Ollama ni TGI. La integración con la app LATENT usa la importación del Stack JSON.
- Latencia y throughput estimados: no disponibles. El contexto probado es de 3 072 tokens y el límite de respuesta de 512 tokens.
- Requiere Python 3.10 o superior para los scripts; el worksheet usa solo la biblioteca estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| LATENT-Fable | ~8B (base Llama 3.1 8B) | 3 072 tokens probados | Apache 2.0 (perfil) | Plantilla de rol + worksheet para prompts imagen |
| Llama 3.1 8B Instruct | 8B | Hasta 128K (según model card del base) | Llama 3.1 Community License | Chat general e instrucciones |
| Grok OSS Apollyon 8B | 8B | No disponible en esta ficha | Ver términos del repo de origen | Base GGUF usada localmente por Fable |
| LATENT-Glass / LATENT-Dusk | No disponible | No disponible | Apache 2.0 (perfil) | Modelos de imagen receptores de los prompts generados |

Los datos de contexto de los modelos base no forman parte de la información proporcionada para esta ficha; se señala como referencia de categoría.

## Limitaciones y advertencias

- El modelo no se publica: hay que descargar y autorizar por separado el GGUF de `mradermacher/grok-oss-Apollyon-8B-GGUF`, cuyos términos pueden diferir de la licencia Apache 2.0 del perfil.
- Idiomas: solo inglés; no hay soporte documentado de castellano ni de otros idiomas.
- La comprobación de continuidad compara literales y puede marcar como ausente un sinónimo correcto en el texto narrativo.
- El contexto de pruebas documentado es de 3 072 tokens; el comportamiento más allá no está verificado.
- Riesgo de alucinación inherente al modelo base de 8B: en tareas creativas puede inventar detalles no incluidos en la regla, por lo que conviene revisar la salida.
- La card advierte de usar Fable solo para analogías visuales, no para datos financieros reales; para comparación de rangos usa Tally y para fees usa Rift.
- No se proporcionan benchmarks ni evaluación de calidad; cualquier afirmación de rendimiento queda sin verificar.
- La model card proporcionada está truncada al final ("The builder verifies th..."), por lo que puede faltar documentación del constructor `build.py`.
- El repositorio no contiene pesos (0,0 GB), solo plantillas y scripts; la reproducibilidad depende de la disponibilidad del GGUF externo citado.

## Enlaces

- Hugging Face: https://huggingface.co/OpenLatentLab/LATENT-Fable
- GGUF de origen: https://huggingface.co/mradermacher/grok-oss-Apollyon-8B-GGUF
- Sitio del proyecto: https://openlatent.net/
- Documentación: https://openlatent.net/docs
- Aplicación LATENT: https://openlatent.net/app/#models
- GitHub OpenLatentLab: https://github.com/OpenLatentLab/latent
- X / Twitter: https://x.com/openlatent
- Modelo LATENT-Glass: https://huggingface.co/OpenLatentLab/LATENT-Glass
- Modelo LATENT-Dusk: https://huggingface.co/OpenLatentLab/LATENT-Dusk
- Modelo LATENT-Tally: https://huggingface.co/OpenLatentLab/LATENT-Tally
- Modelo LATENT-Rift: https://huggingface.co/OpenLatentLab/LATENT-Rift
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/cli
