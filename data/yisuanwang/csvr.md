# yisuanwang/CSVR

## Resumen

CSVR (Code as a World Simulator, Video Models as Real-Time Renderers) es un conjunto de adaptadores LoRA de rango 32 entrenados sobre el modelo de generacion de video Lightricks/LTX-2.5. El proyecto, desarrollado por Junhao Chen, Saining Zhang, Weiqing Xiao y colaboradores (arXiv:2612.25010), propone un enfoque hibrido en el que una simulacion 3D compartida actua como "simulador del mundo" y un modelo de video causal se emplea como "renderizador en tiempo real" que sigue una guia RGB aproximada por camara.

El repositorio contiene tres adaptadores: uno causal en el paso 2.800 (`lora_weights_step_02800.safetensors`), un estudiante causal alternativo destilado (`student_upd_00010.safetensors`) y un maestro de apariencia bidireccional (`clay2real-gt676-r32.safetensors`). Cada vista utiliza un primer fotograma y un prompt para fijar su apariencia, y el renderizador genera detalles que pueden derivar tras oclusiones o cambios de camara.

Es relevante porque combina simulacion determinista en codigo con generacion neuronal de video, lo que permite renderizar escenas interactivas con coherencia fisica sin necesidad de un motor grafico tradicional. El modelo base LTX-2.5 no se incluye en este repositorio y debe descargarse por separado bajo sus propios terminos de acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre LTX-2.5 (transformer de difusion de video) |
| Parametros totales | no disponible (adaptadores LoRA; el base LTX-2.5 es de 22B segun los nombres de fichero) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el base se distribuye en bf16) |
| Idiomas soportados | en |
| Licencia | ltx-2x-community (LTX-2.x Community License Agreement) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CSVR no es un modelo completo, sino tres adaptadores LoRA de rango 32 que modifican el transformer de difusion LTX-2.5. El adaptador causal (`lora_weights_step_02800.safetensors`) se entrena para renderizado causal de video a partir de una guia RGB aproximada y sombreada por camara; el estudiante alternativo (`student_upd_00010.safetensors`) se obtiene mediante destilacion de velocidad del maestro; y `clay2real-gt676-r32.safetensors` actua como maestro de apariencia bidireccional con una fuerza de supervision de 1,2 durante el entrenamiento.

El sistema completo requiere, ademas del adaptador, el transformer LTX-2.5 de 22B en bf16, el codificador de texto Gemma 4 de 12B con proyeccion, un LoRA destilado de 450 pasos, los VAE de video y audio, y un upscaler latente espacial x2. El pipeline es de video-a-video: se parte de una guia (video RGB aproximado) y un fotograma ancla, y se denoiza con un numero reducido de pasos (el ejemplo publicado usa 3 pasos sobre 329 fotogramas de guia). No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Renderizado de video causal a partir de una guia RGB aproximada generada por un simulador 3D.
- Generacion de video condicionada por prompt de texto y fotograma ancla por vista.
- Coherencia multi-camara mediante una simulacion 3D compartida que rastrea interacciones.
- Renderizado en tiempo real con pocos pasos de denoizacion (3 pasos en el ejemplo publicado).
- Salida de video con VAE de video y VAE de audio (el base LTX-2.5 incluye audio).
- Soporte de upscaling latente espacial x2.
- No se mencionan tool calling, function calling, modo thinking ni capacidades de agentes.
- Capacidad multilingue limitada al ingles (`language: en`).

## Casos de uso

