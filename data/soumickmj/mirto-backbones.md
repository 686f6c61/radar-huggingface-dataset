# soumickmj/MIRTO-backbones

## Resumen

MIRTO-backbones es un repositorio de pesos en formato safetensors que agrupa dos redes preentrenadas utilizadas por los métodos del proyecto MIRTO (arXiv:2610.02136), orientado a la deteccion de anomalias y segmentacion en imagenes de resonancia magnetica (MRI) cerebral. No se trata de un modelo nuevo entrenado por el autor, sino de copias sin modificar de dos redes publicadas: un VAE medico (`vae_medical_kl_f8.safetensors`, 335 MB) y un DINOv2 ViT-S/14 (`dinov2_vits14.safetensors`, 88 MB).

El repositorio sirve como punto de descarga reproducible para los backbones que emplean los metodos REFLECT, MAD-AD y AnomalyDINO del proyecto MIRTO. Su relevancia radica en que facilita la replicacion de los experimentos del paper con hashes SHA-256 verificables, evitando depender de enlaces externos o de versiones cambiantes de los modelos originales.

El tamano total del repositorio es de 0,4 GB y la licencia se indica como "other" con la referencia "see-page", por lo que las condiciones de uso deben consultarse en la pagina del repositorio y en las licencias de las redes originales (MIT para Medical-VAE y Apache-2.0 para DINOv2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes independientes: VAE convolucional (Medical-VAE, factor de downsampling f8) y Vision Transformer ViT-S/14 (DINOv2) |
| Parametros totales | No disponible (DINOv2 ViT-S/14 tiene aproximadamente 21-22 M de parametros; el VAE no especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente fp32 o fp16) |
| Idiomas soportados | No aplica (modelos de imagen) |
| Licencia | "other" / see-page; componentes: MIT (Medical-VAE) y Apache-2.0 (DINOv2) |
| Formato de pesos | safetensors |
| Pipeline | image-segmentation |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El repositorio contiene dos arquitecturas distintas sin modificaciones respecto a sus versiones originales. El archivo `vae_medical_kl_f8.safetensors` corresponde a Medical-VAE, un autoencoder variacional con factor de compresion espacial f8, entrenado sobre imagenes medicas y publicado por farzadbz bajo licencia MIT. El archivo `dinov2_vits14.safetensors` corresponde a DINOv2 ViT-S/14, un Vision Transformer pequeno con parches de 14x14 entrenado por Meta con aprendizaje autosupervisado (DINOv2), publicado bajo Apache-2.0.

No se proporcionan en la informacion disponible detalles sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si hubo tecnicas de ajuste adicionales. El autor indica explicitamente que son copias sin cambios de redes ya publicadas, destinadas a ser consumidas por los metodos REFLECT, MAD-AD (que usan el VAE) y AnomalyDINO (que usa DINOv2 ViT-S/14) dentro del proyecto MIRTO.

## Capacidades

- Extraccion de caracteristicas visuales densas mediante DINOv2 ViT-S/14, util para comparacion de parches y deteccion de anomalias.
- Codificacion y reconstruccion de imagenes medicas mediante el VAE con factor f8, adecuado para representaciones latentes comprimidas.
- Soporte para segmentacion de anomalias en MRI cerebral como parte del pipeline MIRTO (el repositorio no incluye cabezales de segmentacion ni logica de inferencia).
- Integracion con los metodos REFLECT, MAD-AD y AnomalyDINO del proyecto MIRTO.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Deteccion de anomalias en MRI cerebral con AnomalyDINO: cargar `dinov2_vits14.safetensors` como extractor de caracteristicas y comparar parches de la imagen de consulta frente a una memoria de imagenes sanas, aprovechando que DINOv2 produce representaciones robustas sin necesidad de reentrenamiento.
- Reconstruccion y puntuacion de anomalias con REFLECT o MAD-AD: usar `vae_medical_kl_f8.safetensors` para codificar la MRI, reconstruirla y medir el error de reconstruccion como proxy de anomalia en regiones cerebrales.
- Replicacion de experimentos del paper arXiv:2610.02136: descargar los pesos con hashes SHA-256 verificables para reproducir exactamente los resultados publicados sin depender de enlaces externos.
- Investigacion en segmentacion medica no supervisada: emplear los backbones como punto de partida congelado y entrenar cabezales ligeros de segmentacion sobre conjuntos propios de MRI.
- Evaluacion comparativa de metodos de anomaly detection: usar el mismo par de backbones para comparar REFLECT, MAD-AD y AnomalyDINO en condiciones controladas.
- Integracion en pipelines de analisis radiologico en investigacion: incorporar los safetensors en un entorno Python con PyTorch para preprocesar volumenes de MRI y generar mapas de anomalia que luego revise un especialista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB para DINOv2 ViT-S/14 en fp32 con lotes pequenos; el VAE de 335 MB requiere un espacio similar. La memoria real dependera de la resolucion de las imagenes de entrada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se puede ejecutar en CPU para inferencia puntual.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1060 6 GB, RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: carga directa con PyTorch (`safetensors.torch.load_file`) o a traves del codigo del repositorio github.com/soumickmj/MIRTO. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son modelos de vision, no de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIRTO-backbones (este repo) | VAE medico + DINOv2 ViT-S/14 | No disponible (DINOv2 ~21-22 M) | No aplica | other / see-page | Hugging Face |
| Medical-VAE (original) | VAE medico | No disponible | No aplica | MIT | Hugging Face |
| DINOv2 ViT-S/14 (original) | Vision Transformer | ~21-22 M | No aplica | Apache-2.0 | GitHub / Hugging Face |
| AnomalyDINO (metodo) | Pipeline de anomaly detection | No disponible | No aplica | No disponible | GitHub |

El repositorio de MIRTO-backbones no aporta un modelo nuevo, sino un empaquetado reproducible de dos backbones ya existentes. Frente a descargar Medical-VAE y DINOv2 por separado, ofrece hashes verificables y una version fijada usada por los metodos del paper.

## Limitaciones y advertencias

- No es un modelo autonomo: no incluye cabezales de segmentacion, logica de inferencia ni pipeline de preprocesado; requiere el codigo de MIRTO para funcionar.
- Licencia "other" / see-page: las condiciones exactas de uso comercial deben verificarse en la pagina del repositorio y en las licencias originales (MIT para Medical-VAE, Apache-2.0 para DINOv2).
- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de modelos entrenados con datos medicos y de vision general, pueden heredar sesgos de sus datasets originales.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero los mapas de anomalia pueden producir falsos positivos o negativos y no deben usarse como diagnostico clinico sin validacion.
- Limitaciones de contexto o idioma: no aplica (modelos de imagen).
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se recomienda validar los hashes SHA-256 y revisar el codigo del proyecto MIRTO antes de integrarlo en entornos productivos.
- No se documentan requisitos de version de PyTorch ni dependencias concretas en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/soumickmj/MIRTO-backbones
- Paper: https://arxiv.org/abs/2610.02136
- Codigo y documentacion: https://github.com/soumickmj/MIRTO
- Medical-VAE original: https://huggingface.co/farzadbz/Medical-VAE
- DINOv2: https://github.com/facebookresearch/dinov2
