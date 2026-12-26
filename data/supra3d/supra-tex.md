# supra3d/supra-tex

## Resumen

SUPRA-Tex es un modelo de generacion de activos 3D texturizados y reiluminables a partir de una unica imagen, desarrollado por el equipo Supra-3D (Yang, Fang, Meng, Huang, Pang, Wu, Bao y Tian). El objetivo es generar una malla 3D con mapas de material fisicamente basados (PBR) —albedo, metallic y roughness— cuya textura quede alineada con la imagen de entrada. El trabajo se publica como ponencia en ICLR 2027.

El repositorio en Hugging Face distribuye dos componentes en formato safetensors: un modelo de finalizacion de materiales de 2.1B parametros en FP32 (8,38 GB, checkpoint `completion/denoiser_step0030000.safetensors`) y un adaptador para Qwen-Image-2.1 de 134 MB en FP32 que predice los mapas de albedo, metallic y roughness. El repo completo ocupa 16,9 GB.

Su relevancia radica en el pipeline image-to-3D con textura super-alineada: permite usar el modelo tanto para generar un activo completo desde una imagen como para texturizar una malla ya existente, requiriendo en este segundo caso solo el modelo de finalizacion y los VAE de TRELLIS.2. El modelo esta etiquetado para ingles y el pipeline de Hugging Face es `image-to-3d`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los pesos se cargan con el codigo de SUPRA-Tex; incluye un adaptador sobre Qwen-Image-2.1 y un denoiser de finalizacion) |
| Parametros totales | 2,1B (modelo de finalizacion); el adaptador de materiales no especifica numero de parametros (134 MB en FP32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de generacion de imagenes/3D, no orientado a texto) |
| Tipos de cuantizacion | no disponible; pesos publicados en FP32 |
| Idiomas soportados | ingles (etiqueta `en`) |
| Licencia | no disponible a nivel de modelo; cada componente tiene su propia licencia en `completion/LICENSE` y `material/LICENSE` con `material/Notice` |
| Formato de pesos | safetensors (FP32; checkpoints `model-*.safetensors` y `denoiser_step0030000.safetensors`) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion disponible. Por la descripcion del repositorio, el sistema combina un modelo de finalizacion de materiales de 2,1B parametros con un adaptador de Qwen-Image-2.1 que predice mapas PBR (albedo, metallic y roughness). El pipeline externo que lo acompana emplea los VAE de TRELLIS.2 para texturizar mallas existentes y descarga modelos externos adicionales listados en `pipeline.json`, entre ellos `facebook/dinov3-vitl16-pretrain-lvd1689m` (DINOv3), cuyo acceso requiere aprobacion de Meta.

El checkpoing por defecto es `completion/denoiser_step0030000.safetensors`; los dos ficheros `model-*.safetensors` fragmentados corresponden a una version anterior conservada como respaldo. No se informa del numero de tokens ni de la composicion del dataset de entrenamiento, ni de si se empleo RLHF o DPO. La innovacion destacada por los autores es la generacion de textura "super-alineada" con la imagen de entrada, manteniendo coherencia entre la imagen de referencia y los mapas de material generados, ademas de producir activos reiluminables mediante mapas PBR.

## Capacidades

- Generacion de activos 3D texturizados y reiluminables desde una unica imagen (pipeline `image-to-3d`).
- Prediccion de mapas PBR: albedo, metallic y roughness, mediante el adaptador Qwen-Image-2.1.
- Texturizado de mallas 3D ya existentes (script `texturing.py`), usando solo el modelo de finalizacion y los VAE de TRELLIS.2.
- Alineacion de textura con la imagen de entrada ("super-aligned texture").
- Exportacion de resultados en formato GLB (los ejemplos generan `spiny_whelk_shell.glb` y `pitcher_plant_textured.glb`).
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo esta etiquetado como ingles.
- Modo thinking, vision o audio: no disponible como capacidad adicional; el modelo consume imagenes como entrada.

## Casos de uso