- Renderizado de escenas simuladas en tiempo real: un simulador 3D en codigo genera una guia RGB aproximada y CSVR la convierte en video fotorrealista, util para prototipado de videojuegos o gemelos digitales donde se necesita coherencia fisica sin motor grafico completo.
- Generacion de video multi-camara sincronizado: al compartir la misma simulacion 3D entre vistas, permite producir clips coherentes desde varios angulos para prevision de escenas o storyboards tecnicos.
- Prototipado de cinematica para animacion: el ejemplo del puente levadizo muestra como se puede previsualizar una secuencia animada con 329 fotogramas de guia y solo 3 pasos de denoizacion.
- Investigacion en world models: sirve como banco de pruebas para estudiar la deriva de detalles generados tras oclusiones o cambios de camara, un problema abierto en renderizado neuronal.
- Renderizado condicionado por prompt: cada vista puede fijar su apariencia mediante un prompt de texto y un fotograma ancla, lo que permite variar estilos o materiales sin reentrenar.
- Destilacion y aceleracion de modelos de video: el adaptador estudiante destilado por velocidad del maestro permite estudiar tecnicas de reduccion de pasos de denoizacion en difusion de video.
- Generacion de video con audio: al apoyarse en el VAE de audio de LTX-2.5, puede emplearse en escenas donde el audio deba acompanar al video generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la pagina de resultados del proyecto reporta reproduccion en navegador y throughput del renderizador de ejecuciones separadas, pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador LoRA ocupa unos 312 MiB (uno) o 937 MiB (los tres), pero el modelo base LTX-2.5 de 22B en bf16 requiere del orden de 44 GB solo para pesos, mas el codificador de texto Gemma 4 de 12B, los VAE y el upscaler.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del base (22B en bf16 mas 12B de text encoder) se necesita hardware de clase A100/H100 o similar para ejecucion comoda.
- Cabe en consumer GPU: no disponible; el conjunto completo de pesos del base supera con holgura la VRAM de una RTX 4090 (24 GB) sin cuantizacion adicional.
- Opciones de despliegue: el proyecto proporciona el comando `csvr-render` y un script de descarga con `hf download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el ejemplo publicado usa 3 pasos de denoizacion sobre 329 fotogramas de guia, pero no se aportan cifras de tiempo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros adaptadores o modelos de renderizado neuronal de video.

## Limitaciones y advertencias

- Deriva de detalles: la propia model card advierte que los detalles generados pueden derivar tras oclusiones o cambios de camara.
- Dependencia del modelo base: no es un modelo autonomo; requiere descargar LTX-2.5 (transformer 22B, text encoder Gemma 4 12B, VAE de video y audio, upscaler y LoRA destilado) bajo sus propios terminos de acceso.
- Licencia restrictiva: los adaptadores se distribuyen bajo la LTX-2.x Community License Agreement, con restricciones de uso y distribucion; las entidades comerciales deben revisar las secciones 2 y 3.5 sobre licenciamiento separado y la excepcion no comercial. El codigo original de CSVR tiene su propia licencia de investigacion academica.
- Idioma: solo ingles (`language: en`).
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion visual: al ser un modelo generativo de video, puede producir contenido plausible pero fisicamente incorrecto fuera de la guia proporcionada.
- Uso en produccion: la naturaleza de investigacion (licencia academica del codigo, repo con 0 descargas y 0 likes, creado en diciembre de 2026) sugiere que no esta maduro para despliegue comercial sin revision adicional.
- Ambito limitado: el pipeline es especificamente video-a-video con guia RGB; no se documentan capacidades de texto-a-video ni de otras modalidades.

## Enlaces

- Hugging Face: https://huggingface.co/yisuanwang/CSVR
- Proyecto: https://yisuanwang.github.io/CSVR/
- GitHub: https://github.com/yisuanwang/CSVR
- Paper (arXiv): https://arxiv.org/abs/2612.25010
- Demo: https://yisuanwang.github.io/CSVR/#film
- Guia de instalacion: https://github.com/yisuanwang/CSVR/blob/main/docs/models.md
- Modelo base LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- Licencia del codigo CSVR: https://github.com/yisuanwang/CSVR/blob/main/LICENSE
- Licencia CC BY-ND 4.0 (aviso original): https://creativecommons.org/licenses/by-nd/4.0/
- Documentacion de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/cli
