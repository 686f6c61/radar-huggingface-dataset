# Team-AER/ace-step-v1.5-sft-mlx

## Resumen

ACE-Step v1.5 SFT para Cantis es una conversión del modelo de generación de música a partir de texto ACE-Music/acestep-v15-sft, adaptada por Team-AER para ejecutarse en Apple Silicon mediante el framework MLX. El modelo original lo desarrolla el equipo de ACE-Step y se distribuye bajo licencia MIT. Cantis, la aplicación de macOS que lo integra, lo comercializa internamente como "Detailed" y lo presenta como la variante orientada a pistas acabadas que siguen con fidelidad la descripción textual del usuario.

La arquitectura sigue el esquema de los modelos de difusión para audio: un diffusion transformer (DiT) que genera latentes de audio, un codificador de texto que procesa el prompt, un VAE de audio que decodifica los latentes a forma de onda y, opcionalmente, un modelo de lenguaje a 5 Hz que actúa como componente auxiliar. El repositorio ocupa 7,7 GB y los pesos se distribuyen en safetensors en FP16, convertidos con la herramienta `tools/convert_weights.py` del propio proyecto Cantis.

La relevancia de esta ficha es doble: por un lado, documenta una conversión específica para el ecosistema MLX que permite generar música en local en equipos Mac sin depender de servicios en la nube; por otro, sirve de referencia del modelo base ACE-Step 1.5 en su variante SFT (supervised fine-tuning). La información pública disponible es escasa y se limita a la model card de la conversión, por lo que varios parámetros técnicos se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión con diffusion transformer (DiT), codificador de texto, VAE de audio y LM auxiliar opcional a 5 Hz |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 en safetensors (conversión MLX); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (el prompt es texto; la salida es audio) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16), organizados en `dit/`, `text/`, `vae/` y `lm/` |
| Tamaño del repositorio | 7,7 GB |
| Framework de ejecución | MLX (Apple Silicon) |
| Modelo base | ACE-Music/acestep-v15-sft |
| Pipeline | text-to-audio |

## Arquitectura y entrenamiento

El modelo es un sistema de difusión para generación de audio musical. La pieza central es un diffusion transformer (DiT) que opera sobre latentes de audio; el prompt de texto se codifica con un encoder dedicado (carpeta `text/`), y un VAE de audio (carpeta `vae/`) se encarga de decodificar los latentes finales a forma de onda. El repositorio incluye además un latente de silencio (`silence latent`) dentro de `dit/`, habitual en pipelines de difusión para inicializar o condicionar la generación. Opcionalmente se distribuye un modelo de lenguaje a 5 Hz con su tokenizador (carpeta `lm/`), que actúa como componente auxiliar del pipeline.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base incorporó RLHF o DPO. La variante aquí documentada es la conversión de los pesos SFT (supervised fine-tuning) del modelo ACE-Step 1.5 al formato MLX en FP16, realizada con el script `tools/convert_weights.py` del repositorio Cantis. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de música a partir de descripciones textuales (text-to-music), con orientación a pistas acabadas que siguen de cerca el prompt.
- Generación de audio en general (pipeline `text-to-audio`), no limitada exclusivamente a música.
- Ejecución local en Apple Silicon mediante MLX, sin necesidad de GPU NVIDIA ni de servicios en la nube.
- Integración con la aplicación Cantis para macOS, que descarga el repositorio automáticamente al seleccionar el modelo.
- Componente de lenguaje auxiliar opcional a 5 Hz para el pipeline.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio de entrada ni modo de razonamiento explícito.

## Casos de uso

- Producción musical asistida en Mac: un compositor describe la pista que quiere (género, instrumentación, tempo, ambiente) y el modelo genera una propuesta inicial que sirve como borrador o maqueta, aprovechando la ejecución local en Apple Silicon.
- Generación de bandas sonoras para vídeo y podcasts: creadores que necesitan música de fondo original sin problemas de licencias pueden generar pistas a medida directamente en su equipo, con la licencia MIT del modelo base.
- Prototipado rápido de ideas musicales: al ejecutarse en local y sin latencia de red, permite iterar sobre variaciones de un mismo prompt en cuestión de segundos o minutos, según el hardware.
- Desarrollo de aplicaciones de audio generativo: integración del modelo MLX en apps de macOS mediante el código de Cantis, que ya gestiona la descarga y carga de los pesos.
- Investigación en generación de audio: el repositorio separa claramente DiT, encoder de texto, VAE y LM, lo que facilita experimentar con cada componente por separado en un entorno MLX.
- Generación de jingles y música para publicidad o contenido corto: la variante SFT está pensada para resultados finales que respetan la descripción, adecuada para piezas breves con requisitos concretos de estilo.
- Pruebas de concepto de text-to-music en entornos sin GPU dedicada: equipos Mac con Apple Silicon pueden ejecutar el pipeline sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 7,7 GB en FP16, por lo que se requiere memoria unificada suficiente para cargar DiT, encoder de texto, VAE y, opcionalmente, el LM.
- GPU recomendadas: exclusivamente Apple Silicon (MLX); no se contemplan GPU NVIDIA en esta conversión.
- Cabe en consumer GPU: no aplica en el sentido tradicional; está pensado para Mac con chip de la serie M. No se documenta el mínimo de memoria unificada.
- Opciones de despliegue: MLX y la aplicación Cantis para macOS; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step v1.5 SFT (MLX, esta ficha) | no disponible | no disponible | MIT | Apple Silicon (MLX) | Hugging Face |
| ACE-Music/acestep-v15-sft (base) | no disponible | no disponible | MIT | no disponible | Hugging Face |
| Otros modelos text-to-music open source | no disponible | no disponible | varía | varía | varía |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La información pública es muy limitada: no se documentan parámetros, contexto, dataset de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Solo funciona en Apple Silicon mediante MLX; no es portable a GPU NVIDIA ni a CPU convencional sin reconversión.
- El modelo base es una variante SFT orientada a seguir descripciones con fidelidad; puede mostrar menor diversidad creativa que variantes más exploratorias.
- Riesgo de alucinación en el sentido de generar audio que no corresponde exactamente al prompt, aunque la variante SFT está optimizada para reducirlo.
- No se documentan sesgos conocidos, pero al ser un modelo generativo de audio entrenado con datos no especificados, puede reproducir estilos o patrones presentes en su corpus de entrenamiento.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base original y de los datos de entrenamiento antes de desplegarlo en producción.
- La carpeta `lm/` es opcional; su omisión puede afectar al pipeline completo según cómo lo invoque la aplicación.
- No se documentan idiomas soportados para el prompt; el rendimiento multilingüe es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Team-AER/ace-step-v1.5-sft-mlx
- Modelo base: https://huggingface.co/ACE-Music/acestep-v15-sft
- Repositorio Cantis: https://github.com/Team-AER/Cantis
- Script de conversión: https://github.com/Team-AER/Cantis/blob/main/tools/convert_weights.py
- Repositorio ACE-Step 1.5: https://github.com/ace-step/ACE-Step-1.5
