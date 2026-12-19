# yanfei0725/PyraGate-VLM-Project-Sakiko

## Resumen

PyraGate-VLM-Project-Sakiko es un backbone DiT (diffusion transformer) 3D para generacion de video mediante flow matching, implementado en PyTorch puro por el usuario yanfei0725. El modelo se presenta como un proyecto de investigacion en desarrollo activo (version v3.7 en la fecha de actualizacion) orientado a la generacion texto-a-video, con una arquitectura propia denominada SDS (Single-Dual-Single) que combina un stem compartido, un nucleo de doble cadena asimetrica y un tail compartido.

El checkpoint real actual tiene 2.615B parametros (2,615,125,364), aunque la instantanea arquitectonica v3.0 tenia 3.653B. El proyecto destaca por su enfoque en optimizacion de ejecucion (perfilado de seis fases, fusion de operadores, eliminacion de cuellos de botella en memoria del host) y por el desarrollo de un optimizador independiente (SNOR/BLAPO). Segun la propia model card, los pesos no estan publicados y la calidad de imagen aun no alcanza el nivel objetivo.

Es relevante como ejemplo de ingenieria de sistemas de entrenamiento en GPU AMD (ROCm), con metricas detalladas de rendimiento (2.26 s/step, 14.53 GB de pico) y documentacion exhaustiva de decisiones tecnicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) 3D con topologia SDS (Single-Dual-Single) y flow matching |
| Parametros totales | 2.615B (2,615,125,364) en el checkpoint actual; 3.653B en la instantanea v3.0 |
| Parametros activos | No disponible (no es MoE; existe un MoE opcional de condicion global con α=0 por defecto) |
| Longitud de contexto | No disponible (modelo de generacion de video, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | business-source-license-1.1 (etiquetada como "other") |
| Formato de pesos | No disponible (pesos no publicados) |

## Arquitectura y entrenamiento

La arquitectura sigue una topologia SDS: un stem compartido de 8 capas (dim 3072), un nucleo de doble cadena asimetrica de 12 capas y un tail compartido de 8 capas. El nucleo se divide en cadena S (Structure, dim 1536, JointAttention) y cadena R (Rendering, dim 2304, SpatialAttention), con comunicacion cruzada de rango bajo (rank=256) cada 2 capas (6 grupos bidireccionales en total). La atencion usa descomposicion espacio-temporal 2+1D y RoPE 3D con tres segmentos de frecuencia (t/h/w). La inyeccion de condiciones emplea AdaLN con un embedder compartido de dos capas y tablas por bloque de forma (1,6,dim) inicializadas a cero.

En v3.4 se sustituyo el FFN SwiGLU 4x (75.553M por bloque) por SXPL/DPLCore (6.425M por bloque), recuperando capacidad mediante cuatro componentes aditivos: backfill SwiGLU de bajo rango (+18.87M/bloque), ParallelMultiCore (cada 4 bloques), operadores residuales R2 joint (cada 4 bloques) y PL-X (cada 8 bloques, con compuerta tanh inicializada a cero). La salida usa FullGatedTokenHead (77.27M, 22.39M entrenables) mas cabezas auxiliares de campo de velocidad, temporal y de detalle de alta frecuencia. En cuanto a entrenamiento, la model card documenta metricas de ejecucion (2.260 s/step, pico de 14.53 GB, backward al 70.5% del tiempo) y un optimizador independiente SNOR con formulacion BLAPO, pero no detalla el numero de tokens ni la composicion del dataset. Se menciona un objetivo de perdida opcional f-loss con FFT 2D por fotograma y un objetivo NSPH-V con log-frequency focal.

## Capacidades

- Generacion texto-a-video mediante flow matching (pipeline `text-to-video`).
- Condicionamiento por prompt de texto a traves del compilador ASP (`--asp-plan`) y del puente VLM (4096→3072).
- Condicionamiento por plan estructurado: nodos, aristas y restricciones compilados a `ASPPlan` e inyectados en el backbone.
- Condicionamiento de estilo por capas y alineacion de fotogramas de referencia.
- Estado mundial unificado con vista geometrica derivada (54 dimensiones) y marcado explicito de geometria desconocida.
- Modo de generacion de video con backbone DiT 3D y atencion espacio-temporal descompuesta.
- Entrenamiento en GPU AMD con ROCm (probado en Radeon RX 7900 XT, ROCm 7.2.1, Windows).
- Instanciacion y autodiagnostico en CPU puro sin dependencias de diffusers ni flash-attn.

## Casos de uso

- Generacion de video a partir de prompts de texto: el modelo actua como backbone de difusion para producir clips de video condicionados por texto, con la cadena S gestionando estructura y la cadena R el renderizado.
- Investigacion en arquitecturas DiT: sirve como banco de pruebas para topologias SDS, atencion 2+1D, RoPE 3D y mecanismos de condicionamiento AdaLN con tablas compartidas.
- Desarrollo de optimizadores y sistemas de entrenamiento: el proyecto documenta perfilado de seis fases, fusion de operadores y el optimizador SNOR/BLAPO, util como referencia para ingenieria de rendimiento en ROCm.
- Generacion de video condicionada por plan estructurado: el compilador ASP permite convertir prompts en planes con nodos y restricciones, adecuado para escenas con requisitos de composicion.
- Prototipado de pipelines de video en hardware AMD: al no depender de flash-attn ni diffusers y estar probado en ROCm, es util para entornos sin CUDA.
- Experimentacion con condicionamiento de estilo y fotogramas de referencia: los encoders de estilo por capas y de alineacion de referencia permiten controlar la apariencia del video generado.
- Auditoria de contratos arquitectonicos: `arch_boundaries.py` valida consumidores de produccion, valores por defecto de interruptores y contratos de sidecar, util en revisiones de codigo de modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FVD, CLIP score, etc.) en la informacion disponible. La model card si reporta metricas de rendimiento de entrenamiento:

| Metrica | Valor |
|---|---|
| Paso de entrenamiento (v3.5, b=4/a=1, bf16) | 2.705 s/step |
| Paso de entrenamiento (v3.7, fusionado) | 2.260 s/step (2.332 s/step en desglose de seis fases) |
| Pico de memoria (v3.7) | 14.53 GB |
| Desglose backward / forward / optimizer | 1628 ms (70.5%) / 496 ms / 193 ms |
| Mejora por fusion de operadores (v3.7) | -3.1% acumulado |
| Mejora por correccion de batch-alignment (v3.5) | -43.2% end-to-end |
| Optimizador SNOR vs baseline (3.4905B) | -49.8% / -47.9% tiempo por paso |
| Optimizador SNOR sobre WAN2.2 TI2V-5B | -81.3% / -79.8% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los pesos no estan publicados).
- VRAM de entrenamiento: pico de 14.53 GB con batch 4 en bf16 sobre el backbone de 3.4905B (v3.5/v3.7).
- GPU recomendadas: AMD Radeon RX 7900 XT (20 GB) probada con ROCm 7.2.1 en Windows; no se documentan pruebas en NVIDIA.
- Compatibilidad con GPU de consumo: si, cabe en una RX 7900 XT para entrenamiento con la configuracion reportada.
- Opciones de despliegue: no disponible; el proyecto no publica pesos ni scripts de inferencia empaquetados (solo `tools/sample_video.py` en el repositorio).
- Latencia y throughput: 2.260 s/step en entrenamiento; no hay datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PyraGate-VLM-Project-Sakiko | 2.615B (actual) / 3.653B (v3.0) | No disponible | Sin benchmarks de calidad; 2.26 s/step en entrenamiento | business-source-license-1.1 | Pesos no publicados |
| WAN2.2 TI2V-5B (mencionado como profesor) | 5.0B | No disponible | Usado como referencia de entrenamiento | No disponible | No disponible |
| Otros DiT texto-a-video open source | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoria; la unica referencia concreta en la model card es WAN2.2 TI2V-5B, empleado como profesor en pruebas del optimizador SNOR.

## Limitaciones y advertencias

- Los pesos no estan publicados; el modelo no es utilizable para inferencia por terceros en el estado actual.
- La propia model card indica que la calidad de imagen aun no alcanza el nivel objetivo.
- Licencia business-source-license-1.1: no es una licencia open source estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- No hay informacion sobre idiomas soportados, sesgos linguisticos ni comportamiento multilingue.
- El proyecto depende de ROCm para las pruebas en GPU; el soporte en CUDA no esta documentado (solo se menciona una reescritura del backend CUDA de SNOR).
- El repositorio en Hugging Face tiene 0.0 GB y 0 descargas, lo que confirma la ausencia de artefactos publicados.
- La documentacion incluye advertencias sobre fallos silenciosos de memoria (spill) y sobre conclusiones erroneas previas de rendimiento, lo que indica inestabilidad conocida en el pipeline de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/yanfei0725/PyraGate-VLM-Project-Sakiko
- Optimizador SNOR (GitHub): https://github.com/yanfei0725/SNOR-Native-GPU-Optimizer
- Optimizador SNOR (Hugging Face): https://huggingface.co/yanfei0725/SNOR-Native-GPU-Optimizer
- Documentacion referenciada en la model card (rutas relativas al repositorio): docs/README_EN.md, docs/MODEL_CARD.md, docs/EXECUTION_PARADIGM_20261212.md
