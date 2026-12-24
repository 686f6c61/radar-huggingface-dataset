# xiangantao/structwam

## Resumen

StructWAM es un conjunto de checkpoints autocontenidos publicados por el usuario xiangantao en Hugging Face para un sistema de politica robotica (visuomotor policy) orientado a manipulacion de robots. El modelo combina un backbone de generacion de video (Cosmos-Predict2.5-2B o Wan2.2-TI2V-5B) con un esquema de denoising de acciones mediante flow-matching, y se distribuye como carpetas por benchmark con checkpoint, configuracion, estadisticas de normalizacion y un codificador de estructura (`student/`).

La variante principal, `v1kv`, emplea un paso de denoising de video combinado con cache KV y 10 pasos de denoising de acciones por flow-matching. Los resultados reportados por el autor alcanzan 98.9% en LIBERO, 85.5% en LIBERO-Plus OOD, 68.7% en RoboCasa (24 tareas) y 50.8%+ en RoboTwin 2.0 (C2R). Es relevante porque propone un enfoque que reutiliza modelos de video preentrenados como backbone de politica con un coste de inferencia reducido (un solo paso de video).

El repositorio es extremadamente grande (1166.5 GB) y no incluye pipeline, licencia ni idiomas declarados en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de video (Cosmos-Predict2.5-2B o Wan2.2-TI2V-5B) + politica con flow-matching de acciones y cache KV (`v1kv`) |
| Parametros totales | 2B (variantes Cosmos-Predict2.5-2B); 5B (variante Wan2.2-TI2V-5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoints por carpeta con config, stats de normalizacion y `student/` encoder) |

## Arquitectura y entrenamiento

StructWAM se estructura como un sistema de politica visuomotora que toma observaciones de camaras (2 o 3 camaras segun la variante: `head`, `wrist`, `relstate`, `g3_v2`, `maps_robotwin_v2`) y produce acciones. El esquema `v1kv` realiza un unico paso de denoising de video con cache KV, seguido de 10 pasos de denoising de acciones mediante flow-matching. Cada carpeta de benchmark incluye un codificador de estructura (`student/`) junto al checkpoint de politica, la configuracion y las estadisticas de normalizacion.

El entrenamiento se realiza por benchmark de forma independiente: LIBERO/LIBERO-Plus con Cosmos-Predict2.5-2B y 2 camaras (checkpoint `s40000`), RoboCasa con Cosmos-Predict2.5-2B y 3 camaras (`s20000`), RoboTwin 2.0 con Wan2.2-TI2V-5B y warm start desde OpenWAM-α, y Piper (robot real, trabajo en progreso) con Cosmos-Predict2.5-2B y 2 camaras. No se detallan en la informacion disponible el numero total de tokens, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales multicamara (2 o 3 camaras).
- Planificacion visuomotora en entornos simulados de manipulacion (LIBERO, LIBERO-Plus, RoboCasa, RoboTwin 2.0).
- Generalizacion out-of-distribution evaluada en LIBERO-Plus OOD (85.5%).
- Inferencia eficiente con un paso de denoising de video y cache KV.
- Denoising de acciones en 10 pasos mediante flow-matching.
- Codificador de estructura (`student/`) incluido por checkpoint.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision: si (entrada visual multicamara).
- Capacidades de audio: no disponible.

## Casos de uso

- Manipulacion robotica en simulacion LIBERO: el checkpoint `libero_cosmos_2cam_s40000_v1kv/` permite ejecutar politicas entrenadas con 2 camaras (`head`, `wrist`) y alcanza 98.9% en LIBERO, adecuado para evaluar transferencia de politicas visuomotoras en tareas estandar.
- Evaluacion de robustez OOD: la variante LIBERO-Plus permite medir generalizacion fuera de distribucion (85.5% OOD), util para validar politicas antes de despliegues con variaciones de iluminacion, textura u objetos.
- Tareas domesticas en RoboCasa: el checkpoint `robocasa_3cam_relstate_s20000_v1kv/` con 3 camaras y estado relativo cubre 24 tareas con 50 demos cada una (68.7%), util para prototipos de robots de servicio en entornos simulados de cocina y hogar.
- Manipulacion bimanual en RoboTwin 2.0: la variante `robotwin_alpha_c2r_wan22_g3_v2/` con backbone Wan2.2-TI2V-5B y 3 camaras (`g3_v2` + `maps_robotwin_v2`) alcanza 50.8%+ en modo aleatorizado (C2R), indicada para experimentos de coordinacion bimanual.
- Investigacion en politicas basadas en modelos de video: el esquema `v1kv` (1 paso de video + 10 pasos de accion) sirve como referencia para estudiar el compromiso entre coste de inferencia y precision en politicas visuomotoras.
- Despliegue en robot real Piper (en progreso): el checkpoint `piper_cosmos_b2_20k/` con Cosmos-Predict2.5-2B y 2 camaras esta pensado para validacion en hardware real, aunque la evaluacion esta pendiente.

