# thomas2modyu/LVRAE-XL

## Resumen

LVRAE-XL es un autoencoder latente de alta capacidad desarrollado por thomas2modyu (grupo de investigacion asociado al articulo arXiv:2602.08620, "Improving Reconstruction of Representation Autoencoder"). No es un modelo generativo de texto ni un LLM, sino un componente de vision: un autoencoder de representacion (RAE) que combina un encoder residual de seis capas con un ViT-B/16 de DINOv3 congelado y un decoder XL de 28 capas y 1152 dimensiones. El modelo mapea una imagen de 256x256 a un latente de 16x16x768 y lo reconstruye, con 654,7 millones de parametros totales.

El problema que resuelve es la reconstruccion de imagenes de alta fidelidad en el espacio latente de un modelo de representacion (DINOv3), de modo que ese latente pueda usarse tanto para reconstruir imagenes codificadas como para decodificar muestras generadas por un modelo de difusion. El decoder se ajusto con latentes perturbados por ruido, lo que habilita ambos usos. Es relevante porque propone una alternativa a los VAE clasicos (como los usados en Stable Diffusion) manteniendo el espacio latente de un encoder de representacion preentrenado, y comparte encoder y espacio latente con la variante LVRAE-B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder de representacion (RAE): encoder residual de 6 capas sobre DINOv3 ViT-B/16 congelado + decoder XL de 28 capas y 1152-d |
| Parametros totales | 654.749.571 (655M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de imagen 256x256, latente 16x16x768 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

LV-RAE anade un encoder residual de seis capas a un DINOv3 ViT-B/16 congelado. La imagen de entrada de 256x256 se proyecta a un latente de 16x16x768. El checkpoint LVRAE-XL contiene el encoder residual y el decoder XL (28 capas, dimension 1152), con 655M de parametros en total. El decoder se ajusto (fine-tuning) sobre latentes perturbados con ruido, lo que le permite decodificar tanto imagenes codificadas por el encoder como latentes muestreados por un modelo de difusion.

El modelo comparte encoder y espacio latente con LVRAE-B, la variante de menor capacidad, y segun la model card ofrece la mejor calidad de reconstruccion y generacion de la familia. El articulo de referencia es "Improving Reconstruction of Representation Autoencoder" (Liu et al., arXiv:2602.08620, 2026). No se dispone de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de tecnicas de alineacion como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconstruccion de imagenes: codifica una imagen de 256x256 a un latente 16x16x768 y la reconstruye con el decoder XL.
- Decodificacion de latentes generados: al estar ajustado con latentes perturbados por ruido, puede decodificar muestras producidas por un modelo de difusion (se incluye un script `infer_dit.py` para muestras condicionales por clase de ImageNet).
- Integracion con pipelines de difusion: actua como VAE/autoencoder dentro de un pipeline de generacion de imagenes.
- Compatibilidad con la familia LVRAE: comparte encoder y espacio latente con LVRAE-B, lo que permite intercambiar decoders manteniendo el mismo latente.
- No dispone de capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Reconstruccion y compresion de imagenes en pipelines de vision: usar `infer_vae.py` para codificar un directorio de imagenes a latentes 16x16x768 y reconstruirlas, aprovechando la reduccion de dimension espacial (de 256x256 a 16x16) para almacenar o transmitir representaciones compactas.
- Generacion de imagenes con modelos de difusion: emplear el modelo como autoencoder en un pipeline de difusion, decodificando latentes muestreados por el modelo de difusion (por ejemplo, muestras condicionales por clase de ImageNet con `infer_dit.py`).
- Investigacion en autoencoders de representacion: servir como referencia reproducible para estudiar el compromiso entre fidelidad de reconstruccion y calidad de generacion en espacios latentes de DINOv3.
- Evaluacion comparativa de decoders: al compartir encoder y latente con LVRAE-B, permite comparar directamente el impacto del decoder XL frente al decoder de la variante B sobre las mismas representaciones.
- Prototipado de sistemas de edicion o manipulacion de imagenes en espacio latente: trabajar sobre el latente 16x16x768 para tareas de interpolacion o modificacion antes de decodificar.
- Docencia y experimentacion con arquitecturas RAE: el codigo de inferencia y los checkpoints publicos permiten reproducir el flujo completo (encoder residual + DINOv3 congelado + decoder XL) en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (PSNR, SSIM, FID u otras) ni comparaciones numericas con otros autoencoders.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 2,6 GB en safetensors y el modelo tiene 655M de parametros, por lo que en precision completa (fp32) rondaria los 2,6 GB de pesos y en fp16/bf16 aproximadamente 1,3 GB, mas el coste de activaciones del decoder de 28 capas.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo es compatible con GPU de consumo con suficiente VRAM, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 655M de parametros, aunque no se confirma en la documentacion.
- Opciones de despliegue: la libreria indicada es diffusers; el flujo de inferencia se ejecuta mediante los scripts `infer_vae.py` e `infer_dit.py` del repositorio https://github.com/modyu-liu/LVRAE. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un autoencoder de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| LVRAE-XL | 655M | Imagen 256x256, latente 16x16x768 | no disponible | Hugging Face (thomas2modyu/LVRAE-XL) |
| LVRAE-B | no disponible | Comparte encoder y latente 16x16x768 | no disponible | Hugging Face (thomas2modyu/LVRAE-B) |
| Autoencoders VAE clasicos (p. ej. los de Stable Diffusion) | no disponible | Imagen a latente espacial reducido | no disponible | no disponible |

La comparativa se limita a la variante LVRAE-B de la misma familia, que comparte encoder y espacio latente pero usa un decoder de menor capacidad; segun la model card, LVRAE-XL ofrece la mejor calidad de reconstruccion y generacion. No se dispone de datos numericos para comparar con autoencoders VAE de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo hereda las representaciones del DINOv3 ViT-B/16 congelado, cuyos sesgos no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; en reconstruccion de imagenes puede haber perdida de detalle fino al comprimir a un latente de 16x16x768.
- Limitaciones de contexto o idioma: no aplica; es un modelo de vision sin componente linguistico. La entrada esta fijada a imagenes de 256x256.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no puede asumirse uso comercial sin consultar al autor y al repositorio.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub, lo que sugiere que no ha sido validado por la comunidad; el pipeline no esta disponible en los metadatos; la codificacion requiere descargar los pesos de DINOv3 ViT-B/16 por separado segun la guia de inferencia; y no se publican benchmarks que respalden las afirmaciones de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/thomas2modyu/LVRAE-XL
- Variante LVRAE-B: https://huggingface.co/thomas2modyu/LVRAE-B
- Coleccion de checkpoints LVRAE: https://huggingface.co/collections/thomas2modyu/lvrae
- Codigo e guia de inferencia: https://github.com/modyu-liu/LVRAE
- Paper: https://arxiv.org/abs/2602.08620
