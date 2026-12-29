# nvidia/PhysicalAI-Simulation-VoMP-Model

## Resumen
VoMP (Predicting Volumetric Mechanical Properties) es un modelo de NVIDIA que predice campos volumetricos de propiedades mecanicas de objetos 3D: modulo de Young (E), coeficiente de Poisson (ν) y densidad (ρ). Funciona sobre multiples representaciones geometricas (mallas en USD, Gaussian Splats, NeRFs y SDFs) a partir de geometria 3D e imagenes multi-vista, lo que permite introducir assets digitales en simulaciones deformables realistas sin anotacion manual de materiales.

El sistema combina dos componentes: un Geometry Transformer decoder-only con atencion 3D Swin que procesa rejillas de vóxeles dispersos y caracteristicas visuales de DINOv2-ViT-L/14, y un MatVAE que decodifica los latentes de material de 2 dimensiones en tripletas fisicamente plausibles (E, ν, ρ). El total de parametros desplegados es de aproximadamente 390,5 M (85,81 M del Geometry Transformer, 304,3 M de DINOv2 y 403,7 K del MatVAE), y el repositorio ocupa 2,8 GB.

Su relevancia actual radica en aplicaciones de gemelos digitales, flujos Real-2-Sim y Sim-2-Real, y simulacion robotica, donde obtener propiedades fisicas volumetricas coherentes de cada activo 3D es un cuello de botella. La model card indica que el modelo esta listo para uso comercial y no comercial bajo la NVIDIA Open Model License Agreement.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Geometry Transformer, decoder-only con atencion 3D Swin) + Variational Autoencoder (MatVAE) con flow radial |
| Parametros totales | 390,5 M aprox. (85,81 M Geometry Transformer + 304,3 M DINOv2 + 403,7 K MatVAE) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (escala a 32.768 vóxeles no vacios por objeto; rejilla de 64³) |
| Tipos de cuantizacion | No disponibles |
| Idiomas soportados | No aplica (modelo 3D/vision); idiomas no disponibles |
| Licencia | NVIDIA Open Model License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El Geometry Transformer es un transformer decoder-only con atencion 3D Swin de 12 bloques, 12 cabezas, 768 canales de modelo, ratio MLP de 4 y ventana de 8, inicializado a partir del backbone de TRELLIS y complementado con DINOv2-ViT-L/14 para extraer caracteristicas visuales a partir de 150 vistas renderizadas con muestreo Hammersley en una esfera de radio 2 y campo de vision de 40°. El input agrega las caracteristicas visuales y una rejilla de vóxeles dispersos (resolucion 64³, objetos normalizados en [-0,5, 0,5]³), y el modelo predice un latente de material 2D por vóxel. MatVAE, con latente de 2 dimensiones y encoder/decoder MLP de 3 capas con 256 dimensiones ocultas, decodifica ese latente a (E, ν, ρ), imponiendo plausibilidad fisica aprendida con MTD mediante una posterior de normalizing flow radial.

El entrenamiento del Geometry Transformer empleo precision FP16, 200.000 pasos, batch de 16 (4 por GPU en 4 A100) y funcion de perdida ℓ2 aplicada sobre las propiedades decodificadas; el optimizador fue AdamW con learning rate 1×10^-4, weight decay 5×10^-2, gradient clipping 1,0 y EMA de 0,9999. MatVAE se entreno en FP32 durante 850 epocas con batch de 256 y objetivo β-TC-VAE modificado (α=1,0 para KL, β=2,0 para TC, γ=1,0 para MI, δ=0,1, annealing de KL en 200 epocas y dropout 0,05). La carga computacional final se estima en unos 2,4×10^20 FLOPs (5 dias con 4 A100 80 GB para el Geometry Transformer y 12 horas para MatVAE).

## Capacidades
- Prediccion volumetrica de tres propiedades mecanicas por vóxel: modulo de Young, coeficiente de Poisson y densidad.
- Entrada multimodal: geometria 3D (malla USD, Gaussian Splat, NeRF, SDF) combinada con imagenes multi-vista.
- Consumo de hasta 32.768 vóxeles no vacios por objeto, lo que permite representar geometrias de resolucion moderada-alta.
- Extraccion de caracteristicas visuales mediante DINOv2-ViT-L/14 integrado.
- Decodificacion de latentes compactos y continuos de material a traves de MatVAE.
- Salida lista para simuladores de deformacion fisica (campos de propiedades mecanicas).
- No ofrece generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni modos de razonamiento.