## Benchmarks y rendimiento

| Benchmark | Variante / Backbone | Resultado |
|---|---|---|
| LIBERO | `libero_cosmos_2cam_s40000_v1kv/` (Cosmos-Predict2.5-2B, 2 camaras) | 98.9% |
| LIBERO-Plus (OOD) | `libero_cosmos_2cam_s40000_v1kv/` (Cosmos-Predict2.5-2B, 2 camaras) | 85.5% |
| RoboCasa (24 tareas x 50 demos) | `robocasa_3cam_relstate_s20000_v1kv/` (Cosmos-Predict2.5-2B, 3 camaras) | 68.7% |
| RoboTwin 2.0 (C2R, aleatorizado) | `robotwin_alpha_c2r_wan22_g3_v2/` (Wan2.2-TI2V-5B, 3 camaras) | 50.8%+ |
| Piper (robot real) | `piper_cosmos_b2_20k/` (Cosmos-Predict2.5-2B, 2 camaras) | Evaluacion pendiente |

No se han publicado en la informacion disponible resultados comparativos frente a otros metodos en las mismas tablas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los backbones son de 2B (Cosmos-Predict2.5-2B) y 5B (Wan2.2-TI2V-5B) parametros, lo que orienta a GPUs con al menos 16-24 GB para el backbone en precision reducida, aunque el autor no publica cifras.
- GPU recomendadas: no disponible; por tamano de backbone, cabria esperar A100, H100 o RTX 4090 para las variantes de 2B y 5B, sin confirmacion del autor.
- Cabe en consumer GPU: no confirmado; el backbone de 2B es compatible en teoria con GPUs de 16-24 GB, pero no hay datos publicados.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el repo distribuye checkpoints por carpeta con config y `student/` encoder).
- Latencia y throughput estimados: no disponible; el esquema `v1kv` reduce a 1 paso de denoising de video y 10 de acciones, lo que sugiere baja latencia relativa, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| StructWAM (este) | 2B / 5B (segun backbone) | no disponible | no disponible | Hugging Face (`xiangantao/structwam`) |
| OpenWAM-α | no disponible | no disponible | no disponible | citado como warm start en RoboTwin, sin ficha en la informacion disponible |
| Cosmos-Predict2.5-2B | 2B | no disponible | no disponible | backbone base, sin ficha en la informacion disponible |
| Wan2.2-TI2V-5B | 5B | no disponible | no disponible | backbone base, sin ficha en la informacion disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio de 1166.5 GB: la descarga y el almacenamiento requieren infraestructura importante.
- Licencia no declarada: no se especifica si se permite uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Metadatos incompletos en Hugging Face: sin pipeline, sin idiomas y sin licencia declarados.
- Resultados reportados por el autor sin comparativa publicada frente a otros metodos en la misma tabla.
- La variante Piper (robot real) tiene evaluacion pendiente; no hay evidencia de rendimiento en hardware fisico.
- Los checkpoints estan especializados por benchmark (LIBERO, RoboCasa, RoboTwin); no se indica una politica unica generalista.
- Riesgo de sobreajuste al simulador: la brecha entre LIBERO (98.9%) y LIBERO-Plus OOD (85.5%) sugiere degradacion en condiciones fuera de distribucion.
- No se detallan sesgos, composicion del dataset ni riesgos de alucinacion (no aplica generacion de texto libre, pero si errores de politica).
- No se especifica el formato de pesos ni la cuantizacion soportada, lo que dificulta la integracion en pipelines estandar.

## Enlaces

- Hugging Face: https://huggingface.co/xiangantao/structwam
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