- Generacion de activos 3D para videojuegos: a partir de una foto de un objeto real, el modelo produce una malla con mapas albedo, metallic y roughness listos para un motor PBR, lo que reduce el trabajo manual de modelado y texturizado.
- Texturizado de mallas ya modeladas: con `texturing.py` y solo el modelo de finalizacion mas los VAE de TRELLIS.2, se puede aplicar textura PBR a un activo existente tomando como referencia una imagen, integrandose en un pipeline de produccion 3D.
- Prototipado rapido de productos en comercio electronico: a partir de una fotografia se obtiene un modelo 3D reiluminable para visualizacion interactiva en web o configuradores.
- Reconstruccion de patrimonio o arqueologia: la generacion desde una unica imagen con textura alineada permite reconstruir piezas fotografiadas en un solo angulo como mallas texturizadas.
- Renderizado y visualizacion con iluminacion variable: los mapas PBR permiten reiluminar el activo en distintos entornos, util en escenas de animacion o simulacion.
- Investigacion en generacion 3D: el modelo sirve como referencia reproducible para comparar metodos de textura alineada a imagen, con codigo, pesos y paper publicados.
- Integracion en herramientas de diseno asistido: un flujo de script (`run_example.py --output ...`) que convierte una imagen en GLB exportable a software de modelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente. El modelo de finalizacion pesa 8,38 GB en FP32 y el adaptador 134 MB; el repo completo ocupa 16,9 GB. A modo orientativo, los pesos en FP32 del componente principal exigen al menos alrededor de 8,4 GB solo para almacenarlos, antes de activaciones y del pipeline completo.
- GPU recomendadas: no disponible en la informacion. Por tamano de pesos, GPUs de datacenter como A100 o H100 son el escenario natural; no se indica soporte para RTX 4090 ni otras consumer.
- Cabe en consumer GPU: no disponible; no hay datos que confirmen ejecucion en tarjetas de consumo.
- Opciones de despliegue: el modelo se carga con el codigo oficial de SUPRA-Tex (`scripts/prepare_models.py`, `scripts/run_example.py`, `texturing.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Otros requisitos: autenticacion con `hf auth login` y acceso aprobado a DINOv3 de Meta, ademas de la descarga de modelos externos listados en `pipeline.json`.

## Comparativa con modelos similares

| Aspecto | SUPRA-Tex | Alternativas |
|---|---|---|
| Parametros | 2,1B (finalizacion) + adaptador Qwen-Image-2.1 | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento | no hay benchmarks publicados en la informacion | no disponible |
| Licencia | no disponible a nivel de modelo; por componente | no disponible |
| Disponibilidad | pesos en Hugging Face, codigo en GitHub, demo y Colab | no disponible |

No se dispone de datos suficientes sobre modelos comparables de generacion 3D texturizada a partir de imagen para elaborar una tabla comparativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se documenta; al ser un generador image-to-3D, la fidelidad de geometria y textura respecto a la imagen de entrada es el punto critico a validar.
- Limitaciones de contexto o idioma: el modelo esta etiquetado como ingles (`en`); no se indica soporte multilingue.
- Restricciones de licencia: la licencia general del modelo figura como no disponible; cada componente tiene su propia licencia (`completion/LICENSE`, `material/LICENSE` y `material/Notice`), por lo que es obligatorio revisarlas antes de uso comercial. Los modelos externos conservan sus licencias.
- Dependencias externas: DINOv3 de Meta requiere aprobacion de acceso, lo que condiciona la reproducibilidad del pipeline completo.
- El adaptador de materiales esta construido sobre Qwen-Image-2.1 ("Built with Qwen"), lo que obliga a respetar los terminos de ese modelo base.
- Checkpoints heredados: los ficheros `model-*.safetensors` son una version anterior; debe usarse `completion/denoiser_step0030000.safetensors` salvo necesidad de respaldo.
- No hay resultados de benchmarks ni datos de hardware publicados, lo que impide estimar calidad y coste de despliegue a partir del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/supra3d/supra-tex
- Paper (arXiv:2610.22352): https://arxiv.org/abs/2610.22352
- Pagina del proyecto: https://supra-3d.github.io/supratex/
- Codigo: https://github.com/Supra-3D/SUPRA-Tex
- Demo (Space): https://huggingface.co/spaces/UniLat3D/Supra-Tex
- Colab: https://github.com/chensjtu/SUPRA-Tex-Colab
- Guia de instalacion: https://github.com/Supra-3D/SUPRA-Tex/blob/main/docs/installation.md
- Documentacion de pesos: https://github.com/Supra-3D/SUPRA-Tex/blob/main/docs/weights.md
- Modelos componentes: https://huggingface.co/supra3d/supra-tex/tree/main/completion y https://huggingface.co/supra3d/supra-tex/tree/main/material
- Modelo externo DINOv3: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