## Casos de uso
- Gemelos digitales industriales: para evaluar el comportamiento estructural de componentes virtuales sin instrumentar la pieza real, VoMP asigna (E, ν, ρ) volumetricos a la malla del activo y permite simulaciones deformables mas cercanas al comportamiento real.
- Flujos Real-2-Sim en robotica: a partir de reconstrucciones NeRF, Gaussian Splat o mallas generadas por fotogrametria, el modelo predice propiedades fisicas por vóxel y las pasa al simulador para entrenar politicas de manipulacion con dinamica plausible.
- Sim-2-Real y entrenamiento de politicas: los simuladores reciben objetos 3D con propiedades mecanicas coherentes, lo que reduce la brecha de sim a real en aprendizaje por refuerzo sin necesidad de anotar manualmente materiales.
- Contenido 3D para videojuegos y VFX: los creadores pueden subir mallas existentes y obtener campos de propiedades fisicas para que los objetos respondan de forma realista en motores con simulacion deformable.
- Evaluacion de activos en pipelines de vision por computador: combinando 150 vistas renderizadas y una malla USD, el modelo produce un campo volumetrico que sirve como etiqueta automatica para datasets fisicos.
- Investigacion en representaciones 3D: como referencia para estudiar la coherencia entre mallas, Gaussian Splats, NeRFs y SDFs en un mismo espacio de propiedades fisicas, usando la representacion que mejor se adapte a cada dato fuente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el modelo suma unos 390,5 M de parametros (de los que 304,3 M son DINOv2) mas activaciones por hasta 32.768 vóxeles y 150 imagenes de 518×518. En FP16, el peso ronda 0,8 GB; el pico de memoria depende de las activaciones y no se especifica.
- GPU recomendadas: no disponibles de forma oficial; el entrenamiento se realizo con 4× NVIDIA A100 80 GB, y por el tamano del modelo cabe con holgura en GPU de gama alta con 24 GB o mas (RTX 3090/4090, L40S, A100, H100) siempre que las activaciones se gestionen bien.
- Cabida en GPU de consumo: plausible con cuantizacion o en FP16 sobre RTX 3090/4090, aunque no hay cifras publicadas de pico de memoria; no es posible confirmarlo con los datos disponibles.
- Opciones de despliegue: no disponibles en la informacion proporcionada; al ser un modelo de simulacion 3D no hay indicacion de soporte para vLLM, llama.cpp, Ollama ni TGI. El acceso a pesos se realiza via Hugging Face (safetensors).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA VoMP | 390,5 M (85,81 M Geometry Transformer + 304,3 M DINOv2 + 403,7 K MatVAE) | Hasta 32.768 vóxeles por objeto; rejilla 64³; 150 vistas | No disponible | NVIDIA Open Model License | Pesos en Hugging Face, demo interactiva y datasets |
| Alternativas de prediccion de propiedades fisicas 3D | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la informacion proporcionada modelos comparables directos de la misma tarea y tamano.

## Limitaciones y advertencias
- No hay resultados publicados de benchmarks en la informacion disponible; no se puede cuantificar la precision frente a metodos clasicos o alternativas neurales.
- No se documentan sesgos conocidos ni riesgos de alucinacion; al tratarse de un modelo de material fisico es mas apropiado hablar de predicciones fuera de distribucion, pero no hay datos al respecto.
- La licencia es la NVIDIA Open Model License Agreement; la model card indica uso comercial y no comercial permitido, pero conviene revisar el texto completo para condiciones adicionales (atribucion, redistribucion, etc.).
- No se especifican idiomas ni aplicabilidad fuera de representaciones 3D y vision; el modelo no genera texto ni codigo.
- La resolucion de vóxeles (64³) y el limite de 32.768 vóxeles no vacios condicionan la precision en objetos con geometrias muy finas o detalle subvoxel.
- Los requisitos de VRAM reales, opciones de despliegue y latencias no estan documentados; en produccion conviene medir el pico de memoria con el pipeline completo (DINOv2 + Geometry Transformer + MatVAE) antes de dimensionar infraestructura.
- El modelo fue entrenado con un numero limitado de categorias de materiales de MTD; la extrapolacion a materiales exoticos (metales, elastomeros, tejidos celulares) no esta garantizada.

## Enlaces
- Hugging Face (pesos): https://huggingface.co/nvidia/PhysicalAI-Simulation-VoMP-Model
- Paper: https://arxiv.org/abs/2510.22975
- Project page: https://research.nvidia.com/labs/sil/projects/vomp/
- Demo interactiva: https://huggingface.co/spaces/nvidia/PhysicalAI-Robotics-VoMP-Demo
- Dataset preprocesado: https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-PhysicalAssets-VoMP
- Dataset de evaluacion: https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-PhysicalAssets-VoMP-Eval
- Repositorio GitHub: https://github.com/nv-tlabs/VoMP
- Imagen teaser: https://raw.githubusercontent.com/nv-tlabs/VoMP/main/images/teaser.png
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
