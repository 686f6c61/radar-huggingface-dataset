# Team-AER/ace-step-v1.5-mlx

## Resumen

ACE-Step v1.5 MLX es una conversión del modelo de generación de música texto-a-audio ACE-Step 1.5 Turbo, adaptada para ejecutarse de forma nativa en Apple Silicon mediante el framework MLX. Lo desarrolla el equipo Team-AER como componente del motor de la aplicación Cantis, una app de macOS para crear música en local, donde el modelo recibe el nombre interno de "Fast". El modelo base original procede del equipo ACE-Step y se distribuye bajo licencia MIT.

La relevancia de esta conversión radica en que permite inferencia local de generación musical en hardware de consumo de Apple (chips M-series), sin depender de GPUs dedicadas ni de servicios en la nube. El repositorio ocupa 12 GB e incluye pesos en FP16 safetensors organizados en cuatro componentes: un diffusion transformer (dit), un codificador de texto con su tokenizador (text), un VAE de audio (vae) y un modelo de lenguaje opcional a 5 Hz (lm).

La información publicada por el autor es escasa: no se detallan el número de parámetros, la longitud de contexto textual ni los datos de entrenamiento del modelo base. Esta ficha recoge únicamente los datos verificables en la model card y en los metadatos de Hugging Face, señalando explícitamente los campos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (dit) + codificador de texto + VAE de audio + LM opcional a 5 Hz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (pesos publicados en safetensors FP16); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (modelo texto-a-audio; el texto de condicionamiento depende del codificador de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16), convertidos con `tools/convert_weights.py` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusión para audio: un diffusion transformer (dit) genera el audio latente a partir de condicionamiento textual, un codificador de texto procesa el prompt del usuario y un VAE de audio decodifica el latente en forma de onda. El repositorio incluye además un modelo de lenguaje opcional a 5 Hz con su tokenizador, presumiblemente para estructuración temporal de la generación musical. El componente `dit/` incorpora también un "silence latent" para el arranque de la difusión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset musical, ni sobre si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La conversión a MLX se realizó exclusivamente con el script `convert_weights.py` del repositorio Cantis, en FP16, sin que la model card documente cambios arquitectónicos respecto al modelo original ACE-Step/Ace-Step1.5.

## Capacidades

- Generación de música y audio a partir de descripciones textuales (text-to-music / text-to-audio).
- Generación de bocetos e ideas musicales rápidas (el autor lo describe como modelo para "sketches" rápidos).
- Integración como modelo "Fast" dentro de la app Cantis para macOS.
- Uso como base para la función "Personal sounds" de Cantis.
- Componente de modelo de lenguaje opcional a 5 Hz para estructura temporal.
- Ejecución local en Apple Silicon mediante MLX.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio de entrada.

## Casos de uso

- Creación musical asistida en macOS: un usuario describe con texto el estilo, instrumentación o ambiente deseado y el modelo genera un boceto de audio que puede iterar dentro de Cantis, aprovechando la ejecución local en Apple Silicon.
- Prototipado rápido de ideas para compositores: el modelo "Fast" está pensado para generar esbozos en segundos, lo que permite explorar variaciones de una idea antes de desarrollarla en un DAW.
- Generación de bandas sonoras para vídeo y podcasts: producir fragmentos musicales de ambiente a partir de prompts de texto, sin salir del equipo ni depender de APIs externas.
- Diseño de sonido personalizado ("Personal sounds"): la app Cantis usa este modelo como base para generar sonidos adaptados al usuario, según indica la model card.
- Aplicaciones de accesibilidad musical: permitir a personas sin formación en producción generar material musical describiéndolo en lenguaje natural, con privacidad total al ejecutarse en local.
- Investigación y experimentación con modelos de difusión de audio en MLX: el repositorio sirve como referencia para estudiar la conversión de un diffusion transformer de audio a Apple Silicon y su integración en una app nativa.
- Desarrollo de demos y herramientas educativas: al ser MIT y ejecutarse en hardware de consumo, puede integrarse en talleres o prototipos docentes sobre generación musical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 12 GB en FP16, por lo que se necesita al menos ese espacio en disco y una cantidad de memoria unificada comparable para cargar todos los componentes (dit, text, vae, lm).
- GPU recomendadas: no disponible. El modelo está diseñado específicamente para Apple Silicon (chips M-series) mediante MLX; no se documenta compatibilidad con CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada suficiente (orientativamente 16 GB o más, dado el tamaño del repo); no se especifican requisitos mínimos exactos.
- Opciones de despliegue: framework MLX y la aplicación Cantis para macOS. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step v1.5 MLX (este) | no disponible | no disponible | MIT | Apple Silicon (MLX) | Hugging Face |
| ACE-Step/Ace-Step1.5 (base) | no disponible | no disponible | MIT | no disponible | Hugging Face |
| Otros modelos text-to-music open source | no disponible | no disponible | varía | varía | varía |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al ser un modelo generativo de música entrenado con datos no especificados, puede reproducir estilos o patrones culturalmente sesgados.
- Riesgo de alucinación en el sentido de generar audio que no se ajuste al prompt; no hay métricas publicadas de fidelidad prompt-audio.
- No se especifican los idiomas soportados en el condicionamiento textual; el comportamiento multilingüe es incierto.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar la atribución al equipo ACE-Step y a Team-AER.
- El modelo está optimizado para Apple Silicon con MLX; no hay garantía de funcionamiento en otras plataformas sin reconversión.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- La información técnica publicada es muy limitada (sin parámetros, contexto ni benchmarks), lo que dificulta evaluar su calidad frente a alternativas.
- El componente de modelo de lenguaje es opcional; su omisión puede alterar el comportamiento de generación.

## Enlaces

- Hugging Face: https://huggingface.co/Team-AER/ace-step-v1.5-mlx
- Modelo base: https://huggingface.co/ACE-Step/Ace-Step1.5
- Repositorio ACE-Step 1.5: https://github.com/ace-step/ACE-Step-1.5
- App Cantis: https://github.com/Team-AER/Cantis
- Script de conversión: https://github.com/Team-AER/Cantis/blob/main/tools/convert_weights.py
